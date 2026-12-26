"""V21 : moelle épinière réelle et ses segments. Territoires cutanés et muscles repères : usage clinique courant."""
import json
from pathlib import Path
CNS="13-2-the-central-nervous-system"
PNS="13-4-the-peripheral-nervous-system"
PARTS={"c":("cervical","cervicaux","Cou",("#e0b972","#c9994a")),"t":("thoracique","thoraciques","Thorax",("#8fc1a9","#6aa58a")),"l":("lombaire","lombaires","Abdomen",("#8fb3dd","#6b93c4")),"s":("sacré","sacrés","Abdomen",("#d59ab5","#bb7998"))}
# segment : rôle moteur, zone de peau
ROLES={
"c1":("Commande surtout de petits muscles entre le crâne et les premières vertèbres.","Il n'a le plus souvent pas de zone de peau propre."),
"c2":("Participe aux mouvements de la tête.","Zone de peau repère : l'arrière de la tête."),
"c3":("Participe aux mouvements du cou et, avec C4 et C5, au diaphragme.","Zone de peau repère : le côté du cou et le creux au-dessus de la clavicule."),
"c4":("Principal niveau du nerf phrénique, qui commande le diaphragme.","Zone de peau repère : le haut de l'épaule."),
"c5":("Commande notamment la flexion du coude et l'écartement du bras.","Zone de peau repère : la face externe du bras."),
"c6":("Commande notamment l'extension du poignet.","Zone de peau repère : le pouce."),
"c7":("Commande notamment l'extension du coude.","Zone de peau repère : le majeur."),
"c8":("Commande notamment la flexion des doigts.","Zone de peau repère : le petit doigt. Il y a huit segments cervicaux pour sept vertèbres cervicales."),
"t1":("Commande notamment l'écartement des doigts.","Zone de peau repère : la face interne du coude."),
"t2":("Commande des muscles entre les côtes.","Zone de peau repère : le creux de l'aisselle."),
"t3":("Commande des muscles entre les côtes.","Zone de peau repère : une bande autour du haut de la poitrine."),
"t4":("Commande des muscles entre les côtes.","Zone de peau repère : la hauteur des mamelons."),
"t5":("Commande des muscles entre les côtes.","Zone de peau repère : une bande entre les mamelons et la pointe du sternum."),
"t6":("Commande des muscles entre les côtes.","Zone de peau repère : la hauteur de la pointe du sternum."),
"t7":("Commande des muscles entre les côtes et de la paroi abdominale.","Zone de peau repère : une bande sous la pointe du sternum."),
"t8":("Commande des muscles entre les côtes et de la paroi abdominale.","Zone de peau repère : une bande entre la pointe du sternum et le nombril."),
"t9":("Commande des muscles entre les côtes et de la paroi abdominale.","Zone de peau repère : une bande juste au-dessus du nombril."),
"t10":("Commande des muscles entre les côtes et de la paroi abdominale.","Zone de peau repère : la hauteur du nombril."),
"t11":("Commande des muscles entre les côtes et de la paroi abdominale.","Zone de peau repère : une bande sous le nombril."),
"t12":("Commande des muscles de la paroi abdominale.","Zone de peau repère : le pli de l'aine, en son milieu."),
"l1":("Participe à la commande du bas de la paroi abdominale.","Zone de peau repère : le haut de la cuisse, sous l'aine."),
"l2":("Commande notamment la flexion de la hanche.","Zone de peau repère : le milieu de l'avant de la cuisse."),
"l3":("Commande notamment l'extension du genou.","Zone de peau repère : la face interne du genou."),
"l4":("Commande notamment le relèvement du pied et participe au réflexe du genou.","Zone de peau repère : la cheville, côté interne."),
"l5":("Commande notamment l'extension du gros orteil.","Zone de peau repère : le dessus du pied."),
"s1":("Commande notamment l'abaissement du pied et participe au réflexe de la cheville.","Zone de peau repère : le bord externe du talon."),
"s2":("Participe à la flexion des orteils et, avec S3 et S4, à la commande de la vessie et du rectum.","Zone de peau repère : le creux derrière le genou."),
"s3":("Participe à la commande de la vessie, du rectum et des organes génitaux.","Zone de peau repère : le bas de la fesse, sur l'ischion."),
"s4":("Participe à la commande du plancher pelvien et du sphincter externe de l'anus.","Zone de peau repère : le pourtour de l'anus, avec S5."),
"s5":("Dernier segment sacré, tout en bas de la moelle.","Zone de peau repère : le pourtour de l'anus, avec S4."),
}

def enrich_v21(parts,expansions,part):
    levels=json.loads((Path(__file__).resolve().parents[1]/"data/cord_levels_v21.json").read_text())["male"]
    idx={p["id"]:p for p in parts}; order=list(ROLES); links={}
    p=idx["spinal"]; p.update(shapes=[],source_required=True,location="Canal vertébral, du bas du crâne à la première ou deuxième vertèbre lombaire",
        aliases=p.get("aliases","")+" segments cône terminal médullaire")
    source,detail=expansions["spinal"]
    expansions["spinal"]=(source,detail+"\nLongueur : chez l'adulte, elle est plus courte que la colonne et s'arrête le plus souvent en face de L1 ou L2. Plus bas, le canal contient les racines nerveuses, qui ne sont pas représentées ici.\nSegments : la région Moelle épinière · segments les montre un par un.")
    for n,seg in enumerate(order):
        adjective,plural,region,colors=PARTS[seg[0]]; number=seg[1:]; ident="cord_"+seg; motor,skin=ROLES[seg]
        part(ident,f"Segment {adjective} {seg.upper()} de la moelle","nervous",region,f"Canal vertébral, en face de la vertèbre {levels[seg].upper()} sur ce modèle",motor,"Tranche de moelle d'où part une paire de nerfs spinaux.",[],PNS,"both")
        parts[-1].update(source_required=True,detail_only=True,study_group="cord",color=colors[n%2],aliases=f"moelle épinière spinale segment {seg} nerf spinal dermatome myotome {plural}")
        text=skin+" Les limites varient d'une personne à l'autre et les zones voisines se recouvrent."
        if seg[0]=="s": text+=" Les segments sacrés se trouvent bien au-dessus du sacrum, car la colonne grandit plus que la moelle."
        elif levels[seg]!=seg and seg!="c8": text+=" Ce segment se trouve plus haut que la vertèbre du même nom, car la colonne grandit plus que la moelle."
        if seg=="s5": text+=" L'atlas féminin ne fournit pas ce segment : il n'est affiché que chez l'homme."
        expansions[ident]=(PNS,text); idx[ident]=parts[-1]
        links[ident]=["spinal",levels[seg]]+(["cord_"+order[n-1]] if n else [])
    links["cord_c4"].append("muscle_diaphragm"); links["cord_s4"].append("muscle_external_anal_sphincter")
    for ident,targets in links.items():
        for target in targets:
            assert target in idx,(ident,target)
            for a,b in ((ident,target),(target,ident)):
                idx[a].setdefault("related",[])
                if b not in idx[a]["related"]: idx[a]["related"].append(b)
