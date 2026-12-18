"""V7: original French educational captions and study groups.
BodyParts3D primitives are matched to named structures; incomplete or
schematic structures are disclosed in the catalogue. No clinical advice.
"""

def enrich_v7(parts, expansions, part, ell, seg):
    HEART="19-1-heart-anatomy"
    BRAIN="13-2-the-central-nervous-system"
    idx={p["id"]:p for p in parts}
    def add(id, name, system, group, loc, fun, structure, detail, center, size, aliases="", note="", role=""):
        source=HEART if system=="cardio" else BRAIN
        part(id,name,system,"Thorax" if system=="cardio" else "Tête",loc,fun,structure,[ell(center,size)],source)
        p=parts[-1]
        p.update(study_group=group,detail_only=True,aliases=aliases,mesh_notes=note)
        if role: p["color_role"]=role
        expansions[id]=(source,detail)
        idx[id]=p
    def cardiac(id,name,loc,fun,structure,detail,c,s,aliases="",note="",role=""):
        add(id,name,"cardio","cardiac",loc,fun,structure,detail,c,s,aliases,note,role)
    def neuro(id,name,loc,fun,structure,detail,c,s,aliases="",note=""):
        add(id,name,"nervous","brain",loc,fun,structure,detail,c,s,aliases,note)
    partial="Ensemble des segments disponibles dans cette base ; les ramifications fines peuvent manquer."
    cardiac("coronary_right","Artère coronaire droite","Surface du cœur, sillon atrioventriculaire droit.","Distribue le sang au myocarde.","Artère issue de la racine aortique, avec ramifications.","Le territoire perfusé varie selon la dominance coronaire.",[-.018,1.32,.075],[.028,.07,.025],"coronaire droite",partial,"artery")
    cardiac("coronary_left","Artère coronaire gauche","À partir de la racine aortique, près de l'atrium gauche.","Distribue le sang à des régions du muscle cardiaque.","Tronc et branches interventriculaire antérieure et circonflexe.","La disposition des branches et leur territoire présentent des variantes.",[.026,1.32,.065],[.05,.08,.025],"coronaire gauche IVA circonflexe",partial,"artery")
    cardiac("coronary_sinus","Sinus coronaire","Face postérieure du cœur, dans le sillon atrioventriculaire.","Draine une grande partie du sang veineux myocardique vers l'atrium droit.","Conduit veineux recevant plusieurs veines cardiaques.","Il appartient à la circulation propre du cœur, distincte du retour provenant des organes.",[.01,1.33,-.045],[.075,.013,.018],"sinus veineux coronaire",partial,"vein")
    cardiac("cardiac_vein_great","Grande veine cardiaque","Sillon interventriculaire antérieur puis sillon atrioventriculaire.","Collecte du sang veineux du myocarde.","Veine accompagnant une partie des artères coronaires.","Elle rejoint le sinus coronaire en arrière du cœur.",[.018,1.30,.065],[.014,.09,.014],"veine coronaire grande veine du coeur",partial,"vein")
    cardiac("valve_mitral","Valve mitrale","Orifice entre atrium gauche et ventricule gauche.","Limite le retour sanguin vers l'atrium lors de la contraction ventriculaire.","Valve atrioventriculaire à deux feuillets et appareil sous-valvulaire.","Les cordages et muscles papillaires participent au maintien des feuillets.",[.038,1.32,.025],[.026,.018,.028],"bicuspidie valve bicuspide","Géométrie de référence, non animée ; ne représente pas une phase du cycle mesurée.")
    cardiac("valve_tricuspid","Valve tricuspide","Orifice entre atrium droit et ventricule droit.","Permet la circulation vers le ventricule droit et limite le reflux.","Valve atrioventriculaire comportant généralement trois feuillets.","L'ouverture et la fermeture suivent les différences de pression entre les cavités.",[-.026,1.32,.035],[.032,.018,.031],"valve atrioventriculaire droite","Géométrie de référence, non animée.")
    cardiac("valve_pulmonary","Valve pulmonaire","Sortie du ventricule droit, avant le tronc pulmonaire.","Empêche normalement le retour du sang depuis le tronc pulmonaire.","Valve semi-lunaire, sans cordages tendineux.","Elle s'ouvre durant l'éjection ventriculaire et se ferme pendant la relaxation.",[-.012,1.36,.055],[.022,.013,.022],"valvule pulmonaire","Géométrie de référence, non animée.")
    cardiac("valve_aortic","Valve aortique","Orifice entre ventricule gauche et aorte ascendante.","Contrôle le passage vers l'aorte et limite le reflux.","Valve semi-lunaire.","Ses cuspides répondent aux différences de pression du cycle cardiaque.",[.018,1.355,.018],[.022,.013,.022],"valvule aortique")
    for label,side,x in [("droit","droite",-1),("gauche","gauche",1)]:
        cardiac("papillary_"+label,"Muscles papillaires du ventricule "+label,"Face interne du ventricule "+label+".","Stabilisent l'appareil valvulaire atrioventriculaire.","Reliefs musculaires reliés aux feuillets par des cordages.","Ils contribuent à éviter le déplacement excessif des feuillets pendant la contraction.",[x*.027,1.285,.03],[.022,.045,.02],"muscles papillaires "+label,"Groupe des muscles disponibles dans BodyParts3D, pas une reconstruction complète de la cavité.")
    for id,name,loc,fun,structure,detail,c,s,alias in [
        ("atrium_right","Atrium droit","Partie supérieure droite du cœur.","Reçoit le retour veineux systémique.","Cavité supérieure droite, séparée de l'atrium gauche par un septum.","Les veines caves et le sinus coronaire rejoignent cette cavité.",[-.036,1.35,.025],[.047,.048,.045],"oreillette droite"),
        ("atrium_left","Atrium gauche","Partie supérieure gauche et postérieure du cœur.","Reçoit le sang des veines pulmonaires.","Cavité supérieure gauche.","Communique avec le ventricule gauche par la valve mitrale.",[.037,1.35,-.014],[.042,.044,.04],"oreillette gauche"),
        ("ventricle_right","Ventricule droit","Partie antérieure et inférieure du cœur droit.","Éjecte le sang vers le circuit pulmonaire.","Cavité musculaire située entre les valves tricuspide et pulmonaire.","Son trajet d'éjection conduit au tronc pulmonaire.",[-.018,1.29,.041],[.058,.067,.048],"ventricule droit VD"),
        ("ventricle_left","Ventricule gauche","Partie gauche et inférieure, vers la pointe cardiaque.","Éjecte le sang vers le circuit systémique.","Cavité à paroi musculaire épaisse.","Le sang sort par la valve aortique. La paroi participe à la pression d'éjection systémique.",[.038,1.285,.009],[.055,.083,.05],"ventricule gauche VG")
    ]: cardiac(id,name,loc,fun,structure,detail,c,s,alias,"Volume schématique de repérage, pas un contour de cavité mesuré.")
    for side,x,adj in [("droit",-1,"droite"),("gauche",1,"gauche")]:
        neuro("thalamus_"+side,"Thalamus "+side,"Région profonde du diencéphale, à côté du troisième ventricule.","Participe à la transmission et à l'intégration de nombreuses informations nerveuses.","Ensemble de noyaux de substance grise.","Il communique avec de multiples régions corticales et contribue à la modulation de leurs activités.",[x*.015,1.645,-.012],[.023,.024,.035],"diencéphale")
        neuro("hippocampus_"+side,"Hippocampe "+side,"Région médiale du lobe temporal.","Participe à la formation de certains souvenirs et à la navigation spatiale.","Structure courbe de la formation hippocampique.","Il fonctionne au sein de réseaux cérébraux étendus ; la mémoire ne dépend pas d'une seule structure.",[x*.037,1.623,-.012],[.023,.018,.044],"formation hippocampique mémoire")
        neuro("amygdala_"+side,"Amygdale "+adj,"Région antérieure du lobe temporal médial.","Participe notamment au traitement de la signification émotionnelle des informations.","Ensemble de noyaux proches de l'hippocampe.","Ses connexions contribuent à l'apprentissage émotionnel et aux réponses comportementales.",[x*.037,1.622,.014],[.018,.02,.018],"complexe amygdalien")
        neuro("occipital_lobe_"+side,"Lobe occipital "+side,"Partie postérieure de l'hémisphère cérébral.","Participe au traitement des informations visuelles.","Région corticale postérieure.","Le traitement visuel implique aussi de nombreuses autres structures cérébrales.",[x*.035,1.665,-.07],[.055,.065,.05],"cortex visuel lobe occipital")
    neuro("hypothalamus","Hypothalamus","Sous le thalamus, près du troisième ventricule.","Contribue à la régulation des fonctions internes et hormonales.","Région composée de plusieurs noyaux et connexions.","Il interagit avec l'hypophyse et différents circuits nerveux.",[0,1.62,.02],[.025,.022,.025],"diencéphale homéostasie","Assemblage des primitives hypothalamiques disponibles.")
    neuro("cerebral_aqueduct","Aqueduc cérébral","Canal étroit traversant le mésencéphale.","Permet le passage du liquide cérébrospinal entre les troisième et quatrième ventricules.","Conduit liquidien au sein du système ventriculaire.","Le modèle source matérialise la cavité, non sa paroi.",[0,1.62,-.02],[.005,.028,.007],"aqueduc de Sylvius","Volume de la cavité, non tissu nerveux.")
    # Keep the complete schematics out of the focused study group so they do
    # not occlude the internal structures. Existing landmarks are included.
    for id in ["aorta","vena_cava","vena_cava_superior","pulmonary_arteries","pulmonary_veins"]:
        idx[id]["study_group"]="cardiac"
    for id in ["midbrain","pons","medulla","pituitary","brain_ventricle_right","brain_ventricle_left","brain_ventricle_third","brain_ventricle_fourth"]:
        idx[id]["study_group"]="brain"
    def link(a,*bs):
        for b in bs:
            assert a!=b and a in idx and b in idx
            for i,j in [(a,b),(b,a)]:
                links=idx[i].setdefault("related",[])
                if j not in links: links.append(j)
    cardiac_ids=[p["id"] for p in parts if p.get("detail_only") and p["system"]=="cardio"]
    brain_ids=[p["id"] for p in parts if p.get("detail_only") and p["system"]=="nervous"]
    link("heart",*cardiac_ids)
    link("brain",*brain_ids)
    link("vena_cava","atrium_right");link("vena_cava_superior","atrium_right");link("coronary_sinus","atrium_right","cardiac_vein_great")
    link("atrium_right","valve_tricuspid");link("valve_tricuspid","ventricle_right","papillary_droit")
    link("ventricle_right","valve_pulmonary");link("valve_pulmonary","pulmonary_arteries")
    link("pulmonary_veins","atrium_left");link("atrium_left","valve_mitral");link("valve_mitral","ventricle_left","papillary_gauche")
    link("ventricle_left","valve_aortic");link("valve_aortic","aorta");link("aorta","coronary_right","coronary_left")
    link("brain_ventricle_third","cerebral_aqueduct","hypothalamus","thalamus_droit","thalamus_gauche")
    link("cerebral_aqueduct","brain_ventricle_fourth","midbrain");link("hypothalamus","pituitary")
    for side in ["droit","gauche"]: link("hippocampus_"+side,"amygdala_"+side)
