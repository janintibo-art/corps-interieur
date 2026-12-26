"""V19 : plancher pelvien, ligaments inguinaux et plantaires, membranes interosseuses, ligne blanche."""
import json
from pathlib import Path
TRUNK="11-4-axial-muscles-of-the-abdominal-wall-and-thorax"
ARM="8-2-bones-of-the-upper-limb"
LEG="8-4-bones-of-the-lower-limb"
IVORY="#cdb98f"
FOOT={"calcaneus":"tars_{}_1","cuboid":"tars_{}_3"}
FLOOR_ALIASES="plancher pelvien périnée releveur de l'anus levator ani continence"
# Mêmes muscles dans les deux sexes, mais pas les mêmes proportions : la fiche le dit.
WOMAN=" Chez la femme, l'ouverture centrale est plus large et laisse aussi passer le vagin ; la pièce du corps féminin est adaptée du modèle masculin, ce n'est pas un plancher pelvien féminin réel."
# clé : nom, emplacement, rôle, structure, détail, liens. « @ » : même côté.
FLOOR={
"pubococcygeus":("Pubo-coccygien","Plancher du bassin, du pubis vers le coccyx","Soutient les organes du bassin et participe à la continence.","Partie du muscle élévateur de l'anus.","Il part de la face interne du pubis et passe de chaque côté des conduits qui traversent le plancher pelvien.",["@muscle_puborectalis","@muscle_iliococcygeus","@pelvis","coccyx","bladder"]),
"puborectalis":("Pubo-rectal","Du pubis à l'arrière de la jonction du rectum et du canal anal","Maintient un angle entre le rectum et le canal anal, ce qui aide à retenir les selles.","Partie du muscle élévateur de l'anus, en forme de fronde avec le côté opposé.","Il se relâche pendant la défécation : l'angle s'ouvre et le passage devient plus direct.",["@muscle_pubococcygeus","muscle_external_anal_sphincter","rectum_organ","@pelvis"]),
"iliococcygeus":("Ilio-coccygien","Partie latérale et postérieure du plancher du bassin","Soutient les organes du bassin.","Partie mince du muscle élévateur de l'anus.","Il s'attache sur l'arc tendineux, un épaississement du fascia de l'obturateur interne.",["@muscle_tendinous_arch","@muscle_pubococcygeus","@muscle_coccygeus","coccyx"]),
"coccygeus":("Coccygien","De l'épine ischiatique au coccyx et au bas du sacrum","Complète en arrière le plancher du bassin.","Muscle triangulaire, distinct de l'élévateur de l'anus.","Avec l'élévateur de l'anus, il forme le diaphragme pelvien.",["@muscle_iliococcygeus","sacrum","coccyx","@pelvis","@muscle_piriformis"]),
"tendinous_arch":("Arc tendineux de l'élévateur de l'anus","Paroi latérale du bassin, du pubis vers l'épine ischiatique","Donne attache à une partie de l'élévateur de l'anus.","Épaississement fibreux du fascia de l'obturateur interne.","Ce n'est pas un muscle : il est rangé ici avec le plancher pelvien qu'il soutient.",["@muscle_iliococcygeus","@muscle_obturator_internus","@pelvis"]),
}
LIGAMENTS={
"ligament_inguinal":("Ligament inguinal","Bassin","Pli de l'aine, de l'épine iliaque antéro-supérieure au tubercule du pubis","Marque la limite entre l'abdomen et la cuisse.","Bord inférieur épaissi de l'aponévrose de l'oblique externe.","Les vaisseaux fémoraux, le nerf fémoral et le muscle ilio-psoas passent sous lui pour gagner la cuisse.",TRUNK,["@pelvis","@muscle_external_oblique","@muscle_psoas_major","@muscle_iliacus"],"aine arcade crurale"),
"membrane_interosseous_forearm":("Membrane interosseuse de l'avant-bras","Avant-bras","Entre le radius et l'ulna","Unit les deux os tout en laissant l'avant-bras pivoter, et donne attache à des muscles.","Lame fibreuse mince.","Elle répartit aussi vers l'ulna une partie des forces reçues par le radius.",ARM,["@radius","@ulna"],"syndesmose avant-bras"),
"membrane_interosseous_leg":("Membrane interosseuse de la jambe","Jambe","Entre le tibia et la fibula","Unit les deux os et sépare les muscles de l'avant et de l'arrière de la jambe.","Lame fibreuse mince.","Contrairement à celle de l'avant-bras, elle relie deux os qui bougent très peu l'un par rapport à l'autre.",LEG,["@tibia","@fibula","@muscle_tibialis_anterior","@muscle_tibialis_posterior"],"syndesmose jambe"),
"ligament_long_plantar":("Long ligament plantaire","Pied","Plante du pied, du calcanéus vers le cuboïde et la base des métatarsiens","Soutient la voûte plantaire.","Bande fibreuse longue et résistante.","Il se distingue de l'aponévrose plantaire, plus superficielle.",LEG,["#calcaneus","#cuboid"],"voûte plantaire calcanéo-cuboïdien"),
}

def enrich_v19(parts,expansions,part):
    receipt=json.loads((Path(__file__).resolve().parents[1]/"data/bodyparts3d_v19_sources.json").read_text())
    idx={p["id"]:p for p in parts}; links={}
    def add(ident,name,system,region,loc,func,structure,detail,source,related,aliases,**extra):
        part(ident,name,system,region,loc,func,structure,[],source,"both")
        p=parts[-1]
        p.update(source_required=True,mesh_notes="Maillage indépendant de la structure identifiée dans BodyParts3D.",**extra)
        p["aliases"]=aliases+" "+" ".join(receipt["files"][i]["name"] for i in receipt["structures"][ident])
        expansions[ident]=(source,detail); idx[ident]=p; links[ident]=related
    for side in ("droit","gauche"):
        def solve(targets):
            out=[]
            for t in targets:
                if t[0]=="@":
                    base=t[1:]; out.append(next(k for k in (f"{base}_{side}",f"{base}_{side}e") if k in idx or k in receipt["structures"]))
                elif t[0]=="#": out.append(FOOT[t[1:]].format(side))
                else: out.append(t)
            return out
        for key,(name,loc,func,structure,detail,related) in FLOOR.items():
            extra={"color":IVORY} if key=="tendinous_arch" else {}
            add(f"muscle_{key}_{side}",f"{name} · {side}","muscles","Bassin / plancher pelvien",loc+" · côté "+side,func,structure,detail+WOMAN,TRUNK,solve(related),FLOOR_ALIASES,muscle_region="trunk",muscle_zone="pelvicfloor",**extra)
        for key,(name,region,loc,func,structure,detail,source,related,aliases) in LIGAMENTS.items():
            add(f"{key}_{side}",f"{name} · {side}","skeleton",region,loc+" · côté "+side,func,structure,detail,source,solve(related),"ligament "+aliases,ligament=True,color=IVORY)
    add("muscle_external_anal_sphincter","Sphincter externe de l'anus","muscles","Bassin / plancher pelvien","Autour de la fin du canal anal","Ferme le canal anal ; on peut le contracter volontairement.","Anneau de muscle strié.","Il entoure le sphincter interne, un muscle lisse involontaire qui n'est pas représenté ici.","23-5-the-small-and-large-intestines",["muscle_puborectalis_droit","muscle_puborectalis_gauche","rectum_organ"],FLOOR_ALIASES,muscle_region="trunk",muscle_zone="pelvicfloor")
    add("muscle_linea_alba","Ligne blanche","muscles","Abdomen musculaire","Milieu de l'abdomen, du sternum au pubis","Réunit les parois musculaires droite et gauche de l'abdomen.","Bande fibreuse formée par l'entrecroisement des aponévroses.","Ce n'est pas un muscle. Elle sépare les deux muscles droits de l'abdomen et peut s'élargir pendant la grossesse.",TRUNK,["rectus_droit","rectus_gauche","sternum"],"linea alba diastasis",muscle_region="trunk",muscle_zone="abdomen",color=IVORY)
    # Le coccyx vient du même fichier que le sacrum : il remplace l'ancienne forme schématique.
    note="Dans BodyParts3D, le sacrum et le coccyx forment une seule pièce. Ils sont séparés ici à l'endroit le plus étroit ; les deux faces planes de cette coupe ne sont pas anatomiques."
    idx["coccyx"].update(shapes=[],source_required=True,mesh_notes=note,structure="Os terminal du rachis, formé le plus souvent de quatre petites vertèbres soudées.")
    idx["sacrum"]["mesh_notes"]=note
    expansions["coccyx"]=("7-3-the-vertebral-column","Il s'articule avec la pointe du sacrum. L'élévateur de l'anus et le muscle coccygien s'y attachent en partie.")
    links["coccyx"]=["sacrum"]
    assert set(links)==set(receipt["structures"])
    for ident,targets in links.items():
        for target in targets:
            assert target in idx,(ident,target)
            for a,b in ((ident,target),(target,ident)):
                idx[a].setdefault("related",[])
                if b not in idx[a]["related"]: idx[a]["related"].append(b)
