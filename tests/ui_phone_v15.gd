extends SceneTree
# Phone layout: every drawer fits a 6.5-inch landscape screen and answers to a finger.
var failures := 0
var flat

func _initialize():
	call_deferred("run")

func check(condition: bool, message: String):
	print("OK: " if condition else "PHONE_FAIL: ",message)
	if not condition: failures+=1

func fits(message: String):
	await process_frame
	await process_frame
	var screen := Rect2(Vector2.ZERO,Vector2(root.size)).grow(.5)
	var stack: Array=[flat]
	while not stack.is_empty():
		var node=stack.pop_back()
		if node is Control and not node.is_visible_in_tree(): continue
		if node is Control and not screen.encloses(node.get_global_rect()): check(false,message+" : "+str(node)+" "+str(node.get_global_rect()))
		if node is ScrollContainer or node is SubViewportContainer: continue
		stack.append_array(node.get_children())
	check(flat.view.size.x>=330 and flat.view.size.y>=170,message+" : vue 3D "+str(flat.view.size))

func press(position: Vector2, pressed: bool) -> InputEventMouseButton:
	var event := InputEventMouseButton.new()
	event.button_index=MOUSE_BUTTON_LEFT
	event.position=position
	event.pressed=pressed
	return event

func run():
	root.content_scale_mode=Window.CONTENT_SCALE_MODE_DISABLED
	for size in [Vector2i(914,411),Vector2i(731,411)]:
		root.size=size
		flat=preload("res://scripts/flat.gd").new()
		flat.compact=true
		flat.study_path="user://study_phone_test.cfg"
		root.add_child(flat)
		await fits("accueil")
		for key in ["systems","catalogue","fiche"]:
			flat.set_drawer(key)
			await fits(key)
		flat.toggle_slice_bar()
		flat.slice_toggle.button_pressed=true
		flat.toggle_slice_bar()
		await fits("coupe")
		check(flat.atlas.slice_mode==1,"coupe activée par son bouton")
		flat.set_motion(true)
		await fits("animation et coupe")
		check(flat.motion_bar.visible and flat.motion_button.button_pressed,"animation lancée")
		flat.set_motion(false)
		flat.choose_region("viscera_teeth")
		flat.start_quiz()
		await fits("quiz")
		check(flat.quiz_active and flat.right_panel.visible and not flat.left_panel.visible,"quiz ouvert")
		flat.answer_quiz(0)
		await fits("réponse")
		flat.go_back()
		check(not flat.quiz_active and flat.drawer=="fiche","retour : quitte le quiz")
		flat.choose_region("")
		flat.set_drawer("catalogue")
		await process_frame
		await process_frame
		var start=flat.list.get_v_scroll_bar().value
		flat.on_list_touch(press(Vector2(40,100),true))
		var drag := InputEventMouseMotion.new()
		drag.relative=Vector2(0,-60)
		flat.on_list_touch(drag)
		flat.on_list_touch(press(Vector2(40,40),false))
		check(flat.list.get_v_scroll_bar().value>start and flat.drawer=="catalogue","la liste suit le doigt sans rien choisir")
		flat.on_list_touch(press(Vector2(40,40),true))
		flat.on_list_touch(press(Vector2(40,40),false))
		check(flat.atlas.selected!="" and flat.drawer=="fiche","toucher une ligne ouvre sa fiche")
		await fits("fiche remplie")
		flat.go_back()
		check(flat.drawer=="" and flat.atlas.selected!="","retour : ferme le volet")
		flat.go_back()
		check(flat.atlas.selected=="","retour : revient au corps entier")
		flat.queue_free()
		await process_frame
	check(is_equal_approx(preload("res://scripts/flat.gd").compact_factor(420,1.5),1.75),"échelle d'un téléphone 1080p")
	check(preload("res://scripts/flat.gd").compact_factor(274,2.0)==1.0,"tablette : trois colonnes")
	DirAccess.remove_absolute(ProjectSettings.globalize_path("user://study_phone_test.cfg"))
	print("PHONE_OK" if failures==0 else "PHONE_FAILED")
	quit(0 if failures==0 else 1)
