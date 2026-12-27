extends Node
## V33: the beating heart and the breathing chest.
## The meshes never change. A few numbers are sent once per frame, the graphics card
## moves the vertices (shaders/living.gdshaderinc). At rest the usual materials are used.

const SOLID = preload("res://shaders/living.gdshader")
const RHYTHMS = [
	{"name":"Au repos","heart":70.0,"breath":14.0,"depth":1.0},
	{"name":"À l’effort","heart":140.0,"breath":30.0,"depth":1.6},
	{"name":"Au ralenti","heart":12.0,"breath":3.0,"depth":1.0},
]
# A phone redraws only when something changes: 30 images per second are enough here.
const PHONE_STEP = 1.0/30.0
const PHONE_SLACK = .004

var atlas: Node3D
var landmarks: Dictionary = {}
var playing := false
var rhythm := 0
var materials: Dictionary = {}
var heart_phase := 0.0
var breath_phase := 0.0
var saved_time := 0.0
var step := 0.0

func _ready():
	set_process(false)
	var data=JSON.parse_string(FileAccess.get_file_as_string("res://data/motion_v33.json"))
	if data is Dictionary: landmarks=data

func set_playing(value: bool):
	value=value and landmarks.has(atlas.sex)
	if playing==value: return
	playing=value
	heart_phase=0.0
	breath_phase=0.0
	saved_time=0.0
	step=PHONE_STEP if OS.has_feature("mobile") and OS.low_processor_usage_mode else 0.0
	send_landmarks()
	send_motion()
	set_process(playing)
	atlas.refresh()

func set_rhythm(value: int):
	rhythm=clampi(value,0,RHYTHMS.size()-1)

func caption() -> String:
	var r: Dictionary=RHYTHMS[rhythm]
	return "Cœur "+str(roundi(r.heart))+" battements/min · "+str(roundi(r.breath))+" respirations/min"

func _process(delta: float):
	saved_time+=delta
	if saved_time<step-PHONE_SLACK: return
	advance(saved_time)
	saved_time=0.0

func advance(time: float):
	heart_phase=fposmod(heart_phase+time*RHYTHMS[rhythm].heart/60.0,1.0)
	breath_phase=fposmod(breath_phase+time*RHYTHMS[rhythm].breath/60.0,1.0)
	send_motion()

static func ventricles(phase: float) -> float:
	# Contraction after the atria, then a quick relaxation and a pause while they fill.
	return smoothstep(.16,.42,phase)*(1.0-smoothstep(.46,.68,phase))

static func atria(phase: float) -> float:
	return smoothstep(.0,.09,phase)*(1.0-smoothstep(.11,.22,phase))

static func inlets(phase: float) -> float:
	# Mitral and tricuspid: wide open as the ventricles relax, half closed during the pause,
	# pushed again by the atria, shut as soon as the ventricles squeeze.
	if phase<.4: return lerpf(.6,1.0,smoothstep(.0,.09,phase))*(1.0-smoothstep(.13,.21,phase))
	return smoothstep(.55,.66,phase)*lerpf(1.0,.6,smoothstep(.70,.90,phase))

static func outlets(phase: float) -> float:
	# Aortic and pulmonary: open only while the ventricles push. All four are shut just before and just after.
	return smoothstep(.23,.30,phase)*(1.0-smoothstep(.45,.53,phase))

static func inspiration(phase: float) -> float:
	# Breathing in is active and shorter; breathing out is slower, then a short pause.
	return smoothstep(.0,.40,phase)*(1.0-smoothstep(.42,.90,phase))

func send_motion():
	var beat := Vector2(ventricles(heart_phase),atria(heart_phase)) if playing else Vector2.ZERO
	RenderingServer.global_shader_parameter_set("living_beat",beat)
	RenderingServer.global_shader_parameter_set("living_valves",Vector2(inlets(heart_phase),outlets(heart_phase)) if playing else Vector2.ZERO)
	RenderingServer.global_shader_parameter_set("living_breath",inspiration(breath_phase)*RHYTHMS[rhythm].depth if playing else 0.0)

func send_landmarks():
	if not landmarks.has(atlas.sex): return
	var m: Dictionary=landmarks[atlas.sex]
	RenderingServer.global_shader_parameter_set("living_heart_base",Vector4(m.heart_base[0],m.heart_base[1],m.heart_base[2],m.heart_apex))
	RenderingServer.global_shader_parameter_set("living_heart_axis",Vector4(m.heart_axis[0],m.heart_axis[1],m.heart_axis[2],m.heart_roof))
	RenderingServer.global_shader_parameter_set("living_trunk",Vector4(m.lung_top,m.dome,m.diaphragm_low,m.belly_low))
	RenderingServer.global_shader_parameter_set("living_chest",Vector4(m.spine_front,m.chest_front,m.chest_side,m.heart_radius))

func role_of(id: String) -> Vector2:
	# x < 0: the part stays still. See living.gdshaderinc for the other values.
	var still := Vector2(-1,0)
	var p: Dictionary=atlas.index[id]
	var group: String=p.get("study_group","")
	var m: Dictionary=landmarks[atlas.sex]
	var box: AABB=atlas.bounds_of(id)
	if box.end.y<m.belly_low-.08 or box.position.y>m.lung_top+.08 or group in ["cord","lymph_node"] or id=="spinal": return still
	if p.system=="skeleton" and (id.begins_with("disc_") or p.name.begins_with("Vertèbre") or id in ["sacrum","coccyx","pelvis_droit","pelvis_gauche"]): return still
	if id=="muscle_diaphragm": return Vector2(3,0)
	if p.system in ["skin","skeleton","muscles","nervous"] or id.begins_with("mammary_gland_"): return Vector2(0,0)
	var beats: float=1.0 if id=="heart" or group=="cardiac" else 0.0
	if atlas.is_rebuilt(id): beats=2.0 if id in ["valve_mitral","valve_tricuspid"] else 3.0
	var held: bool=id in ["aorta","vena_cava","celiac_trunk","mesenteric_superior","mesenteric_inferior"] or id.begins_with("renal_") or id.begins_with("iliac_") or id.begins_with("subclavian_") or id.begins_with("carotid_")
	return Vector2(2.0 if held else 1.0,beats)

func material_for(base: StandardMaterial3D, id: String, usual: Material) -> Material:
	# Clear tissues and still parts keep their usual material.
	var role: Vector2=role_of(id)
	if role.x<0.0 or base.transparency!=BaseMaterial3D.TRANSPARENCY_DISABLED: return usual
	var key: String=str(usual.get_instance_id())+str(role)
	if materials.has(key): return materials[key]
	var material: ShaderMaterial
	if usual is ShaderMaterial:
		# Cut and Super HD shaders already know the motion.
		material=usual.duplicate()
	else:
		material=ShaderMaterial.new()
		material.shader=SOLID
		material.set_shader_parameter("base_color",base.albedo_color)
		material.set_shader_parameter("surface_roughness",base.roughness)
		var glow: Color=base.emission*base.emission_energy_multiplier if base.emission_enabled else Color.BLACK
		material.set_shader_parameter("glow_color",Vector3(glow.r,glow.g,glow.b))
	material.set_shader_parameter("living_role",role)
	materials[key]=material
	return material
