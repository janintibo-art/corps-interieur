#!/usr/bin/env python3
"""Place l'intérieur des yeux des atlas HuBMAP (homme et femme) dans les globes oculaires de l'application.

Une seule échelle par œil : le centre et le rayon de la sclère de l'atlas rejoignent ceux du globe de BodyParts3D,
qui est plus grand que nature. Dans les deux sources le regard est droit devant, il n'y a donc pas de rotation.

Usage : python3 scripts/build_eyes.py <3d-vh-m-united.glb> <3d-vh-f-united.glb>
À lancer après build_female.py, build_ligaments.py, build_spinal_cord.py, build_ducts.py et build_heart.py.
"""
import json, sys
import numpy as np
import trimesh
from build_female import ROOT
from build_female_native import atlas, part, simplify
from build_ligaments import save

# pièce de l'application : (nœud de l'atlas, nombre de triangles). Choroïde et rétine se touchent presque : elles restent entières.
PIECES = {"sclera": ("sclera", 7000), "cornea": ("cornea", 2000), "choroid": ("optic_choroid", 12100), "retina": ("retina", 10778),
    "macula": ("macula_lutea", 800), "optic_disc": ("optic_disc", 2000), "vitreous": ("vitreous_humor", 2500), "lens": ("lens", 1684),
    "iris": ("iris", 6000), "ciliary_body": ("ciliary_body", 5000), "zonule": ("suspensory_ligament_of_lens", 10456)}
# Anneau blanc entre la cornée et la sclère : il est joint à la sclère.
RIM = "corneo_scleral_junction"
NOTE = "Pièce de l'atlas mise à l'échelle du globe oculaire de l'application, qui est plus grand que nature."


def sphere(p):
    """Centre et rayon de la sphère la plus proche des points (moindres carrés)."""
    q = np.linalg.lstsq(np.c_[2 * p, np.ones(len(p))], (p ** 2).sum(1), rcond=None)[0]
    return q[:3], np.sqrt(q[3] + q[:3] @ q[:3])


def back(p):
    """Points de la moitié arrière du globe, là où il est rond dans les deux sources."""
    return p[p[:, 2] < p[:, 2].min() + .55 * np.ptp(p[:, 2])]


def main():
    female_path, male_path = ROOT / "data/female_manifest.json", ROOT / "data/hubmap_male_manifest.json"
    female, male = json.loads(female_path.read_text()), json.loads(male_path.read_text())
    for sex, source, parts in (("male", sys.argv[1], male["parts"]), ("female", sys.argv[2], female["parts"])):
        A = {k.removeprefix("VH_M_").removeprefix("VH_F_"): v for k, v in atlas(source).items()}
        globes = [np.asarray(c.vertices) for c in trimesh.Trimesh(*part("eyeballs", sex)[:2]).split(only_watertight=False) if len(c.faces) > 200]
        for side, sign in (("droit", -1), ("gauche", 1)):
            globe = next(p for p in globes if np.sign(p[:, 0].mean()) == sign)
            letter = next(s for s in "RL" if np.sign(A["sclera_" + s][0][:, 0].mean()) == sign)
            shell = np.asarray(A["sclera_" + letter][0]); outer = shell[np.linalg.norm(shell - sphere(back(shell))[0], axis=1) > sphere(back(shell))[1]]
            (a, ra), (b, rb) = sphere(back(outer)), sphere(back(globe)); scale = rb / ra
            print(sex, side, "atlas", letter, "échelle %.3f, rayon %.1f mm" % (scale, rb * 1000))
            for key, (node, budget) in PIECES.items():
                p, f = A[f"{node}_{letter}"][:2]; p, f = np.asarray(p, float), np.asarray(f)
                if len(f) > budget: p, f = simplify(p, f, budget)
                if key == "sclera":
                    q, g = simplify(np.asarray(A[f"{RIM}_{letter}"][0], float), np.asarray(A[f"{RIM}_{letter}"][1]), 2000)
                    p, f = np.concatenate([p, q]), np.concatenate([f, g + len(p)])
                name = f"eye_{key}_{side}"; parts[name] = save(name, sex, (p - a) * scale + b, f, f"{node}_{letter}", NOTE)
                if key == "sclera": parts[name]["source_nodes"].append(("VH_M_" if sex == "male" else "VH_F_") + f"{RIM}_{letter}")
    for path, data in ((female_path, female), (male_path, male)): path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")


if __name__ == "__main__":
    main()
