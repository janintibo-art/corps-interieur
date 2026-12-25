extends SceneTree
## Real-GPU check of Super HD, outside CI. Run with:
## godot --path . --rendering-method forward_plus --resolution 2560x1440 --script res://tests/super_capture.gd -- <output folder>
const VIEWS = [
	["peau",["skin"],"",0.0,0.0], ["muscles",["muscles"],"",0.35,0.0], ["dos",["muscles"],"",PI-0.3,0.0],
	["squelette",["skeleton"],"",0.4,0.0], ["organes",["cardio","respiratory","digestive","urinary"],"",0.2,0.0],
	["visage",[],"muscles_face",0.5,0.0], ["encephale",[],"viscera_brain_surface_detail",1.2,0.2],
	["main",[],"hand_droit",0.0,0.0], ["coeur",[],"viscera_cardiac_detail",0.2,0.0]]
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
	quit()
