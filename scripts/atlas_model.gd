extends Node3D
const CUT_SHADER = preload("res://shaders/anatomical_cut.gdshader")
const CUT_CLEAR_SHADER = preload("res://shaders/anatomical_cut_clear.gdshader")
const SuperHD = preload("res://scripts/super_hd.gd")
const Living = preload("res://scripts/living.gd")
const SLICE_LABELS = ["Sans coupe","Sagittale","Frontale","Transversale"]
const SLICE_AXES = [Vector3.ZERO,Vector3.RIGHT,Vector3.BACK,Vector3.UP]
const LABELS = {"skin":"Peau", "muscles":"Muscles", "skeleton":"Squelette", "cardio":"Cardiovasculaire", "respiratory":"Respiratoire", "digestive":"Digestif", "urinary":"Urinaire", "nervous":"Nerveux", "lymphatic":"Lymphatique", "endocrine":"Endocrinien", "reproductive":"Reproducteur"}
const COLORS = {"skin":"c39076","muscles":"a34a4e","skeleton":"f4e3bf","cardio":"c54755","respiratory":"c6a9a9","digestive":"ba8065","urinary":"916765","nervous":"e0b972","lymphatic":"88c7a2","endocrine":"9d80bf","reproductive":"d887a8"}
const LAYERS = ["skin","muscles","skeleton","cardio","respiratory","digestive","urinary","nervous","lymphatic","endocrine","reproductive"]
const ORGAN_LAYERS = ["cardio","respiratory","digestive","urinary","nervous","lymphatic","endocrine","reproductive"]
const KNEE_BONES = {"droit":["femur_droit","tibia_droit","fibula_droit","patella_droit"], "gauche":["femur_gauche","tibia_gauche","fibula_gauche","patella_gauche"]}
const PELVIC_BONES = ["pelvis_droit","pelvis_gauche","sacrum","coccyx"]
# Small parts that are always shown with their surroundings, and the layers these regions need.
## Extra fiche sections since V34: catalogue field, title.
const FICHE_SECTIONS = [["mechanism","Comment ça marche"],["facts","Repères"],["clinical","À savoir pour la santé"]]
const HEALTH_NOTE = "Information générale, pas un avis médical."
const STUDY_REGIONS = {"eye_muscles":"viscera_eyemuscles_detail","tonsil":"viscera_tonsil_detail","lymph_node":"viscera_node_detail"}
const MOTION_PARTS = ["heart","lung_droit","lung_gauche","trachea","bronchi","muscle_diaphragm","aorta","vena_cava","vena_cava_superior","pulmonary_arteries","pulmonary_veins","coronary_right","coronary_left","coronary_sinus","cardiac_vein_great"]
const REGION_LAYERS = {"viscera_motion_detail":["cardio","respiratory","muscles"],"viscera_eyemuscles_detail":["muscles","nervous"],"viscera_tonsil_detail":["lymphatic","skeleton","respiratory"]}
const REGIONS = {"":"Corps entier", "head":"Crâne et os de la tête", "torso":"Thorax et rachis", "spine":"Colonne vertébrale", "cage":"Cage thoracique", "pelvis":"Bassin · os et ligaments", "hand_droit":"Main droite", "hand_gauche":"Main gauche", "foot_droit":"Pied droit", "foot_gauche":"Pied gauche", "knee_droit":"Genou droit", "knee_gauche":"Genou gauche", "viscera_head":"Tête et cou · organes", "viscera_teeth":"Dents", "viscera_thorax":"Thorax · organes", "viscera_abdomen":"Abdomen · organes", "viscera_pelvis":"Bassin · organes", "viscera_motion_detail":"Cœur et respiration", "viscera_cardiac_detail":"Cœur · détails", "viscera_valves_detail":"Cœur · valves et septum", "viscera_brain_surface_detail":"Encéphale · surface", "viscera_brain_detail":"Encéphale · profondeur", "viscera_cord_detail":"Moelle épinière · segments", "viscera_prostate_detail":"Prostate · zones et conduits", "viscera_eye_droit_detail":"Œil droit · intérieur", "viscera_eye_gauche_detail":"Œil gauche · intérieur", "viscera_eyemuscles_detail":"Yeux · muscles", "viscera_kidney_droit_detail":"Rein droit · intérieur", "viscera_kidney_gauche_detail":"Rein gauche · intérieur", "viscera_larynx_detail":"Larynx · cartilages et muscles", "viscera_lobes_detail":"Poumons · lobes", "viscera_bronchi_detail":"Bronches · par lobe", "viscera_lung_droit_detail":"Poumon droit · segments", "viscera_lung_gauche_detail":"Poumon gauche · segments", "viscera_liver_detail":"Foie · segments", "viscera_bile_detail":"Foie · voies biliaires et veines", "viscera_pancreas_detail":"Pancréas et duodénum · parties", "viscera_intestine_detail":"Intestins · parties", "viscera_thymus_detail":"Thymus · lobes", "viscera_tonsil_detail":"Amygdales · gorge", "viscera_node_detail":"Ganglion lymphatique · intérieur", "muscles_upper":"Muscles · membres supérieurs", "muscles_trunk":"Muscles · tronc", "muscles_breathing":"Muscles · respiration", "muscles_pelvicfloor":"Muscles · plancher pelvien", "muscles_lower":"Muscles · membres inférieurs", "muscles_shoulder":"Muscles · épaules", "muscles_arm":"Muscles · bras / coudes", "muscles_forearm_droit":"Muscles · avant-bras droit", "muscles_forearm_gauche":"Muscles · avant-bras gauche", "muscles_hand_droit":"Muscles · main droite", "muscles_hand_gauche":"Muscles · main gauche", "muscles_hip":"Muscles · bassin / hanches", "muscles_thigh_droit":"Muscles · cuisse droite", "muscles_thigh_gauche":"Muscles · cuisse gauche", "muscles_leg_droit":"Muscles · jambe droite", "muscles_leg_gauche":"Muscles · jambe gauche", "muscles_foot_droit":"Muscles · pied droit", "muscles_foot_gauche":"Muscles · pied gauche", "muscles_back":"Muscles · dos", "muscles_chest":"Muscles · thorax", "muscles_abdomen":"Muscles · abdomen", "muscles_neck":"Muscles · cou", "muscles_head":"Muscles · tête", "muscles_face":"Muscles · expression du visage", "muscles_jaw":"Muscles · mastication"}
var region_filter: String = ""
var catalog: Array = []
var index: Dictionary = {}
var groups: Dictionary = {}
var enabled: Dictionary = {}
var hidden: Dictionary = {}
var selected: String = ""
var isolated: String = ""
var sex: String = "male"
var materials: Dictionary = {}
var schematic_materials: Dictionary = {}
var source_manifest: Dictionary = {}
# Female meshes: reshaped from the male ones, or taken from a real female atlas.
var female_manifest: Dictionary = {}
# Male parts from the HuBMAP atlas, absent from BodyParts3D.
var male_native: Dictionary = {}
var male_derived: Dictionary = {}
const FEMALE_SCHEMATIC_SCALE: float = .93
var source_parts: Dictionary = {}
# HD scenes are instantiated only while their anatomical part is visible.
# The standard mesh remains available for immediate fallback.
var hd_manifest: Dictionary = {}
var hd_enabled := false
var hd_nodes: Dictionary = {}
var standard_nodes: Dictionary = {}
var standard_bounds: Dictionary = {}
var real_bounds: Dictionary = {}
var source_only: bool = false
var selected_mat: StandardMaterial3D
var slice_mode: int = 0
var slice_fraction: float = 0.5
var slice_reverse: bool = false
var slice_normal: Vector3 = Vector3.RIGHT
var slice_offset: float = 0.0
var slice_materials: Dictionary = {}
var slice_last_transform: Transform3D = Transform3D.IDENTITY
var super_hd: Node
var living: Node

func _ready():
	set_process(false)
	super_hd=SuperHD.new()
	super_hd.atlas=self
	living=Living.new()
	living.atlas=self
	add_child(living)
	add_child(super_hd)
	for k in LAYERS:
		enabled[k] = k == "skin"
		var mat = StandardMaterial3D.new()
		mat.albedo_color = Color.html(COLORS[k])
		mat.roughness = 0.65
		materials[k] = mat
		var schematic = mat.duplicate()
		if k != "skin":
			schematic.albedo_color = mat.albedo_color.lerp(Color("#798f96"), 0.53)
		schematic_materials[k] = schematic
	var vein = StandardMaterial3D.new()
	vein.albedo_color=Color("#567fc8")
	vein.roughness=.65
	materials["vein"]=vein
	var schematic_vein = vein.duplicate()
	schematic_vein.albedo_color=vein.albedo_color.lerp(Color("#798f96"),.53)
	schematic_materials["vein"]=schematic_vein
	var enamel = StandardMaterial3D.new()
	enamel.albedo_color=Color("#e9e2cf")
	enamel.roughness=.35
	materials["tooth"]=enamel
	schematic_materials["tooth"]=enamel
	selected_mat = StandardMaterial3D.new()
	selected_mat.albedo_color = Color("#58f3cf")
	selected_mat.emission_enabled = true
	selected_mat.emission = Color("#1c887f")
	selected_mat.emission_energy_multiplier = 0.2
	var imported_manifest = JSON.parse_string(FileAccess.get_file_as_string("res://data/bodyparts3d_manifest.json"))
	if imported_manifest is Dictionary:
		source_manifest = imported_manifest.get("parts",{})
	var female_data=JSON.parse_string(FileAccess.get_file_as_string("res://data/female_manifest.json"))
	if female_data is Dictionary:
		female_manifest=female_data.get("parts",{})
	var native_data=JSON.parse_string(FileAccess.get_file_as_string("res://data/hubmap_male_manifest.json"))
	if native_data is Dictionary:
		male_native=native_data.get("parts",{})
	var heart_data=JSON.parse_string(FileAccess.get_file_as_string("res://data/heart_v24_manifest.json"))
	if heart_data is Dictionary:
		male_derived=heart_data.get("parts",{})
	for file in ["lungs_v28","liver_v29","digestive_v30","lymphatic_v32","valves_v36"]:
		var cut_data=JSON.parse_string(FileAccess.get_file_as_string("res://data/"+file+"_manifest.json"))
		if cut_data is Dictionary:
			male_derived=male_derived.merged(cut_data.get("parts",{}))
	var hd_data=JSON.parse_string(FileAccess.get_file_as_string("res://data/bodyparts3d_hd_manifest.json"))
	if hd_data is Dictionary:
		hd_manifest=hd_data.get("parts",{})
	var data = JSON.parse_string(FileAccess.get_file_as_string("res://data/catalog.json"))
	if data is Array:
		catalog = data
		for p in catalog:
			index[p.id] = p
	rebuild()

func vec(a: Array) -> Vector3:
	return Vector3(float(a[0]),float(a[1]),float(a[2]))

func rebuild():
	super_hd.forget_scene()
	for g in groups.values():
		remove_child(g)
		g.queue_free()
	groups.clear()
	source_parts.clear()
	real_bounds.clear()
	standard_nodes.clear()
	standard_bounds.clear()
	hd_nodes.clear()
	var records: Dictionary=source_manifest.merged(male_native).merged(male_derived) if sex=="male" else female_manifest
	for p in catalog:
		if p.sex != "both" and p.sex != sex:
			continue
		# Source-required fine structures remain absent unless the selected morphology
		# has its own mesh; the unadapted male model is never shown on the female body.
		var source_required: bool=p.get("source_required",false)
		var path = "res://models/" + sex + "/" + p.id + ".glb"
		if not ResourceLoader.exists(path):
			if source_required: continue
			path = "res://models/" + p.id + ".glb"
		var group = Node3D.new()
		group.name = p.id
		add_child(group)
		groups[p.id] = group
		var imported = false
		if ResourceLoader.exists(path):
			var packed = load(path)
			if packed is PackedScene:
				var mesh_scene = packed.instantiate()
				group.add_child(mesh_scene)
				register_imported(mesh_scene, p, group)
				imported = real_bounds.has(p.id)
				if imported and records.has(p.id):
					source_parts[p.id]=records[p.id]
					standard_nodes[p.id]=mesh_scene
					if is_rebuilt(p.id):
						# Simplified copies are made from the closed valve: they would tear when it opens.
						for mesh in group.find_children("*","MeshInstance3D",true,false):
							mesh.lod_bias=128.0
							mesh.extra_cull_margin=.02
					standard_bounds[p.id]=real_bounds[p.id]
				if not imported:
					group.remove_child(mesh_scene)
					mesh_scene.queue_free()
		if not imported:
			if source_required:
				groups.erase(p.id)
				remove_child(group)
				group.queue_free()
				continue
			for shape_data in p.shapes:
				make_piece(group, shape_data, p)
	if source_parts.is_empty(): source_only=false
	refresh()

func material_key(p: Dictionary) -> String:
	if p.get("study_group","")=="teeth": return "tooth"
	if p.has("color"):
		# Tints that tell neighbouring parts of the brain apart.
		if not materials.has(p.color):
			var tint = StandardMaterial3D.new()
			tint.albedo_color=Color(p.color)
			tint.roughness=.65
			if p.has("opacity"):
				# Clear tissues, seen through until they are selected.
				tint.albedo_color.a=p.opacity
				tint.roughness=.12
				tint.transparency=BaseMaterial3D.TRANSPARENCY_ALPHA
			materials[p.color]=tint
			schematic_materials[p.color]=tint
		return p.color
	return "vein" if p.get("color_role","")=="vein" else p.system

func color_note(id: String) -> String:
	if not index.has(id): return ""
	if index[id].has("color"): return "Teinte de repérage : elle distingue les structures voisines et n'a rien de naturel."
	match index[id].get("color_role",""):
		"vein": return "Bleu : code de repérage des veines, indépendamment de l'oxygénation."
		"artery": return "Rouge : code de repérage des artères, indépendamment de l'oxygénation."
	return ""

func register_imported(node: Node, p: Dictionary, group: Node3D):
	if node is MeshInstance3D and node.mesh:
		node.set_meta("pick_mesh",true)
		node.material_override = materials[material_key(p)]
		# Union all transformed mesh AABBs in the group's anatomical coordinates.
		var transformed: AABB = (group.global_transform.affine_inverse() * node.global_transform) * node.mesh.get_aabb()
		if real_bounds.has(p.id):
			real_bounds[p.id] = real_bounds[p.id].merge(transformed)
		else:
			real_bounds[p.id] = transformed
	for c in node.get_children():
		register_imported(c,p,group)

func is_source(id: String) -> bool:
	return source_parts.has(id)

func is_hubmap(id: String) -> bool:
	return source_parts.has(id) and source_parts[id].get("origin","")=="native"

func from_male_atlas(id: String) -> bool:
	# HuBMAP male pieces fitted to the female body, absent from the female atlas.
	return source_parts.has(id) and source_parts[id].get("origin","")=="male_atlas"

func is_rebuilt(id: String) -> bool:
	# Heart valves drawn by the application, at the size of the measured openings (scripts/build_valves.py).
	return source_parts.has(id) and source_parts[id].get("origin","")=="rebuilt"

func is_real_female(id: String) -> bool:
	return sex=="female" and is_hubmap(id)

func source_url(id: String) -> String:
	if is_rebuilt(id): return "https://github.com/janintibo-art/corps-interieur/blob/main/docs/SOURCES.md"
	if (sex=="male" and is_hubmap(id)) or from_male_atlas(id): return "https://doi.org/10.48539/HBM646.RKKC.257"
	return "https://doi.org/10.48539/HBM352.BTSQ.586" if is_real_female(id) else "https://github.com/Kevin-Mattheus-Moerman/BodyParts3D"

func source_credit() -> String:
	return "BodyParts3D / DBCLS (CC BY-SA 2.1 JP) et HuBMAP (CC BY 4.0)" if sex=="male" else "BodyParts3D adapté (CC BY-SA 2.1 JP) et HuBMAP (CC BY 4.0)"

func source_description(id: String) -> String:
	var color: String = color_note(id)
	var suffix: String = "\n"+color if color!="" else ""
	if is_source(id):
		if is_real_female(id) and id=="skin":
			return "Peau composée • HuBMAP, Visible Human Female (CC BY 4.0) et BodyParts3D 3.0 adapté (CC BY-SA 2.1 JP) • "+str(source_parts[id].get("note",""))+suffix
		if is_rebuilt(id):
			return str(source_parts[id].note)+suffix
		if from_male_atlas(id):
			return "Adapté du modèle masculin • HuBMAP, atlas de référence humain (Visible Human Male) • CC BY 4.0 • "+str(source_parts[id].get("note",""))+suffix
		if is_real_female(id):
			return "Maillage féminin réel • HuBMAP, atlas de référence humain (Visible Human Female) • CC BY 4.0 • "+str(source_parts[id].get("note",""))+suffix
		if is_hubmap(id):
			return "HuBMAP, atlas de référence humain (Visible Human Male) • CC BY 4.0 • "+str(source_parts[id].get("note",""))+suffix
		var fma = ", ".join(PackedStringArray(source_parts[id].get("fma",[])))
		var note: String = index[id].get("mesh_notes","")
		if sex=="female":
			return "Adapté du modèle masculin aux proportions féminines moyennes • BodyParts3D 3.0 • "+fma+(" • maillage Super HD actif ("+str(super_hd.manifest()[id].triangles)+" triangles), grain de surface décoratif" if super_hd.detailed(id) else "")+("\n"+note if note!="" else "")+suffix
		var tier="maillage HD actif ("+str(hd_manifest[id].triangles)+" triangles)" if hd_nodes.has(id) else "maillage adapté et réduit"
		if super_hd.detailed(id): tier="maillage Super HD actif ("+str(super_hd.manifest()[id].triangles)+" triangles), grain de surface décoratif"
		elif not hd_nodes.has(id) and hd_manifest.has(id) and not OS.has_feature("mobile"):
			tier+=" · HD disponible en Ultra"
		return "BodyParts3D 3.0 • "+fma+" • "+tier+("\n"+note if note!="" else "")+suffix
	var note: String = index[id].get("mesh_notes","") if index.has(id) else ""
	return "Représentation schématique : maillage anatomique à intégrer."+("\n"+note if note!="" else "")+suffix

func available_related(id: String) -> Array[String]:
	var result: Array[String] = []
	if not index.has(id): return result
	for target in index[id].get("related",[]):
		if groups.has(target) and (not source_only or is_source(target)):
			result.append(target)
	return result

func set_source_only(value: bool):
	source_only = value and not source_parts.is_empty()
	isolated=""
	if source_only:
		if selected!="" and not is_source(selected): selected=""
		var any_active=false
		for id in source_parts:
			if enabled.get(index[id].system,false): any_active=true
		if not any_active:
			for k in LAYERS: enabled[k]=k=="skeleton"
	refresh()

func make_piece(group: Node3D, s: Dictionary, p: Dictionary):
	var mesh_instance = MeshInstance3D.new()
	mesh_instance.set_meta("pick_mesh",true)
	group.add_child(mesh_instance)
	var stature: float=1.0 if sex=="male" else FEMALE_SCHEMATIC_SCALE
	if s.type == "ellipsoid":
		var m = SphereMesh.new()
		m.radius = 0.5
		m.height = 1.0
		m.radial_segments = 20
		m.rings = 12
		mesh_instance.mesh = m
		mesh_instance.scale = vec(s.size)*stature
		mesh_instance.position = vec(s.center)*stature
	elif s.type == "segment":
		var a = vec(s.a)*stature
		var b = vec(s.b)*stature
		var d = b-a
		var radius = float(s.radius)*stature
		var m = CapsuleMesh.new()
		m.radius = radius
		m.height = d.length()+radius*2.0
		m.radial_segments = 12
		m.rings = 6
		mesh_instance.mesh = m
		mesh_instance.position = (a+b)*0.5
		if d.length() > 0.00001:
			mesh_instance.quaternion = Quaternion(Vector3.UP,d.normalized())
	mesh_instance.material_override = materials[material_key(p)]

func matches_region(id: String, key: String) -> bool:
	if key=="": return true
	if not index.has(id): return false
	var p: Dictionary = index[id]
	if key=="viscera_cardiac_detail": return p.get("study_group","")=="cardiac"
	if key=="viscera_valves_detail": return id=="ventricular_septum" or id.begins_with("valve_") or id.begins_with("papillary_")
	if key=="viscera_brain_surface_detail": return p.get("study_group","")=="cortex" or p.get("surface",false)
	if key=="viscera_cord_detail": return p.get("study_group","")=="cord"
	if key=="viscera_prostate_detail": return p.get("study_group","")=="prostate" or id in ["urethra_male","seminal_vesicle_droit","seminal_vesicle_gauche"]
	if key=="viscera_motion_detail": return id in MOTION_PARTS
	if key=="viscera_thymus_detail": return id.begins_with("thymus_lobe_") or id in ["heart","trachea"]
	if key=="viscera_tonsil_detail": return id.begins_with("tonsil_") or id in ["hyoid","palatine_droit","palatine_gauche","larynx_epiglottis","laryngeal_cartilage"]
	if key=="viscera_node_detail": return id.begins_with("lymph_node_")
	if key=="viscera_eyemuscles_detail": return p.get("study_group","")=="eye_muscles" or id.begins_with("eye_sclera_") or id.begins_with("eye_cornea_") or id.begins_with("eye_iris_") or id.begins_with("eye_lens_") or id.begins_with("optic_nerve_") or id=="optic_chiasm"
	if key.begins_with("viscera_eye_"): return p.get("study_group","")=="eye" and id.ends_with("_droit" if key.contains("_droit_") else "_gauche")
	if key.begins_with("viscera_kidney_"): return p.get("study_group","")=="kidney" and id.ends_with("_droit" if key.contains("_droit_") else "_gauche")
	if key=="viscera_larynx_detail": return p.get("study_group","")=="larynx" or id in ["laryngeal_cartilage","hyoid"]
	if key=="viscera_lobes_detail": return id.begins_with("lung_lobe_")
	if key=="viscera_bronchi_detail": return id.begins_with("bronchi_")
	# The bronchi show up inside the segments once a slice is open.
	if key.begins_with("viscera_lung_"): return (id.begins_with("lung_segment_") or id.begins_with("bronchi_")) and id.ends_with("_droit" if key.contains("_droit_") else "_gauche")
	if key=="viscera_liver_detail": return id.begins_with("liver_segment_") or id.begins_with("hepatic_vein_") or id=="portal_vein"
	if key=="viscera_pancreas_detail": return id.begins_with("pancreas_") or id.begins_with("duodenum_") or id.begins_with("pancreatic_duct_") or id=="bile_duct_common"
	if key=="viscera_intestine_detail": return id.begins_with("colon_") or id in ["jejunum","ileum","appendix","rectum_organ"]
	if key=="viscera_bile_detail": return (p.get("study_group","")=="liver" and not id.begins_with("liver_segment_")) or id=="gallbladder"
	if key=="viscera_brain_detail": return p.get("study_group","")=="brain"
	# The pelvic floor is unreadable without the bones it hangs from.
	if key=="muscles_pelvicfloor" and id in PELVIC_BONES: return true
	if key.begins_with("muscles_"):
		if p.system!="muscles": return false
		var group_key: String=key.substr(8)
		if group_key in ["upper","trunk","lower","head"]: return p.get("muscle_region","")==group_key
		if group_key in ["shoulder","arm","hip","back","chest","abdomen","neck","face","jaw","pelvicfloor"]: return p.get("muscle_zone","")==group_key
		if group_key=="breathing": return p.get("breathing",false)
		var zone: String=group_key.get_slice("_",0)
		if zone not in ["forearm","hand","thigh","leg","foot"]: return false
		var side_key: String="droit" if group_key.ends_with("_droit") else "gauche"
		return p.get("muscle_zone","")==zone and id.ends_with("_"+side_key)
	if key.begins_with("viscera_"):
		if not ORGAN_LAYERS.has(p.system): return false
		var place: String = p.region.to_lower()
		match key:
			"viscera_teeth": return p.get("study_group","")=="teeth"
			"viscera_head": return place.contains("tête") or place.contains("cou")
			"viscera_thorax": return place.contains("thorax")
			"viscera_abdomen": return place.contains("abdomen")
			"viscera_pelvis": return place.contains("bassin")
		return false
	if p.system!="skeleton": return false
	if key=="head": return p.region=="Tête"
	if key=="spine": return id.begins_with("disc_") or p.name.begins_with("Vertèbre") or id in ["c1","c2","sacrum","coccyx"]
	if key=="cage": return id.begins_with("rib_") or id.begins_with("costal_cartilage_") or id=="sternum" or (p.region=="Thorax" and (id.begins_with("disc_") or p.name.begins_with("Vertèbre")))
	if key=="pelvis": return p.region=="Bassin" or id in ["l5","disc_l5"]
	if key=="torso": return p.region in ["Thorax","Cou","Abdomen"]
	var side: String = "droit" if key.ends_with("droit") else "gauche"
	if key.begins_with("hand_"):
		return p.region=="Main" and id.contains("_"+side+"_")
	if key.begins_with("knee_"):
		return id in KNEE_BONES[side] or (p.region=="Genou" and id.ends_with("_"+side))
	if key.begins_with("foot_"):
		return p.region=="Pied" and (id.contains("_"+side+"_") or id.ends_with("_"+side))
	return false

func region_available(key: String) -> bool:
	if key=="": return true
	for id in groups:
		if matches_region(id,key) and (not source_only or is_source(id)): return true
	return false

func set_region(key: String):
	if not REGIONS.has(key): return
	var organs: bool = key.begins_with("viscera_") or (key=="" and region_filter.begins_with("viscera_"))
	var muscles: bool = key.begins_with("muscles_") or (key=="" and region_filter.begins_with("muscles_"))
	region_filter=key
	isolated=""
	hidden.clear()
	selected=""
	for k in LAYERS: enabled[k]=(k=="muscles") if muscles else ORGAN_LAYERS.has(k) if organs else k=="skeleton"
	if key=="muscles_pelvicfloor": enabled.skeleton=true
	for k in REGION_LAYERS.get(key,[]): enabled[k]=true
	if key=="viscera_larynx_detail":
		enabled.skeleton=true
		enabled.muscles=true
	refresh()

func moving_part_visible() -> bool:
	for id in ["heart","lung_droit","lung_gauche","muscle_diaphragm","sternum"]:
		if groups.has(id) and groups[id].visible: return true
	return false

func region_bounds() -> AABB:
	var box := AABB()
	var first := true
	for id in groups:
		if not matches_region(id,region_filter) or (source_only and not is_source(id)): continue
		# Frame the joint, not the whole length of the bones that meet there.
		if region_filter.begins_with("knee_") and index[id].region!="Genou": continue
		var b: AABB = bounds_of(id)
		box=b if first else box.merge(b)
		first=false
	return box

func refresh():
	for id in groups:
		var g: Node3D = groups[id]
		var p = index[id]
		var show_it = matches_region(id,region_filter) and not hidden.has(id) and (not source_only or is_source(id)) and (id == isolated if isolated != "" else enabled.get(p.system,false))
		if id=="brain" and isolated!=id and shows_brain_detail(selected): show_it=false
		if id=="spinal" and isolated!=id and index.has(selected) and index[selected].get("study_group","")=="cord": show_it=false
		if id=="prostate" and isolated!=id and index.has(selected) and index[selected].get("study_group","")=="prostate": show_it=false
		if id=="thymus" and isolated!=id and index.has(selected) and index[selected].get("study_group","")=="thymus": show_it=false
		if id=="eyeballs" and isolated!=id and index.has(selected) and index[selected].get("study_group","")=="eye": show_it=false
		if isolated!=id and replaced_by_kidney_detail(id): show_it=false
		if isolated!=id and (replaced_by_lung_detail(id) or replaced_by_liver_detail(id) or replaced_by_digestive_detail(id)): show_it=false
		# The trachea mesh has a cricoid of its own.
		if id=="trachea" and isolated!=id and selected=="larynx_cricoid": show_it=false
		if p.get("detail_only",false) and not region_filter.ends_with("_detail") and selected!=id and isolated!=id:
			show_it=false
		g.visible = show_it
		var part_mat = materials[material_key(p)] if is_source(id) else schematic_materials[material_key(p)]
		var final_material: StandardMaterial3D = selected_mat if selected == id else part_mat
		var render_mat: Material = cut_material(final_material) if slice_mode!=0 else final_material
		if super_hd.active and final_material.transparency==BaseMaterial3D.TRANSPARENCY_DISABLED: render_mat=super_hd.material_for(final_material,p,slice_mode!=0)
		if living.playing and show_it: render_mat=living.material_for(final_material,id,render_mat)
		if standard_nodes.has(id):
			switch_hd_for_part(id,show_it,render_mat)
			if super_hd.active: super_hd.sync_part(id,show_it,render_mat)
		else:
			update_child(g,render_mat)
	if slice_mode!=0: recalculate_slice()

func replaced_by_kidney_detail(id: String) -> bool:
	# The whole kidney would cover its pieces; the ureter mesh has calyces of its own.
	if not index.has(selected) or index[selected].get("study_group","")!="kidney": return false
	var side: String="_droit" if selected.ends_with("_droit") else "_gauche"
	return id=="kidney"+side or (id=="ureter"+side and (selected.contains("calyces") or selected.contains("pelvis")))

func replaced_by_lung_detail(id: String) -> bool:
	# The whole lung would cover its lobes, segments and bronchi.
	if not index.has(selected) or index[selected].get("study_group","")!="lung": return false
	return id=="lung"+("_droit" if selected.ends_with("_droit") else "_gauche") or (id=="bronchi" and selected.begins_with("bronchi_"))

func replaced_by_digestive_detail(id: String) -> bool:
	# The pancreas, small intestine and colon cover their own parts.
	if not index.has(selected) or index[selected].get("study_group","")!="digestive_tract": return false
	if selected.begins_with("pancreas_"): return id=="pancreas"
	return id==("colon" if selected.begins_with("colon_") else "small_intestine")

func replaced_by_liver_detail(id: String) -> bool:
	# The liver covers its segments, veins and bile ducts; the pancreas covers its own ducts.
	if not index.has(selected) or index[selected].get("study_group","")!="liver": return false
	return id=="liver" or (id=="pancreas" and (selected.begins_with("pancreatic_duct_") or selected=="bile_duct_common"))

func shows_brain_detail(id: String) -> bool:
	# The assembled brain would cover, or overlap exactly, the piece being studied.
	if not index.has(id): return false
	return index[id].get("detail_only",false) and index[id].get("study_group","") in ["cortex","brain"]

func set_hd_enabled(value: bool):
	value=value and not OS.has_feature("mobile")
	if hd_enabled==value: return
	hd_enabled=value
	refresh()

func active_hd_count() -> int:
	return hd_nodes.size()

func switch_hd_for_part(id: String, active: bool, mat: Material):
	var standard: Node3D=standard_nodes[id]
	var group: Node3D=groups[id]
	var requested: bool=hd_enabled and active and sex=="male" and hd_manifest.has(id)
	if not requested and hd_nodes.has(id):
		var old: Node3D=hd_nodes[id]
		group.remove_child(old)
		old.queue_free()
		hd_nodes.erase(id)
		real_bounds[id]=standard_bounds[id]
	if requested and not hd_nodes.has(id):
		var path: String="res://"+str(hd_manifest[id].asset)
		# Missing/invalid variants never remove the normal anatomical structure.
		if ResourceLoader.exists(path,"PackedScene"):
			var packed=ResourceLoader.load(path,"PackedScene",ResourceLoader.CACHE_MODE_IGNORE)
			if packed is PackedScene:
				var scene=packed.instantiate()
				if scene is Node3D:
					group.add_child(scene)
					real_bounds.erase(id)
					register_imported(scene,index[id],group)
					if real_bounds.has(id):
						hd_nodes[id]=scene
					else:
						group.remove_child(scene)
						scene.queue_free()
						real_bounds[id]=standard_bounds[id]
				else:
					scene.free()
	var use_hd=hd_nodes.has(id)
	standard.visible=not use_hd
	if not use_hd: update_child(standard,mat)
	if use_hd:
		var variant: Node3D=hd_nodes[id]
		variant.visible=active
		update_child(variant,mat)

func cut_material(base: StandardMaterial3D) -> ShaderMaterial:
	var key: int=base.get_instance_id()
	if slice_materials.has(key): return slice_materials[key]
	var material := ShaderMaterial.new()
	material.shader=CUT_SHADER if base.transparency==BaseMaterial3D.TRANSPARENCY_DISABLED else CUT_CLEAR_SHADER
	material.set_shader_parameter("base_color",base.albedo_color)
	material.set_shader_parameter("surface_roughness",base.roughness)
	var glow: Color=base.emission*base.emission_energy_multiplier if base.emission_enabled else Color.BLACK
	material.set_shader_parameter("glow_color",Vector3(glow.r,glow.g,glow.b))
	slice_materials[key]=material
	return material

func visible_bounds() -> AABB:
	var found := false
	var result := AABB()
	for id in groups:
		if not groups[id].visible: continue
		var b: AABB=bounds_of(id)
		result=result.merge(b) if found else b
		found=true
	return result if found else AABB(Vector3(-0.4,0.0,-0.2),Vector3(0.8,1.8,0.4))

func set_slice(mode: int, fraction: float=0.5, reversed: bool=false):
	var was_active: bool=slice_mode!=0
	slice_mode=clampi(mode,0,3)
	slice_fraction=clampf(fraction,0.0,1.0)
	slice_reverse=reversed
	set_process(slice_mode!=0)
	if was_active!=(slice_mode!=0):
		refresh()
	elif slice_mode!=0:
		recalculate_slice()

func recalculate_slice():
	if slice_mode==0: return
	var axis: Vector3=SLICE_AXES[slice_mode]
	var b: AABB=visible_bounds()
	var low: float=axis.dot(b.position)
	var high: float=axis.dot(b.end)
	# Tiny margins guarantee that the two endpoints can reveal/hide the whole view.
	var padding: float=maxf((high-low)*0.005,0.00005)
	var coordinate: float=lerpf(low-padding,high+padding,slice_fraction)
	slice_normal=-axis if slice_reverse else axis
	slice_offset=slice_normal.dot(axis*coordinate)
	sync_slice_shader()

func sync_slice_shader():
	var world_normal: Vector3=(global_transform.basis.inverse().transposed()*slice_normal).normalized()
	var world_origin: Vector3=global_transform*(slice_normal*slice_offset)
	var world_distance: float=world_normal.dot(world_origin)
	for material in slice_materials.values()+super_hd.materials.values()+living.materials.values():
		material.set_shader_parameter("cut_normal",world_normal)
		material.set_shader_parameter("cut_distance",world_distance)
	slice_last_transform=global_transform

func _process(_delta):
	if slice_mode!=0 and not global_transform.is_equal_approx(slice_last_transform):
		sync_slice_shader()

func slice_caption() -> String:
	if slice_mode==0: return SLICE_LABELS[0]
	return SLICE_LABELS[slice_mode]+" · "+str(roundi(slice_fraction*100.0))+" % · côté "+("+" if slice_reverse else "−")

func slice_contains(local_point: Vector3) -> bool:
	return slice_mode==0 or slice_normal.dot(local_point)<=slice_offset+0.000001

func clipped_ray(from: Vector3, to: Vector3) -> Array:
	# Clip the ray in model coordinates to the retained half-space.
	if slice_mode==0: return [from,to]
	var inv: Transform3D=global_transform.affine_inverse()
	var a: float=slice_normal.dot(inv*from)-slice_offset
	var b: float=slice_normal.dot(inv*to)-slice_offset
	if a>0.0 and b>0.0: return []
	if a<=0.0 and b<=0.0: return [from,to]
	var crossing: Vector3=from.lerp(to,clampf(a/(a-b),0.0,1.0))
	return [crossing,to] if a>0.0 else [from,crossing]

func update_child(node: Node, mat: Material):
	if node is MeshInstance3D and node.has_meta("pick_mesh"):
		node.material_override = mat
	for child in node.get_children():
		update_child(child,mat)

func set_sex(value: String):
	region_filter=""
	sex = value
	source_only=false
	selected = ""
	isolated = ""
	hidden.clear()
	living.send_landmarks()
	rebuild()

func set_layer(layer: String, on: bool):
	region_filter=""
	isolated = ""
	enabled[layer] = on
	if on and layer != "skin":
		enabled.skin = false
	refresh()

func show_preset(layers: Array):
	region_filter=""
	isolated = ""
	hidden.clear()
	for k in LAYERS:
		enabled[k] = layers.has(k)
	refresh()

func choose(id: String, reveal: bool = true):
	if not index.has(id) or not groups.has(id) or (source_only and not is_source(id)):
		return
	selected = id
	if reveal:
		# An eye muscle makes no sense without the eye, a tonsil without the throat.
		region_filter=STUDY_REGIONS.get(index[id].get("study_group",""),region_filter)
		if not matches_region(id,region_filter): region_filter=""
		var layer: String = index[id].system
		isolated = ""
		hidden.erase(id)
		for k in LAYERS:
			enabled[k] = k == layer or k in REGION_LAYERS.get(region_filter,[])
	refresh()

func isolate():
	if selected == "":
		return
	hidden.erase(selected)
	isolated = "" if isolated == selected else selected
	refresh()

func hide_selected():
	if selected != "":
		hidden[selected] = true
		isolated = ""
		refresh()

func bounds_of(id: String) -> AABB:
	if real_bounds.has(id): return real_bounds[id]
	if not index.has(id): return AABB(Vector3(-.2,.0,-.2),Vector3(.4,1.8,.4))
	var bounds := AABB()
	var first = true
	for s in index[id].shapes:
		var b: AABB
		if s.type=="ellipsoid":
			var size=vec(s.size)
			b=AABB(vec(s.center)-size*.5,size)
		else:
			var a=vec(s.a)
			var z=vec(s.b)
			var pad=Vector3.ONE*float(s.radius)
			var low=a.min(z)-pad
			b=AABB(low,a.max(z)+pad-low)
		bounds=b if first else bounds.merge(b)
		first=false
	if sex=="female": bounds=AABB(bounds.position*FEMALE_SCHEMATIC_SCALE,bounds.size*FEMALE_SCHEMATIC_SCALE)
	return bounds

func extent_of(id: String) -> float:
	var size=bounds_of(id).size
	return maxf(maxf(size.x,size.y),size.z)

func center_of(id: String) -> Vector3:
	return bounds_of(id).get_center()

# Building a collision shape for every mesh at startup cost seconds and hundreds of
# megabytes. The shape of a mesh is now built the first time a ray crosses its bounds,
# kept for later, and only listens during the query.
func pick_hit(from: Vector3, to: Vector3) -> Dictionary:
	var segment: Array=clipped_ray(from,to)
	if segment.is_empty() or segment[0].is_equal_approx(segment[1]): return {}
	var candidates: Array[StaticBody3D]=[]
	for id in groups:
		if not groups[id].visible: continue
		for mesh_node in pickable_meshes(groups[id]):
			var inverse: Transform3D=mesh_node.global_transform.affine_inverse()
			if mesh_node.mesh.get_aabb().grow(0.0001).intersects_segment(inverse*segment[0],inverse*segment[1])==null: continue
			candidates.append(collision_body(mesh_node,id))
	for body in candidates: body.collision_layer=1
	var query = PhysicsRayQueryParameters3D.create(segment[0],segment[1],1)
	query.hit_back_faces=true
	var hit: Dictionary=get_world_3d().direct_space_state.intersect_ray(query) if not candidates.is_empty() else {}
	for body in candidates: body.collision_layer=0
	if hit.has("collider") and hit.collider.has_meta("part_id") and slice_contains(global_transform.affine_inverse()*hit.position):
		return hit
	return {}

func pickable_meshes(node: Node3D) -> Array[MeshInstance3D]:
	var result: Array[MeshInstance3D]=[]
	if not node.visible: return result
	if node is MeshInstance3D and node.has_meta("pick_mesh"): result.append(node)
	for child in node.get_children():
		if child is Node3D and not child is StaticBody3D: result.append_array(pickable_meshes(child))
	return result

func collision_body(mesh_node: MeshInstance3D, id: String) -> StaticBody3D:
	if mesh_node.has_meta("pick_body"): return mesh_node.get_meta("pick_body")
	var collision_mesh: ConcavePolygonShape3D=mesh_node.mesh.create_trimesh_shape()
	var stretch: Vector3=mesh_node.scale
	if not stretch.is_equal_approx(Vector3.ONE):
		# Physics bodies do not support the uneven scale of schematic ellipsoids.
		var faces: PackedVector3Array=collision_mesh.get_faces()
		for i in range(faces.size()): faces[i]*=stretch
		collision_mesh.set_faces(faces)
	collision_mesh.backface_collision=true
	var shape := CollisionShape3D.new()
	shape.shape=collision_mesh
	var body := StaticBody3D.new()
	body.set_meta("part_id",id)
	body.collision_layer=0
	body.add_child(shape)
	body.scale=Vector3.ONE/stretch
	mesh_node.add_child(body)
	mesh_node.set_meta("pick_body",body)
	return body

func pick(from: Vector3, to: Vector3) -> String:
	var hit: Dictionary=pick_hit(from,to)
	return str(hit.collider.get_meta("part_id")) if not hit.is_empty() else ""
