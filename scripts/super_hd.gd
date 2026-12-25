extends Node
## Super HD: PC screen mode only, with the Forward+ renderer.
## Dense meshes are read in the background and drawn in place of the standard ones.
## The standard mesh stays in the scene, undrawn: it still answers clicks and bounds.
const SOLID = preload("res://shaders/super_solid.gdshader")
const CUT = preload("res://shaders/super_cut.gdshader")
const MANIFESTS = {"male":"res://data/bodyparts3d_super_manifest.json","female":"res://data/female_super_manifest.json"}
const MAX_TASKS = 6
# rough, specular, moisture, softness (light passing through), grain size, grain depth, mottling
const TISSUES = {
	"skin":[.52,.42,.0,.38,.0011,.16,.05],
	"muscles":[.48,.45,.14,.10,.0013,.17,.13],
	"skeleton":[.60,.40,.0,.10,.0012,.15,.10],
	"tooth":[.22,.55,.35,.12,.0009,.02,.03],
	"nervous":[.45,.5,.35,.22,.0016,.08,.06],
	"organ":[.38,.5,.45,.20,.0017,.12,.10]}
var atlas: Node3D
var manifests: Dictionary = {"male":{},"female":{}}
var active := false
var meshes: Dictionary = {}
var tasks: Dictionary = {}
var waiting: Array[String] = []
var broken: Dictionary = {}
var nodes: Dictionary = {}
var materials: Dictionary = {}

static func available() -> bool:
	return not OS.has_feature("mobile") and RenderingServer.get_current_rendering_method()=="forward_plus"

func _ready():
	set_process(false)
	for sex in MANIFESTS:
		if not FileAccess.file_exists(MANIFESTS[sex]): continue
		var data=JSON.parse_string(FileAccess.get_file_as_string(MANIFESTS[sex]))
		if data is Dictionary: manifests[sex]=data.get("parts",{})

func manifest() -> Dictionary:
	return manifests[atlas.sex]

# Loaded meshes are kept for both bodies: their keys carry the sex.
func key_of(id: String) -> String:
	return atlas.sex+"/"+id

func _exit_tree():
	for task in tasks.values(): WorkerThreadPool.wait_for_task_completion(task.job)
	tasks.clear()

func set_active(value: bool):
	if active==value: return
	active=value
	if not active: forget_scene()
	atlas.refresh()

func forget_scene():
	# Called before the atlas rebuilds its nodes, and when leaving Super HD.
	for id in nodes:
		if is_instance_valid(nodes[id]):
			if atlas.standard_nodes.has(id) and is_instance_valid(atlas.standard_nodes[id]): draw_layers(atlas.standard_nodes[id],1)
			nodes[id].queue_free()
	nodes.clear()
	waiting.clear()

func draw_layers(node: Node, value: int):
	if node is MeshInstance3D: node.layers=value
	for child in node.get_children(): draw_layers(child,value)

func detailed(id: String) -> bool:
	return active and nodes.has(id)

func sync_part(id: String, visible: bool, material: Material):
	if not manifest().has(id): return
	var key: String=key_of(id)
	if nodes.has(id): nodes[id].material_override=material
	elif visible and meshes.has(key): show_part(id,material)
	elif visible and not tasks.has(key) and not waiting.has(id) and not broken.has(key):
		waiting.append(id)
		set_process(true)

func show_part(id: String, material: Material):
	var node := MeshInstance3D.new()
	node.mesh=meshes[key_of(id)]
	node.material_override=material
	atlas.groups[id].add_child(node)
	draw_layers(atlas.standard_nodes[id],0)
	nodes[id]=node

func pending() -> int:
	return waiting.size()+tasks.size()

func _process(_delta):
	var changed := false
	for key in tasks.keys():
		var task: Dictionary=tasks[key]
		if not WorkerThreadPool.is_task_completed(task.job): continue
		WorkerThreadPool.wait_for_task_completion(task.job)
		tasks.erase(key)
		if task.box.is_empty():
			broken[key]=true
			push_warning("Maillage Super HD illisible : "+key)
		else:
			meshes[key]=task.box[0]
			changed=true
	while tasks.size()<MAX_TASKS and not waiting.is_empty():
		var id: String=waiting.pop_front()
		if meshes.has(key_of(id)) or not atlas.groups.has(id) or not atlas.groups[id].visible: continue
		var box: Array=[]
		var record: Dictionary=manifest()[id]
		var shape: String="res://"+str(record.asset)
		var faces: String="res://"+str(record.get("faces",record.asset))
		tasks[key_of(id)]={"box":box,"job":WorkerThreadPool.add_task(func():
			var mesh: ArrayMesh=read_mesh(faces,shape)
			if mesh: box.append(mesh))}
	if changed and active: atlas.refresh()
	if pending()==0: set_process(false)

# CHD1: vertex and triangle counts, then positions, normals and indices, each one a
# deflated Godot variant (packed array), so no script loop runs over the vertices.
# CHF1 (female body): a vertex count, then positions and normals only. Its faces are
# those of the male file.
static func read_mesh(path: String, shape_path: String="") -> ArrayMesh:
	var file := FileAccess.open(path,FileAccess.READ)
	if file==null or file.get_buffer(4).get_string_from_ascii()!="CHD1": return null
	file.get_32()
	file.get_32()
	var parts: Array=[]
	if shape_path!="" and shape_path!=path:
		var shape := FileAccess.open(shape_path,FileAccess.READ)
		if shape==null or shape.get_buffer(4).get_string_from_ascii()!="CHF1": return null
		shape.get_32()
		for i in 2: parts.append(read_blob(shape))
		for i in 2: file.seek(file.get_position()+8+peek_size(file))
		parts.append(read_blob(file))
	else:
		for i in 3: parts.append(read_blob(file))
	if not parts[0] is PackedVector3Array or not parts[1] is PackedVector3Array or not parts[2] is PackedInt32Array: return null
	if parts[0].is_empty() or parts[0].size()!=parts[1].size(): return null
	var arrays: Array=[]
	arrays.resize(Mesh.ARRAY_MAX)
	arrays[Mesh.ARRAY_VERTEX]=parts[0]
	arrays[Mesh.ARRAY_NORMAL]=parts[1]
	arrays[Mesh.ARRAY_INDEX]=parts[2]
	var mesh := ArrayMesh.new()
	mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,arrays)
	return mesh

static func read_blob(file: FileAccess) -> Variant:
	var raw: int=file.get_32()
	var packed: PackedByteArray=file.get_buffer(file.get_32())
	return bytes_to_var(packed.decompress(raw,FileAccess.COMPRESSION_DEFLATE))

static func peek_size(file: FileAccess) -> int:
	var start: int=file.get_position()
	file.seek(start+4)
	var size: int=file.get_32()
	file.seek(start)
	return size

static func tissue_of(p: Dictionary) -> String:
	if p.get("study_group","")=="teeth": return "tooth"
	return p.system if TISSUES.has(p.system) else "organ"

func material_for(base: StandardMaterial3D, p: Dictionary, cut: bool) -> ShaderMaterial:
	var tissue: String=tissue_of(p)
	var key: String=str(base.get_instance_id())+tissue+("/cut" if cut else "")
	if materials.has(key): return materials[key]
	var material := ShaderMaterial.new()
	material.shader=CUT if cut else SOLID
	var t: Array=TISSUES[tissue]
	material.set_shader_parameter("base_color",base.albedo_color.darkened(.35) if base.emission_enabled else base.albedo_color)
	material.set_shader_parameter("surface_roughness",t[0])
	material.set_shader_parameter("surface_specular",t[1])
	material.set_shader_parameter("moisture",t[2])
	material.set_shader_parameter("softness",t[3])
	material.set_shader_parameter("grain_size",t[4])
	material.set_shader_parameter("grain_depth",t[5])
	material.set_shader_parameter("mottling",t[6])
	var glow: Color=base.emission*base.emission_energy_multiplier*.4 if base.emission_enabled else Color.BLACK
	material.set_shader_parameter("glow_color",Vector3(glow.r,glow.g,glow.b))
	materials[key]=material
	return material

# --- Stage: light, shadows and camera --------------------------------------

static func dress_stage(on: bool, vp: Viewport, key: DirectionalLight3D, fill: DirectionalLight3D, env: Environment):
	env.tonemap_mode=Environment.TONE_MAPPER_ACES if on else Environment.TONE_MAPPER_LINEAR
	env.tonemap_exposure=.74 if on else 1.0
	env.ssao_enabled=on
	# Tone mapping darkens the backdrop: start from a lighter one.
	env.background_color=Color("#1d3038") if on else Color("#10242f")
	env.ambient_light_source=Environment.AMBIENT_SOURCE_SKY if on else Environment.AMBIENT_SOURCE_COLOR
	env.reflected_light_source=Environment.REFLECTION_SOURCE_SKY if on else Environment.REFLECTION_SOURCE_BG
	key.light_angular_distance=1.6 if on else 0.0
	key.directional_shadow_mode=DirectionalLight3D.SHADOW_ORTHOGONAL if on else DirectionalLight3D.SHADOW_PARALLEL_4_SPLITS
	if not on:
		key.directional_shadow_max_distance=100.0
		vp.scaling_3d_scale=1.0
		return
	if env.sky==null:
		# A soft studio: only seen in reflections and ambient light, never as a background.
		var studio := ProceduralSkyMaterial.new()
		studio.sky_top_color=Color("#cfe0ea")
		studio.sky_horizon_color=Color("#7d94a1")
		studio.ground_horizon_color=Color("#5b6a72")
		studio.ground_bottom_color=Color("#1c2529")
		studio.sun_angle_max=0.0
		env.sky=Sky.new()
		env.sky.sky_material=studio
	env.ambient_light_energy=.6
	env.ssao_intensity=3.0
	env.ssao_power=1.5
	env.ssao_light_affect=.2
	key.sky_mode=DirectionalLight3D.SKY_MODE_LIGHT_ONLY
	fill.sky_mode=DirectionalLight3D.SKY_MODE_LIGHT_ONLY
	key.light_energy=1.65
	fill.light_energy=.9
	key.shadow_bias=.03
	key.shadow_normal_bias=.8
	vp.msaa_3d=Viewport.MSAA_4X
	RenderingServer.directional_shadow_atlas_set_size(8192,true)
	RenderingServer.directional_soft_shadow_filter_set_quality(RenderingServer.SHADOW_QUALITY_SOFT_HIGH)
	RenderingServer.environment_set_ssao_quality(RenderingServer.ENV_SSAO_QUALITY_HIGH,false,.5,2,50,300)
	RenderingServer.sub_surface_scattering_set_quality(RenderingServer.SUB_SURFACE_SCATTERING_QUALITY_HIGH)

static func follow_camera(cam: Camera3D, distance: float, key: DirectionalLight3D, fill: DirectionalLight3D, env: Environment):
	# The studio turns with the viewer, so that the side being studied is always lit,
	# and shadows and contact shading keep their fineness at every zoom level.
	key.global_basis=cam.global_basis*Basis.from_euler(Vector3(-.62,-.68,0))
	fill.global_basis=cam.global_basis*Basis.from_euler(Vector3(-.35,2.45,0))
	key.directional_shadow_max_distance=distance*1.8+.12
	env.ssao_radius=clampf(distance*.035,.002,.09)
