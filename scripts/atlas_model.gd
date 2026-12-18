extends Node3D
const LABELS = {"skin":"Peau", "muscles":"Muscles", "skeleton":"Squelette", "cardio":"Cardiovasculaire", "respiratory":"Respiratoire", "digestive":"Digestif", "urinary":"Urinaire", "nervous":"Nerveux", "lymphatic":"Lymphatique", "endocrine":"Endocrinien", "reproductive":"Reproducteur"}
const COLORS = {"skin":"c39076","muscles":"a34a4e","skeleton":"f4e3bf","cardio":"c54755","respiratory":"c6a9a9","digestive":"ba8065","urinary":"916765","nervous":"e0b972","lymphatic":"88c7a2","endocrine":"9d80bf","reproductive":"d887a8"}
const LAYERS = ["skin","muscles","skeleton","cardio","respiratory","digestive","urinary","nervous","lymphatic","endocrine","reproductive"]
const ORGAN_LAYERS = ["cardio","respiratory","digestive","urinary","nervous","lymphatic","endocrine","reproductive"]
const REGIONS = {"":"Corps entier", "head":"Crâne et os de la tête", "torso":"Thorax et rachis", "hand_droit":"Main droite", "hand_gauche":"Main gauche", "foot_droit":"Pied droit", "foot_gauche":"Pied gauche", "viscera_head":"Tête et cou · organes", "viscera_thorax":"Thorax · organes", "viscera_abdomen":"Abdomen · organes", "viscera_pelvis":"Bassin · organes", "viscera_cardiac_detail":"Cœur · détails", "viscera_brain_detail":"Encéphale · détails"}
var region_filter: String = ""
var catalog: Array = []
var index: Dictionary = {}
var groups: Dictionary = {}
var enabled: Dictionary = {}
var hidden: Dictionary = {}
var selected: String = ""
var isolated: String = ""
var sex: String = "male"
var materials: Dictionary = {}
var schematic_materials: Dictionary = {}
var source_manifest: Dictionary = {}
var source_parts: Dictionary = {}
var real_bounds: Dictionary = {}
var source_only: bool = false
var selected_mat: StandardMaterial3D

func _ready():
	for k in LAYERS:
		enabled[k] = k == "skin"
		var mat = StandardMaterial3D.new()
		mat.albedo_color = Color.html(COLORS[k])
		mat.roughness = 0.65
		materials[k] = mat
		var schematic = mat.duplicate()
		if k != "skin":
			schematic.albedo_color = mat.albedo_color.lerp(Color("#798f96"), 0.53)
		schematic_materials[k] = schematic
	var vein = StandardMaterial3D.new()
	vein.albedo_color=Color("#567fc8")
	vein.roughness=.65
	materials["vein"]=vein
	var schematic_vein = vein.duplicate()
	schematic_vein.albedo_color=vein.albedo_color.lerp(Color("#798f96"),.53)
	schematic_materials["vein"]=schematic_vein
	selected_mat = StandardMaterial3D.new()
	selected_mat.albedo_color = Color("#58f3cf")
	selected_mat.emission_enabled = true
	selected_mat.emission = Color("#1c887f")
	selected_mat.emission_energy_multiplier = 0.2
	var imported_manifest = JSON.parse_string(FileAccess.get_file_as_string("res://data/bodyparts3d_manifest.json"))
	if imported_manifest is Dictionary:
		source_manifest = imported_manifest.get("parts",{})
	var data = JSON.parse_string(FileAccess.get_file_as_string("res://data/catalog.json"))
	if data is Array:
		catalog = data
		for p in catalog:
			index[p.id] = p
	rebuild()

func vec(a: Array) -> Vector3:
	return Vector3(float(a[0]),float(a[1]),float(a[2]))

func rebuild():
	for g in groups.values():
		remove_child(g)
		g.queue_free()
	groups.clear()
	source_parts.clear()
	real_bounds.clear()
	for p in catalog:
		if p.sex != "both" and p.sex != sex:
			continue
		var group = Node3D.new()
		group.name = p.id
		add_child(group)
		groups[p.id] = group
		# The supplied source meshes describe one adult male, never substitute
		# these assets for an explicitly female anatomical model.
		var path = "res://models/" + sex + "/" + p.id + ".glb"
		if not ResourceLoader.exists(path):
			path = "res://models/" + p.id + ".glb"
		var imported = false
		if ResourceLoader.exists(path):
			var packed = load(path)
			if packed is PackedScene:
				var mesh_scene = packed.instantiate()
				group.add_child(mesh_scene)
				register_imported(mesh_scene, p, group)
				imported = real_bounds.has(p.id)
				if imported and sex=="male" and source_manifest.has(p.id):
					source_parts[p.id]=source_manifest[p.id]
				if not imported:
					group.remove_child(mesh_scene)
					mesh_scene.queue_free()
		if not imported:
			for shape_data in p.shapes:
				make_piece(group, shape_data, p)
			if p.id == "skin" and sex == "female":
				for x in [-1,1]:
					make_piece(group,{"type":"ellipsoid","center":[x*0.075,1.365,0.083],"size":[0.125,0.12,0.10]},p)
	if source_parts.is_empty(): source_only=false
	refresh()

func material_key(p: Dictionary) -> String:
	return "vein" if p.get("color_role","")=="vein" else p.system

func color_note(id: String) -> String:
	if not index.has(id): return ""
	match index[id].get("color_role",""):
		"vein": return "Bleu : code de repérage des veines, indépendamment de l'oxygénation."
		"artery": return "Rouge : code de repérage des artères, indépendamment de l'oxygénation."
	return ""

func register_imported(node: Node, p: Dictionary, group: Node3D):
	if node is MeshInstance3D and node.mesh:
		node.set_meta("pick_mesh",true)
		node.material_override = materials[material_key(p)]
		# Union all transformed mesh AABBs in the group's anatomical coordinates.
		var transformed: AABB = (group.global_transform.affine_inverse() * node.global_transform) * node.mesh.get_aabb()
		if real_bounds.has(p.id):
			real_bounds[p.id] = real_bounds[p.id].merge(transformed)
		else:
			real_bounds[p.id] = transformed
		var body = StaticBody3D.new()
		body.set_meta("part_id",p.id)
		node.add_child(body)
		var shape = CollisionShape3D.new()
		shape.shape = node.mesh.create_trimesh_shape()
		body.add_child(shape)
	for c in node.get_children():
		if not c is StaticBody3D:
			register_imported(c,p,group)

func is_source(id: String) -> bool:
	return source_parts.has(id)

func source_description(id: String) -> String:
	var color: String = color_note(id)
	var suffix: String = "\n"+color if color!="" else ""
	if is_source(id):
		var fma = ", ".join(PackedStringArray(source_parts[id].get("fma",[])))
		var note: String = index[id].get("mesh_notes","")
		return "BodyParts3D 3.0 • "+fma+" • maillage adapté et réduit"+("\n"+note if note!="" else "")+suffix
	var note: String = index[id].get("mesh_notes","") if index.has(id) else ""
	return "Représentation schématique : maillage anatomique à intégrer."+("\n"+note if note!="" else "")+suffix

func available_related(id: String) -> Array[String]:
	var result: Array[String] = []
	if not index.has(id): return result
	for target in index[id].get("related",[]):
		if groups.has(target) and (not source_only or is_source(target)):
			result.append(target)
	return result

func set_source_only(value: bool):
	source_only = value and not source_parts.is_empty()
	isolated=""
	if source_only:
		if selected!="" and not is_source(selected): selected=""
		var any_active=false
		for id in source_parts:
			if enabled.get(index[id].system,false): any_active=true
		if not any_active:
			for k in LAYERS: enabled[k]=k=="skeleton"
	refresh()

func make_piece(group: Node3D, s: Dictionary, p: Dictionary):
	var body = StaticBody3D.new()
	body.set_meta("part_id",p.id)
	group.add_child(body)
	var mesh_instance = MeshInstance3D.new()
	mesh_instance.set_meta("pick_mesh",true)
	body.add_child(mesh_instance)
	var col = CollisionShape3D.new()
	body.add_child(col)
	if s.type == "ellipsoid":
		var size_v = vec(s.size)
		var m = SphereMesh.new()
		m.radius = 0.5
		m.height = 1.0
		m.radial_segments = 20
		m.rings = 12
		mesh_instance.mesh = m
		mesh_instance.scale = size_v
		var shape = BoxShape3D.new()
		shape.size = size_v
		col.shape = shape
		body.position = vec(s.center)
	elif s.type == "segment":
		var a = vec(s.a)
		var b = vec(s.b)
		var d = b-a
		var radius = float(s.radius)
		var m = CapsuleMesh.new()
		m.radius = radius
		m.height = d.length()+radius*2.0
		m.radial_segments = 12
		m.rings = 6
		mesh_instance.mesh = m
		var shape = CapsuleShape3D.new()
		shape.radius = radius
		shape.height = m.height
		col.shape = shape
		body.position = (a+b)*0.5
		if d.length() > 0.00001:
			body.quaternion = Quaternion(Vector3.UP,d.normalized())
	mesh_instance.material_override = materials[material_key(p)]

func matches_region(id: String, key: String) -> bool:
	if key=="": return true
	if not index.has(id): return false
	var p: Dictionary = index[id]
	if key=="viscera_cardiac_detail": return p.get("study_group","")=="cardiac"
	if key=="viscera_brain_detail": return p.get("study_group","")=="brain"
	if key.begins_with("viscera_"):
		if not ORGAN_LAYERS.has(p.system): return false
		var place: String = p.region.to_lower()
		match key:
			"viscera_head": return place.contains("tête") or place.contains("cou")
			"viscera_thorax": return place.contains("thorax")
			"viscera_abdomen": return place.contains("abdomen")
			"viscera_pelvis": return place.contains("bassin")
		return false
	if p.system!="skeleton": return false
	if key=="head": return p.region=="Tête"
	if key=="torso": return p.region in ["Thorax","Cou","Abdomen"]
	var side: String = "droit" if key.ends_with("droit") else "gauche"
	if key.begins_with("hand_"):
		return p.region=="Main" and id.contains("_"+side+"_")
	if key.begins_with("foot_"):
		return p.region=="Pied" and id.contains("_"+side+"_")
	return false

func set_region(key: String):
	if not REGIONS.has(key): return
	var organs: bool = key.begins_with("viscera_") or (key=="" and region_filter.begins_with("viscera_"))
	region_filter=key
	isolated=""
	hidden.clear()
	selected=""
	for k in LAYERS: enabled[k]=ORGAN_LAYERS.has(k) if organs else k=="skeleton"
	refresh()

func region_bounds() -> AABB:
	var box := AABB()
	var first := true
	for id in groups:
		if not matches_region(id,region_filter) or (source_only and not is_source(id)): continue
		var b: AABB = bounds_of(id)
		box=b if first else box.merge(b)
		first=false
	return box

func refresh():
	for id in groups:
		var g: Node3D = groups[id]
		var p = index[id]
		var show_it = matches_region(id,region_filter) and not hidden.has(id) and (not source_only or is_source(id)) and (id == isolated if isolated != "" else enabled.get(p.system,false))
		if p.get("detail_only",false) and not region_filter.ends_with("_detail") and selected!=id and isolated!=id:
			show_it=false
		g.visible = show_it
		var part_mat = materials[material_key(p)] if is_source(id) else schematic_materials[material_key(p)]
		update_child(g, show_it, selected_mat if selected == id else part_mat)

func update_child(node: Node, active: bool, mat: Material):
	if node is StaticBody3D:
		node.collision_layer = 1 if active else 0
	if node is MeshInstance3D and node.has_meta("pick_mesh"):
		node.material_override = mat
	for child in node.get_children():
		update_child(child,active,mat)

func set_sex(value: String):
	region_filter=""
	sex = value
	source_only=false
	selected = ""
	isolated = ""
	hidden.clear()
	rebuild()

func set_layer(layer: String, on: bool):
	region_filter=""
	isolated = ""
	enabled[layer] = on
	if on and layer != "skin":
		enabled.skin = false
	refresh()

func show_preset(layers: Array):
	region_filter=""
	isolated = ""
	hidden.clear()
	for k in LAYERS:
		enabled[k] = layers.has(k)
	refresh()

func choose(id: String, reveal: bool = true):
	if not index.has(id) or not groups.has(id) or (source_only and not is_source(id)):
		return
	selected = id
	if reveal:
		if not matches_region(id,region_filter): region_filter=""
		var layer: String = index[id].system
		isolated = ""
		hidden.erase(id)
		for k in LAYERS:
			enabled[k] = k == layer
	refresh()

func isolate():
	if selected == "":
		return
	hidden.erase(selected)
	isolated = "" if isolated == selected else selected
	refresh()

func hide_selected():
	if selected != "":
		hidden[selected] = true
		isolated = ""
		refresh()

func bounds_of(id: String) -> AABB:
	if real_bounds.has(id): return real_bounds[id]
	if not index.has(id): return AABB(Vector3(-.2,.0,-.2),Vector3(.4,1.8,.4))
	var bounds := AABB()
	var first = true
	for s in index[id].shapes:
		var b: AABB
		if s.type=="ellipsoid":
			var size=vec(s.size)
			b=AABB(vec(s.center)-size*.5,size)
		else:
			var a=vec(s.a)
			var z=vec(s.b)
			var pad=Vector3.ONE*float(s.radius)
			var low=a.min(z)-pad
			b=AABB(low,a.max(z)+pad-low)
		bounds=b if first else bounds.merge(b)
		first=false
	return bounds

func extent_of(id: String) -> float:
	var size=bounds_of(id).size
	return maxf(maxf(size.x,size.y),size.z)

func center_of(id: String) -> Vector3:
	return bounds_of(id).get_center()

func pick(from: Vector3, to: Vector3) -> String:
	var query = PhysicsRayQueryParameters3D.create(from,to,1)
	var hit = get_world_3d().direct_space_state.intersect_ray(query)
	if hit.has("collider") and hit.collider.has_meta("part_id"):
		return str(hit.collider.get_meta("part_id"))
	return ""
