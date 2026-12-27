extends Node3D
const Quality = preload("res://scripts/quality.gd")
const Model = preload("res://scripts/atlas_model.gd")
const PAGE_LINES = 15 ## Lines between the top of the text and the "Fiche +" button.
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
var quality_device := "pcvr"
var quality_level := 1
var quality_label: Label3D
var zoom_label: Label3D
var graphics_key: DirectionalLight3D
var graphics_fill: DirectionalLight3D
var graphics_env: Environment
var zoom_factor := 1.0
var report_elapsed := 0.0

func _ready():
	var env = WorldEnvironment.new()
	var resource = Environment.new()
	resource.background_mode = Environment.BG_COLOR
	resource.background_color = Color("#132730")
	resource.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	resource.ambient_light_color = Color("#e6f4fb")
	resource.ambient_light_energy = .8
	env.environment=resource
	graphics_env=resource
	add_child(env)
	var light = DirectionalLight3D.new()
	light.rotation_degrees=Vector3(-45,-20,0)
	light.light_energy=1.2
	add_child(light)
	graphics_key=light
	graphics_fill=DirectionalLight3D.new()
	graphics_fill.rotation_degrees=Vector3(-25,145,0)
	graphics_fill.light_color=Color("#b5deef")
	add_child(graphics_fill)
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
	c.near=.02
	origin.add_child(c)
	left=make_controller("left_hand")
	right=make_controller("right_hand")
	model_title=make_label(Vector3(0,2.02,-1.8),"CORPS INTÉRIEUR",30,Color("#8de9d9"))
	model_title.pixel_size=.004
	info=make_label(Vector3(.42,1.86,-1.85),"Pointez une structure\net pressez la gâchette.\n\nModèles masculin et féminin.\nRégions : organes, muscles des membres, du tronc et du cou.",24,Color("#f5ede1"))
	info.width=440 # Ends before the zoom column.
	info.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART
	info.pixel_size=.0021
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
	# Additional controls in their own column; no camera/FOV alterations.
	zoom_label=make_label(Vector3(1.55,1.93,-1.72),"Zoom 100 %",18,Color("#9be7dc"))
	zoom_label.pixel_size=.0022
	make_button(Vector3(1.55,1.68,-1.72),"Zoom +","zoom_plus")
	make_button(Vector3(1.55,1.53,-1.72),"Zoom −","zoom_minus")
	make_button(Vector3(1.55,1.38,-1.72),"Zoom 100 %","zoom_fit")
	make_button(Vector3(1.55,1.13,-1.72),"Qualité 3D","quality")
	make_button(Vector3(1.55,.74,-1.72),"Animer / arrêter","motion")
	make_button(Vector3(1.55,.59,-1.72),"Rythme","rhythm")
	quality_label=make_label(Vector3(1.55,.99,-1.72),"",18,Color("#9be7dc"))
	quality_label.pixel_size=.0022
	quality_device=Quality.platform(true)
	quality_level=Quality.load_level(quality_device)
	set_quality(quality_level)

func set_quality(level: int, persist: bool=false):
	quality_level=clampi(level,0,2 if quality_device=="quest" else 3)
	Quality.apply(quality_level,quality_device,get_viewport(),graphics_key,graphics_fill,graphics_env)
	atlas.set_hd_enabled(quality_level==3 and quality_device=="pcvr")
	if atlas.selected!="" and not info_pages.is_empty(): show_info(atlas.selected)
	if persist and Quality.save_level(quality_device,quality_level)!=OK:
		info.text="Impossible d’enregistrer la qualité."
	refresh_quality_label()

func refresh_quality_label():
	if is_instance_valid(quality_label):
		quality_label.text=Quality.NAMES[quality_level]+"\n"+str(Engine.get_frames_per_second())+" FPS"
		if atlas.hd_enabled: quality_label.text+=" · "+str(atlas.active_hd_count())+" HD"

func _process(delta: float):
	report_elapsed+=delta
	if report_elapsed>=2.0:
		report_elapsed=0.0
		refresh_quality_label()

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

func page_lines(text: String) -> int:
	var font=ThemeDB.fallback_font
	return roundi(font.get_multiline_string_size(text+"\n\n10/10",HORIZONTAL_ALIGNMENT_LEFT,info.width,info.font_size).y/font.get_height(info.font_size))

## Long texts continue on the next page instead of running under the buttons.
func add_pages(title: String, text: String):
	var head=title+"\n\n"
	var page=head
	for paragraph in text.split("\n",false):
		var gap="" if page==head else "\n\n"
		if page_lines(page+gap+paragraph)<=PAGE_LINES:
			page+=gap+paragraph
			continue
		if page!=head: info_pages.append(page)
		page=head
		for word in paragraph.split(" ",false):
			if page!=head and page_lines(page+word+"…")>PAGE_LINES:
				info_pages.append(page.strip_edges(false)+"…")
				page=head
			page+=word+" "
		page=page.strip_edges(false)
	info_pages.append(page)

func show_info(id: String):
	if id=="": return
	var p=atlas.index[id]
	related_pages.clear()
	info_pages.clear()
	add_pages(p.name+"\n"+Model.LABELS[p.system],p.location+"\n\n"+p.function+"\n\n"+p.structure)
	if p.detail!="":
		for paragraph in p.detail.split("\n"): add_pages(p.name,paragraph)
	for section in Model.FICHE_SECTIONS:
		if str(p.get(section[0],""))!="": add_pages(p.name+"\n"+section[1],p[section[0]]+("\n\n"+Model.HEALTH_NOTE if section[0]=="clinical" else ""))
	add_pages(p.name,atlas.source_description(id)+("\n\nBodyParts3D © DBCLS. Dérivés CC BY-SA 2.1 JP. Maillages réduits et alignés." if atlas.is_source(id) else "")+"\n\nÀ titre pédagogique.")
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
	zoom_factor=1.0
	update_zoom_label()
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
	zoom_factor=1.0
	update_zoom_label()

func zoom_anchor() -> Vector3:
	if zoomed_part and atlas.selected!="": return atlas.center_of(atlas.selected)
	if atlas.region_filter!="": return atlas.region_bounds().get_center()
	return Vector3(0,.9,0)

func update_zoom_label():
	if is_instance_valid(zoom_label): zoom_label.text="Zoom "+str(roundi(zoom_factor*100.0))+" %"

func adjust_zoom(factor: float):
	var next=clampf(zoom_factor*factor,.5,2.0)
	var ratio=next/zoom_factor
	# Keep the point under study fixed in world coordinates. No artificial player motion.
	var anchor=zoom_anchor()
	var world_anchor: Vector3=atlas.position+atlas.basis*anchor
	atlas.scale*=ratio
	atlas.position=world_anchor-atlas.basis*anchor
	zoom_factor=next
	update_zoom_label()

func command(cmd: String):
	if cmd in ["peel","organs","bones","sex","reset","source_only","region"]:
		zoomed_part=false
		zoom_factor=1.0
		update_zoom_label()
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
			info.text="Sources 3D uniquement" if atlas.source_only else "Mode mixte"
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
		"zoom_plus": adjust_zoom(1.2)
		"zoom_minus": adjust_zoom(1/1.2)
		"zoom_fit": adjust_zoom(1/zoom_factor)
		"quality": set_quality((quality_level+1)%(3 if quality_device=="quest" else 4),true)
		"motion":
			if not atlas.living.playing and atlas.region_filter=="" and not atlas.moving_part_visible():
				atlas.set_region("viscera_motion_detail")
				frame_region()
			atlas.living.set_playing(not atlas.living.playing)
			info_pages.clear()
			info.text="Cœur et respiration\n\n"+atlas.living.caption()+"\n\nMouvement simplifié et un peu amplifié, à but pédagogique." if atlas.living.playing else "Mouvement arrêté"
		"rhythm":
			atlas.living.set_rhythm((atlas.living.rhythm+1)%atlas.living.RHYTHMS.size())
			info_pages.clear()
			info.text=atlas.living.RHYTHMS[atlas.living.rhythm].name+"\n\n"+atlas.living.caption()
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
		"reset": atlas.set_slice(0); atlas.living.set_playing(false); atlas.scale=Vector3.ONE; atlas.position=Vector3(0,0,-1.8); atlas.rotation=Vector3.ZERO; atlas.set_source_only(false); atlas.show_preset(["skin"]); atlas.selected=""; atlas.refresh(); phase=0; info_pages.clear(); info.text="Pointez une structure et pressez la gâchette."; update_provenance()
	if is_instance_valid(slice_info): slice_info.text=atlas.slice_caption().replace(" · ","\n")

func rotate_model(angle: float):
	if zoomed_part or atlas.region_filter!="" or not is_equal_approx(zoom_factor,1.0):
		var anchor=zoom_anchor()
		var world_anchor: Vector3=atlas.position+atlas.basis*anchor
		atlas.rotate_y(angle)
		atlas.position=world_anchor-atlas.basis*anchor
	else:
		atlas.rotate_y(angle)

func update_provenance():
	provenance.text=("Sources seules · " if atlas.source_only else "Mode mixte · ")+atlas.source_credit()

