#!/usr/bin/env python3
"""Ajoute les lobes du thymus, les amygdales palatines et un ganglion lymphatique ouvert, homme et femme.

Thymus : les deux lobes de BodyParts3D (FMA71194, FMA71195) sont réunis dans l'application ; ils sont rendus séparés.
Amygdales : pièces des atlas HuBMAP, mises entre l'os hyoïde et le palais, derrière celui-ci, contre le muscle
ptérygoïdien médial. Elles sont réduites, car cet espace est moins haut dans l'application que dans l'atlas.
Ganglion : pièces des atlas HuBMAP, en grandeur réelle, à l'endroit le plus dégagé entre la colonne et les anses grêles.

Usage : python3 scripts/build_lymphatic.py <3d-vh-m-united.glb> <3d-vh-f-united.glb>
À lancer après build_female.py et build_digestive.py.
"""
import json, sys
import numpy as np
import trimesh
from scipy.spatial import cKDTree
from build_digestive import weld
from build_female import ROOT
from build_female_native import atlas, part, simplify
from build_ligaments import save

NODE = {"capsule": ("Yao_capsule_of_lymph_node", 6000), "medulla": ("Yao_medulla_of_lymph_node", 20000), "afferent": ("Yao_afferent_lymphatic_vessel", 2500), "efferent": ("Yao_efferent_lymph_node", 2500)}
AROUND = ["jejunum", "ileum", "duodenum_horizontal", "duodenum_ascending", "aorta", "vena_cava", "l2", "l3", "l4", "disc_l2", "disc_l3", "pancreas"]
TONSIL_NOTE = "Pièce de l'atlas réduite et placée entre l'os hyoïde et le palais de l'application."
NODE_NOTE = "Pièce de l'atlas en grandeur réelle. Sa place dans l'abdomen est un choix de l'application : il existe des centaines de ganglions."


def cloud(names, sex, count=20000):
    return cKDTree(np.concatenate([trimesh.sample.sample_surface(trimesh.Trimesh(*part(n, sex)[:2]), count, seed=1)[0] for n in names]))


def main():
    source = json.loads((ROOT / "data/bodyparts3d_manifest.json").read_text())["parts"]["thymus"]; paths = [ROOT / "data/hubmap_male_manifest.json", ROOT / "data/female_manifest.json"]
    male, female = (json.loads(p.read_text()) for p in paths); derived = {"dataset": "BodyParts3D 3.0", "license": "CC BY-SA 2.1 Japan", "parts": {}}
    (p, f), (q, g) = (part("thymus", s)[:2] for s in ("male", "female")); assert np.array_equal(f, g); half = len(f) // 2
    for side, fma, faces in (("droit", "FMA71194", f[:half]), ("gauche", "FMA71195", f[half:])):
        points, h = weld(p, q, faces)
        for sex, x, out in zip(("male", "female"), points, (derived["parts"], female["parts"])):
            r = out["thymus_lobe_" + side] = save("thymus_lobe_" + side, sex, x, h, "", "Lobe du thymus de BodyParts3D, déjà séparé dans la source."); del r["source_nodes"]; r.update(origin="derived", fma=[fma], sha256_stl={fma: source["sha256_stl"][fma]})
    for sex, path, out in (("male", sys.argv[1], male["parts"]), ("female", sys.argv[2], female["parts"])):
        A = {k.removeprefix("VH_M_").removeprefix("VH_F_"): v for k, v in atlas(path).items()}
        floor = part("hyoid", sex)[0][:, 1].max()
        for side, letter, sign in (("droit", "R", -1), ("gauche", "L", 1)):
            p, f = np.asarray(A["palatine_tonsil_" + letter][0], float), np.asarray(A["palatine_tonsil_" + letter][1]); palate = part("palatine_" + side, sex)[0]; roof = palate[:, 1].min()
            low, high = p.min(0), p.max(0); scale = .62 * (roof - floor) / (high[1] - low[1]); p, f = simplify(p, f, 4000); q = (p - (low + high) / 2) * scale
            q += [0, floor + .62 * (roof - floor), palate[:, 2].min() - q[:, 2].max() * .3]; wall = cloud(["muscle_medial_pterygoid_" + side, "mandible", "palatine_" + side], sex)
            for x in np.arange(.022, .004, -.0005):  # du dehors vers le dedans, jusqu'à dégager le muscle et l'os
                if wall.query(q + [sign * x, 0, 0])[0].min() > .001 and (sign * (q[:, 0] + sign * x)).max() < .021: break
            q[:, 0] += sign * x; print(sex, side, "amygdale : échelle %.2f, à %.1f mm du milieu, dégagement %.1f mm" % (scale, x * 1000, wall.query(q)[0].min() * 1000))
            out["tonsil_palatine_" + side] = save("tonsil_palatine_" + side, sex, q, f, "palatine_tonsil_" + letter, TONSIL_NOTE)
        shapes = {k: (np.asarray(A[n][0], float), np.asarray(A[n][1])) for k, (n, _) in NODE.items()}; whole = np.concatenate([p for p, _ in shapes.values()]); middle = (whole.min(0) + whole.max(0)) / 2
        shell = shapes["capsule"][0][::25] - middle; spine = part("l3", sex)[0]; busy = cloud(AROUND, sex)
        grid = np.stack(np.meshgrid(np.arange(-.03, .031, .003), np.arange(spine[:, 1].min() - .03, spine[:, 1].max() + .02, .003), np.arange(spine[:, 2].max() + .01, spine[:, 2].max() + .05, .003)), -1).reshape(-1, 3)
        room = np.array([busy.query(shell + c)[0].min() for c in grid]); best = grid[room.argmax()]; print(sex, "ganglion en", (best * 1000).round(), "dégagement %.1f mm" % (room.max() * 1000))
        for key, (node, budget) in NODE.items():
            p, f = shapes[key]; p, f = simplify(p, f, budget) if len(f) > budget else (p, f)
            out["lymph_node_" + key] = save("lymph_node_" + key, sex, p - middle + best, f, node, NODE_NOTE)
    for path, data in ((paths[0], male), (paths[1], female), (ROOT / "data/lymphatic_v32_manifest.json", derived)): path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    print("LYMPHATIQUE_OK")


if __name__ == "__main__":
    main()
