extends SceneTree
var failures = 0

func check(condition: bool, message: String):
	if not condition:
		print("FAIL: ",message)
		failures+=1
	else:
		print("OK: ",message)

func _initialize():
	call_deferred("run_test")

func run_test():
	var flat = preload("res://scripts/flat.gd").new()
	flat.study_path="user://study_smoke_"+str(Time.get_ticks_usec())+".cfg"
	root.add_child(flat)
	await process_frame
	await physics_frame
	var atlas = flat.atlas
	flat.quality_device="pc"
	flat.set_quality(2)
	check(atlas.catalog.size()==972,"972 entrées")
	var bones=0
	var seen={}
	for p in atlas.catalog:
		if p.system=="skeleton" and not p.get("cartilage",false) and not p.get("ligament",false): bones+=1
		check(not seen.has(p.id),"ID unique "+p.id)
		seen[p.id]=true
		if (p.shapes.is_empty() and not p.get("source_required",false)) or p.source.is_empty(): failures+=1
		if p.get("source_required",false) and p.sex!="female": check(p.shapes.is_empty() and atlas.is_source(p.id),"maillage obligatoire "+p.id)
	check(bones==206,"206 os")
	check(atlas.groups.has("prostate") and not atlas.groups.has("uterus"),"modèle masculin")
	check(atlas.groups.skin.visible and not atlas.groups.heart.visible,"peau initiale")
	check(atlas.source_manifest.size()==744 and atlas.source_parts.size()==946 and atlas.male_native.size()==134 and atlas.male_derived.size()==68,"744 structures BodyParts3D, 134 HuBMAP et 4 valves reconstruites")
	for id in atlas.source_parts:
		var record=atlas.source_parts[id]
		var b: AABB=atlas.bounds_of(id)
		var lower: Vector3=atlas.vec(record.bounds_min)
		var upper: Vector3=atlas.vec(record.bounds_max)
		check(b.position.distance_to(lower)<.002 and b.end.distance_to(upper)<.002,"limites réelles "+id)
	check(atlas.is_source("femur_gauche") and not atlas.is_source("malleus_droit"),"statut source / schéma")
	flat.toggle_mesh_only(true)
	check(atlas.groups.skin.visible and atlas.is_source("skin"),"peau source conservée par le filtre")
	check(atlas.bounds_of("skin").size.y>1.7 and atlas.source_description("skin").contains("surfaces internes"),"surface cutanée et limites documentées")
	await physics_frame
	await physics_frame
	check(atlas.find_children("*","StaticBody3D",true,false).is_empty(),"aucune collision construite au démarrage")
	check(atlas.pick(Vector3(0,1.2,1),Vector3(0,1.2,-1))=="skin","sélection du nouveau mannequin masculin")
	flat.preset(["skeleton"])
	check(atlas.source_only and atlas.groups.femur_droit.visible and not atlas.groups.malleus_droit.visible,"filtre maillages seuls")
	flat.query="FMA24474"
	flat.populate()
	check(flat.rows==["femur_droit"],"recherche par FMA")
	flat.query=""
	var sourced_bones=0
	for id in atlas.source_parts:
		if atlas.index[id].system=="skeleton" and not atlas.index[id].get("cartilage",false) and not atlas.index[id].get("ligament",false): sourced_bones+=1
	check(sourced_bones==200,"200 os sourcés sur 206")
	flat.choose_region("spine")
	check(flat.rows.size()==49 and atlas.groups.disc_l5.visible and atlas.groups.l5.visible and atlas.groups.sacrum.visible and not atlas.groups.rib_1_droite.visible,"colonne : 23 disques, vertèbres et sacrum")
	var stack=["c2","c3","c4","c5","c6","c7","t1","t2","t3","t4","t5","t6","t7","t8","t9","t10","t11","t12","l1","l2","l3","l4","l5"]
	for i in stack.size()-1:
		check(atlas.bounds_of("disc_"+stack[i]).get_center().y>atlas.bounds_of("disc_"+stack[i+1]).get_center().y,"ordre des disques "+stack[i])
	flat.choose_region("cage")
	check(flat.rows.size()==65 and atlas.groups.sternum.visible and atlas.groups.costal_cartilage_1_droit.visible and not atlas.groups.l1.visible,"cage : côtes, sternum, cartilages, vertèbres et disques")
	flat.choose_region("pelvis")
	check(flat.rows.size()==8 and atlas.groups.ligament_inguinal_droit.visible and atlas.groups.sacrum.visible and not atlas.groups.femur_droit.visible,"bassin : os, L5, disque et ligaments inguinaux")
	flat.choose_region("muscles_pelvicfloor")
	check(flat.rows.size()==15 and atlas.groups.muscle_puborectalis_droit.visible and atlas.groups.pelvis_droit.visible and not atlas.groups.muscle_piriformis_droit.visible and not atlas.groups.femur_droit.visible,"plancher pelvien : onze pièces dans leur cadre osseux")
	for side in ["droit","gauche"]:
		flat.choose_region("knee_"+side)
		check(flat.rows.size()==12 and atlas.groups["meniscus_medial_"+side].visible and atlas.groups["femur_"+side].visible and atlas.region_bounds().size.y<.16,"genou "+side+" : quatre os, six ligaments, deux ménisques, cadrés sur l'articulation")
	check(atlas.source_url("ligament_patellar_droit").contains("HBM646") and atlas.source_description("ligament_patellar_droit").contains("Visible Human Male"),"source du genou masculin")
	flat.select_part("ligament_patellar_droit",false)
	check(not flat.details.text.contains("DBCLS"),"pas d'attribution BodyParts3D sur une pièce HuBMAP")
	flat.select_part("femur_droit",false)
	check(flat.details.text.contains("DBCLS"),"attribution BodyParts3D conservée")
	flat.choose_region("muscles_breathing")
	check(flat.rows.size()==11 and atlas.groups.muscle_diaphragm.visible and not atlas.groups.sternum.visible,"onze muscles de la respiration")
	for id in atlas.groups:
		if atlas.index[id].get("cartilage",false) or atlas.index[id].get("breathing",false) or atlas.index[id].get("ligament",false) or atlas.index[id].get("muscle_zone","")=="pelvicfloor":
			var middle: float=atlas.bounds_of(id).get_center().x
			if id.ends_with("_droit"): check(middle<0,"côté droit "+id)
			elif id.ends_with("_gauche"): check(middle>0,"côté gauche "+id)
	flat.choose_region("hand_droit")
	check(flat.rows.size()==27 and atlas.groups.carp_droit_0.visible and not atlas.groups.carp_gauche_0.visible and not atlas.groups.femur_droit.visible,"27 os de la main droite isolés")
	check(flat.distance<.65 and atlas.region_bounds().size.y<.3,"cadrage anatomique main")
	flat.select_part("ph_hand_droit_1_1",true)
	check(flat.details.text.contains("pouce") and flat.details.text.contains("deux phalanges"),"fiche du pouce")
	flat.query="scaphoide"
	flat.populate()
	check(flat.rows==["carp_droit_0"],"recherche par synonyme")
	flat.choose_region("foot_gauche")
	check(flat.rows.size()==27 and atlas.groups.ligament_long_plantar_gauche.visible and atlas.groups.tars_gauche_1.visible and not atlas.groups.tars_droit_1.visible,"26 os et un ligament du pied gauche isolés")
	var toe: AABB = atlas.bounds_of("ph_foot_gauche_1_1")
	atlas.choose("ph_foot_gauche_1_1",false)
	atlas.isolate()
	await physics_frame
	await physics_frame
	var toe_picked=false
	for i in range(1,8):
		for j in range(1,8):
			var point=Vector3(toe.position.x+toe.size.x*i/8.0,1.0,toe.position.z+toe.size.z*j/8.0)
			if atlas.pick(point,point-Vector3(0,2,0))=="ph_foot_gauche_1_1": toe_picked=true
	check(toe_picked,"sélection précise d'une phalange du pied")
	flat.choose_region("")
	check(atlas.region_filter=="" and atlas.groups.femur_droit.visible,"retour squelette entier")
	# V6: links and internal anatomy regions, in source-only mode.
	check(atlas.material_key(atlas.index.pulmonary_veins)=="vein" and atlas.material_key(atlas.index.pulmonary_arteries)=="cardio","couleur pédagogique artères / veines")
	check(atlas.source_description("pulmonary_veins").contains("indépendamment de l'oxygénation"),"légende couleur")
	flat.choose_region("viscera_thorax")
	check(atlas.groups.lung_droit.visible and atlas.groups.bronchi.visible and not atlas.groups.femur_droit.visible and atlas.groups.heart.visible,"thorax source uniquement avec paroi cardiaque")
	check(atlas.is_source("lung_droit") and atlas.is_source("lung_gauche") and atlas.is_source("pancreas") and atlas.is_source("colon"),"organes sources V6")
	check(atlas.source_manifest.lung_droit.fma.size()==3 and atlas.source_manifest.lung_gauche.fma.size()==2,"lobes des poumons assemblés")
	flat.select_part("lung_droit",true)
	check(flat.details.text.contains("atlas:bronchi") and flat.details.text.contains("atlas:heart"),"lien anatomique dans la fiche")
	flat.on_detail_link("atlas:bronchi")
	check(atlas.selected=="bronchi" and atlas.isolated=="bronchi" and not atlas.groups.lung_droit.visible and atlas.groups.bronchi.visible,"lien vers bronches isolées")
	flat.choose_region("viscera_abdomen")
	check(atlas.groups.pancreas.visible and atlas.groups.kidney_droit.visible and not atlas.groups.lung_droit.visible,"région abdominale")
	flat.select_part("kidney_droit",true)
	flat.on_detail_link("atlas:renal_artery_droit")
	check(atlas.selected=="renal_artery_droit" and atlas.isolated=="renal_artery_droit","lien entre systèmes")
	flat.choose_region("viscera_pelvis")
	check(atlas.groups.prostate.visible and not atlas.groups.pancreas.visible,"région pelvienne")
	# V22: male urethra, epididymides and seminal vesicles.
	for id in ["urethra_male","epididymis_droit","epididymis_gauche","seminal_vesicle_droit","seminal_vesicle_gauche"]:
		check(atlas.is_source(id) and atlas.groups[id].visible,"V22 visible dans le bassin : "+id)
		check(atlas.bounds_of("skin").grow(.004).encloses(atlas.bounds_of(id)),"V22 dans la silhouette : "+id)
	# V23: deferent ducts, prostate zones.
	for id in ["vas_deferens_droit","vas_deferens_gauche"]:
		check(atlas.is_source(id) and atlas.groups[id].visible and atlas.bounds_of("skin").grow(.004).encloses(atlas.bounds_of(id)),"V23 conduit déférent : "+id)
	check(not atlas.groups.prostate_peripheral_zone.visible,"zones de la prostate sur demande")
	flat.choose_region("viscera_prostate_detail")
	check(flat.rows.size()==8 and atlas.groups.prostate_central_zone.visible and atlas.groups.ejaculatory_duct_droit.visible and not atlas.groups.prostate.visible,"région des zones de la prostate")
	flat.choose_region("viscera_pelvis")
	flat.select_part("prostate_transition_zone",true)
	check(atlas.groups.prostate_transition_zone.visible and not atlas.groups.prostate.visible,"la zone choisie remplace la prostate entière")
	check(atlas.source_url("prostate_transition_zone").contains("HBM646"),"source HuBMAP de la zone")
	flat.choose_region("viscera_pelvis")
	check(atlas.available_related("prostate").has("urethra_male") and atlas.available_related("testis_droit").has("epididymis_droit"),"V22 liens")
	flat.choose_region("viscera_head")
	# V29: liver segments, bile ducts and veins.
	flat.choose_region("viscera_abdomen")
	check(atlas.groups.liver.visible and not atlas.groups.liver_segment_4.visible and not atlas.groups.portal_vein.visible,"segments du foie sur demande")
	flat.select_part("liver_segment_4",true)
	check(atlas.groups.liver_segment_4.visible and not atlas.groups.liver.visible and atlas.groups.pancreas.visible,"le segment choisi remplace le foie")
	flat.select_part("pancreatic_duct_main",true)
	check(atlas.groups.pancreatic_duct_main.visible and not atlas.groups.pancreas.visible,"le conduit choisi remplace le pancréas")
	check(atlas.source_url("portal_vein").contains("HBM646") and atlas.source_url("liver_segment_4").contains("BodyParts3D") and atlas.available_related("gallbladder").has("bile_duct_cystic"),"source et liens du foie")
	flat.choose_region("viscera_liver_detail")
	check(flat.rows.size()==12 and atlas.groups.liver_segment_8.visible and atlas.groups.portal_vein.visible and not atlas.groups.liver.visible,"région des segments du foie")
	flat.choose_region("viscera_bile_detail")
	check(flat.rows.size()==12 and atlas.groups.bile_duct_common.visible and atlas.groups.gallbladder.visible and not atlas.groups.liver_segment_8.visible,"région des voies biliaires")
	# V30: parts of the pancreas, small intestine and colon.
	flat.choose_region("viscera_abdomen")
	check(atlas.groups.colon.visible and not atlas.groups.colon_sigmoid.visible and not atlas.groups.jejunum.visible,"parties des intestins sur demande")
	flat.select_part("colon_transverse",true)
	check(atlas.groups.colon_transverse.visible and not atlas.groups.colon.visible and atlas.groups.small_intestine.visible,"la partie choisie remplace le côlon")
	flat.select_part("duodenum_descending",true)
	check(atlas.groups.duodenum_descending.visible and not atlas.groups.small_intestine.visible and atlas.groups.colon.visible,"le duodénum remplace l'intestin grêle")
	flat.select_part("pancreas_neck",true)
	check(atlas.groups.pancreas_neck.visible and not atlas.groups.pancreas.visible,"la partie choisie remplace le pancréas")
	check(atlas.source_url("ileum").contains("BodyParts3D") and atlas.available_related("colon").has("colon_caecum"),"source et liens des intestins")
	flat.choose_region("viscera_pancreas_detail")
	check(flat.rows.size()==11 and atlas.groups.pancreas_tail.visible and atlas.groups.duodenum_superior.visible and not atlas.groups.pancreas.visible,"région du pancréas et du duodénum")
	flat.choose_region("viscera_intestine_detail")
	check(flat.rows.size()==11 and atlas.groups.colon_caecum.visible and atlas.groups.jejunum.visible and atlas.groups.appendix.visible and not atlas.groups.colon.visible,"région des intestins")
	# V28: lobes, segments and bronchi.
	flat.choose_region("viscera_thorax")
	check(atlas.groups.lung_droit.visible and atlas.groups.bronchi.visible and not atlas.groups.lung_segment_apical_droit.visible,"segments du poumon sur demande")
	flat.select_part("lung_segment_apical_droit",true)
	check(atlas.groups.lung_segment_apical_droit.visible and not atlas.groups.lung_droit.visible and atlas.groups.lung_gauche.visible and atlas.groups.bronchi.visible,"le segment choisi remplace le poumon du même côté")
	flat.select_part("bronchi_lower_gauche",true)
	check(atlas.groups.bronchi_lower_gauche.visible and not atlas.groups.bronchi.visible and not atlas.groups.lung_gauche.visible,"les bronches choisies remplacent l'arbre entier")
	check(atlas.source_url("lung_segment_apical_droit").contains("BodyParts3D") and atlas.source_description("lung_segment_apical_droit").contains("HuBMAP") and atlas.available_related("lung_droit").has("lung_lobe_middle_droit"),"source et liens du poumon")
	for item in [["viscera_lobes_detail",5,"lung_lobe_middle_droit"],["viscera_bronchi_detail",7,"bronchi_main_gauche"],["viscera_lung_droit_detail",14,"lung_segment_medial_droit"],["viscera_lung_gauche_detail",13,"lung_segment_lingular_superior_gauche"]]:
		flat.choose_region(item[0])
		check(flat.rows.size()==item[1] and atlas.groups[item[2]].visible and not atlas.groups.lung_droit.visible and not atlas.groups.bronchi.visible,"région "+item[0])
	# V34: fuller fiches, in three more sections.
	flat.select_part("kidney_cortex_gauche",false)
	for title in ["Comment ça marche","Repères","À savoir pour la santé","pas un avis médical"]: check(flat.details.text.contains(title),"fiche complétée : "+title)
	for id in ["cord_c5","uterus","brain_ventricle_left"]: check(atlas.FICHE_SECTIONS.all(func(section): return str(atlas.index[id].get(section[0],""))!=""),"fiche V35 "+id)
	# V37: every fiche has the three sections.
	check(atlas.catalog.all(func(p): return str(p.get("mechanism",""))!="" and str(p.get("facts",""))!=""),"toutes les fiches sont complétées")
	flat.select_part("femur_droit",false)
	check(flat.details.text.contains("Comment ça marche") and flat.details.text.contains("un quart de la taille"),"fiche V37 du fémur")
	flat.select_part("muscle_soleus_gauche",false)
	check(flat.details.text.contains("phlébite"),"fiche V37 d'un muscle")
	# V33: beating heart and breathing chest.
	flat.choose_region("")
	flat.preset(["skin"])
	flat.set_motion(true)
	check(atlas.living.playing and atlas.region_filter=="viscera_motion_detail" and flat.rows.size()==15 and atlas.groups.heart.visible and atlas.groups.muscle_diaphragm.visible and flat.motion_bar.visible,"l'animation montre le cœur et les poumons")
	var moving_heart: ShaderMaterial=atlas.pickable_meshes(atlas.groups.heart)[0].material_override
	check(moving_heart.shader==atlas.Living.SOLID and moving_heart.get_shader_parameter("living_role")==Vector2(1,1),"le cœur bat")
	check(atlas.living.role_of("lung_droit")==Vector2(1,0) and atlas.living.role_of("sternum")==Vector2(0,0) and atlas.living.role_of("t8").x<0 and atlas.living.role_of("femur_droit").x<0 and atlas.living.role_of("muscle_diaphragm").x==3,"rôles du mouvement")
	check(atlas.Living.ventricles(.0)==0.0 and atlas.Living.ventricles(.44)==1.0 and atlas.Living.atria(.10)==1.0 and atlas.Living.ventricles(.10)==0.0,"les oreillettes se contractent avant les ventricules")
	# V36: the valves open and close, never the inlet and the outlet ones together.
	check(atlas.living.role_of("valve_mitral")==Vector2(1,2) and atlas.living.role_of("valve_aortic")==Vector2(1,3) and atlas.living.role_of("papillary_gauche")==Vector2(1,1),"rôles des valves")
	check(range(1001).all(func(k): return minf(atlas.Living.inlets(k/1000.0),atlas.Living.outlets(k/1000.0))==0.0) and atlas.Living.inlets(.68)>.99 and atlas.Living.outlets(.40)==1.0 and is_equal_approx(atlas.Living.inlets(.0),atlas.Living.inlets(1.0)),"les valves d'entrée et de sortie ne s'ouvrent jamais ensemble")
	var valve_mesh: MeshInstance3D=atlas.groups.valve_mitral.find_children("*","MeshInstance3D",true,false)[0]
	var valve_arrays: Array=valve_mesh.mesh.surface_get_arrays(0)
	check(valve_mesh.lod_bias>100.0 and valve_arrays[Mesh.ARRAY_TEX_UV].size()==valve_arrays[Mesh.ARRAY_VERTEX].size() and valve_arrays[Mesh.ARRAY_TEX_UV2].size()==valve_arrays[Mesh.ARRAY_VERTEX].size() and valve_arrays[Mesh.ARRAY_COLOR].size()==valve_arrays[Mesh.ARRAY_VERTEX].size(),"chemin d'ouverture conservé à l'import")
	atlas.living.advance(60.0/70.0*10.25)
	check(is_equal_approx(snappedf(atlas.living.heart_phase,.001),.25),"70 battements par minute")
	flat.set_slice_mode(2)
	var cut_heart: ShaderMaterial=atlas.pickable_meshes(atlas.groups.heart)[0].material_override
	check(cut_heart.shader==atlas.CUT_SHADER and cut_heart.get_shader_parameter("living_role")==Vector2(1,1) and cut_heart.get_shader_parameter("cut_normal")!=null,"le cœur bat aussi en coupe")
	flat.set_slice_mode(0)
	atlas.living.set_rhythm(1)
	check(atlas.living.caption().contains("140"),"rythme à l'effort")
	atlas.living.set_rhythm(0)
	flat.set_motion(false)
	check(not atlas.living.playing and atlas.pickable_meshes(atlas.groups.heart)[0].material_override is StandardMaterial3D and not flat.motion_bar.visible,"arrêt : matières habituelles")
	# V32: thymus, tonsils and lymph node.
	flat.choose_region("viscera_thorax")
	check(atlas.groups.thymus.visible and not atlas.groups.thymus_lobe_droit.visible,"lobes du thymus sur demande")
	flat.select_part("thymus_lobe_droit",true)
	check(atlas.groups.thymus_lobe_droit.visible and not atlas.groups.thymus.visible,"le lobe choisi remplace le thymus")
	flat.choose_region("viscera_thymus_detail")
	check(flat.rows.size()==4 and atlas.groups.thymus_lobe_gauche.visible and atlas.groups.heart.visible and not atlas.groups.thymus.visible,"région du thymus")
	flat.choose_region("")
	flat.select_part("tonsil_palatine_gauche",true)
	check(atlas.region_filter=="viscera_tonsil_detail" and flat.rows.size()>0 and atlas.groups.tonsil_palatine_droit.visible and atlas.groups.hyoid.visible and atlas.groups.palatine_droit.visible and not atlas.groups.mandible.visible,"amygdales avec la gorge")
	flat.choose_region("viscera_node_detail")
	check(flat.rows.size()==4 and atlas.groups.lymph_node_medulla.visible and atlas.materials[atlas.index.lymph_node_capsule.color].transparency==BaseMaterial3D.TRANSPARENCY_ALPHA,"ganglion ouvert, capsule transparente")
	check(atlas.source_url("tonsil_palatine_droit").contains("HBM646") and atlas.source_url("thymus_lobe_droit").contains("BodyParts3D") and atlas.available_related("thymus").has("thymus_lobe_gauche"),"source et liens lymphatiques")
	# V31: muscles that move the eyes.
	flat.choose_region("viscera_head")
	check(atlas.groups.eyeballs.visible and not atlas.groups.eye_muscle_rectus_medial_droit.visible,"muscles de l'œil sur demande")
	flat.choose_region("viscera_eyemuscles_detail")
	check(flat.rows.size()==23 and atlas.groups.eye_muscle_oblique_superior_gauche.visible and atlas.groups.eye_sclera_droit.visible and not atlas.groups.eyeballs.visible and atlas.groups.optic_nerve_droit.visible and not atlas.groups.eye_retina_droit.visible,"région des muscles de l'œil")
	flat.choose_region("")
	flat.select_part("eye_muscle_rectus_lateral_droit",true)
	check(atlas.region_filter=="viscera_eyemuscles_detail" and atlas.groups.eye_muscle_rectus_lateral_droit.visible and atlas.groups.eye_muscle_rectus_medial_droit.visible and atlas.groups.eye_sclera_droit.visible,"le muscle choisi garde l'œil")
	check(atlas.source_url("eye_muscle_rectus_lateral_droit").contains("HBM646") and atlas.available_related("eyeballs").has("eye_muscle_oblique_inferior_droit"),"source et liens des muscles de l'œil")
	flat.choose_region("viscera_head")
	# V27: larynx.
	flat.choose_region("viscera_head")
	check(atlas.groups.trachea.visible and not atlas.groups.larynx_cricoid.visible,"pièces du larynx sur demande")
	flat.select_part("larynx_cricoid",true)
	check(atlas.groups.larynx_cricoid.visible and not atlas.groups.trachea.visible,"le cricoïde choisi remplace celui de la trachée")
	flat.choose_region("viscera_larynx_detail")
	check(flat.rows.size()==19 and atlas.groups.larynx_epiglottis.visible and atlas.groups.larynx_vocalis.visible and atlas.groups.laryngeal_cartilage.visible and atlas.groups.hyoid.visible and not atlas.groups.trachea.visible,"région du larynx")
	check(atlas.source_url("larynx_vocalis").contains("HBM646") and atlas.available_related("laryngeal_cartilage").has("larynx_epiglottis"),"source et liens du larynx")
	# V26: inside of the kidneys.
	flat.choose_region("viscera_abdomen")
	check(atlas.groups.kidney_droit.visible and not atlas.groups.kidney_cortex_droit.visible,"intérieur du rein sur demande")
	flat.select_part("kidney_pyramids_droit",true)
	check(atlas.groups.kidney_pyramids_droit.visible and not atlas.groups.kidney_droit.visible and atlas.groups.kidney_gauche.visible and atlas.groups.ureter_droit.visible,"la pièce choisie remplace le rein du même côté")
	flat.select_part("kidney_pelvis_droit",true)
	check(not atlas.groups.ureter_droit.visible and atlas.groups.ureter_gauche.visible,"le bassinet choisi remplace celui de l'uretère")
	check(atlas.source_url("kidney_pelvis_droit").contains("HBM646") and atlas.available_related("kidney_pelvis_droit").has("ureter_droit"),"source et liens du rein")
	flat.choose_region("viscera_kidney_gauche_detail")
	check(flat.rows.size()==6 and atlas.groups.kidney_cortex_gauche.visible and not atlas.groups.kidney_cortex_droit.visible and not atlas.groups.kidney_gauche.visible,"région du rein gauche")
	flat.choose_region("viscera_head")
	# V25: inside of the eye.
	check(atlas.groups.eyeballs.visible and not atlas.groups.eye_lens_droit.visible,"intérieur de l'œil sur demande")
	flat.select_part("eye_lens_droit",true)
	check(atlas.groups.eye_lens_droit.visible and not atlas.groups.eyeballs.visible,"la pièce choisie remplace les globes oculaires")
	check(atlas.source_url("eye_lens_droit").contains("HBM646") and atlas.available_related("eye_optic_disc_droit").has("optic_nerve_droit"),"source et liens de l'œil")
	flat.choose_region("viscera_eye_droit_detail")
	check(flat.rows.size()==11 and atlas.groups.eye_retina_droit.visible and not atlas.groups.eye_retina_gauche.visible and not atlas.groups.eyeballs.visible,"région de l'œil droit")
	check(atlas.materials[atlas.index.eye_cornea_droit.color].transparency==BaseMaterial3D.TRANSPARENCY_ALPHA and atlas.materials[atlas.index.eye_lens_droit.color].transparency==BaseMaterial3D.TRANSPARENCY_DISABLED,"cornée transparente, cristallin opaque")
	flat.set_slice_mode(1)
	check(atlas.cut_material(atlas.materials[atlas.index.eye_cornea_droit.color]).shader==atlas.CUT_CLEAR_SHADER and atlas.cut_material(atlas.materials[atlas.index.eye_lens_droit.color]).shader==atlas.CUT_SHADER,"cornée transparente en coupe")
	flat.set_slice_mode(0)
	flat.choose_region("viscera_head")
	check(atlas.groups.pituitary.visible and atlas.groups.pons.visible and not atlas.groups.prostate.visible,"région tête et cou")
	# V7: dedicated non-overlapping study groups, provenanced subsets.
	flat.toggle_mesh_only(false)
	flat.choose_region("viscera_cardiac_detail")
	check(atlas.groups.valve_mitral.visible and atlas.groups.ventricle_right.visible and not atlas.groups.heart.visible,"détails cardiaques sans enveloppe")
	check(atlas.is_source("valve_mitral") and atlas.is_source("valve_tricuspid") and atlas.is_source("coronary_left") and atlas.is_source("ventricle_right") and atlas.is_source("ventricular_septum") and atlas.is_source("valve_aortic"),"cavités, septum et valves sourcés")
	flat.toggle_mesh_only(true)
	check(atlas.groups.ventricle_right.visible and atlas.groups.valve_pulmonary.visible,"cavités conservées par le filtre source")
	# V24: chambers cut from the heart wall. V36: the four valves are rebuilt.
	check(atlas.source_url("ventricle_left").contains("BodyParts3D") and ["valve_mitral","valve_tricuspid","valve_pulmonary","valve_aortic"].all(func(k): return atlas.is_rebuilt(k) and atlas.source_description(k).contains("reconstituée") and atlas.source_url(k).contains("SOURCES.md")),"cavités découpées, valves annoncées comme reconstituées")
	check(atlas.source_description("ventricle_left").contains("découpée dans la paroi"),"découpe signalée")
	for id in ["ventricle_left","ventricle_right","atrium_left","atrium_right","ventricular_septum"]:
		check(atlas.bounds_of("heart").grow(.002).encloses(atlas.bounds_of(id)),"cavité dans le cœur : "+id)
	flat.choose_region("viscera_valves_detail")
	check(flat.rows.size()==7 and atlas.groups.valve_aortic.visible and atlas.groups.ventricular_septum.visible and not atlas.groups.ventricle_left.visible,"valves et septum sans les parois")
	flat.choose_region("viscera_cardiac_detail")
	flat.select_part("valve_mitral",true)
	check(flat.details.text.contains("atlas:papillary_gauche"),"liens cardiaques adaptés au filtre")
	flat.on_detail_link("atlas:papillary_gauche")
	check(atlas.selected=="papillary_gauche" and atlas.isolated=="papillary_gauche","navigation cardiaque")
	flat.choose_region("viscera_cord_detail")
	check(flat.rows.size()==30 and atlas.groups.cord_c1.visible and atlas.groups.cord_s5.visible and not atlas.groups.spinal.visible,"trente segments de la moelle")
	flat.choose_region("")
	atlas.show_preset(["nervous"])
	check(atlas.groups.spinal.visible and not atlas.groups.cord_t6.visible,"moelle entière dans le système nerveux")
	flat.select_part("cord_t6",true)
	check(atlas.groups.cord_t6.visible and not atlas.groups.spinal.visible,"le segment choisi remplace la moelle entière")
	var canal: AABB=atlas.bounds_of("spinal")
	check(canal.position.y>atlas.bounds_of("l2").position.y and canal.position.y<atlas.bounds_of("t12").end.y and absf(canal.end.y-atlas.bounds_of("medulla").position.y)<.006,"moelle de la moelle allongée à L1-L2")
	flat.choose_region("viscera_brain_detail")
	check(atlas.groups.hippocampus_droit.visible and atlas.groups.caudate_gauche.visible and not atlas.groups.gyrus_precentral_droit.visible and not atlas.groups.brain.visible and not atlas.groups.valve_mitral.visible,"détails cérébraux")
	flat.select_part("cerebral_aqueduct",true)
	check(flat.details.text.contains("atlas:brain_ventricle_fourth"),"liaison système ventriculaire")
	flat.on_detail_link("atlas:brain_ventricle_fourth")
	check(atlas.isolated=="brain_ventricle_fourth","navigation cérébrale")
	flat.toggle_mesh_only(false)
	flat.preset(["cardio","nervous"])
	check(not atlas.groups.hippocampus_droit.visible and not atlas.groups.valve_mitral.visible,"détails cachés dans vue générale")
	flat.select_part("hippocampus_droit",true)
	check(atlas.groups.hippocampus_droit.visible,"sélection d’un détail depuis catalogue")
	flat.choose_region("")
	flat.preset(["skeleton"])
	flat.toggle_mesh_only(false)
	flat.select_part("femur_droit",true)
	check(flat.details.text.contains("FMA24474") and not flat.mesh_source_button.disabled,"provenance dans la fiche")
	atlas.isolate()
	await physics_frame
	await physics_frame
	var b: AABB=atlas.bounds_of("femur_droit")
	var picked=false
	for i in range(1,10):
		var x=b.position.x+b.size.x*i/10.0
		var point=Vector3(x,b.get_center().y,1.0)
		if atlas.pick(point,point-Vector3(0,0,2))=="femur_droit":picked=true
	check(picked,"collision triangulée du maillage anatomique")
	atlas.isolate()
	flat.select_part("heart",true)
	check(atlas.selected=="heart" and atlas.groups.heart.visible and not atlas.groups.skin.visible,"sélection et révélation")
	check(flat.details.text.contains("Cœur") and flat.details.text.contains("Architecture"),"fiche synchronisée et détaillée")
	atlas.isolate()
	await physics_frame
	await physics_frame
	var heart_bounds: AABB=atlas.bounds_of("heart")
	var heart_picked=false
	for i in range(1,8):
		for j in range(1,8):
			var point=Vector3(heart_bounds.position.x+heart_bounds.size.x*i/8.0,heart_bounds.position.y+heart_bounds.size.y*j/8.0,1.0)
			if atlas.pick(point,point-Vector3(0,0,2))=="heart": heart_picked=true
	check(heart_picked,"sélection par rayon 3D de la paroi cardiaque")
	check(atlas.source_description("heart").contains("paroi cardiaque"),"paroi cardiaque explicitement partielle")
	check(atlas.isolated=="heart" and not atlas.groups.aorta.visible,"isoler")
	atlas.hide_selected()
	check(not atlas.groups.heart.visible,"masquer")
	atlas.show_preset(["skeleton"])
	check(atlas.hidden.is_empty() and atlas.groups.femur_droit.visible,"restaurer / squelette")
	# V10: skin, muscular source models and three muscle study regions.
	var muscle_count=0
	for p in atlas.catalog:
		if p.system=="muscles" and atlas.is_source(p.id): muscle_count+=1
	check(muscle_count==353,"353 muscles et groupes musculaires sourcés")
	for muscle in ["deltoid","biceps","triceps","pectoralis","rectus","quadriceps","hamstrings","gastrocnemius","latissimus","gluteus"]:
		check(atlas.center_of(muscle+"_droit").x<0.0 and atlas.center_of(muscle+"_gauche").x>0.0,"latéralité musculaire "+muscle)
	check(atlas.is_source("scapula_gauche") and atlas.is_source("skin") and atlas.is_source("heart"),"peau, scapula gauche et paroi cardiaque")
	check(atlas.source_manifest.deltoid_droit.fma.size()==3 and atlas.source_manifest.quadriceps_gauche.fma.size()==4 and atlas.source_manifest.hamstrings_droit.fma.size()==4,"composants musculaires assemblés")
	flat.choose_region("muscles_upper")
	check(flat.rows.size()==80 and atlas.groups.biceps_droit.visible and not atlas.groups.quadriceps_droit.visible and not atlas.groups.femur_droit.visible,"étude musculaire membres supérieurs")
	flat.toggle_mesh_only(true)
	flat.select_part("biceps_droit",true)
	check(flat.details.text.contains("Deux chefs") and flat.details.text.contains("atlas:radius_droit"),"fiche musculaire enrichie et lien osseux")
	flat.on_detail_link("atlas:radius_droit")
	check(atlas.isolated=="radius_droit" and atlas.groups.radius_droit.visible,"lien muscle-os")
	flat.choose_region("muscles_trunk")
	check(flat.rows.size()==105 and atlas.groups.pectoralis_gauche.visible and atlas.groups.rectus_droit.visible and not atlas.groups.biceps_droit.visible,"étude musculaire tronc")
	flat.choose_region("muscles_lower")
	check(flat.rows.size()==100 and atlas.groups.gluteus_gauche.visible and atlas.groups.gastrocnemius_droit.visible and not atlas.groups.pectoralis_droit.visible,"étude musculaire membres inférieurs")
	var muscle_bank: Array=flat.study.question_bank(atlas,"",atlas.region_filter)
	check(muscle_bank.size()==10,"quiz des muscles sourcés")
	flat.choose_region("")
	check(atlas.groups.biceps_droit.visible and atlas.groups.quadriceps_droit.visible and not atlas.groups.femur_droit.visible,"retour ensemble musculaire")
	flat.toggle_mesh_only(false)
	# V11: fine upper-limb source structures and side-specific regions.
	for p in atlas.catalog:
		if p.get("source_required",false) and p.sex!="female":
			var center: Vector3=atlas.center_of(p.id)
			if p.id.ends_with("_droit") or p.id.ends_with("_gauche"):
				check((center.x<0.0 if p.id.ends_with("_droit") else center.x>0.0),"latéralité détaillée "+p.id)
			elif p.get("study_group","") not in ["teeth","cardiac","liver","digestive_tract","lymph_node"]: # the liver lies on the right, the heart leans to the left
				check(absf(center.x)<.015,"structure médiane "+p.id)
	flat.choose_region("muscles_shoulder")
	check(flat.rows.size()==12 and atlas.groups.muscle_subscapularis_droit.visible and not atlas.groups.muscle_pronator_teres_droit.visible,"région coiffe des rotateurs")
	flat.select_part("muscle_supraspinatus_droit",true)
	check(flat.details.text.contains("coiffe des rotateurs") and flat.details.text.contains("atlas:scapula_droit"),"fiche de la coiffe et lien osseux")
	flat.query="FMA32544"
	flat.populate()
	check(flat.rows==["muscle_supraspinatus_droit"],"recherche par FMA détaillée")
	flat.choose_region("muscles_arm")
	check(flat.rows.size()==10 and atlas.groups.muscle_brachialis_gauche.visible and not atlas.groups.muscle_supraspinatus_droit.visible,"région bras et coude")
	flat.choose_region("muscles_forearm_droit")
	check(flat.rows.size()==19 and atlas.groups.muscle_supinator_droit.visible and not atlas.groups.muscle_supinator_gauche.visible,"19 groupes avant-bras droit")
	flat.choose_region("muscles_forearm_gauche")
	check(flat.rows.size()==19 and atlas.groups.muscle_extensor_digitorum_gauche.visible and not atlas.groups.muscle_extensor_digitorum_droit.visible,"19 groupes avant-bras gauche")
	check(atlas.source_manifest.muscle_extensor_carpi_ulnaris_gauche.fma==["BP44","BP46"],"composants ulnaire gauche contrôlés")
	flat.choose_region("muscles_hand_droit")
	check(flat.rows.size()==10 and atlas.groups.muscle_lumbricals_droit.visible and not atlas.groups.muscle_lumbricals_gauche.visible,"10 groupes main droite")
	var hand_bank: Array=flat.study.question_bank(atlas,"",atlas.region_filter)
	check(hand_bank.size()==10,"quiz des muscles intrinsèques de la main")
	flat.select_part("muscle_opponens_pollicis_droit",true)
	atlas.isolate()
	await physics_frame
	await physics_frame
	var thumb_bounds: AABB=atlas.bounds_of("muscle_opponens_pollicis_droit")
	var thumb_picked=false
	for i in range(1,9):
		for j in range(1,9):
			var point=Vector3(thumb_bounds.position.x+thumb_bounds.size.x*i/9.0,thumb_bounds.position.y+thumb_bounds.size.y*j/9.0,1.0)
			if atlas.pick(point,point-Vector3(0,0,2))=="muscle_opponens_pollicis_droit": thumb_picked=true
	check(thumb_picked,"sélection précise du muscle du pouce")
	flat.choose_region("muscles_hand_gauche")
	check(flat.rows.size()==10 and atlas.groups.muscle_palmar_interossei_gauche.visible and not atlas.groups.muscle_palmar_interossei_droit.visible,"10 groupes main gauche")
	flat.choose_region("")
	# V12: detailed hips, thighs, legs and feet.
	flat.choose_region("muscles_hip")
	check(flat.rows.size()==24 and atlas.groups.muscle_iliacus_droit.visible and not atlas.groups.muscle_abductor_hallucis_droit.visible,"24 groupes bassin et hanches")
	flat.select_part("muscle_gluteus_medius_droit",true)
	check(flat.details.text.contains("atlas:pelvis_droit"),"fiche du moyen glutéal et lien vers le bassin")
	for side in ["droit","gauche"]:
		var other="gauche" if side=="droit" else "droit"
		flat.choose_region("muscles_thigh_"+side)
		check(flat.rows.size()==8 and atlas.groups["muscle_sartorius_"+side].visible and not atlas.groups["muscle_sartorius_"+other].visible,"8 groupes cuisse "+side)
		flat.choose_region("muscles_leg_"+side)
		check(flat.rows.size()==13 and atlas.groups["muscle_soleus_"+side].visible and not atlas.groups["muscle_soleus_"+other].visible,"13 groupes jambe "+side)
		flat.choose_region("muscles_foot_"+side)
		check(flat.rows.size()==17 and atlas.groups["muscle_lumbrical_foot_1_"+side].visible and not atlas.groups["muscle_lumbrical_foot_1_"+other].visible,"17 groupes pied "+side)
	flat.choose_region("muscles_foot_droit")
	var foot_bank: Array=flat.study.question_bank(atlas,"",atlas.region_filter)
	check(foot_bank.size()==10,"quiz muscles du pied")
	flat.select_part("muscle_abductor_hallucis_droit",true)
	atlas.isolate()
	await physics_frame
	await physics_frame
	var foot_bounds: AABB=atlas.bounds_of("muscle_abductor_hallucis_droit")
	var foot_picked=false
	for i in range(1,9):
		for j in range(1,9):
			var point=Vector3(foot_bounds.position.x+foot_bounds.size.x*i/9.0,foot_bounds.position.y+foot_bounds.size.y*j/9.0,1.0)
			if atlas.pick(point,point-Vector3(0,0,2))=="muscle_abductor_hallucis_droit": foot_picked=true
	check(foot_picked,"sélection précise de l'abducteur de l'hallux")
	flat.choose_region("")
	# V13: axial muscle regions and true graphic/zoom controls.
	for pair in [["muscles_back",14,"muscle_multifidus_droit"],["muscles_chest",19,"muscle_pectoralis_minor_droit"],["muscles_abdomen",11,"muscle_transversus_abdominis_gauche"],["muscles_neck",50,"muscle_longus_colli_gauche"]]:
		flat.choose_region(pair[0])
		check(flat.rows.size()==pair[1] and atlas.groups[pair[2]].visible and not atlas.groups.muscle_soleus_droit.visible,"V13 région "+pair[0])
	flat.select_part("muscle_longus_colli_gauche",true)
	check(flat.details.text.contains("atlas:c1") and atlas.source_manifest.muscle_longus_colli_gauche.fma.size()==3,"long du cou et liens vertébraux")
	var original_zoom: float=flat.distance
	flat.change_zoom(2.0)
	check(is_equal_approx(flat.distance,original_zoom*.5) and flat.zoom_caption.text=="200 %","zoom écran relatif")
	flat.change_zoom(.5)
	check(is_equal_approx(flat.distance,original_zoom),"zoom écran réversible")
	var target_before: Vector3=flat.body_target
	flat.pan_view(Vector2(30,0))
	check(not flat.body_target.is_equal_approx(target_before),"déplacement latéral du cadrage")
	flat.focus_region()
	flat.zoom_slider.value=100
	check(is_equal_approx(flat.distance,flat.MIN_DISTANCE),"curseur zoom fin")
	flat.zoom_slider.value=0
	check(is_equal_approx(flat.distance,flat.MAX_DISTANCE),"curseur zoom arrière")
	flat.focus_region()
	# Synthetic two-finger pinch: grows from 100 to 150 pixels.
	var touch_a=InputEventScreenTouch.new()
	touch_a.index=0; touch_a.position=Vector2(100,100); touch_a.pressed=true
	var touch_b=InputEventScreenTouch.new()
	touch_b.index=1; touch_b.position=Vector2(200,100); touch_b.pressed=true
	flat.on_view_input(touch_a)
	flat.on_view_input(touch_b)
	var pinch_distance: float=flat.distance
	var drag_b=InputEventScreenDrag.new()
	drag_b.index=1; drag_b.position=Vector2(250,100); drag_b.relative=Vector2(50,0)
	flat.on_view_input(drag_b)
	check(is_equal_approx(flat.distance,pinch_distance/1.5),"pincement à deux doigts multiplie le zoom")
	touch_b.pressed=false; flat.on_view_input(touch_b)
	touch_a.pressed=false; flat.on_view_input(touch_a)
	check(flat.fingers.is_empty(),"fin de geste multitouch")
	flat.quality_device="pc"
	for q in range(4):
		flat.set_quality(q)
		check(flat.viewport.msaa_3d==preload("res://scripts/quality.gd").MSAA[q] and flat.graphics_key.shadow_enabled==(q>=2) and flat.view.stretch_shrink==(2 if q==0 else 1),"profil graphique PC "+str(q))
	flat.quality_device="phone"
	flat.set_quality(3)
	check(flat.quality_level==1 and not flat.graphics_key.shadow_enabled,"limitation automatique téléphone")
	var controller=preload("res://scripts/quality.gd").new()
	var level=1
	for i in range(3): level=controller.next_phone_level(level,35)
	check(level==0,"profil téléphone réduit après mesures lentes")
	for i in range(8): level=controller.next_phone_level(level,60)
	check(level==1,"profil téléphone récupère après mesures stables")
	var Q=preload("res://scripts/quality.gd")
	var settings_path="user://graphics_v13_test.cfg"
	DirAccess.remove_absolute(ProjectSettings.globalize_path(settings_path))
	check(Q.save_level("pc",3,settings_path)==OK and Q.save_level("pcvr",0,settings_path)==OK and Q.load_level("pc",settings_path)==3 and Q.load_level("pcvr",settings_path)==0 and Q.load_level("quest",settings_path)==1,"préférences graphiques indépendantes")
	DirAccess.remove_absolute(ProjectSettings.globalize_path(settings_path))
	flat.quality_device="pc"
	flat.set_quality(2)
	flat.choose_region("")
	# V14: head/neck regions and true HD asset selection, fallback and collisions.
	for pair in [["muscles_head",45,"muscle_masseter_droit"],["muscles_face",37,"muscle_orbicularis_oris"],["muscles_jaw",8,"muscle_temporalis_gauche"],["muscles_neck",50,"muscle_scalenus_medius_droit"]]:
		flat.choose_region(pair[0])
		var target=pair[2]
		check(flat.rows.size()==pair[1] and atlas.groups[target].visible and not atlas.groups.muscle_soleus_droit.visible,"V14 région "+pair[0])
	# V16: brain surface, deep nuclei and visual pathway.
	flat.choose_region("viscera_brain_surface_detail")
	check(flat.rows.size()==33 and atlas.groups.gyrus_precentral_droit.visible and atlas.groups.cerebellum.visible and atlas.groups.pons.visible and not atlas.groups.caudate_droit.visible,"surface de l'encéphale")
	check(atlas.material_key(atlas.index.gyrus_precentral_droit)!=atlas.material_key(atlas.index.gyrus_postcentral_droit),"teintes distinctes autour du sillon central")
	check(atlas.center_of("gyrus_precentral_gauche").z>atlas.center_of("gyrus_postcentral_gauche").z and atlas.center_of("cerebellum").y<atlas.center_of("corpus_callosum").y,"disposition avant/arrière et haut/bas")
	flat.select_part("optic_chiasm",true)
	check(flat.details.text.contains("atlas:optic_nerve_droit"),"voie visuelle reliée")
	flat.choose_region("")
	flat.preset(["nervous"])
	check(atlas.is_source("brain") and atlas.groups.brain.visible and not atlas.groups.gyrus_precentral_droit.visible,"encéphale assemblé dans la vue générale")
	flat.select_part("gyrus_angular_gauche",true)
	check(atlas.groups.gyrus_angular_gauche.visible and not atlas.groups.brain.visible,"pièce étudiée sans l'enveloppe assemblée")
	flat.choose_region("")
	# V15: teeth, suboccipital muscles and tolerant search.
	flat.choose_region("viscera_teeth")
	check(flat.rows.size()==28 and atlas.groups.tooth_11.visible and not atlas.groups.liver.visible,"28 dents isolées")
	check(atlas.center_of("tooth_11").x<0 and atlas.center_of("tooth_21").x>0 and atlas.center_of("tooth_16").y>atlas.center_of("tooth_46").y,"côtés et arcades dentaires")
	flat.choose_region("")
	flat.query="orbiculaire de l'oeil"; flat.populate()
	check(flat.rows.size()==2,"recherche avec apostrophe droite")
	flat.query="abaisseur inferieure droit"; flat.populate()
	check(flat.rows==["muscle_depressor_labii_inferioris_droit"],"recherche par mots séparés")
	flat.query=""; flat.populate()
	check(flat.list_name(atlas.index.muscle_masseter_gauche)=="G · Masséter","côté lisible au début du nom")
	flat.choose_region("muscles_face")
	check(atlas.source_manifest.muscle_orbicularis_oculi_droit.fma.size()==2 and atlas.source_manifest.muscle_orbicularis_oris.fma.size()==1,"groupes orbiculaires sourcés")
	flat.select_part("muscle_zygomaticus_major_droit",true)
	check(flat.details.text.contains("atlas:zygomatic_droit"),"fiche du sourire et lien osseux")
	check(atlas.hd_manifest.size()==22 and atlas.hd_nodes.is_empty(),"variantes connues, non chargées en Haute")
	var SuperHD=preload("res://scripts/super_hd.gd")
	check(atlas.super_hd.manifests.male.size()==atlas.source_manifest.size() and atlas.super_hd.manifests.male.keys().all(func(k): return FileAccess.file_exists("res://"+atlas.super_hd.manifests.male[k].asset)),"un maillage Super HD par pièce sourcée")
	var dense: ArrayMesh=SuperHD.read_mesh("res://models/super/muscle_masseter_droit.chd")
	check(dense!=null and dense.surface_get_array_index_len(0)==int(atlas.super_hd.manifests.male.muscle_masseter_droit.triangles)*3 and dense.get_aabb().get_center().distance_to(atlas.center_of("muscle_masseter_droit"))<.003,"lecture d'un maillage Super HD")
	var dense_female: Dictionary=atlas.super_hd.manifests.female
	check(atlas.female_manifest.keys().all(func(k): return (atlas.female_manifest[k].origin!="adapted" and k!="skin") or dense_female.has(k)) and dense_female.values().all(func(r): return FileAccess.file_exists("res://"+r.asset)),"un maillage Super HD par pièce féminine adaptée")
	var her: ArrayMesh=SuperHD.read_mesh("res://"+dense_female.muscle_masseter_droit.faces,"res://"+dense_female.muscle_masseter_droit.asset)
	var her_bounds: Dictionary=atlas.female_manifest.muscle_masseter_droit
	check(her!=null and her.surface_get_array_index_len(0)==dense.surface_get_array_index_len(0) and her.get_aabb().position.distance_to(atlas.vec(her_bounds.bounds_min))<.003 and her.get_aabb().end.distance_to(atlas.vec(her_bounds.bounds_max))<.003,"lecture d'un maillage Super HD féminin")
	check(preload("res://scripts/quality.gd").max_level("phone")==1 and preload("res://scripts/quality.gd").max_level("quest")==2 and preload("res://scripts/quality.gd").max_level("pcvr")==3 and not atlas.super_hd.active,"Super HD absent du téléphone et de la VR")
	flat.set_quality(3)
	check(atlas.hd_enabled and atlas.hd_nodes.size()==2 and atlas.hd_nodes.has("muscle_orbicularis_oculi_droit") and not atlas.hd_nodes.has("skin"),"Ultra charge seulement variantes visibles")
	check(atlas.groups.muscle_zygomaticus_major_droit.visible and atlas.standard_nodes.muscle_zygomaticus_major_droit.visible and not atlas.hd_nodes.has("muscle_zygomaticus_major_droit"),"Ultra conserve maillage standard si pas de variante")
	flat.choose_region("muscles_jaw")
	check(atlas.hd_nodes.size()==4 and not atlas.hd_nodes.has("muscle_orbicularis_oculi_droit"),"changement région décharge HD précédente")
	flat.select_part("muscle_masseter_droit",true)
	atlas.isolate()
	check(atlas.hd_nodes.size()==1 and atlas.hd_nodes.has("muscle_masseter_droit") and not atlas.standard_nodes.muscle_masseter_droit.visible,"isolation HD et standard masqué")
	check(atlas.source_description("muscle_masseter_droit").contains("HD actif") and atlas.hd_manifest.muscle_masseter_droit.triangles>atlas.source_manifest.muscle_masseter_droit.triangles,"fiche informe du niveau géométrique")
	var hd_id="muscle_masseter_droit"
	var hd_bounds: AABB=atlas.bounds_of(hd_id)
	check(hd_bounds.position.distance_to(atlas.vec(atlas.hd_manifest[hd_id].bounds_min))<.002 and hd_bounds.end.distance_to(atlas.vec(atlas.hd_manifest[hd_id].bounds_max))<.002,"limites exactes HD")
	await physics_frame
	await physics_frame
	var hd_picked=false
	for i in range(1,9):
		for j in range(1,9):
			var point=Vector3(hd_bounds.position.x+hd_bounds.size.x*i/9.0,hd_bounds.position.y+hd_bounds.size.y*j/9.0,1.0)
			if atlas.pick(point,point-Vector3(0,0,2))==hd_id: hd_picked=true
	check(hd_picked,"collision et sélection du vrai maillage HD")
	check(atlas.standard_nodes[hd_id].find_children("*","StaticBody3D",true,false).is_empty() and not atlas.hd_nodes[hd_id].find_children("*","StaticBody3D",true,false).is_empty(),"seul le maillage HD affiché reçoit une collision")
	flat.set_slice_mode(1)
	check(atlas.hd_nodes.has(hd_id) and atlas.slice_mode==1,"coupe conservée en HD")
	var hd_meshes=atlas.hd_nodes[hd_id].find_children("*","MeshInstance3D",true,false)
	check(not hd_meshes.is_empty() and hd_meshes.all(func(mesh): return mesh.material_override is ShaderMaterial),"shader de coupe sur les véritables maillages HD")
	flat.set_quality(2)
	check(not atlas.hd_enabled and atlas.hd_nodes.is_empty() and atlas.standard_nodes[hd_id].visible and atlas.selected==hd_id and atlas.isolated==hd_id and atlas.slice_mode==1,"retour standard sans perte sélection/isolation/coupe")
	check(atlas.bounds_of(hd_id).position.distance_to(atlas.vec(atlas.source_manifest[hd_id].bounds_min))<.002,"limites standard restaurées")
	flat.set_slice_mode(0)
	flat.choose_region("")
	flat.reset_view()
	# V9: clipping plane in anatomical coordinates, selection and reversible materials.
	flat.preset(["skeleton"])
	flat.select_part("femur_droit",true)
	atlas.isolate()
	var cut_b: AABB=atlas.bounds_of("femur_droit")
	flat.set_slice_mode(3)
	flat.set_slice_fraction(.5)
	check(atlas.slice_normal==Vector3.UP and is_equal_approx(atlas.slice_offset,cut_b.get_center().y),"coupe transversale centrée sur la structure visible")
	check(flat.slice_slider.editable and flat.slice_menu.selected==3 and not flat.slice_invert.disabled,"commandes de coupe actives")
	var below: Vector3=cut_b.position+cut_b.size*Vector3(.5,.2,.5)
	var above: Vector3=cut_b.position+cut_b.size*Vector3(.5,.8,.5)
	check(atlas.slice_contains(below) and not atlas.slice_contains(above),"demi-espace conservé")
	var cross: Array=atlas.clipped_ray(above,below)
	check(cross.size()==2 and absf(cross[0].y-atlas.slice_offset)<.00001,"rayon tronqué au plan de coupe")
	check(atlas.clipped_ray(above,above+Vector3.BACK).is_empty(),"rayon dans la partie supprimée ignoré")
	await physics_frame
	await physics_frame
	var cut_hit=false
	for i in range(1,10):
		for j in range(1,5):
			var ray=Vector3(cut_b.position.x+cut_b.size.x*i*.1,cut_b.position.y+cut_b.size.y*j*.1,1.0)
			if atlas.pick(ray,ray-Vector3(0,0,2))=="femur_droit": cut_hit=true
	check(cut_hit,"sélection 3D préservée dans la partie conservée")
	var removed_hit=false
	for i in range(1,10):
		var ray=Vector3(cut_b.position.x+cut_b.size.x*i*.1,above.y,1.0)
		if atlas.pick(ray,ray-Vector3(0,0,2))!="": removed_hit=true
	check(not removed_hit,"aucune sélection de géométrie masquée")
	flat.set_slice_side(true)
	check(not atlas.slice_contains(below) and atlas.slice_contains(above),"inversion du plan sans déplacement")
	flat.set_slice_mode(1)
	check(atlas.slice_normal==Vector3.LEFT and is_equal_approx(atlas.slice_offset,-cut_b.get_center().x),"coupe sagittale")
	flat.set_slice_mode(2)
	check(atlas.slice_normal==Vector3.FORWARD and is_equal_approx(atlas.slice_offset,-cut_b.get_center().z),"coupe frontale")
	flat.set_slice_side(false)
	flat.set_slice_fraction(0.0)
	check(not atlas.slice_contains(cut_b.position),"extrémité du curseur masquant la structure")
	flat.set_slice_fraction(1.0)
	check(atlas.slice_contains(cut_b.end),"extrémité du curseur restituant la structure")
	var meshes: Array=atlas.groups.femur_droit.find_children("*","MeshInstance3D",true,false)
	check(not meshes.is_empty() and meshes[0].material_override is ShaderMaterial,"matériau de coupe appliqué")
	flat.set_slice_mode(0)
	check(atlas.slice_mode==0 and not flat.slice_slider.editable and meshes[0].material_override is StandardMaterial3D,"retour aux véritables matériaux de l'atlas")
	flat.set_slice_fraction(.5)
	# V8: offline favorites and four-choice 3D quiz.
	flat.select_part("femur_droit",true)
	flat.toggle_favorite()
	check(flat.study.favorites.has("femur_droit"),"ajout favori")
	var reload_study = preload("res://scripts/study.gd").new()
	reload_study.save_path=flat.study_path
	reload_study.load_favorites()
	check(reload_study.favorites.has("femur_droit"),"favoris relus depuis le stockage")
	flat.fav_only.button_pressed=true
	check(flat.rows==["femur_droit"],"filtre favoris")
	flat.toggle_favorite()
	reload_study.load_favorites()
	check(reload_study.favorites.is_empty() and flat.rows.is_empty(),"suppression persistée et filtre rafraîchi")
	flat.fav_only.button_pressed=false
	flat.choose_region("hand_droit")
	flat.select_part("carp_droit_0",true)
	var previous_region: String=atlas.region_filter
	var previous_id: String=atlas.selected
	var previous_distance: float=flat.distance
	flat.set_slice_mode(1)
	flat.set_slice_fraction(.35)
	flat.set_slice_side(true)
	flat.start_quiz()
	check(atlas.slice_mode==0 and not flat.slice_bar.visible,"le quiz ne découpe pas les modèles")
	check(flat.quiz_active and flat.quiz_questions.size()==10,"quiz dix questions de la main")
	var quiz_ids={}
	for q in flat.quiz_questions:
		check(not quiz_ids.has(q.id) and atlas.is_source(q.id) and atlas.matches_region(q.id,previous_region),"question unique et sourcée "+q.id)
		quiz_ids[q.id]=true
		var option_ids={}
		for option in q.options: option_ids[option]=true
		check(option_ids.size()==4 and q.id in q.options,"quatre propositions uniques")
	check(atlas.selected=="" and atlas.isolated==flat.quiz_questions[0].id and not flat.details.visible,"quiz modèle isolé sans réponse visible")
	for i in range(flat.quiz_questions.size()):
		var q: Dictionary=flat.quiz_questions[i]
		var correct: int=q.options.find(q.id)
		flat.answer_quiz(correct if i!=1 else posmod(correct+1,4))
		flat.answer_quiz(correct)
		flat.advance_quiz()
	check(flat.quiz_score==9 and flat.quiz_title.text=="Quiz terminé","score exact et double réponse ignorée")
	flat.advance_quiz()
	check(not flat.quiz_active and atlas.region_filter==previous_region and atlas.selected==previous_id and is_equal_approx(flat.distance,previous_distance),"retour à l’état de l’atlas")
	check(atlas.slice_mode==1 and is_equal_approx(atlas.slice_fraction,.35) and atlas.slice_reverse and flat.slice_bar.visible,"coupe restaurée après le quiz")
	flat.set_slice_mode(0)
	DirAccess.remove_absolute(ProjectSettings.globalize_path(flat.study_path))
	flat.set_quality(3)
	flat.switch_sex("female")
	check(atlas.hd_nodes.is_empty(),"aucune géométrie HD masculine utilisée sur femme")
	check(atlas.region_filter=="","changement de sexe réinitialise la région")
	check(atlas.groups.has("uterus") and not atlas.groups.has("prostate") and not atlas.groups.has("testis_droit") and not atlas.groups.has("urethra_male") and not atlas.groups.has("epididymis_droit"),"organes propres à chaque sexe")
	check(atlas.source_parts.size()==atlas.female_manifest.size() and atlas.source_parts.size()==949,"949 maillages féminins chargés")
	for id in atlas.source_parts:
		var box: AABB=atlas.bounds_of(id)
		check(box.position.distance_to(atlas.vec(atlas.source_parts[id].bounds_min))<.002 and box.end.distance_to(atlas.vec(atlas.source_parts[id].bounds_max))<.002,"limites féminines "+id)
	var body: AABB=atlas.bounds_of("skin").grow(.004)
	for id in atlas.groups:
		check(body.encloses(atlas.bounds_of(id)),"dans la silhouette féminine : "+id)
	for id in atlas.source_parts:
		if (id.ends_with("_droit") or id.ends_with("_gauche")) and not id.begins_with("papillary"): check((atlas.center_of(id).x<0.0)==id.ends_with("_droit"),"latéralité féminine "+id)
	check(atlas.source_description("uterus").contains("Maillage féminin réel") and atlas.source_description("femur_droit").contains("Adapté du modèle masculin"),"origine de chaque pièce indiquée")
	check(atlas.source_url("skin").contains("HBM352") and atlas.source_url("femur_droit").contains("BodyParts3D"),"lien vers la bonne source")
	check(atlas.is_rebuilt("valve_aortic") and not atlas.is_real_female("valve_aortic") and atlas.source_description("ventricle_left").contains("Adapté du modèle masculin") and atlas.region_available("viscera_valves_detail"),"cœur féminin détaillé")
	check(atlas.is_real_female("eye_retina_droit") and atlas.region_available("viscera_eye_gauche_detail"),"œil féminin détaillé")
	check(atlas.is_real_female("eye_muscle_rectus_medial_droit") and atlas.region_available("viscera_eyemuscles_detail"),"muscles de l'œil féminins")
	check(atlas.is_real_female("tonsil_palatine_droit") and not atlas.is_real_female("thymus_lobe_droit") and atlas.region_available("viscera_node_detail"),"lymphatique féminin")
	flat.choose_region("viscera_thorax")
	flat.set_motion(true)
	check(atlas.living.playing and atlas.living.role_of("heart")==Vector2(1,1) and atlas.pickable_meshes(atlas.groups.lung_gauche)[0].material_override is ShaderMaterial,"animation du corps féminin")
	flat.set_motion(false)
	flat.choose_region("")
	check(atlas.is_real_female("kidney_cortex_droit") and not atlas.is_real_female("kidney_droit") and atlas.region_available("viscera_kidney_droit_detail"),"rein féminin détaillé")
	check(atlas.is_real_female("larynx_cricoid") and not atlas.is_real_female("larynx_vocalis") and atlas.source_description("larynx_vocalis").contains("Adapté du modèle masculin") and atlas.source_url("larynx_vocalis").contains("HBM646"),"origine des pièces du larynx féminin")
	check(atlas.source_description("lung_segment_apical_droit").contains("Adapté du modèle masculin") and atlas.region_available("viscera_lung_droit_detail"),"poumon féminin détaillé")
	check(atlas.is_real_female("portal_vein") and not atlas.is_real_female("liver_segment_1") and atlas.region_available("viscera_bile_detail"),"foie féminin détaillé")
	check(not atlas.is_real_female("colon_sigmoid") and atlas.region_available("viscera_pancreas_detail") and atlas.region_available("viscera_intestine_detail"),"intestins féminins détaillés")
	check(not atlas.region_available("viscera_prostate_detail"),"région de la prostate absente chez la femme")
	check(atlas.region_available("muscles_foot_droit") and atlas.region_available("muscles_hand_droit") and atlas.region_available("viscera_brain_surface_detail"),"régions détaillées disponibles sur la femme")
	check(not flat.region_menu.is_item_disabled(preload("res://scripts/atlas_model.gd").REGIONS.keys().find("muscles_hand_droit")),"région active dans le menu")
	flat.choose_region("viscera_pelvis")
	check(atlas.groups.ligament_uterus_round_droit.visible and not atlas.groups.ligament_uterus_broad.visible,"ligaments de l'utérus visibles, ligament large sur demande")
	flat.select_part("ligament_uterus_broad",false)
	check(atlas.groups.ligament_uterus_broad.visible and atlas.source_url("ligament_uterus_broad").contains("HBM352"),"ligament large affiché une fois choisi")
	flat.choose_region("viscera_pelvis")
	check(atlas.groups.uterine_tube_droit.visible and atlas.groups.vagina.visible and atlas.groups.bladder.visible,"bassin féminin")
	atlas.set_source_only(true)
	check(atlas.source_only and not atlas.groups.thyroid.visible,"filtre maillages sur la femme")
	atlas.set_source_only(false)
	flat.choose_region("")
	check(atlas.available_related("bladder").has("uterus") and not atlas.available_related("bladder").has("prostate"),"liens adaptés au sexe")
	flat.query="femur"
	flat.populate()
	check(flat.rows.slice(0,2)==["femur_droit","femur_gauche"] and flat.rows.size()==12,"recherche sans accents, noms avant mentions")
	flat.select_part("femur_gauche",true)
	flat.focus_selected()
	check(flat.distance<1.5,"zoom")
	atlas.show_preset(["cardio","respiratory"])
	check(atlas.groups.heart.visible and atlas.groups.lung_gauche.visible,"superposer")
	root.remove_child(flat)
	flat.queue_free()
	var vr = preload("res://scripts/vr.gd").new()
	root.add_child(vr)
	await process_frame
	check(vr.atlas.catalog.size()==972 and vr.right is XRController3D,"scène VR créée sans casque")
	vr.command("bones")
	check(vr.atlas.groups.femur_droit.visible,"commande VR squelette")
	vr.command("source_only")
	check(vr.atlas.source_only and not vr.atlas.groups.malleus_droit.visible,"filtre maillages VR")
	vr.command("region")
	vr.command("region")
	vr.command("region")
	check(vr.atlas.region_filter=="spine" and vr.atlas.groups.disc_l5.visible,"VR colonne vertébrale")
	vr.command("region")
	check(vr.atlas.region_filter=="cage" and vr.atlas.groups.costal_cartilage_1_droit.visible,"VR cage thoracique")
	vr.command("region")
	check(vr.atlas.region_filter=="pelvis" and vr.atlas.groups.ligament_inguinal_gauche.visible,"VR bassin")
	vr.command("region")
	check(vr.atlas.region_filter=="hand_droit" and vr.atlas.scale.x>1.0 and vr.atlas.groups.carp_droit_0.visible,"zoom régional VR")
	vr.command("next")
	check(vr.atlas.matches_region(vr.atlas.selected,"hand_droit"),"navigation VR restreinte à la main")
	vr.command("zoom")
	check(vr.zoomed_part and vr.atlas.isolated!="","zoom VR d'un petit os")
	vr.command("zoom")
	check(not vr.zoomed_part and vr.atlas.region_filter=="hand_droit" and vr.atlas.isolated=="","retour à la région VR")
	vr.command("bones")
	vr.command("next")
	check(vr.atlas.selected!="","navigation catalogue VR")
	vr.command("zoom")
	check(vr.atlas.isolated!="","zoom VR isolé")
	vr.command("reset")
	vr.command("organs")
	vr.atlas.choose("lung_droit",true)
	vr.show_info("lung_droit")
	vr.command("related")
	check(vr.related_pages.has(vr.page_index),"VR page structure associée")
	var linked_id: String = vr.related_pages[vr.page_index]
	vr.command("related")
	check(vr.atlas.selected==linked_id and vr.zoomed_part and vr.atlas.isolated==linked_id,"VR lien vers structure isolée")
	vr.command("reset")
	vr.command("reset")
	vr.command("motion")
	check(vr.atlas.living.playing and vr.atlas.region_filter=="viscera_motion_detail" and vr.atlas.groups.heart.visible and vr.info.text.contains("70 battements"),"VR animation")
	vr.command("rhythm")
	check(vr.info.text.contains("140"),"VR rythme")
	vr.command("rhythm")
	vr.command("motion")
	check(not vr.atlas.living.playing,"VR arrêt de l'animation")
	vr.command("reset")
	vr.atlas.set_region("viscera_cardiac_detail")
	vr.frame_region()
	check(vr.atlas.groups.valve_mitral.visible and not vr.atlas.groups.heart.visible,"étude cardiaque VR")
	vr.atlas.choose("valve_mitral",true)
	vr.show_info("eye_lens_droit")
	check(vr.info_pages.any(func(page): return page.contains("Comment ça marche")) and vr.info_pages.any(func(page): return page.contains("avis médical")),"rubriques V34 en VR")
	var longest=[0,""]
	for id in vr.atlas.index:
		vr.show_info(id)
		for page in vr.info_pages:
			var height: int=vr.page_lines(page)
			if height>longest[0]: longest=[height,id]
	check(longest[0]<=vr.PAGE_LINES and vr.info.position.x+vr.info.width*vr.info.pixel_size<1.37,"les pages VR ne passent pas sous les boutons "+str(longest))
	vr.show_info("valve_mitral")
	check(not vr.related_pages.is_empty(),"fiches et liens cardiaques VR")
	vr.command("slice_axis")
	check(vr.atlas.slice_mode==1 and vr.slice_info.text.contains("Sagittale"),"commande VR plan sagittal")
	vr.command("slice_plus")
	check(is_equal_approx(vr.atlas.slice_fraction,.6),"commande VR déplacement du plan")
	vr.command("slice_flip")
	check(vr.atlas.slice_reverse,"commande VR inversion")
	vr.command("slice_axis")
	check(vr.atlas.slice_mode==2,"commande VR plan frontal")
	var retained_local: Vector3=vr.atlas.slice_normal*(vr.atlas.slice_offset-.05)
	var rejected_local: Vector3=vr.atlas.slice_normal*(vr.atlas.slice_offset+.05)
	vr.rotate_model(.35)
	await process_frame
	await process_frame
	var clipped: Array=vr.atlas.clipped_ray(vr.atlas.global_transform*rejected_local,vr.atlas.global_transform*retained_local)
	check(clipped.size()==2 and vr.atlas.slice_contains(vr.atlas.global_transform.affine_inverse()*clipped[0]),"coupe VR attachée au repère anatomique après rotation")
	check(vr.atlas.slice_last_transform.is_equal_approx(vr.atlas.global_transform),"plan graphique synchronisé au modèle VR")
	vr.command("slice_axis")
	check(vr.atlas.slice_mode==3,"commande VR plan transversal")
	vr.command("slice_clear")
	check(vr.atlas.slice_mode==0 and vr.slice_info.text=="Sans coupe","commande VR annuler la coupe")
	vr.atlas.set_region("viscera_brain_detail")
	vr.command("region")
	check(vr.atlas.region_filter=="viscera_cord_detail" and vr.atlas.groups.cord_l1.visible,"VR segments de la moelle")
	vr.command("region")
	check(vr.atlas.region_filter=="viscera_prostate_detail" and vr.atlas.groups.prostate_central_zone.visible,"VR zones de la prostate")
	for side in ["droit","gauche"]:
		vr.command("region")
		check(vr.atlas.region_filter=="viscera_eye_"+side+"_detail" and vr.atlas.groups["eye_iris_"+side].visible,"VR intérieur de l'œil "+side)
	vr.command("region")
	check(vr.atlas.region_filter=="viscera_eyemuscles_detail" and vr.atlas.groups.eye_muscle_rectus_superior_droit.visible,"VR muscles de l'œil")
	for side in ["droit","gauche"]:
		vr.command("region")
		check(vr.atlas.region_filter=="viscera_kidney_"+side+"_detail" and vr.atlas.groups["kidney_pyramids_"+side].visible,"VR intérieur du rein "+side)
	vr.command("region")
	check(vr.atlas.region_filter=="viscera_larynx_detail" and vr.atlas.groups.larynx_arytenoid_droit.visible and vr.atlas.groups.larynx_vocalis.visible,"VR larynx")
	for item in [["lobes","lung_lobe_upper_gauche"],["bronchi","bronchi_upper_droit"],["lung_droit","lung_segment_apical_droit"],["lung_gauche","lung_segment_apical_gauche"]]:
		vr.command("region")
		check(vr.atlas.region_filter=="viscera_"+item[0]+"_detail" and vr.atlas.groups[item[1]].visible,"VR poumons "+item[0])
	for item in [["liver","liver_segment_1"],["bile","bile_duct_cystic"]]:
		vr.command("region")
		check(vr.atlas.region_filter=="viscera_"+item[0]+"_detail" and vr.atlas.groups[item[1]].visible,"VR foie "+item[0])
	for item in [["pancreas","pancreas_neck"],["intestine","colon_sigmoid"]]:
		vr.command("region")
		check(vr.atlas.region_filter=="viscera_"+item[0]+"_detail" and vr.atlas.groups[item[1]].visible,"VR digestif "+item[0])
	for item in [["thymus","thymus_lobe_droit"],["tonsil","tonsil_palatine_droit"],["node","lymph_node_medulla"]]:
		vr.command("region")
		check(vr.atlas.region_filter=="viscera_"+item[0]+"_detail" and vr.atlas.groups[item[1]].visible,"VR lymphatique "+item[0])
	vr.command("region")
	check(vr.atlas.region_filter=="muscles_upper" and vr.atlas.groups.biceps_droit.visible,"VR région musculaire membres supérieurs")
	vr.command("region")
	check(vr.atlas.region_filter=="muscles_trunk" and vr.atlas.groups.pectoralis_droit.visible,"VR région musculaire tronc")
	vr.command("region")
	check(vr.atlas.region_filter=="muscles_breathing" and vr.atlas.groups.muscle_diaphragm.visible,"VR muscles de la respiration")
	vr.command("region")
	check(vr.atlas.region_filter=="muscles_pelvicfloor" and vr.atlas.groups.muscle_coccygeus_droit.visible,"VR plancher pelvien")
	vr.command("region")
	check(vr.atlas.region_filter=="muscles_lower" and vr.atlas.groups.quadriceps_droit.visible,"VR région musculaire membres inférieurs")
	vr.command("region")
	check(vr.atlas.region_filter=="muscles_shoulder" and vr.atlas.groups.muscle_infraspinatus_gauche.visible,"VR épaules")
	vr.command("region")
	check(vr.atlas.region_filter=="muscles_arm","VR bras")
	vr.command("region")
	check(vr.atlas.region_filter=="muscles_forearm_droit" and vr.atlas.groups.muscle_supinator_droit.visible,"VR avant-bras droit")
	vr.command("region")
	check(vr.atlas.region_filter=="muscles_forearm_gauche","VR avant-bras gauche")
	vr.command("region")
	check(vr.atlas.region_filter=="muscles_hand_droit" and vr.atlas.groups.muscle_opponens_pollicis_droit.visible and vr.atlas.scale.x>1.0,"VR main droite détaillée cadrée")
	vr.command("region")
	check(vr.atlas.region_filter=="muscles_hand_gauche","VR main gauche")
	for region in ["muscles_hip","muscles_thigh_droit","muscles_thigh_gauche","muscles_leg_droit","muscles_leg_gauche","muscles_foot_droit","muscles_foot_gauche"]:
		vr.command("region")
		check(vr.atlas.region_filter==region,"VR région "+region)
	check(vr.atlas.groups.muscle_abductor_hallucis_gauche.visible and not vr.atlas.groups.muscle_abductor_hallucis_droit.visible and vr.atlas.scale.x>1.0,"VR pied gauche cadré")
	for region in ["muscles_back","muscles_chest","muscles_abdomen","muscles_neck"]:
		vr.command("region")
		check(vr.atlas.region_filter==region,"VR région "+region)
	var vr_scale: float=vr.atlas.scale.x
	var pivot: Vector3=vr.atlas.position+vr.atlas.basis*vr.zoom_anchor()
	vr.command("zoom_plus")
	check(is_equal_approx(vr.atlas.scale.x,vr_scale*1.2) and (vr.atlas.position+vr.atlas.basis*vr.zoom_anchor()).is_equal_approx(pivot),"VR zoom progressif sans déplacement du pivot")
	vr.command("rotate_l")
	check(is_equal_approx(vr.zoom_factor,1.2) and (vr.atlas.position+vr.atlas.basis*vr.zoom_anchor()).is_equal_approx(pivot),"VR conserve zoom et pivot après rotation")
	vr.command("zoom_fit")
	check(is_equal_approx(vr.atlas.scale.x,vr_scale),"VR retour zoom 100 %")
	vr.quality_device="quest"
	vr.set_quality(3)
	check(vr.quality_level==2 and vr.get_viewport().msaa_3d==Viewport.MSAA_4X and not vr.graphics_key.shadow_enabled,"profil Quest plafond 4x sans ombres")
	vr.quality_device="pcvr"
	vr.set_quality(3)
	check(vr.get_viewport().msaa_3d==Viewport.MSAA_8X and vr.graphics_key.shadow_enabled,"profil Ultra PCVR")
	for region in ["muscles_head","muscles_face","muscles_jaw"]:
		vr.command("region")
		check(vr.atlas.region_filter==region,"VR région "+region)
	check(vr.atlas.hd_enabled and vr.atlas.hd_nodes.size()==4,"Ultra PCVR utilise modèles HD visibles")
	vr.quality_device="quest"
	vr.set_quality(2)
	check(not vr.atlas.hd_enabled and vr.atlas.hd_nodes.is_empty(),"Quest conserve les modèles standard")
	vr.command("reset")
	vr.command("sex")
	check(vr.atlas.groups.has("uterus"),"commande VR sexe")
	root.remove_child(vr)
	vr.queue_free()
	await process_frame
	if failures==0: print("TESTS_OK")
	else: print("TESTS_FAILURES: ",failures)
	quit(0 if failures==0 else 1)
