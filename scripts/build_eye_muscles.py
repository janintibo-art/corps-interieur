#!/usr/bin/env python3
"""Place les six muscles qui bougent chaque œil (atlas HuBMAP, homme et femme) dans les orbites de l'application.

Le globe de l'application est plus grand que nature et son orbite est plus courte derrière lui : une seule échelle ne
suffit pas. Autour du globe, les muscles suivent la sclère, à la même échelle qu'elle (voir build_eyes.py). Derrière, ils
suivent le nerf optique, du globe jusqu'à l'entrée du canal optique, où ils s'attachent.

Usage : python3 scripts/build_eye_muscles.py <3d-vh-m-united.glb> <3d-vh-f-united.glb>
À lancer après build_eyes.py.
"""
import json, sys
import numpy as np
import trimesh
from scipy.interpolate import RBFInterpolator
from scipy.spatial import cKDTree
from build_female import ROOT
from build_female_native import atlas, part, simplify
from build_eyes import back, sphere
from build_ligaments import save

MUSCLES = {"rectus_superior": "superior_rectus", "rectus_inferior": "inferior_rectus", "rectus_medial": "medial_rectus", "rectus_lateral": "lateral_rectus",
    "oblique_superior": "superior_oblique", "oblique_inferior": "inferior_oblique"}
BONES = ["sphenoid", "frontal", "ethmoid"] + [f"{b}_{s}" for b in ("maxilla", "zygomatic", "lacrimal", "palatine") for s in ("droit", "gauche")]
BUDGET = 2500
OUTSIDE = .8  # épaisseur conservée hors du globe : l'orbite laisse peu de place
NOTE = "Pièce de l'atlas ajustée au globe oculaire et au nerf optique de l'application. Le globe est plus grand que nature, le muscle a donc été raccourci derrière lui."


def smooth(t): t = np.clip(t, 0, 1); return t * t * (3 - 2 * t)


def centres(p, step=.003):
    """Ligne centrale d'un nerf, tranche par tranche, d'arrière en avant : (z, x, y)."""
    k = np.floor(p[:, 2] / step); return np.array([p[k == i].mean(0)[[2, 0, 1]] for i in np.unique(k)])


def mapping(a, ra, nerve, apex, b, rb, target, end):
    """Déformation souple de l'orbite de l'atlas (globe a, ra ; nerf ; fond) vers celle de l'application, par points de repère."""
    scale = rb / ra; at = lambda line, z: np.stack([np.interp(z, line[:, 0], line[:, k]) for k in (1, 2)], 1)
    k = np.arange(300) + .5; turn, tilt = np.pi * (1 + 5 ** .5) * k, np.arccos(1 - 2 * k / 300); ball = np.c_[np.cos(turn) * np.sin(tilt), np.sin(turn) * np.sin(tilt), np.cos(tilt)]
    P, Q = [a + ball * ra], [b + ball * rb]; front = ball[ball[:, 2] > -.2]
    P.append(a + front * (ra + .006)); Q.append(b + front * (rb + .006 * OUTSIDE))  # l'orbite est étroite autour du globe
    ring = np.linspace(0, 2 * np.pi, 8, endpoint=False); ring = np.c_[np.cos(ring), np.sin(ring)]
    for depth in np.linspace(.15, 1.1, 8):  # anneaux autour du nerf optique, du globe au canal
        z, y = a[2] - ra - depth * (a[2] - ra - apex), b[2] - rb - depth * (b[2] - rb - end); size = scale + (1 - scale) * smooth(depth)
        for wide in (.002, .005): P.append(np.c_[at(nerve, [z]) + ring * wide, np.full(8, z)]); Q.append(np.c_[at(target, [y]) + ring * wide * size, np.full(8, y)])
    warp = RBFInterpolator(np.concatenate(P), np.concatenate(Q), kernel="thin_plate_spline", smoothing=1e-6, degree=1)
    def move(p):
        q = warp(p); d = q - b; rho = np.linalg.norm(d, axis=1); low = rb + np.minimum(np.linalg.norm(p - a, axis=1) - ra, .0002) * scale  # pas plus enfoncé dans la sclère que dans l'atlas
        rho_out = np.maximum(rho, low) + .0008 * (1 - smooth((rho - rb) / .006))  # le dessus du muscle reste au-dessus du blanc de l'œil
        return b + d * (rho_out / rho)[:, None]
    return move


def main():
    paths = [ROOT / "data/hubmap_male_manifest.json", ROOT / "data/female_manifest.json"]
    for sex, source, path in zip(("male", "female"), sys.argv[1:3], paths):
        data = json.loads(path.read_text()); A = {k.removeprefix("VH_M_").removeprefix("VH_F_"): v for k, v in atlas(source).items()}
        bones = cKDTree(np.concatenate([trimesh.sample.sample_surface(trimesh.Trimesh(*part(n, sex)[:2]), 20000, seed=1)[0] for n in BONES]))
        ends = []
        for side in ("droit", "gauche"):  # entrée du canal optique : le nerf y passe à moins de 1,5 mm de l'os
            line = centres(part("optic_nerve_" + side, sex)[0]); line = line[line[:, 0] < part("eye_sclera_" + side, sex)[0][:, 2].min()]; ends.append(line[bones.query(line[:, [1, 2, 0]])[0] < .0015][-1, 0])
        end = np.mean(ends)
        for side, sign in (("droit", -1), ("gauche", 1)):
            letter, word = next((l, w) for l, w in (("R", "right"), ("L", "left")) if np.sign(A["sclera_" + l][0][:, 0].mean()) == sign)
            shell = np.asarray(A["sclera_" + letter][0]); c, r = sphere(back(shell)); a, ra = sphere(back(shell[np.linalg.norm(shell - c, axis=1) > r]))
            eye = part("eye_sclera_" + side, sex)[0]; c, r = sphere(back(eye)); b, rb = sphere(back(eye[np.linalg.norm(eye - c, axis=1) > r]))
            shapes = {k: (np.asarray(A[f"{n}_extraocular_muscle_{letter}"][0], float), np.asarray(A[f"{n}_extraocular_muscle_{letter}"][1])) for k, n in MUSCLES.items()}
            nerve, target = centres(np.asarray(A[word + "_optic_nerve"][0])), centres(part("optic_nerve_" + side, sex)[0])
            apex = min(p[:, 2].min() for p, _ in shapes.values())
            move = mapping(a, ra, nerve, apex, b, rb, target, end); print(sex, side, "échelle %.2f, derrière le globe %.0f mm au lieu de %.0f" % (rb / ra, (b[2] - rb - end) * 1000, (a[2] - ra - apex) * 1000))
            for key, (p, f) in shapes.items():
                if len(f) > BUDGET: p, f = simplify(p, f, BUDGET)
                q = move(p); low = np.linalg.norm(p - a, axis=1).min() - ra, np.linalg.norm(q - b, axis=1).min() - rb
                print("  %-17s distance à la sclère %.1f mm (atlas %.1f), à l'os %.1f mm au plus près" % (key, low[1] * 1000, low[0] * 1000, bones.query(q)[0].min() * 1000))
                name = f"eye_muscle_{key}_{side}"; data["parts"][name] = save(name, sex, q, f, f"{MUSCLES[key]}_extraocular_muscle_{letter}", NOTE)
        path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    print("MUSCLES_OEIL_OK")


if __name__ == "__main__":
    main()
