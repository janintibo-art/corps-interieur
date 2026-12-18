extends RefCounted
## Render presets, independent for desktop, phone, PCVR and Quest.
## Atlas loads available HD variants on desktop Ultra; other profiles use standard meshes.
const NAMES = ["Éco","Équilibrée","Haute","Ultra"]
const MSAA = [Viewport.MSAA_DISABLED,Viewport.MSAA_2X,Viewport.MSAA_4X,Viewport.MSAA_8X]
const PATH = "user://graphics_v13.cfg"
static func platform(vr: bool) -> String:
	if OS.has_feature("mobile"): return "quest" if vr else "phone"
	return "pcvr" if vr else "pc"

static func default_level(device: String) -> int:
	return 2 if device == "pc" else 1

static func load_level(device: String, path: String=PATH) -> int:
	var cfg=ConfigFile.new()
	cfg.load(path)
	return clampi(int(cfg.get_value("graphics",device,default_level(device))),0,3)

static func save_level(device: String, level: int, path: String=PATH) -> Error:
	var cfg=ConfigFile.new()
	cfg.load(path)
	cfg.set_value("graphics",device,clampi(level,0,3))
	return cfg.save(path)

static func apply(level: int, device: String, vp: Viewport, key: DirectionalLight3D, fill: DirectionalLight3D, env: Environment, container: SubViewportContainer=null):
	level=clampi(level,0,3)
	# Phone automatic policy uses only levels 0/1. Quest test presets avoid 8x MSAA.
	vp.msaa_3d=MSAA[mini(level,2)] if device=="quest" else MSAA[level]
	if is_instance_valid(container):
		container.stretch_shrink=2 if level==0 else 1
	# Extra shadows are reserved for desktop and PCVR high/ultra.
	key.shadow_enabled=level>=2 and device in ["pc","pcvr"]
	key.shadow_bias=.06
	key.shadow_normal_bias=.5
	key.light_energy=[1.05,1.15,1.25,1.35][level]
	fill.visible=level>0
	fill.light_energy=[0.0,.48,.65,.82][level]
	env.ambient_light_energy=[.85,.76,.58,.52][level]
	# Ultra requests 8x MSAA on PC/PCVR (GPU support must be verified).
	# VR stays on native OpenXR eye buffers, not software supersampling.

# Stable adaptive controller: three slow 2-second samples to reduce,
# eight good samples to recover; dead band prevents rapid toggling.
var slow=0
var fast=0
func next_phone_level(level: int, fps: float) -> int:
	if fps<43:
		slow+=1
		fast=0
	elif fps>=57:
		fast+=1
		slow=0
	else:
		slow=0
		fast=0
	if slow>=3 and level>0:
		slow=0
		return level-1
	if fast>=8 and level<1:
		fast=0
		return level+1
	return level
