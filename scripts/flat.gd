extends Control
const Model = preload("res://scripts/atlas_model.gd")
const Quality = preload("res://scripts/quality.gd")
const Study = preload("res://scripts/study.gd")
var atlas
var cam: Camera3D
var viewport: SubViewport
var view: SubViewportContainer
var list: ItemList
var search: LineEdit
var category: OptionButton
var region_menu: OptionButton
var details: RichTextLabel
var status: Label
var layer_checks: Dictionary = {}
var rows: Array[String] = []
var query: String = ""
var category_key: String = ""
var body_target = Vector3(0,0.9,0)
var yaw = 0.0
var pitch = 0.0
var distance = 2.45
var dragging = false
var pressed_at = Vector2.ZERO
var moved = 0.0
var phase = 0
var mode_label: Label
var ids: Array[String] = []
var source_button: Button
var mesh_source_button: Button
var mesh_only: CheckButton
var source_status: Label
var current_source = ""
var action_buttons: Array[Button] = []
var startup_notice = ""
var study = Study.new()
var study_path = "user://study_v8.cfg"
var fav_only: CheckButton
var favorite_button: Button
var quiz_button: Button
var quiz_panel: VBoxContainer
var quiz_title: Label
var quiz_feedback: Label
var quiz_options: Array[Button] = []
var quiz_next: Button
var quiz_active := false
var quiz_answered := false
var quiz_questions: Array = []
var quiz_index := 0
var quiz_score := 0
var quiz_snapshot: Dictionary = {}
var library_controls: Array[Control] = []
var blocked_controls: Array[Control] = []
var slice_bar: HBoxContainer
var slice_menu: OptionButton
var slice_slider: HSlider
var slice_invert: Button
var slice_value: Label
var quality_device := "pc"
var quality_level := 2
var graphics_menu: OptionButton
var graphics_label: Label
var quality_controller=Quality.new()
var quality_elapsed := 0.0
var graphics_key: DirectionalLight3D
var graphics_fill: DirectionalLight3D
var graphics_env: Environment
var zoom_slider: HSlider
var zoom_caption: Label
var zoom_base := 2.45
var panning := false
var fingers: Dictionary = {}
var touch_moved := false
var touch_travel := 0.0
const MIN_DISTANCE=.012
const MAX_DISTANCE=4.5


func style(bg: Color, border: Color, r: int = 12) -> StyleBoxFlat:
	var st = StyleBoxFlat.new()
	st.bg_color = bg
	st.border_color = border
	st.set_border_width_all(1)
	st.set_corner_radius_all(r)
	st.content_margin_left = 12
	st.content_margin_right = 12
	st.content_margin_top = 9
	st.content_margin_bottom = 9
	return st

func button(txt: String, cb: Callable) -> Button:
	var b = Button.new()
	b.text = txt
	b.custom_minimum_size.y = 35
	b.pressed.connect(cb)
	return b

func label(txt: String, font_size: int = 16, color: Color = Color("#dce8e7")) -> Label:
	var l = Label.new()
	l.text = txt
	l.add_theme_font_size_override("font_size",font_size)
	l.add_theme_color_override("font_color",color)
	return l

func box(parent: Node, title: String, min_width: int) -> VBoxContainer:
	var panel = PanelContainer.new()
	panel.custom_minimum_size.x = min_width
	panel.add_theme_stylebox_override("panel",style(Color("#142a37"),Color("#294652")))
	parent.add_child(panel)
	var v = VBoxContainer.new()
	v.add_theme_constant_override("separation",7)
	panel.add_child(v)
	v.add_child(label(title,18,Color("#74e1d3")))
	return v

func _ready():
	study.save_path=study_path
	study.load_favorites()
	set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	var theme_obj = Theme.new()
	theme_obj.default_font_size = 16
	for type in ["Button","OptionButton","LineEdit","CheckButton"]:
		theme_obj.set_stylebox("normal",type,style(Color("#203a48"),Color("#385564"),8))
		theme_obj.set_stylebox("hover",type,style(Color("#284f5b"),Color("#63cabb"),8))
		theme_obj.set_stylebox("pressed",type,style(Color("#1a685f"),Color("#84eadb"),8))
		theme_obj.set_color("font_color",type,Color("#e5f4f0"))
	theme_obj.set_stylebox("panel","ItemList",style(Color("#10212c"),Color("#31505d"),8))
	theme_obj.set_stylebox("selected","ItemList",style(Color("#226d69"),Color("#54c3b4"),6))
	theme_obj.set_stylebox("selected_focus","ItemList",style(Color("#226d69"),Color("#54c3b4"),6))
	theme = theme_obj
	var bg = ColorRect.new()
	bg.color = Color("#0c1a24")
	bg.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	bg.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(bg)
	var margin = MarginContainer.new()
	margin.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	for side in ["top","left","bottom","right"]:
		margin.add_theme_constant_override("margin_"+side,14)
	add_child(margin)
	var all = VBoxContainer.new()
	all.add_theme_constant_override("separation",10)
	margin.add_child(all)
	var header = HBoxContainer.new()
	header.add_theme_constant_override("separation",12)
	all.add_child(header)
	var logo = TextureRect.new()
	logo.texture = preload("res://assets/icon.svg")
	logo.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	logo.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	logo.custom_minimum_size = Vector2(48,48)
	header.add_child(logo)
	var title_box = VBoxContainer.new()
	title_box.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	header.add_child(title_box)
	title_box.add_child(label("CORPS INTÉRIEUR",24,Color("#e5f4f0")))
	title_box.add_child(label("Atlas anatomique interactif · V14",13,Color("#8ab8bb")))
	var sex_button = OptionButton.new()
	sex_button.add_item("Homme")
	sex_button.add_item("Femme")
	sex_button.item_selected.connect(func(i): switch_sex("male" if i == 0 else "female"))
	header.add_child(sex_button)
	header.add_child(button("Crédits 3D",open_credits))
	var reset_button = button("Réinitialiser",reset_view)
	header.add_child(reset_button)
	quiz_button=button("Quiz 3D",toggle_quiz)
	header.add_child(quiz_button)
	blocked_controls.append(sex_button)
	blocked_controls.append(reset_button)
	var content = HBoxContainer.new()
	content.size_flags_vertical = Control.SIZE_EXPAND_FILL
	content.add_theme_constant_override("separation",10)
	all.add_child(content)
	var left = box(content,"SYSTÈMES",250)
	blocked_controls.append(left.get_parent())
	var scroll = ScrollContainer.new()
	scroll.custom_minimum_size.y = 210
	scroll.size_flags_vertical = Control.SIZE_EXPAND_FILL
	scroll.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	left.add_child(scroll)
	var checks = VBoxContainer.new()
	checks.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	scroll.add_child(checks)
	for k in Model.LAYERS:
		var cb = CheckButton.new()
		cb.text = Model.LABELS[k]
		cb.button_pressed = k == "skin"
		cb.toggled.connect(func(on): set_system(k,on))
		checks.add_child(cb)
		layer_checks[k] = cb
	mesh_only=CheckButton.new()
	mesh_only.text="Maillages anatomiques seuls"
	mesh_only.add_theme_font_size_override("font_size",13)
	mesh_only.toggled.connect(toggle_mesh_only)
	left.add_child(mesh_only)
	left.add_child(button("Retirer une couche",peel))
	left.add_child(button("Voir les organes",func(): preset(["cardio","respiratory","digestive","urinary","nervous","lymphatic","endocrine","reproductive"])))
	left.add_child(button("Squelette complet",func(): preset(["skeleton"])))
	region_menu=OptionButton.new()
	region_menu.add_theme_font_size_override("font_size",14)
	for k in Model.REGIONS: region_menu.add_item("Régions anatomiques" if k=="" else Model.REGIONS[k])
	region_menu.item_selected.connect(func(i): choose_region(Model.REGIONS.keys()[i]))
	left.add_child(region_menu)
	left.add_child(button("Restaurer tout",func(): atlas.hidden.clear(); atlas.isolated=""; atlas.refresh()))
	var hint = label("Régions du corps : détails des organes et des muscles. Filtre 3D : uniquement les maillages source.",13,Color("#91b0b7"))
	hint.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	left.add_child(hint)
	# Center view
	var mid = VBoxContainer.new()
	mid.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	content.add_child(mid)
	var bar = HBoxContainer.new()
	mid.add_child(bar)
	mode_label = label("Vue 3D · Face",16,Color("#a8e4de"))
	mode_label.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	bar.add_child(mode_label)
	bar.add_child(button("Face",func(): yaw=0; pitch=0; camera_update()))
	bar.add_child(button("Dos",func(): yaw=PI; pitch=0; camera_update()))
	bar.add_child(button("Profil",func(): yaw=PI/2; pitch=0; camera_update()))
	build_slice_bar(mid)
	view = SubViewportContainer.new()
	view.stretch = true
	view.size_flags_vertical = Control.SIZE_EXPAND_FILL
	view.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	view.gui_input.connect(on_view_input)
	mid.add_child(view)
	viewport = SubViewport.new()
	viewport.own_world_3d = true
	viewport.render_target_update_mode = SubViewport.UPDATE_ALWAYS
	viewport.msaa_3d = Viewport.MSAA_2X
	view.add_child(viewport)
	var scene = Node3D.new()
	viewport.add_child(scene)
	setup_lights(scene)
	atlas = Model.new()
	scene.add_child(atlas)
	sync_slice_controls()
	cam = Camera3D.new()
	cam.fov = 44
	cam.near = .001
	scene.add_child(cam)
	cam.current = true
	camera_update()
	var controls = HBoxContainer.new()
	mid.add_child(controls)
	status = label("Glisser : tourner  ·  clic : sélectionner",14,Color("#92b9be"))
	status.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	status.clip_text=true
	status.tooltip_text="Souris : glisser pour tourner, molette pour zoomer, clic droit ou milieu glissé pour déplacer le cadrage. Tactile : pincer ou écarter deux doigts, déplacer deux doigts pour cadrer."
	status.text_overrun_behavior=TextServer.OVERRUN_TRIM_ELLIPSIS
	mid.add_child(status)
	controls.add_child(button("−",func(): change_zoom(1/1.2)))
	zoom_slider=HSlider.new()
	zoom_slider.min_value=0
	zoom_slider.max_value=100
	zoom_slider.step=.1
	zoom_slider.custom_minimum_size.x=65
	zoom_slider.size_flags_horizontal=Control.SIZE_EXPAND_FILL
	zoom_slider.tooltip_text="Zoom continu"
	zoom_slider.value_changed.connect(func(v): distance=MAX_DISTANCE*pow(MIN_DISTANCE/MAX_DISTANCE,v/100.0); camera_update())
	controls.add_child(zoom_slider)
	controls.add_child(button("+",func(): change_zoom(1.2)))
	zoom_caption=label("100 %",13,Color("#91c9c4"))
	controls.add_child(zoom_caption)
	var reset_zoom_button=button("100 %",func(): distance=zoom_base; camera_update())
	reset_zoom_button.tooltip_text="Revenir au cadrage initial de la région ou de la sélection."
	controls.add_child(reset_zoom_button)
	var full_button = button("Corps entier",func(): choose_region("") if atlas.region_filter!="" else reset_camera())
	controls.add_child(full_button)
	blocked_controls.append(full_button)
	var graphics_row=HBoxContainer.new()
	mid.add_child(graphics_row)
	graphics_row.add_child(label("Qualité 3D",13))
	graphics_menu=OptionButton.new()
	graphics_menu.add_theme_font_size_override("font_size",13)
	graphics_menu.tooltip_text="Éco : résolution 3D réduite ; Équilibrée : MSAA 2× ; Haute : MSAA 4× et ombres PC ; Ultra : MSAA 8×, ombres PC et variantes HD disponibles."
	quality_device=Quality.platform(false)
	quality_level=Quality.default_level(quality_device) if quality_device=="phone" else Quality.load_level(quality_device)
	if quality_device=="phone":
		Engine.max_fps=60
		graphics_menu.add_item("Automatique")
		graphics_menu.disabled=true
	else:
		for n in Quality.NAMES: graphics_menu.add_item(n)
		graphics_menu.select(quality_level)
		graphics_menu.item_selected.connect(func(n): set_quality(n,true))
	graphics_row.add_child(graphics_menu)
	graphics_label=label("",13,Color("#91c9c4"))
	graphics_label.size_flags_horizontal=Control.SIZE_EXPAND_FILL
	graphics_label.clip_text=true
	graphics_row.add_child(graphics_label)
	set_quality(quality_level)
	camera_update()
	# Catalogue + fiche
	var right = box(content,"ENCYCLOPÉDIE",335)
	search = LineEdit.new()
	search.placeholder_text = "Chercher un os, organe, muscle…"
	search.text_changed.connect(func(t): query=t; populate())
	right.add_child(search)
	category = OptionButton.new()
	category.add_item("Tous les systèmes")
	ids.append("")
	for k in Model.LAYERS:
		category.add_item(Model.LABELS[k])
		ids.append(k)
	category.item_selected.connect(func(i): category_key=ids[i]; populate())
	right.add_child(category)
	var study_row = HBoxContainer.new()
	right.add_child(study_row)
	fav_only = CheckButton.new()
	fav_only.text="Favoris seuls"
	fav_only.toggled.connect(func(_value): populate())
	fav_only.size_flags_horizontal=Control.SIZE_EXPAND_FILL
	study_row.add_child(fav_only)
	favorite_button=button("☆ Ajouter",toggle_favorite)
	study_row.add_child(favorite_button)
	list = ItemList.new()
	list.custom_minimum_size.y = 120
	list.size_flags_vertical = Control.SIZE_EXPAND_FILL
	list.size_flags_stretch_ratio = 1.0
	list.item_selected.connect(func(i): select_part(rows[i],true))
	right.add_child(list)
	details = RichTextLabel.new()
	details.bbcode_enabled = true
	details.meta_clicked.connect(on_detail_link)
	details.selection_enabled = true
	details.custom_minimum_size.y = 145
	details.size_flags_vertical = Control.SIZE_EXPAND_FILL
	details.size_flags_stretch_ratio = 1.5
	right.add_child(details)
	var actions = HBoxContainer.new()
	right.add_child(actions)
	for pair_value in [["Examiner",func(): atlas.isolate(); focus_selected()],["Masquer",func(): atlas.hide_selected(); status.text="Structure masquée"],["Zoom",focus_selected]]:
		var b = button(pair_value[0],pair_value[1])
		b.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		actions.add_child(b)
		action_buttons.append(b)
	source_button = button("Source de la fiche",func(): if current_source!="": OS.shell_open(current_source))
	var source_row = HBoxContainer.new()
	right.add_child(source_row)
	source_button.text="Source fiche"
	source_button.size_flags_horizontal=Control.SIZE_EXPAND_FILL
	source_row.add_child(source_button)
	mesh_source_button=button("Source 3D",func(): OS.shell_open("https://github.com/Kevin-Mattheus-Moerman/BodyParts3D"))
	mesh_source_button.size_flags_horizontal=Control.SIZE_EXPAND_FILL
	source_row.add_child(mesh_source_button)
	for child in right.get_children():
		if child is Control: library_controls.append(child)
	build_quiz_panel(right)
	source_status = label("",12,Color("#e9bf88"))
	all.add_child(source_status)
	update_source_status()
	populate()
	clear_detail()
	if startup_notice != "": status.text=startup_notice

func build_slice_bar(parent: VBoxContainer):
	slice_bar=HBoxContainer.new()
	slice_bar.add_theme_constant_override("separation",6)
	parent.add_child(slice_bar)
	blocked_controls.append(slice_bar)
	slice_menu=OptionButton.new()
	for name_value in Model.SLICE_LABELS: slice_menu.add_item(name_value)
	slice_menu.tooltip_text="Sagittale : gauche/droite · Frontale : avant/arrière · Transversale : haut/bas."
	slice_menu.item_selected.connect(func(i): set_slice_mode(i))
	slice_bar.add_child(slice_menu)
	slice_slider=HSlider.new()
	slice_slider.min_value=0
	slice_slider.max_value=100
	slice_slider.step=1
	slice_slider.size_flags_horizontal=Control.SIZE_EXPAND_FILL
	slice_slider.custom_minimum_size.x=65
	slice_slider.tooltip_text="Déplacer le plan dans les structures visibles."
	slice_slider.value_changed.connect(func(value): set_slice_fraction(value/100.0))
	slice_bar.add_child(slice_slider)
	slice_value=label("50 %",13,Color("#91c9c4"))
	slice_value.custom_minimum_size.x=46
	slice_bar.add_child(slice_value)
	slice_invert=button("Inverser",func(): set_slice_side(slice_invert.button_pressed))
	slice_invert.toggle_mode=true
	slice_invert.tooltip_text="Conserver l’autre côté du plan."
	slice_bar.add_child(slice_invert)

func set_slice_mode(mode: int):
	if not is_instance_valid(atlas): return
	atlas.set_slice(mode,atlas.slice_fraction,atlas.slice_reverse)
	sync_slice_controls()
	if mode!=0: status.text="Coupe géométrique · surfaces ouvertes (sans tissu de section)"
	else: status.text="Corps non découpé"

func set_slice_fraction(fraction: float):
	if not is_instance_valid(atlas): return
	atlas.set_slice(atlas.slice_mode,fraction,atlas.slice_reverse)
	sync_slice_controls()

func set_slice_side(reversed: bool):
	if not is_instance_valid(atlas): return
	atlas.set_slice(atlas.slice_mode,atlas.slice_fraction,reversed)
	sync_slice_controls()

func sync_slice_controls():
	slice_menu.select(atlas.slice_mode)
	slice_slider.set_value_no_signal(atlas.slice_fraction*100.0)
	slice_slider.editable=atlas.slice_mode!=0
	slice_invert.disabled=atlas.slice_mode==0
	slice_invert.set_pressed_no_signal(atlas.slice_reverse)
	slice_value.text=str(roundi(atlas.slice_fraction*100.0))+" %"
	update_source_status()

func setup_lights(scene: Node3D):
	var env = WorldEnvironment.new()
	var resource = Environment.new()
	resource.background_mode = Environment.BG_COLOR
	resource.background_color = Color("#10242f")
	resource.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	resource.ambient_light_color = Color("#d2ecf4")
	resource.ambient_light_energy = 0.62
	env.environment = resource
	graphics_env=resource
	scene.add_child(env)
	for light_data in [[Vector3(-3,4,4),1.2,Color("#fdf0dd")],[Vector3(3,3,-4),0.8,Color("#ade7f0")]]:
		var l = DirectionalLight3D.new()
		l.light_energy = light_data[1]
		l.light_color = light_data[2]
		scene.add_child(l)
		l.position = light_data[0]
		l.look_at(Vector3(0,0.9,0))
		if not is_instance_valid(graphics_key): graphics_key=l
		else: graphics_fill=l

func simplified(s: String) -> String:
	s=s.to_lower()
	for pair_value in [["é","e"],["è","e"],["ê","e"],["ë","e"],["à","a"],["â","a"],["î","i"],["ï","i"],["ô","o"],["ü","u"],["ù","u"],["ç","c"],["œ","oe"]]:
		s=s.replace(pair_value[0],pair_value[1])
	return s

func populate():
	list.clear()
	rows.clear()
	var candidates: Array = []
	for p in atlas.catalog:
		if p.sex != "both" and p.sex != atlas.sex: continue
		if not atlas.groups.has(p.id): continue
		if category_key != "" and p.system != category_key: continue
		if atlas.source_only and not atlas.is_source(p.id): continue
		if fav_only.button_pressed and not study.favorites.has(p.id): continue
		if not atlas.matches_region(p.id,atlas.region_filter): continue
		var text_to_search: String = p.name+" "+p.region+" "+p.location+" "+p.get("aliases","")
		if atlas.is_source(p.id): text_to_search+=" "+", ".join(PackedStringArray(atlas.source_parts[p.id].fma))
		if not query.strip_edges().is_empty() and not simplified(text_to_search).contains(simplified(query.strip_edges())): continue
		candidates.append(p)
	candidates.sort_custom(func(a,b): return simplified(a.name)<simplified(b.name))
	for p in candidates:
		rows.append(p.id)
		list.add_item(("★ " if study.favorites.has(p.id) else "")+p.name+("  ·  3D" if atlas.is_source(p.id) else "  ·  Schéma" if p.get("detail_only",false) else ""))
		if atlas.is_source(p.id): list.set_item_custom_fg_color(rows.size()-1,Color("#94ecdb"))
		if p.id == atlas.selected: list.select(rows.size()-1)
	list.tooltip_text = str(rows.size())+" structures"

func select_part(id: String, reveal: bool):
	atlas.choose(id,reveal)
	if atlas.selected!=id: return
	var p = atlas.index[id]
	var linked_text: String = ""
	for target in atlas.available_related(id):
		linked_text+="\n[url=atlas:"+target+"]"+atlas.index[target].name+"[/url]"
	if linked_text!="": linked_text="\n\n[b]Structures associées[/b]"+linked_text
	details.text = "[color=#64ddce][font_size=21][b]"+p.name+"[/b][/font_size][/color]\n[color=#96b9bf]"+Model.LABELS[p.system]+"  ·  "+p.region+"[/color]\n\n[b]Localisation[/b]\n"+p.location+"\n\n[b]Fonction[/b]\n"+p.function+"\n\n[b]Structure[/b]\n"+p.structure+("\n\n[b]Anatomie et relations[/b]\n"+p.detail if p.detail!="" else "")+linked_text+"\n\n[color=#e8b37e][b]Modèle 3D[/b]\n"+atlas.source_description(id)+"[/color]"+("\nBodyParts3D © DBCLS · dérivé CC BY-SA 2.1 JP." if atlas.is_source(id) else "")+"\n\n[color=#96b9bf]Texte pédagogique, non validé médicalement.[/color]"
	current_source = p.source
	source_button.disabled=false
	mesh_source_button.disabled=not atlas.is_source(id)
	for b in action_buttons: b.disabled=false
	status.text = p.name
	update_favorite_button()
	sync_layers()
	if id in rows: list.select(rows.find(id))

func on_detail_link(meta: Variant):
	var link: String = str(meta)
	if not link.begins_with("atlas:"): return
	var target: String = link.substr(6)
	if not atlas.available_related(atlas.selected).has(target): return
	query=""
	search.text=""
	category_key=""
	category.select(0)
	select_part(target,true)
	atlas.isolated=target
	atlas.refresh()
	populate()
	focus_selected()

func clear_detail():
	details.text = "[color=#80ddd1][font_size=20][b]Explorer le corps[/b][/font_size][/color]\n\nSélectionnez une structure dans la vue 3D ou recherchez-la dans le catalogue.\n\nLe catalogue compte "+str(atlas.catalog.size())+" entrées, dont les 206 os du squelette adulte de référence. Le modèle masculin intègre "+str(atlas.source_manifest.size())+" maillages anatomiques issus de BodyParts3D. Choisissez une région anatomique pour étudier les os ou les organes. Les liens dans les fiches ouvrent les structures associées. Les régions détaillées du cœur, de l’encéphale et des muscles facilitent l’étude. Les structures non importées et le mannequin féminin demeurent schématiques."
	for b in action_buttons: b.disabled=true
	source_button.disabled=true
	mesh_source_button.disabled=true
	current_source=""
	if is_instance_valid(favorite_button): favorite_button.disabled=true

func update_source_status():
	if not is_instance_valid(atlas) or not is_instance_valid(source_status): return
	if atlas.sex=="male":
		source_status.text=str(atlas.source_parts.size())+" maillages BodyParts3D / DBCLS · CC BY-SA 2.1 JP · autres formes schématiques."
	else:
		source_status.text="Modèle féminin schématique. Muscles détaillés V11 à V14 disponibles sur le modèle masculin uniquement."
	if atlas.slice_mode!=0: source_status.text+=" · Coupe géométrique, sans surface de section."
	mesh_only.disabled=atlas.source_parts.is_empty()
	mesh_only.set_pressed_no_signal(atlas.source_only)

func toggle_mesh_only(on: bool):
	atlas.set_source_only(on)
	sync_layers()
	populate()
	if atlas.selected=="": clear_detail()
	else: select_part(atlas.selected,false)
	if atlas.region_filter!="": focus_region()
	else: reset_camera()

func sync_layers():
	if is_instance_valid(region_menu):
		var keys: Array=Model.REGIONS.keys()
		for i in range(keys.size()):
			region_menu.set_item_disabled(i,not atlas.region_available(keys[i]))
		region_menu.select(keys.find(atlas.region_filter))
	for k in layer_checks: layer_checks[k].set_pressed_no_signal(atlas.enabled[k])
	update_source_status()

func switch_sex(s: String):
	atlas.set_slice(0)
	sync_slice_controls()
	atlas.set_sex(s)
	populate()
	clear_detail()
	reset_camera()
	sync_layers()

func set_system(key: String,on: bool):
	var was_region: bool = atlas.region_filter!=""
	atlas.set_layer(key,on)
	sync_layers()
	populate()
	if was_region: reset_camera()

func preset(keys: Array):
	var was_region: bool = atlas.region_filter!=""
	atlas.show_preset(keys)
	sync_layers()
	populate()
	if was_region: reset_camera()

func choose_region(key: String):
	if not atlas.region_available(key):
		status.text="Région sans modèle disponible pour cette morphologie."
		return
	atlas.set_region(key)
	query=""
	search.text=""
	category_key=""
	category.select(0)
	sync_layers()
	populate()
	clear_detail()
	if key=="":
		reset_camera()
	else:
		focus_region()
		status.text=Model.REGIONS[key]+" · "+str(rows.size())+" structures"
	
func focus_region():
	var b: AABB = atlas.region_bounds()
	if b.size.length()<.001:
		reset_camera()
		return
	body_target=b.get_center()
	distance=clampf(maxf(b.size.x,maxf(b.size.y,b.size.z))*2.35,.055,2.65)
	zoom_base=distance
	yaw=0
	pitch=.68 if atlas.region_filter.begins_with("foot_") or atlas.region_filter.begins_with("muscles_foot_") else 0.0
	camera_update()

func peel():
	phase = (phase+1)%4
	match phase:
		0: preset(["skin"])
		1: preset(["muscles"])
		2: preset(["skeleton","cardio","respiratory","digestive","urinary","nervous","lymphatic","endocrine","reproductive"])
		3: preset(["skeleton"])
	status.text = ["Peau","Muscles","Organes et squelette","Squelette"][phase]

func focus_selected():
	if atlas.selected != "":
		body_target=atlas.center_of(atlas.selected)
		distance=clampf(atlas.extent_of(atlas.selected)*2.3,.025,2.65)
		zoom_base=distance
		camera_update()

func reset_camera():
	body_target=Vector3(0,0.9,0)
	distance=2.45
	zoom_base=distance
	yaw=0
	pitch=0
	camera_update()

func reset_view():
	atlas.set_slice(0)
	sync_slice_controls()
	phase=0
	atlas.selected=""
	atlas.set_source_only(false)
	preset(["skin"])
	clear_detail()
	populate()
	reset_camera()
	status.text="Glisser : tourner · clic : sélectionner"

func camera_update():
	if not is_instance_valid(cam): return
	cam.position = body_target + Vector3(sin(yaw)*cos(pitch),sin(pitch),cos(yaw)*cos(pitch))*distance
	cam.look_at(body_target)
	mode_label.text="Vue 3D · "+("Face" if abs(wrapf(yaw,-PI,PI))<0.25 else "Rotation")
	if is_instance_valid(zoom_slider):
		zoom_slider.set_value_no_signal(clampf(log(distance/MAX_DISTANCE)/log(MIN_DISTANCE/MAX_DISTANCE)*100.0,0,100))
		zoom_caption.text=str(roundi(zoom_base/distance*100.0))+" %"

func set_quality(level: int, persist: bool=false):
	quality_level=clampi(level,0,1 if quality_device=="phone" else 3)
	Quality.apply(quality_level,quality_device,viewport,graphics_key,graphics_fill,graphics_env,view)
	atlas.set_hd_enabled(quality_level==3 and quality_device=="pc")
	if is_instance_valid(details) and atlas.selected!="":
		select_part(atlas.selected,false)
	if persist and Quality.save_level(quality_device,quality_level)!=OK:
		status.text="Impossible d’enregistrer la qualité."
	update_graphics_label(float(Engine.get_frames_per_second()))

func update_graphics_label(fps: float):
	graphics_label.text=Quality.NAMES[quality_level]+" · "+str(roundi(fps))+" FPS"
	if atlas.hd_enabled:
		graphics_label.text+=" · "+str(atlas.active_hd_count())+" HD"

func _process(delta: float):
	if not is_instance_valid(graphics_label): return
	quality_elapsed+=delta
	if quality_elapsed<2.0: return
	quality_elapsed=0.0
	var fps=float(Engine.get_frames_per_second())
	if quality_device=="phone" and DisplayServer.get_name()!="headless":
		var next=quality_controller.next_phone_level(quality_level,fps)
		if next!=quality_level: set_quality(next)
	update_graphics_label(fps)

func change_zoom(factor: float):
	distance=clampf(distance/maxf(factor,.01),MIN_DISTANCE,MAX_DISTANCE)
	camera_update()

func pan_view(relative: Vector2):
	var units=2.0*distance*tan(deg_to_rad(cam.fov*.5))/maxf(view.size.y,1.0)
	body_target+=(-cam.global_basis.x*relative.x+cam.global_basis.y*relative.y)*units
	camera_update()

func pick_view(pos: Vector2):
	if quiz_active: return
	var v=pos*Vector2(viewport.size)/view.size
	var from=cam.project_ray_origin(v)
	var to=from+cam.project_ray_normal(v)*10.0
	var hit=atlas.pick(from,to)
	if hit!="": select_part(hit,false)

func orbit_motion(relative: Vector2):
	yaw-=relative.x*.008
	pitch=clampf(pitch+relative.y*.008,-1.45,1.45)
	camera_update()

func on_view_input(event: InputEvent):
	# Process real touch explicitly; discard synthesized mouse in the 3D view only.
	if event is InputEventScreenTouch:
		if event.pressed:
			if fingers.is_empty():
				touch_moved=false
				touch_travel=0.0
			fingers[event.index]=event.position
			if fingers.size()>1: touch_moved=true
		else:
			if fingers.has(event.index) and fingers.size()==1 and not touch_moved and not event.canceled:
				pick_view(event.position)
			fingers.erase(event.index)
		return
	if event is InputEventScreenDrag:
		if not fingers.has(event.index): return
		if fingers.size()==2:
			var keys=fingers.keys()
			var old_a: Vector2=fingers[keys[0]]
			var old_b: Vector2=fingers[keys[1]]
			fingers[event.index]=event.position
			var new_a: Vector2=fingers[keys[0]]
			var new_b: Vector2=fingers[keys[1]]
			var old_span=old_a.distance_to(old_b)
			var new_span=new_a.distance_to(new_b)
			if old_span>4 and new_span>4: change_zoom(new_span/old_span)
			pan_view((new_a+new_b-old_a-old_b)*.5)
			touch_moved=true
		elif fingers.size()==1:
			fingers[event.index]=event.position
			touch_travel+=event.relative.length()
			if touch_travel>8: touch_moved=true
			orbit_motion(event.relative)
		return
	if event is InputEventMagnifyGesture:
		change_zoom(event.factor)
		return
	if event.device==InputEvent.DEVICE_ID_EMULATION and DisplayServer.is_touchscreen_available(): return
	if event is InputEventMouseButton:
		if event.button_index in [MOUSE_BUTTON_RIGHT,MOUSE_BUTTON_MIDDLE]:
			panning=event.pressed
		elif event.button_index==MOUSE_BUTTON_LEFT:
			if event.pressed:
				dragging=true
				pressed_at=event.position
				moved=0
			else:
				if dragging and moved<10: pick_view(event.position)
				dragging=false
		elif event.pressed and event.button_index==MOUSE_BUTTON_WHEEL_UP: change_zoom(1.12)
		elif event.pressed and event.button_index==MOUSE_BUTTON_WHEEL_DOWN: change_zoom(1/1.12)
	elif event is InputEventMouseMotion:
		if panning: pan_view(event.relative)
		elif dragging:
			moved+=event.relative.length()
			orbit_motion(event.relative)

func update_favorite_button():
	favorite_button.disabled=atlas.selected==""
	favorite_button.text="★ Retirer" if study.favorites.has(atlas.selected) else "☆ Ajouter"

func toggle_favorite():
	if atlas.selected=="": return
	var id: String = atlas.selected
	if not study.toggle_favorite(id):
		status.text="Impossible d’enregistrer les favoris."
		return
	update_favorite_button()
	populate()
	status.text="Favori ajouté" if study.favorites.has(id) else "Favori retiré"

func build_quiz_panel(parent: VBoxContainer):
	quiz_panel = VBoxContainer.new()
	quiz_panel.visible=false
	quiz_panel.size_flags_vertical=Control.SIZE_EXPAND_FILL
	quiz_panel.add_theme_constant_override("separation",10)
	parent.add_child(quiz_panel)
	quiz_title=label("Quiz 3D",20,Color("#74e1d3"))
	quiz_title.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART
	quiz_panel.add_child(quiz_title)
	var prompt=label("Identifiez la structure isolée. Faites-la tourner si nécessaire.",15)
	prompt.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART
	quiz_panel.add_child(prompt)
	for i in range(4):
		var b=button("",func(): answer_quiz(i))
		b.custom_minimum_size.y=54
		b.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART
		quiz_options.append(b)
		quiz_panel.add_child(b)
	quiz_feedback=label("",15,Color("#dce8e7"))
	quiz_feedback.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART
	quiz_feedback.size_flags_vertical=Control.SIZE_EXPAND_FILL
	quiz_panel.add_child(quiz_feedback)
	quiz_next=button("Question suivante",advance_quiz)
	quiz_panel.add_child(quiz_next)
	quiz_panel.add_child(button("Quitter le quiz",stop_quiz))

func toggle_quiz():
	if quiz_active: stop_quiz()
	else: start_quiz()

func start_quiz():
	var bank: Array = study.question_bank(atlas,category_key,atlas.region_filter)
	if bank.is_empty():
		var pop=AcceptDialog.new()
		pop.title="Quiz anatomique"
		pop.dialog_text="Le quiz nécessite au moins quatre maillages anatomiques sources dans la région et le système choisis. Essayez le corps entier ou le modèle masculin."
		add_child(pop)
		pop.confirmed.connect(pop.queue_free)
		pop.close_requested.connect(pop.queue_free)
		pop.popup_centered()
		return
	quiz_snapshot={"selected":atlas.selected,"isolated":atlas.isolated,"region":atlas.region_filter,"enabled":atlas.enabled.duplicate(),"hidden":atlas.hidden.duplicate(),"source_only":atlas.source_only,"body_target":body_target,"distance":distance,"zoom_base":zoom_base,"yaw":yaw,"pitch":pitch,"slice_mode":atlas.slice_mode,"slice_fraction":atlas.slice_fraction,"slice_reverse":atlas.slice_reverse}
	quiz_questions=bank
	atlas.set_slice(0)
	sync_slice_controls()
	quiz_index=0
	quiz_score=0
	quiz_active=true
	quiz_button.text="Quitter le quiz"
	for child in library_controls: child.hide()
	for control in blocked_controls:
		if control is BaseButton: control.disabled=true
		else: control.hide()
	quiz_panel.show()
	show_quiz_question()

func show_quiz_question():
	var q: Dictionary = quiz_questions[quiz_index]
	quiz_answered=false
	# No active selection, label or fiche can disclose the answer.
	atlas.set_region("")
	atlas.source_only=true
	atlas.selected=""
	atlas.isolated=q.id
	atlas.hidden.clear()
	atlas.refresh()
	body_target=atlas.center_of(q.id)
	distance=clampf(atlas.extent_of(q.id)*2.65,.025,2.65)
	yaw=0
	pitch=0
	camera_update()
	quiz_title.text="Question "+str(quiz_index+1)+" / "+str(quiz_questions.size())
	quiz_feedback.text=""
	quiz_next.text="Question suivante"
	quiz_next.disabled=true
	for i in range(4):
		quiz_options[i].show()
		quiz_options[i].disabled=false
		quiz_options[i].text=atlas.index[q.options[i]].name
	status.text="Quiz · tourner et zoomer librement"

func answer_quiz(option: int):
	if not quiz_active or quiz_answered or option<0 or option>3: return
	var q: Dictionary=quiz_questions[quiz_index]
	quiz_answered=true
	var correct: bool=q.options[option]==q.id
	if correct: quiz_score+=1
	for b in quiz_options: b.disabled=true
	quiz_feedback.text=("Bonne réponse ! " if correct else "Réponse correcte : ")+atlas.index[q.id].name+"

"+atlas.index[q.id].location
	quiz_next.disabled=false
	if quiz_index==quiz_questions.size()-1: quiz_next.text="Voir le résultat"

func advance_quiz():
	if not quiz_active: return
	if quiz_next.text=="Revenir à l’atlas":
		stop_quiz()
		return
	if not quiz_answered: return
	if quiz_index+1>=quiz_questions.size():
		quiz_title.text="Quiz terminé"
		quiz_feedback.text="Score : "+str(quiz_score)+" / "+str(quiz_questions.size())+"

Retournez à l’atlas pour réviser ou démarrez un autre quiz."
		for b in quiz_options: b.hide()
		quiz_next.disabled=false
		quiz_next.text="Revenir à l’atlas"
		quiz_answered=false
		quiz_next.disabled=false
		return
	quiz_index+=1
	show_quiz_question()

func stop_quiz():
	if not quiz_active: return
	quiz_active=false
	quiz_panel.hide()
	quiz_button.text="Quiz 3D"
	for child in library_controls: child.show()
	for control in blocked_controls:
		if control is BaseButton: control.disabled=false
		else: control.show()
	atlas.selected=quiz_snapshot.selected
	atlas.isolated=quiz_snapshot.isolated
	atlas.region_filter=quiz_snapshot.region
	atlas.enabled=quiz_snapshot.enabled
	atlas.hidden=quiz_snapshot.hidden
	atlas.source_only=quiz_snapshot.source_only
	atlas.set_slice(quiz_snapshot.slice_mode,quiz_snapshot.slice_fraction,quiz_snapshot.slice_reverse)
	atlas.refresh()
	sync_slice_controls()
	body_target=quiz_snapshot.body_target
	distance=quiz_snapshot.distance
	zoom_base=quiz_snapshot.get("zoom_base",distance)
	yaw=quiz_snapshot.yaw
	pitch=quiz_snapshot.pitch
	camera_update()
	sync_layers()
	populate()
	if atlas.selected=="": clear_detail()
	else: select_part(atlas.selected,false)
	status.text="Retour à l’atlas"

func open_credits():
	var pop=AcceptDialog.new()
	pop.title="Provenance et licences des modèles 3D"
	pop.ok_button_text="Fermer"
	add_child(pop)
	var txt=RichTextLabel.new()
	txt.custom_minimum_size=Vector2(650,400)
	txt.text=FileAccess.get_file_as_string("res://models/LICENSE_BODY_PARTS_3D.txt")
	txt.selection_enabled=true
	pop.add_child(txt)
	pop.confirmed.connect(pop.queue_free)
	pop.close_requested.connect(pop.queue_free)
	pop.popup_centered(Vector2i(700,500))
