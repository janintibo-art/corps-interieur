extends SceneTree
## Real-GPU check of Super HD, outside CI. Run with:
## godot --path . --rendering-method forward_plus --resolution 2560x1440 --script res://tests/super_capture.gd -- <output folder>
const VIEWS = [
	["peau",["skin"],"",0.0,0.0], ["muscles",["muscles"],"",0.35,0.0], ["dos",["muscles"],"",PI-0.3,0.0],
	["squelette",["skeleton"],"",0.4,0.0], ["organes",["cardio","respiratory","digestive","urinary"],"",0.2,0.0],
	["visage",[],"muscles_face",0.5,0.0], ["encephale",[],"viscera_brain_surface_detail",1.2,0.2],
	["main",[],"hand_droit",0.0,0.0], ["coeur",[],"viscera_cardiac_detail",0.2,0.0], ["cage",[],"cage",0.4,0.0], ["colonne",[],"spine",1.0,0.0]]
var flat: Control

func _initialize(): run.call_deferred()

func run():
	var out: String=OS.get_cmdline_user_args()[0]
	flat=load("res://scripts/flat.gd").new()
	root.add_child(flat)
	DisplayServer.window_set_vsync_mode(DisplayServer.VSYNC_DISABLED)
	await process_frame
	var top: int=load("res://scripts/quality.gd").max_level("pc")
	print("CAPTURE méthode ",RenderingServer.get_current_rendering_method()," niveau max ",top)
	for level in ([2,4] if top==4 else [2]):
		flat.set_quality(level)
		for v in VIEWS:
			if v[2]!="": flat.choose_region(v[2])
			else:
				flat.choose_region("")
				flat.preset(v[1])
				flat.reset_camera()
			flat.yaw=v[3]; flat.pitch=v[4]; flat.camera_update()
			var begin=Time.get_ticks_msec()
			await process_frame
			while flat.atlas.super_hd.pending()>0: await process_frame
			var loaded=Time.get_ticks_msec()-begin
			for i in 12: await process_frame
			begin=Time.get_ticks_usec()
			for i in 60: await process_frame
			var fps=60e6/(Time.get_ticks_usec()-begin)
			await RenderingServer.frame_post_draw
			root.get_texture().get_image().save_jpg(out+"/"+v[0]+"_"+str(level)+".jpg",.93)
			print("CAPTURE ",v[0]," niveau ",level," fps ",roundi(fps)," chargement ms ",loaded," triangles ",flat.viewport.get_render_info(Viewport.RENDER_INFO_TYPE_VISIBLE,Viewport.RENDER_INFO_PRIMITIVES_IN_FRAME)," vue ",flat.viewport.size)
	if top==4: await interactions(out)
	quit()

var failures := 0
func check(ok: bool, what: String):
	if not ok: failures+=1
	print("CAPTURE ","OK " if ok else "ÉCHEC ",what)

func settle():
	await process_frame
	while flat.atlas.super_hd.pending()>0: await process_frame
	for i in 5: await physics_frame

func shot(path: String):
	for i in 8: await process_frame
	await RenderingServer.frame_post_draw
	root.get_texture().get_image().save_jpg(path,.93)

func interactions(out: String):
	var atlas=flat.atlas
	flat.set_quality(4)
	flat.choose_region("muscles_jaw")
	flat.yaw=-1.2; flat.pitch=0.0; flat.camera_update()
	await settle()
	var id="muscle_masseter_droit"
	check(atlas.super_hd.detailed(id),"masséter Super HD affiché")
	# A click on the screen position of the muscle must select it.
	var where: Vector2=flat.cam.unproject_position(atlas.center_of(id))*flat.view.size/Vector2(flat.viewport.size)
	flat.pick_view(where)
	check(atlas.selected!="" and atlas.index[atlas.selected].system=="muscles","clic sur la vue : "+atlas.selected)
	flat.select_part(id,false)
	atlas.isolate(); flat.focus_selected()
	await settle()
	check(flat.details.text.contains("Super HD actif"),"fiche Super HD")
	await shot(out+"/zoom_selection_4.jpg")
	flat.reset_view()
	flat.choose_region("")
	flat.preset(["muscles","skeleton","nervous","digestive","respiratory","cardio"])
	flat.yaw=0.9; flat.camera_update()
	flat.set_slice_mode(1)
	await settle()
	await shot(out+"/coupe_4.jpg")
	flat.set_slice_mode(0)
	flat.set_quality(2)
	await settle()
	check(flat.view.stretch and flat.viewport.get_parent()==flat.view and atlas.super_hd.nodes.is_empty(),"retour en Haute")
	check(atlas.standard_nodes[id].find_children("*","MeshInstance3D",true,false).all(func(m): return m.layers==1) or atlas.standard_nodes[id].layers==1,"maillage standard de nouveau visible")
	await shot(out+"/retour_2.jpg")
	flat.set_quality(4)
	flat.switch_sex("female")
	await settle()
	check(atlas.super_hd.detailed(id) and atlas.super_hd.nodes[id].mesh==atlas.super_hd.meshes["female/"+id] and atlas.super_hd.nodes[id].get_aabb().get_center().distance_to(atlas.center_of(id))<.003,"maillage féminin dense, bien placé")
	check(not atlas.super_hd.detailed("uterus") and atlas.groups.uterus.visible or not atlas.enabled.reproductive,"pièces féminines réelles conservées")
	await shot(out+"/femme_4.jpg")
	for v in VIEWS:
		if v[2]!="": flat.choose_region(v[2])
		else:
			flat.choose_region(""); flat.preset(v[1]); flat.reset_camera()
		flat.yaw=v[3]; flat.pitch=v[4]; flat.camera_update()
		for level in [2,4]:
			flat.set_quality(level)
			await settle()
			await shot(out+"/f_"+v[0]+"_"+str(level)+".jpg")
	flat.choose_region(""); flat.preset(["muscles"])
	flat.switch_sex("male")
	await settle()
	check(atlas.super_hd.detailed(id),"retour à l'homme")
	print("CAPTURE_FIN échecs ",failures)
