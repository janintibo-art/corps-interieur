"""V22 : urètre, épididymes et vésicules séminales du modèle masculin."""
import json
from pathlib import Path
REPRO="27-1-anatomy-and-physiology-of-the-testicular-reproductive-system"
URINE="25-2-gross-anatomy-of-urine-transport"
NOTE="Maillage indépendant de la structure identifiée dans BodyParts3D."

def enrich_v22(parts,expansions,part):
    receipt=json.loads((Path(__file__).resolve().parents[1]/"data/bodyparts3d_v22_sources.json").read_text())
    idx={p["id"]:p for p in parts}; links={}
    def add(ident,name,system,loc,func,structure,detail,source,related,aliases):
        part(ident,name,system,"Bassin",loc,func,structure,[],source,"male")
        p=parts[-1]; p.update(source_required=True,mesh_notes=NOTE)
        p["aliases"]=aliases+" "+" ".join(receipt["files"][i]["name"] for i in receipt["structures"][ident])
        expansions[ident]=(source,detail); idx[ident]=p; links[ident]=related
    add("urethra_male","Urètre masculin","urinary","De la vessie à l'extrémité du pénis, à travers la prostate","Évacue l'urine ; chez l'homme, il conduit aussi le sperme.","Conduit unique, d'environ 20 cm chez l'homme adulte.",
        "Trajet : il traverse la prostate, puis le plancher du bassin, et parcourt enfin le pénis.\nContinence : un sphincter volontaire l'entoure sous la prostate.\nChez la femme, l'urètre est plus court, environ 4 cm, et ne conduit que l'urine. Il n'est pas représenté sur le modèle féminin, car la source ne le contient pas.",
        URINE,["bladder","prostate","seminal_vesicle_droit","seminal_vesicle_gauche"],"uretre canal urinaire miction urine")
    for side in ("droit","gauche"):
        fem="droite" if side=="droit" else "gauche"
        add(f"epididymis_{side}",f"Épididyme {side}","reproductive",f"En arrière du testicule, côté {side}","Les spermatozoïdes y finissent leur maturation et y sont stockés.","Long tube très replié, coiffant le testicule.",
            "Déplié, ce tube mesurerait plusieurs mètres. Il se prolonge par le conduit déférent, qui rejoint la région de la prostate et n'est pas représenté ici.",
            REPRO,[f"testis_{side}"],"epididyme spermatozoides testicule")
        add(f"seminal_vesicle_{side}",f"Vésicule séminale {fem}","reproductive",f"Derrière la vessie et au-dessus de la prostate, côté {side}","Produit une grande partie du liquide séminal.","Glande allongée, de forme bosselée.",
            "Son liquide contient du fructose, une source d'énergie pour les spermatozoïdes. Son conduit rejoint le conduit déférent pour former le conduit éjaculateur, qui traverse la prostate ; ces conduits ne sont pas représentés ici.",
            REPRO,["prostate","bladder","rectum_organ"],"vesicule seminale glande sperme")
    assert set(links)==set(receipt["structures"])
    for ident,targets in links.items():
        for target in targets:
            for a,b in ((ident,target),(target,ident)):
                idx[a].setdefault("related",[])
                if b not in idx[a]["related"]: idx[a]["related"].append(b)
