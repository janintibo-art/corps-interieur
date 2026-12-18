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
	root.add_child(flat)
	await process_frame
	await physics_frame
	var atlas = flat.atlas
	check(atlas.catalog.size()==259,"259 entrées")
	var bones=0
	var seen={}
	for p in atlas.catalog:
		if p.system=="skeleton": bones+=1
		check(not seen.has(p.id),"ID unique "+p.id)
		seen[p.id]=true
		if p.shapes.is_empty() or p.source.is_empty(): failures+=1
	check(bones==206,"206 os")
	check(atlas.groups.has("prostate") and not atlas.groups.has("uterus"),"modèle masculin")
	check(atlas.groups.skin.visible and not atlas.groups.heart.visible,"peau initiale")
	check(atlas.source_manifest.size()==211 and atlas.source_parts.size()==211,"211 structures importées")
	for id in atlas.source_parts:
		var record=atlas.source_parts[id]
		var b: AABB=atlas.bounds_of(id)
		var lower: Vector3=atlas.vec(record.bounds_min)
		var upper: Vector3=atlas.vec(record.bounds_max)
		check(b.position.distance_to(lower)<.002 and b.end.distance_to(upper)<.002,"limites réelles "+id)
	check(atlas.is_source("femur_gauche") and not atlas.is_source("heart"),"statut source / schéma")
	flat.toggle_mesh_only(true)
	check(atlas.source_only and atlas.groups.femur_droit.visible and not atlas.groups.coccyx.visible,"filtre maillages seuls")
	flat.query="FMA24474"
	flat.populate()
	check(flat.rows==["femur_droit"],"recherche par FMA")
	flat.query=""
	var sourced_bones=0
	for id in atlas.source_parts:
		if atlas.index[id].system=="skeleton": sourced_bones+=1
	check(sourced_bones==198,"198 os sourcés sur 206")
	flat.choose_region("hand_droit")
	check(flat.rows.size()==27 and atlas.groups.carp_droit_0.visible and not atlas.groups.carp_gauche_0.visible and not atlas.groups.femur_droit.visible,"27 os de la main droite isolés")
	check(flat.distance<.65 and atlas.region_bounds().size.y<.3,"cadrage anatomique main")
	flat.select_part("ph_hand_droit_1_1",true)
	check(flat.details.text.contains("pouce") and flat.details.text.contains("deux phalanges"),"fiche du pouce")
	flat.query="scaphoide"
	flat.populate()
	check(flat.rows==["carp_droit_0"],"recherche par synonyme")
	flat.choose_region("foot_gauche")
	check(flat.rows.size()==26 and atlas.groups.tars_gauche_1.visible and not atlas.groups.tars_droit_1.visible,"26 os du pied gauche isolés")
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
	await physics_frame
	await physics_frame
	check(atlas.pick(Vector3(.023,1.31,1),Vector3(.023,1.31,-1))=="heart","sélection par rayon 3D")
	atlas.isolate()
	check(atlas.isolated=="heart" and not atlas.groups.aorta.visible,"isoler")
	atlas.hide_selected()
	check(not atlas.groups.heart.visible,"masquer")
	atlas.show_preset(["skeleton"])
	check(atlas.hidden.is_empty() and atlas.groups.femur_droit.visible,"restaurer / squelette")
	flat.switch_sex("female")
	check(atlas.region_filter=="","changement de sexe réinitialise la région")
	check(atlas.groups.has("uterus") and not atlas.groups.has("prostate") and atlas.source_parts.is_empty() and not atlas.source_only,"modèle féminin sans mélange masculin")
	flat.query="femur"
	flat.populate()
	check(flat.rows.size()==2,"recherche sans accents")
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
	check(vr.atlas.catalog.size()==259 and vr.right is XRController3D,"scène VR créée sans casque")
	vr.command("bones")
	check(vr.atlas.groups.femur_droit.visible,"commande VR squelette")
	vr.command("source_only")
	check(vr.atlas.source_only and not vr.atlas.groups.coccyx.visible,"filtre maillages VR")
	vr.command("region")
	vr.command("region")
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
	vr.command("sex")
	check(vr.atlas.groups.has("uterus"),"commande VR sexe")
	root.remove_child(vr)
	vr.queue_free()
	await process_frame
	if failures==0: print("TESTS_OK")
	else: print("TESTS_FAILURES: ",failures)
	quit(0 if failures==0 else 1)
