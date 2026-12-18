"""Original introductory French descriptions and links for V10.
Geometry comes from documented BodyParts3D components; not medical validation.
"""
UPPER="11-5-muscles-of-the-pectoral-girdle-and-upper-limbs"
LOWER="11-6-appendicular-muscles-of-the-pelvic-girdle-and-lower-limbs"
AXIAL="11-4-axial-muscles-of-the-abdominal-wall-and-thorax"
def enrich_v10(parts, expansions):
    idx={p["id"]:p for p in parts}
    studies={
        "deltoid":("upper",UPPER,"Trois portions : claviculaire, acromiale et spinale. Elles convergent vers la face latérale de l'humérus. Les portions antérieure, moyenne et postérieure contribuent différemment aux mouvements de l'épaule.", "Deltoïde", ["clavicle","scapula","humerus"],"Les trois portions sources sont assemblées dans ce maillage."),
        "biceps":("upper",UPPER,"Deux chefs partent de la scapula et se rejoignent dans le bras. Le tendon distal s'insère sur le radius. Le muscle participe notamment à la flexion du coude et à la supination de l'avant-bras.","Biceps brachial",["scapula","radius","humerus","triceps"],"Les deux chefs sources sont assemblés."),
        "triceps":("upper",UPPER,"Trois chefs (long, latéral et médial) convergent vers le tendon attaché à l'olécrâne de l'ulna. Le chef long prend origine sur la scapula ; les autres sur l'humérus.","Triceps brachial",["scapula","humerus","ulna","biceps"],"Les trois chefs sources sont assemblés."),
        "pectoralis":("trunk",UPPER,"Ce muscle superficiel couvre la partie antérieure du thorax. Ses fibres convergent vers l'humérus et contribuent à l'adduction et à la rotation médiale du bras.","Grand pectoral",["clavicle","humerus","sternum","deltoid"],"Les portions claviculaire, sternocostale et abdominale disponibles sont assemblées."),
        "rectus":("trunk",AXIAL,"Long muscle pair de la paroi abdominale antérieure, entre le pubis et la région du sternum et des cartilages costaux. Les intersections tendineuses segmentent son aspect. Il participe à la flexion du tronc et à la tension de la paroi.","Grand droit de l’abdomen rectus abdominis",["pelvis","sternum"],"Maillage de la portion du muscle représentée dans la source ; tendons et fascias ne sont pas séparés."),
        "latissimus":("trunk",UPPER,"Large muscle du dos dont les fibres convergent vers l'humérus. L'extension, l'adduction et la rotation médiale du bras font partie de ses actions.","Grand dorsal latissimus dorsi",["humerus","scapula","pelvis","t12","l1"],"Maillage du muscle représenté dans la source ; les fascias ne sont pas distingués."),
        "quadriceps":("lower",LOWER,"Le groupe comprend le droit fémoral et les trois vastes (latéral, médial et intermédiaire). Il forme l'essentiel de la loge antérieure de la cuisse et s'inscrit dans l'appareil extenseur du genou. Le droit fémoral agit aussi sur la hanche.","Quadriceps droit fémoral vastes",["femur","patella","tibia","pelvis","hamstrings"],"Les quatre muscles sources sont réunis dans ce groupe."),
        "hamstrings":("lower",LOWER,"La loge postérieure de la cuisse comprend notamment le biceps fémoral, le semi-tendineux et le semi-membraneux. Ensemble, ils participent surtout à la flexion du genou ; les portions qui franchissent la hanche contribuent aussi à son extension.","Ischio-jambiers biceps fémoral semi-tendineux semi-membraneux",["pelvis","femur","tibia","fibula","quadriceps"],"Regroupement des deux chefs disponibles du biceps fémoral, du semi-tendineux et du semi-membraneux ; ces pièces ne sont pas sélectionnables séparément."),
        "gastrocnemius":("lower",LOWER,"Deux chefs prennent naissance près des condyles fémoraux, puis se prolongent vers le tendon calcanéen. Le gastrocnémien franchit genou et cheville ; il intervient dans la flexion plantaire et la flexion du genou.","Gastrocnémien jumeaux du mollet",["femur","tibia","fibula","tars_{side}_1"],"Les chefs médial et latéral sources sont assemblés. Le soléaire n'est pas inclus."),
        "gluteus":("lower",LOWER,"Muscle superficiel volumineux de la région fessière. Il intervient notamment dans l'extension de la hanche et contribue à la stabilité lors des mouvements des membres inférieurs.","Grand glutéal grand fessier gluteus maximus",["pelvis","femur","hamstrings"],"Maillage du grand glutéal seul ; les moyens et petits glutéaux ne sont pas présents.")
    }
    for key,(region,source,text,aliases,targets,notes) in studies.items():
        for side in ("droit","gauche"):
            ident=f"{key}_{side}"
            p=idx[ident]
            p["muscle_region"]=region
            p["aliases"]=aliases
            p["mesh_notes"]=notes
            p["structure"]="Muscle strié squelettique ou groupe de muscles du côté "+side+"."
            expansions[ident]=(source,text)
            ids=[]
            for target in targets:
                dest=target.format(side=side)
                if dest not in idx: dest=f"{dest}_{side}"
                if dest in idx and dest!=ident and dest not in ids:
                    ids.append(dest)
                    peer=idx[dest]
                    peer.setdefault("related",[])
                    if ident not in peer["related"]: peer["related"].append(ident)
            p.setdefault("related",[])
            p["related"]=list(dict.fromkeys(p["related"]+ids))
    idx["skin"]["mesh_notes"]="Surface cutanée BodyParts3D adulte masculin, réduite. La source contient aussi des surfaces internes ; il ne s'agit pas d'une enveloppe étanche ni d'une représentation histologique."
    expansions["skin"]=("5-chapter-review","La surface 3D permet de repérer les contours du corps. Les couches de la peau, ses annexes et les tissus sous-cutanés ne sont pas représentés séparément dans ce maillage.")
    idx["heart"]["mesh_notes"]="FMA7274 — paroi cardiaque : représentation de la paroi du cœur. Les cavités et la valve aortique restent schématiques ; les détails des valves et des vaisseaux disponibles sont accessibles par la région Cœur · détails."
    # Adjacent thoracic structures are now both represented by source models.
    for lung in ("lung_droit","lung_gauche"):
        if "heart" not in idx[lung]["related"]: idx[lung]["related"].append("heart")
        if lung not in idx["heart"]["related"]: idx["heart"]["related"].append(lung)
