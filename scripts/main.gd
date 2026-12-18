extends Node
const Atlas = preload("res://scripts/atlas_model.gd")
const Flat = preload("res://scripts/flat.gd")
const VR = preload("res://scripts/vr.gd")

func _ready():
	var wants_vr = OS.has_feature("vr") or "--vr" in OS.get_cmdline_user_args()
	if wants_vr:
		var xr = XRServer.find_interface("OpenXR")
		if xr and (xr.is_initialized() or xr.initialize()):
			get_viewport().use_xr = true
			DisplayServer.window_set_vsync_mode(DisplayServer.VSYNC_DISABLED)
			add_child(VR.new())
			return
		push_warning("OpenXR indisponible : ouverture du mode écran.")
	var screen = Flat.new()
	if wants_vr: screen.startup_notice="OpenXR indisponible : mode écran."
	add_child(screen)
