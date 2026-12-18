extends Node3D
const Model = preload("res://scripts/atlas_model.gd")
var atlas
var origin: XROrigin3D
var right: XRController3D
var left: XRController3D
var info: Label3D
var model_title: Label3D
var provenance: Label3D
var slice_info: Label3D
var phase: int = 0
var queued_controllers: Array[XRController3D] = []
var page_index = 0
var zoomed_part: bool = false
var info_pages: Array[String] = []
var related_pages: Dictionary = {}

func _ready():
	var env = WorldEnvironment.new()
	var resource = Environment.new()
	resource.background_mode = Environment.BG_COLOR
	resource.background_color = Color("#132730")
	resource.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	resource.ambient_light_color = Color("#e6f4fb")
	resource.ambient_light_energy = .8
	env.environment=resource
	add_child(env)
	var light = DirectionalLight3D.new()
	light.rotation_degrees=Vector3(-45,-20,0)
	light.light_energy=1.2
	add_child(light)
	var floor_mesh=MeshInstance3D.new()
	var plane=PlaneMesh.new()
	plane.size=Vector2(12,12)
	floor_mesh.mesh=plane
	var mat=StandardMaterial3D.new()
	mat.albedo_color=Color("#163644")
	floor_mesh.material_override=mat
	add_child(floor_mesh)
	atlas=Model.new()
	add_child(atlas)
	atlas.position=Vector3(0,0,-1.8)
	origin=XROrigin3D.new()
	add_child(origin)
	var c=XRCamera3D.new()
	origin.add_child(c)
	left=make_controller("left_hand")
	right=make_controller("right_hand")
	model_title=make_label(Vector3(0,2.02,-1.8),"CORPS INTÉRIEUR",30,Color("#8de9d9"))
	model_title.pixel_size=.004
	info=make_label(Vector3(.78,1.86,-1.85),"Pointez une structure\net pressez la gâchette.\n\nMaillages source sur le modèle masculin.\nRégions : organes, muscles des bras, jambes et pieds.",24,Color("#f5ede1"))
	info.width=380
	info.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART
	info.pixel_size=.0027
	info.horizontal_alignment=HORIZONTAL_ALIGNMENT_LEFT
	info.vertical_alignment=VERTICAL_ALIGNMENT_TOP
	for row in [["Couche suivante","peel"],["Organes","organs"],["Squelette","bones"],["Homme / Femme","sex"],["Isoler","isolate"],["Masquer","hide"],["Tourner ←","rotate_l"],["Tourner →","rotate_r"],["Restaurer","reset"],["Zoom / retour","zoom"],["3D source seule","source_only"],["Région suivante","region"]]:
		var i=["peel","organs","bones","sex","isolate","hide","rotate_l","rotate_r","reset","zoom","source_only","region"].find(row[1])
		make_button(Vector3(-.72,1.84-i*.15,-1.66),row[0],row[1])
	slice_info=make_label(Vector3(-1.22,1.93,-1.66),"Sans coupe",18,Color("#9be7dc"))
	slice_info.pixel_size=.0022
	for row in [["Coupe / axe","slice_axis"],["Plan −","slice_minus"],["Plan +","slice_plus"],["Inverser","slice_flip"],["Sans coupe","slice_clear"]]:
		var i=["slice_axis","slice_minus","slice_plus","slice_flip","slice_clear"].find(row[1])
		make_button(Vector3(-1.22,1.66-i*.15,-1.66),row[0],row[1])
	make_button(Vector3(.78,.68,-1.72),"Fiche +","detail")
	make_button(Vector3(.78,.53,-1.72),"Précédent","previous")
	make_button(Vector3(.78,.38,-1.72),"Suivant","next")
	make_button(Vector3(.78,.23,-1.72),"Lien anatomique","related")
	provenance=make_label(Vector3(0,.18,-1.72),"BodyParts3D / DBCLS · CC BY-SA 2.1 JP",16,Color("#e9b983"))
	update_provenance()

func make_label(pos: Vector3, txt: String, size: int, color: Color) -> Label3D:
	var l=Label3D.new()
	l.text=txt
	l.font_size=size
	l.pixel_size=.003
	l.modulate=color
	l.outline_size=4
	l.position=pos
	add_child(l)
	return l

func make_button(pos: Vector3, txt: String, command: String):
	var body=StaticBody3D.new()
	body.position=pos
	body.collision_layer=2
	body.set_meta("command",command)
	add_child(body)
	var mesh=MeshInstance3D.new()
	var m=BoxMesh.new()
	m.size=Vector3(.44,.12,.045)
	mesh.mesh=m
	var mat=StandardMaterial3D.new()
	mat.albedo_color=Color("#215867")
	mesh.material_override=mat
	body.add_child(mesh)
	var shape=CollisionShape3D.new()
	var box_shape=BoxShape3D.new()
	box_shape.size=m.size
	shape.shape=box_shape
	body.add_child(shape)
	make_label(pos+Vector3(0,0,.026),txt,24,Color("#eef7f4"))

func make_controller(tracker_name: String) -> XRController3D:
	var controller=XRController3D.new()
	controller.tracker=tracker_name
	controller.pose="aim"
	origin.add_child(controller)
	var beam=MeshInstance3D.new()
	var m=BoxMesh.new()
	m.size=Vector3(.004,.004,3.0)
	beam.mesh=m
	beam.position.z=-1.5
	var mat=StandardMaterial3D.new()
	mat.shading_mode=BaseMaterial3D.SHADING_MODE_UNSHADED
	mat.albedo_color=Color("#54e0cf")
	beam.material_override=mat
	controller.add_child(beam)
	controller.button_pressed.connect(func(name): if name=="trigger_click": queued_controllers.append(controller))
	return controller

func _physics_process(_delta):
	for c in queued_controllers: activate(c)
	queued_controllers.clear()

func activate(controller: XRController3D):
	if not controller.get_is_active(): return
	var from=controller.global_position
	var to=from-controller.global_transform.basis.z*5.0
	var q=PhysicsRayQueryParameters3D.create(from,to,2)
	var panel_hit: Dictionary=get_world_3d().direct_space_state.intersect_ray(q)
	var part_hit: Dictionary=atlas.pick_hit(from,to)
	var hit: Dictionary=panel_hit
	if not part_hit.is_empty() and (panel_hit.is_empty() or from.distance_squared_to(part_hit.position)<from.distance_squared_to(panel_hit.position)):
		hit=part_hit
	if hit.has("collider"):
		var c=hit.collider
		if c.has_meta("command"): command(str(c.get_meta("command")))
		elif c.has_meta("part_id"):
			var id=str(c.get_meta("part_id"))
			atlas.choose(id,false)
			show_info(id)

func show_info(id: String):
	if id=="": return
	var p=atlas.index[id]
	related_pages.clear()
	info_pages=[p.name+"\n"+Model.LABELS[p.system]+"\n\n"+p.location+"\n\n"+p.function+"\n\n"+p.structure]
	if p.detail!="":
		for paragraph in p.detail.split("\n"):
			info_pages.append(p.name+"\n\n"+paragraph)
	info_pages.append(p.name+"\n\n"+atlas.source_description(id)+("\n\nBodyParts3D © DBCLS. Dérivés CC BY-SA 2.1 JP. Maillages réduits et alignés." if atlas.is_source(id) else "")+"\n\nÀ titre pédagogique.")
	for target in atlas.available_related(id):
		related_pages[info_pages.size()]=target
		info_pages.append(p.name+"\n\nStructure associée :\n"+atlas.index[target].name+"\n\nAppuyez sur Lien anatomique pour ouvrir cette fiche.")
	page_index=0
	render_page()

func follow_related():
	if info_pages.is_empty() or related_pages.is_empty(): return
	if not related_pages.has(page_index):
		page_index=related_pages.keys()[0]
		render_page()
		return
	var target: String = related_pages[page_index]
	if not atlas.available_related(atlas.selected).has(target): return
	if zoomed_part: zoom_selected()
	atlas.choose(target,true)
	show_info(target)
	zoom_selected()

func render_page():
	if info_pages.is_empty(): return
	info.text=info_pages[page_index]+"\n\n"+str(page_index+1)+"/"+str(info_pages.size())

func browse(direction: int):
	var available: Array[String]=[]
	for p in atlas.catalog:
		if atlas.groups.has(p.id) and atlas.enabled.get(p.system,false) and atlas.matches_region(p.id,atlas.region_filter) and (not atlas.source_only or atlas.is_source(p.id)):
			available.append(p.id)
	if available.is_empty(): return
	var i=available.find(atlas.selected)
	var id=available[posmod(i+direction,available.size())]
	if zoomed_part: zoom_selected()
	atlas.isolated=""
	atlas.hidden.erase(id)
	atlas.choose(id,false)
	show_info(id)

func frame_region():
	atlas.scale=Vector3.ONE
	atlas.position=Vector3(0,0,-1.8)
	if atlas.region_filter=="": return
	var b: AABB = atlas.region_bounds()
	var extent: float = maxf(b.size.x,maxf(b.size.y,b.size.z))
	if extent<.001: return
	var factor=clampf(.62/extent,.6,10.0)
	atlas.scale=Vector3.ONE*factor
	atlas.position=Vector3(0,1.3,-1.8)-atlas.basis*b.get_center()

func zoom_selected():
	if zoomed_part:
		zoomed_part=false
		atlas.isolated=""
		atlas.refresh()
		frame_region()
		return
	if atlas.selected=="": return
	var id=atlas.selected
	atlas.isolated=id
	atlas.hidden.erase(id)
	atlas.refresh()
	var factor=clampf(.55/atlas.extent_of(id),1.0,45.0)
	atlas.scale=Vector3.ONE*factor
	atlas.position=Vector3(0,1.3,-1.8)-atlas.basis*atlas.center_of(id)
	zoomed_part=true

func command(cmd: String):
	if cmd in ["peel","organs","bones","sex","reset","source_only","region"]:
		zoomed_part=false
		atlas.scale=Vector3.ONE
		atlas.position=Vector3(0,0,-1.8)
	match cmd:
		"peel":
			phase=(phase+1)%4
			match phase:
				0: atlas.show_preset(["skin"])
				1: atlas.show_preset(["muscles"])
				2: atlas.show_preset(["cardio","respiratory","digestive","urinary","nervous","lymphatic","endocrine","reproductive"])
				3: atlas.show_preset(["skeleton"])
		"organs": atlas.show_preset(["cardio","respiratory","digestive","urinary","nervous","lymphatic","endocrine","reproductive"])
		"bones": atlas.show_preset(["skeleton"])
		"sex": atlas.set_slice(0); atlas.set_sex("female" if atlas.sex=="male" else "male"); info_pages.clear(); info.text="Modèle "+("femme" if atlas.sex=="female" else "homme"); update_provenance()
		"isolate": atlas.isolate()
		"hide": atlas.hide_selected()
		"rotate_l": rotate_model(deg_to_rad(30))
		"rotate_r": rotate_model(deg_to_rad(-30))
		"next": browse(1)
		"related": follow_related()
		"previous": browse(-1)
		"detail":
			if not info_pages.is_empty():
				page_index=(page_index+1)%info_pages.size()
				render_page()
		"source_only":
			atlas.set_source_only(not atlas.source_only)
			info_pages.clear()
			info.text="Sources 3D uniquement" if atlas.source_only else "Mode mixte" if atlas.sex=="male" else "Pas de maillages féminins importés."
			update_provenance()
			frame_region()
		"region":
			var keys: Array = Model.REGIONS.keys()
			var next_key: String=""
			for step in range(1,keys.size()+1):
				var candidate: String=keys[(keys.find(atlas.region_filter)+step)%keys.size()]
				if atlas.region_available(candidate):
					next_key=candidate
					break
			atlas.set_region(next_key)
			frame_region()
			info_pages.clear()
			info.text=Model.REGIONS[next_key]+"\n\nPointez une structure ou utilisez Précédent / Suivant."
		"zoom": zoom_selected()
		"slice_axis":
			var next_axis: int=(atlas.slice_mode+1)%4
			atlas.set_slice(next_axis,atlas.slice_fraction,atlas.slice_reverse)
		"slice_minus":
			if atlas.slice_mode!=0: atlas.set_slice(atlas.slice_mode,atlas.slice_fraction-0.1,atlas.slice_reverse)
		"slice_plus":
			if atlas.slice_mode!=0: atlas.set_slice(atlas.slice_mode,atlas.slice_fraction+0.1,atlas.slice_reverse)
		"slice_flip":
			if atlas.slice_mode!=0: atlas.set_slice(atlas.slice_mode,atlas.slice_fraction,not atlas.slice_reverse)
		"slice_clear": atlas.set_slice(0)
		"reset": atlas.set_slice(0); atlas.scale=Vector3.ONE; atlas.position=Vector3(0,0,-1.8); atlas.rotation=Vector3.ZERO; atlas.set_source_only(false); atlas.show_preset(["skin"]); atlas.selected=""; atlas.refresh(); phase=0; info_pages.clear(); info.text="Pointez une structure et pressez la gâchette."; update_provenance()
	if is_instance_valid(slice_info): slice_info.text=atlas.slice_caption().replace(" · ","\n")

func rotate_model(angle: float):
	atlas.rotate_y(angle)
	if zoomed_part and atlas.selected!="":
		atlas.position=Vector3(0,1.3,-1.8)-atlas.basis*atlas.center_of(atlas.selected)
	elif atlas.region_filter!="":
		frame_region()

func update_provenance():
	if atlas.sex=="female":
		provenance.text="Modèle féminin schématique · muscles V11/V12 sur homme"
	else:
		provenance.text=("Sources seules · " if atlas.source_only else "Mode mixte · ")+"BodyParts3D / DBCLS CC BY-SA 2.1 JP"

