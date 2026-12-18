extends SceneTree
# Confirm that the important controls fit at the reference landscape size.
func _initialize():
	call_deferred("run")
func run():
	root.size=Vector2i(1280,720)
	var flat=preload("res://scripts/flat.gd").new()
	root.add_child(flat)
	await process_frame
	await process_frame
	for c in [flat.graphics_menu,flat.graphics_label,flat.zoom_slider,flat.zoom_caption,flat.view,flat.list,flat.details]:
		print(c.get_class()," ", c.get_global_rect())
		if not Rect2(Vector2.ZERO,Vector2(root.size)).encloses(c.get_global_rect()):
			print("LAYOUT_FAIL ",c.get_class())
			quit(1)
			return
	print("LAYOUT_OK")
	quit()
