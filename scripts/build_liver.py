#!/usr/bin/env python3
"""Divise le foie de l'application en huit segments et place les voies biliaires et les veines des atlas HuBMAP.

Segments : l'atlas (CC BY 4.0) donne leur dessin à la surface du foie. Il est ajusté au foie de BodyParts3D (FMA7197,
CC BY-SA 2.1 JP), puis prolongé jusqu'au hile, comme pour les poumons (voir build_lungs.py).
Conduits et veines : une seule déformation, qui amène le foie, la vésicule biliaire et le pancréas de l'atlas sur ceux
de l'application.

Usage : python3 scripts/build_liver.py <3d-vh-m-united.glb> <3d-vh-f-united.glb>
À lancer après build_female.py et build_lungs.py.
"""
import json, sys
import numpy as np
import trimesh
from scipy.interpolate import RBFInterpolator
from scipy.spatial import cKDTree
from build_female import ROOT
from build_female_native import atlas, part, simplify
from build_kidneys import sample
from build_ligaments import save
from build_lungs import fit, split

# Segment de Couinaud : nœuds de l'atlas. Dans l'atlas féminin, le segment II porte le nom du segment IV.
SEGMENTS = {
    "male": [["caudate_lobe_of_liver"], ["left_posterolateral_segment"], ["left_anterolateral_segment"], ["left_superiomedial_segment", "left_inferomedial_segment", "quadrate_lobe_of_liver"],
        ["right_anteroinferior_segment"], ["right_posteroinferior_segment"], ["right_posterosuperior_segment"], ["right_anterosuperior_segment"]],
    "female": [["caudate_lobe"], ["left_superomedial_segment"], ["left_anterolateral_segment"], ["left_superomedial_segment1", "left_inferomedial_segment", "quadrate_lobe"],
        ["right_anteroinferior_segment"], ["right_posteroinferior_segment"], ["right_posterosuperior_segment"], ["right_anterosuperior_segment"]]}
TUBES = {"bile_duct_hepatic_right": ["right_hepatic_duct"], "bile_duct_hepatic_left": ["left_hepatic_duct"], "bile_duct_hepatic_common": ["common_hepatic_duct"], "bile_duct_cystic": ["cystic_duct"],
    "bile_duct_common": ["common_bile_duct", "hepatopancreatic_ampulla"], "pancreatic_duct_main": ["ventral_pancreatic_duct"], "pancreatic_duct_accessory": ["dorsal_pancreatic_duct"],
    "portal_vein": ["portal_vein|hepatic_portal_vein", "left_branch_of_portal_vein", "right_branch_of_portal_vein"],
    "hepatic_vein_right": ["right_hepatic_vein"], "hepatic_vein_middle": ["middle_hepatic_vein"], "hepatic_vein_left": ["left_hepatic_vein"]}
PANCREAS = ["head_of_pancreas", "neck_of_pancreas", "body_of_pancreas", "tail_of_pancreas"]
SEGMENT_NOTE = "Foie de BodyParts3D divisé d'après le dessin des segments de l'atlas HuBMAP, %s ; les limites internes sont approchées."
TUBE_NOTE = "Pièce de l'atlas placée d'après le foie, la vésicule biliaire et le pancréas de l'application."


def join(A, nodes):
    P, F, at = [], [], 0
    for n in nodes: p, f = np.asarray(A[n][0], float), np.asarray(A[n][1]); P.append(p); F.append(f + at); at += len(p)
    return np.concatenate(P), np.concatenate(F)


def main():
    source = json.loads((ROOT / "data/bodyparts3d_manifest.json").read_text())["parts"]["liver"]; paths = {k: ROOT / f"data/{k}_manifest.json" for k in ("female", "hubmap_male")}
    female, male = (json.loads(p.read_text()) for p in paths.values()); derived = {"dataset": "BodyParts3D 3.0", "license": "CC BY-SA 2.1 Japan", "segments": "HuBMAP 3D Reference Organ Set v1.5, CC BY 4.0", "parts": {}}
    for sex, path, cut, tubes in (("male", sys.argv[1], derived["parts"], male["parts"]), ("female", sys.argv[2], female["parts"], female["parts"])):
        A = {k.removeprefix("VH_M_").removeprefix("VH_F_"): v for k, v in atlas(path).items()}; prefix = "VH_M_" if sex == "male" else "VH_F_"
        # Repères communs aux deux corps : trois organes, chacun ajusté séparément.
        P, Q = [], []
        for nodes, organ, count in ((sum(SEGMENTS[sex], []), "liver", 900), (["gallbladder"], "gallbladder", 250), (PANCREAS, "pancreas", 350)):
            a, na = sample(*join(A, nodes), 5000); b, nb = sample(*part(organ, sex)[:2], 5000); r = fit(a, na, b, nb); near, i = cKDTree(b).query(r); print(sex, organ, "écart médian %.1f mm, 90 %% %.1f mm" % tuple(np.percentile(near * 1000, [50, 90])))
            pick = np.random.default_rng(1).permutation(len(a))[:count]; P.append(a[pick]); Q.append(r[pick])
        P, Q = np.concatenate(P), np.concatenate(Q); warp = RBFInterpolator(P, Q, kernel="thin_plate_spline", smoothing=.002, degree=1); print("  reste de la déformation commune : %.1f mm" % (np.median(np.linalg.norm(warp(P) - Q, axis=1)) * 1000))
        entry = warp(np.asarray(A["porta_hepatis"][0], float)).mean(0)
        pieces, gap, volume = split(part("liver", sex)[:2], [join(A, n) for n in SEGMENTS[sex]], entry); print("  foie %.0f ml :" % (volume * 1e6), ", ".join("%d %.0f" % (k + 1, x[2] * 1e6) for k, x in enumerate(pieces)))
        for k, ((p, f, _), nodes) in enumerate(zip(pieces, SEGMENTS[sex])):
            r = cut[f"liver_segment_{k + 1}"] = save(f"liver_segment_{k + 1}", sex, *simplify(p, f, 4500), "", SEGMENT_NOTE % ("femme" if sex == "female" else "homme")); r.update(origin="derived", fma=source["fma"], sha256_stl=source["sha256_stl"], source_nodes=[prefix + n for n in nodes])
        for name, nodes in TUBES.items():
            nodes = [next(k for k in n.split("|") if k in A) for n in nodes]; p, f = join(A, nodes)
            if len(f) > 4000: p, f = simplify(p, f, 4000)
            r = tubes[name] = save(name, sex, warp(p), f, nodes[0], TUBE_NOTE); r["source_nodes"] = [prefix + n for n in nodes]
    for path, data in ((paths["female"], female), (paths["hubmap_male"], male), (ROOT / "data/liver_v29_manifest.json", derived)): path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    print("FOIE_OK")


if __name__ == "__main__":
    main()
