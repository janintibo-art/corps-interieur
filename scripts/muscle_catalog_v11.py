"""Original introductory French descriptions for 74 upper-limb source structures.
The new fine meshes are shown only on the morphologies for which a model exists.
The anatomical names describe both sexes; no female geometry is invented.
"""
import json
from pathlib import Path
SOURCE="11-5-muscles-of-the-pectoral-girdle-and-upper-limbs"
# French name, position, principal action, short description, associated landmarks.
DEFS={
"supraspinatus":("Supra-épineux","Fosse supra-épineuse de la scapula","Participe à l'abduction initiale du bras et stabilise l'articulation de l'épaule.","Un des quatre muscles de la coiffe des rotateurs ; son tendon rejoint la tête humérale.",["scapula","humerus","deltoid","@infraspinatus"]),
"infraspinatus":("Infra-épineux","Face postérieure de la scapula, sous son épine","Rotation latérale du bras et stabilisation de l'épaule.","Le muscle couvre une grande partie de la fosse infra-épineuse ; il appartient à la coiffe des rotateurs.",["scapula","humerus","@supraspinatus","@teres_minor"]),
"teres_minor":("Petit rond","Bord latéral de la scapula","Contribue à la rotation latérale du bras et à la stabilité de l'épaule.","Muscle allongé de la coiffe des rotateurs, en voisinage de l'infra-épineux.",["scapula","humerus","@infraspinatus","@teres_major"]),
"teres_major":("Grand rond","Partie inférieure de la scapula","Adduction et rotation médiale du bras ; contribue à l'extension.","Muscle proche du petit rond et du grand dorsal ; il ne fait pas partie de la coiffe des rotateurs.",["scapula","humerus","latissimus","@teres_minor"]),
"subscapularis":("Subscapulaire","Face antérieure de la scapula, contre la cage thoracique","Rotation médiale du bras et stabilisation de l'épaule.","Muscle profond de la coiffe des rotateurs, visible entre la scapula et le thorax.",["scapula","humerus","@supraspinatus","@infraspinatus"]),
"coracobrachialis":("Coracobrachial","Partie médiale du bras proximal","Aide à fléchir et rapprocher le bras du tronc.","Relie la région du processus coracoïde à l'humérus ; il se trouve au voisinage du biceps.",["scapula","humerus","biceps"]),
"brachialis":("Brachial","Face antérieure de l'humérus, sous le biceps","Flexion du coude.","Muscle profond qui relie l'humérus à la partie proximale de l'ulna.",["humerus","ulna","biceps","triceps"]),
"anconeus":("Anconé","Région postérolatérale du coude","Assiste l'extension et la stabilisation du coude.","Petit muscle entre la région épicondylaire latérale et l'ulna proximal.",["humerus","ulna","triceps"]),
"pronator_teres":("Rond pronateur","Partie proximale et antérieure de l'avant-bras","Pronation de l'avant-bras ; participe à la flexion du coude.","Deux chefs rejoignent le radius. Le maillage montre la disposition oblique du muscle.",["humerus","ulna","radius","@pronator_quadratus","@supinator"]),
"flexor_carpi_radialis":("Fléchisseur radial du carpe","Loge antérieure superficielle de l'avant-bras","Flexion du poignet et inclinaison radiale.","Muscle dont le tendon se dirige vers les bases métacarpiennes du côté radial.",["humerus","radius","meta_hand_{side}_2","@flexor_carpi_ulnaris"]),
"palmaris_longus":("Long palmaire","Loge antérieure superficielle de l'avant-bras","Met en tension l'aponévrose de la paume et aide à fléchir le poignet.","Muscle fusiforme prolongé par un tendon ; sa présence varie selon les individus.",["humerus","@flexor_carpi_radialis","@flexor_carpi_ulnaris"]),
"flexor_carpi_ulnaris":("Fléchisseur ulnaire du carpe","Bord ulnaire de la loge antérieure","Flexion du poignet et inclinaison ulnaire.","Les deux chefs se prolongent vers la région du pisiforme.",["humerus","ulna","carp_{side}_3","meta_hand_{side}_5","@flexor_carpi_radialis"]),
"flexor_digitorum_superficialis":("Fléchisseur superficiel des doigts","Loge antérieure intermédiaire de l'avant-bras","Fléchit surtout les articulations interphalangiennes proximales des doigts II à V.","Ses tendons traversent le poignet pour rejoindre les doigts. Les chefs huméro-ulnaire et radial sont réunis.",["radius","ulna","ph_hand_{side}_2_1","@flexor_digitorum_profundus","@extensor_digitorum"]),
"flexor_digitorum_profundus":("Fléchisseur profond des doigts","Loge antérieure profonde de l'avant-bras","Fléchit les articulations interphalangiennes distales des doigts II à V.","Situé sous le fléchisseur superficiel ; ses tendons atteignent normalement les phalanges distales.",["ulna","ph_hand_{side}_2_2","ph_hand_{side}_5_2","@flexor_digitorum_superficialis","@lumbricals"]),
"flexor_pollicis_longus":("Long fléchisseur du pouce","Loge antérieure profonde, côté radial","Flexion du pouce, notamment à l'articulation interphalangienne.","Son tendon rejoint la phalange distale du pouce.",["radius","ph_hand_{side}_1_1","@flexor_pollicis_brevis","@extensor_pollicis_longus"]),
"pronator_quadratus":("Carré pronateur","Extrémité distale de la loge antérieure de l'avant-bras","Pronation et participation à la stabilité radio-ulnaire distale.","Muscle plat et profond réunissant les régions distales du radius et de l'ulna.",["radius","ulna","@pronator_teres","@supinator"]),
"brachioradialis":("Brachioradial","Bord latéral de l'avant-bras","Flexion du coude, notamment en position intermédiaire de l'avant-bras.","Muscle long s'étendant de l'humérus à la région distale du radius.",["humerus","radius","@brachialis","@extensor_carpi_radialis_longus"]),
"extensor_carpi_radialis_longus":("Long extenseur radial du carpe","Partie latérale superficielle de l'avant-bras","Extension du poignet et inclinaison radiale.","Le tendon passe vers la base du deuxième métacarpien.",["humerus","radius","meta_hand_{side}_2","@extensor_carpi_radialis_brevis"]),
"extensor_carpi_radialis_brevis":("Court extenseur radial du carpe","Loge postérolatérale superficielle de l'avant-bras","Extension du poignet et contribution à l'inclinaison radiale.","Son tendon se dirige vers la base du troisième métacarpien.",["humerus","radius","meta_hand_{side}_3","@extensor_carpi_radialis_longus"]),
"extensor_digitorum":("Extenseur des doigts","Loge postérieure superficielle de l'avant-bras","Extension des doigts II à V, avec participation au mouvement du poignet.","Les tendons passent sur le dos de la main et rejoignent les expansions dorsales des doigts.",["humerus","@extensor_indicis","@extensor_digiti_minimi","@flexor_digitorum_superficialis"]),
"extensor_digiti_minimi":("Extenseur du petit doigt","Loge postérieure superficielle de l'avant-bras","Assiste l'extension du cinquième doigt.","Tendon distinct situé du côté ulnaire du groupe extenseur.",["humerus","ph_hand_{side}_5_0","@extensor_digitorum"]),
"extensor_carpi_ulnaris":("Extenseur ulnaire du carpe","Bord ulnaire de la loge postérieure","Extension du poignet et inclinaison ulnaire.","Les chefs huméral et ulnaire se prolongent en direction du cinquième métacarpien.",["humerus","ulna","meta_hand_{side}_5","@flexor_carpi_ulnaris"]),
"supinator":("Supinateur","Loge postérieure profonde, près du coude","Supination de l'avant-bras.","Muscle profond qui entoure une partie du radius proximal.",["humerus","ulna","radius","@pronator_teres","@pronator_quadratus"]),
"abductor_pollicis_longus":("Long abducteur du pouce","Loge postérieure profonde de l'avant-bras","Écarte le pouce au niveau de sa base et contribue à son extension.","Son tendon se dirige vers le premier métacarpien.",["radius","ulna","meta_hand_{side}_1","@abductor_pollicis_brevis"]),
"extensor_pollicis_brevis":("Court extenseur du pouce","Loge postérieure profonde, côté radial","Extension du pouce, principalement à l'articulation métacarpo-phalangienne.","Son tendon rejoint généralement la phalange proximale du pouce.",["radius","ph_hand_{side}_1_0","@extensor_pollicis_longus"]),
"extensor_pollicis_longus":("Long extenseur du pouce","Loge postérieure profonde de l'avant-bras","Extension du pouce, notamment à l'articulation interphalangienne.","Son tendon rejoint la phalange distale du pouce.",["ulna","ph_hand_{side}_1_1","@extensor_pollicis_brevis","@flexor_pollicis_longus"]),
"extensor_indicis":("Extenseur propre de l'index","Loge postérieure profonde de l'avant-bras","Assiste l'extension indépendante de l'index.","Tendon vers l'expansion dorsale de l'index, en complément de l'extenseur commun.",["ulna","ph_hand_{side}_2_0","@extensor_digitorum"]),
"abductor_pollicis_brevis":("Court abducteur du pouce","Éminence thénar de la paume","Écarte le pouce du plan de la paume.","Petit muscle superficiel de la base du pouce, associé aux gestes de préhension.",["meta_hand_{side}_1","ph_hand_{side}_1_0","@opponens_pollicis","@abductor_pollicis_longus"]),
"flexor_pollicis_brevis":("Court fléchisseur du pouce","Éminence thénar","Flexion du pouce au niveau métacarpo-phalangien.","Le muscle comporte classiquement une portion superficielle et une portion profonde.",["meta_hand_{side}_1","ph_hand_{side}_1_0","@opponens_pollicis","@flexor_pollicis_longus"]),
"opponens_pollicis":("Opposant du pouce","Partie profonde de l'éminence thénar","Participe à l'opposition du pouce vers les autres doigts.","Agit sur le premier métacarpien en participant à sa rotation.",["meta_hand_{side}_1","@abductor_pollicis_brevis","@flexor_pollicis_brevis"]),
"adductor_pollicis":("Adducteur du pouce","Paume profonde, entre pouce et index","Rapproche le pouce de la paume et contribue à la pince.","Le modèle réunit les chefs oblique et transverse.",["meta_hand_{side}_1","meta_hand_{side}_3","ph_hand_{side}_1_0","@opponens_pollicis"]),
"abductor_digiti_minimi":("Abducteur du petit doigt","Éminence hypothénar","Écarte le petit doigt.","Muscle intrinsèque superficiel du bord ulnaire de la main.",["carp_{side}_3","ph_hand_{side}_5_0","@flexor_digiti_minimi_brevis","@opponens_digiti_minimi"]),
"flexor_digiti_minimi_brevis":("Court fléchisseur du petit doigt","Éminence hypothénar","Fléchit le petit doigt à l'articulation métacarpo-phalangienne.","Petit muscle situé du côté ulnaire de la paume.",["meta_hand_{side}_5","ph_hand_{side}_5_0","@abductor_digiti_minimi"]),
"opponens_digiti_minimi":("Opposant du petit doigt","Partie profonde de l'éminence hypothénar","Participe au déplacement du cinquième métacarpien lors du creusement de la paume.","Muscle profond agissant sur le cinquième métacarpien.",["meta_hand_{side}_5","@abductor_digiti_minimi","@flexor_digiti_minimi_brevis"]),
"lumbricals":("Lombricaux de la main (groupe)","Paume, en relation avec les tendons fléchisseurs profonds","Participent à la flexion métacarpo-phalangienne et à l'extension interphalangienne.","Les quatre lombricaux sont généralement décrits entre les tendons fléchisseurs profonds et les expansions dorsales. La source représente un ensemble.",["@flexor_digitorum_profundus","@dorsal_interossei","@palmar_interossei","meta_hand_{side}_2"]),
"palmar_interossei":("Interosseux palmaires (groupe)","Espaces entre les métacarpiens, côté palmaire","Rapprochent les doigts de l'axe du troisième doigt et participent à leurs mouvements articulaires.","Muscles intrinsèques profonds ; la source les regroupe au lieu de les isoler un par un.",["meta_hand_{side}_2","meta_hand_{side}_3","meta_hand_{side}_4","@dorsal_interossei","@lumbricals"]),
"dorsal_interossei":("Interosseux dorsaux (groupe)","Espaces inter-métacarpiens, côté dorsal","Écartent les doigts de l'axe du troisième doigt et participent aux mouvements des articulations des doigts.","L'ensemble des interosseux dorsaux est normalement constitué de quatre muscles. Le maillage est un groupe.",["meta_hand_{side}_2","meta_hand_{side}_3","meta_hand_{side}_4","@palmar_interossei","@lumbricals"]),
}
ZONE_NAMES={"shoulder":"Épaule","arm":"Bras / coude","forearm":"Avant-bras","hand":"Main"}
def enrich_v11(parts,expansions,part):
    receipt=json.loads((Path(__file__).resolve().parents[1]/"data/bodyparts3d_v11_sources.json").read_text())
    idx={p["id"]:p for p in parts}
    for side in ("droit","gauche"):
        idx[f"deltoid_{side}"]["muscle_zone"]="shoulder"
        idx[f"biceps_{side}"]["muscle_zone"]="arm"
        idx[f"triceps_{side}"]["muscle_zone"]="arm"
    new_links={}
    for key,(title,loc,func,detail,links) in DEFS.items():
        for side in ("droit","gauche"):
            ident=f"muscle_{key}_{side}"
            ids=receipt["structures"][ident]
            zone=receipt["zones"][ident]
            # No schematic fallback for the new fine structures. They appear in
            # any morphology that has a corresponding source mesh.
            part(ident,f"{title} · {side}","muscles",ZONE_NAMES[zone],loc+" · côté "+side,func,"Muscle strié squelettique ou groupe de muscles.",[],SOURCE,"both")
            p=parts[-1]
            p["source_required"]=True
            p["muscle_region"]="upper"
            p["muscle_zone"]=zone
            p["aliases"]=title+" "+key.replace("_"," ")+" "+" ".join(receipt["files"][i]["name"] for i in ids)
            if len(ids)>1:
                p["mesh_notes"]="Assemblage des "+str(len(ids))+" composants disponibles ; les chefs ne sont pas sélectionnables séparément."
            elif key in ("lumbricals","palmar_interossei","dorsal_interossei"):
                p["mesh_notes"]="Groupe fourni par la source. Il ne s'agit pas de maillages séparés pour chacun de ses muscles."
            else:
                p["mesh_notes"]="Maillage indépendant de la structure identifiée dans BodyParts3D ; tendons et autres tissus ne sont pas distingués comme des objets séparés."
            expansions[ident]=(SOURCE,detail)
            idx[ident]=p
            new_links[ident]=(side,links)
    assert set(new_links)==set(receipt["structures"])
    for ident,(side,links) in new_links.items():
        for value in links:
            if value.startswith("@"): target="muscle_"+value[1:]+"_"+side
            else:
                target=value.format(side=side)
                if target not in idx: target+="_"+side
            if target not in idx: raise ValueError(f"{ident}: lien absent {target}")
            for a,b in [(ident,target),(target,ident)]:
                idx[a].setdefault("related",[])
                if b not in idx[a]["related"]:idx[a]["related"].append(b)
