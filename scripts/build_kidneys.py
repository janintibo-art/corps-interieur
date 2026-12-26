#!/usr/bin/env python3
"""Place l'intérieur des reins des atlas HuBMAP (homme et femme) dans les reins de l'application.

La capsule de l'atlas est amenée sur la surface du rein de l'application : repère commun (grand axe, côté du hile),
puis transformation affine et enfin déformation douce. Toutes les pièces internes suivent le même déplacement.

Usage : python3 scripts/build_kidneys.py <3d-vh-m-united.glb> <3d-vh-f-united.glb>
À lancer après build_female.py, build_ligaments.py, build_spinal_cord.py, build_ducts.py, build_heart.py et build_eyes.py.
"""
import json, re, sys
import numpy as np
import trimesh
from scipy.interpolate import RBFInterpolator
from scipy.spatial import cKDTree
from build_female import ROOT
from build_female_native import atlas, part, simplify
from build_ligaments import save

# pièce : (nœuds de l'atlas, nombre de triangles). Dans l'atlas homme, les pyramides droites n'ont pas de lettre de côté.
PIECES = {"cortex": ("outer_cortex_of_kidney_{0}", 9000), "columns": ("renal_column_{0}", 14000),
    "pyramids": ("renal_(pyramid|papilla)_{0}_[a-z]", 14000), "minor_calyces": ("minor_calyx_{0}_[a-z]", 8000),
    "major_calyces": ("major_calyx_{0}_[a-z]", 5000), "pelvis": ("renal_pelvis_{0}", 3000)}
GAP = .0005  # retrait des pyramides et des colonnes : dans l'atlas, les pièces voisines ont exactement la même surface
NOTE = "Pièce de l'atlas ajustée à la forme du rein de l'application."


def shrink(p, f):
    m = trimesh.Trimesh(p, f); m.merge_vertices(); n = np.asarray(m.vertex_normals); q = np.asarray(m.vertices)
    return q - GAP * n, np.asarray(m.faces)


def join(A, nodes, budget):
    P, F, at, whole = [], [], 0, sum(len(A[n][1]) for n in nodes)
    for n in nodes:
        p, f = np.asarray(A[n][0], float), np.asarray(A[n][1])
        if whole > budget and len(f) > 150: p, f = simplify(p, f, max(150, int(len(f) * budget / whole)))
        if "pyramid" in n or "column" in n: p, f = shrink(p, f)
        P.append(p); F.append(f + at); at += len(p)
    return np.concatenate(P), np.concatenate(F)


def sample(p, f, n):
    """Points et normales répartis sur la surface, toujours les mêmes d'un lancement à l'autre."""
    m = trimesh.Trimesh(p, f); q, i = trimesh.sample.sample_surface(m, n, seed=1)
    return np.asarray(q), np.asarray(m.face_normals[i])


def frame(q, hilum):
    """Centre et axes du rein : grand axe vers le haut, côté du hile, troisième axe."""
    c = q.mean(0); up = np.linalg.svd(q - c, full_matrices=False)[2][0]; up *= np.sign(up[1])
    side = hilum - c; side -= side @ up * up; side /= np.linalg.norm(side)
    return c, np.stack([up, side, np.cross(up, side)])


def fit(capsule, kidney, hilum_atlas, hilum_app):
    a, na = sample(*capsule, 6000); b, nb = sample(*kidney, 6000); (ca, Ra), (cb, Rb) = frame(a, hilum_atlas), frame(b, hilum_app)
    M = Rb.T @ np.diag([np.ptp((b - cb) @ Rb[k]) / np.ptp((a - ca) @ Ra[k]) for k in range(3)]) @ Ra; t = cb - M @ ca

    def pairs(p, n, reach):
        # Les parois internes du hile de la capsule n'ont pas de vis-à-vis : seules comptent les faces de même sens.
        d, i = cKDTree(b).query(p); e, j = cKDTree(p).query(b)
        k = (d < reach) & ((n * nb[i]).sum(1) > .5); l = (e < reach) & ((n[j] * nb).sum(1) > .5)
        return np.r_[np.where(k)[0], j[l]], np.r_[i[k], np.where(l)[0]]
    turn = lambda N, L: (lambda v: v / np.linalg.norm(v, axis=1)[:, None])(N @ np.linalg.inv(L))
    for step in range(80):
        i, j = pairs(a @ M.T + t, turn(na, M), .02 if step < 30 else .01)
        S = np.linalg.lstsq(np.c_[a[i], np.ones(len(i))], b[j], rcond=None)[0]; M, t = S[:3].T, S[3]
    p = a @ M.T + t; i, j = pairs(p, turn(na, M), .01)
    pick = np.random.default_rng(1).permutation(len(i))[:900]; warp = RBFInterpolator(p[i[pick]], b[j[pick]] - p[i[pick]], kernel="thin_plate_spline", smoothing=2e-3, degree=1)
    return lambda q: (lambda r: r + warp(r))(q @ M.T + t), np.linalg.svd(M)[1]


def main():
    female_path, male_path = ROOT / "data/female_manifest.json", ROOT / "data/hubmap_male_manifest.json"
    female, male = json.loads(female_path.read_text()), json.loads(male_path.read_text())
    for sex, source, parts in (("male", sys.argv[1], male["parts"]), ("female", sys.argv[2], female["parts"])):
        prefix = "VH_M_" if sex == "male" else "VH_F_"
        A = {k.removeprefix("VH_M_").removeprefix("VH_F_"): v for k, v in atlas(source).items()}
        for k in [k for k in A if re.fullmatch("renal_pyramid_[a-z]", k)]: A[k.replace("pyramid_", "pyramid_R_")] = A.pop(k)
        for side, letter in (("droit", "R"), ("gauche", "L")):
            kidney = part(f"kidney_{side}", sex)[:2]; vessel = part(f"renal_artery_{side}", sex)[0]; end = vessel[abs(vessel[:, 0]) > abs(vessel[:, 0]).max() - .012].mean(0)
            place, scales = fit(A[f"kidney_capsule_{letter}"][:2], kidney, np.asarray(A[f"hilum_of_kidney_{letter}"][0]).mean(0), end)
            q, _ = sample(*A[f"kidney_capsule_{letter}"][:2], 3000); gap = cKDTree(sample(*kidney, 40000)[0]).query(place(q))[0] * 1000
            print(sex, side, "échelles", scales.round(2), "écart capsule-rein : médiane %.1f mm, 90 %% %.1f mm" % (np.median(gap), np.percentile(gap, 90)))
            for key, (pattern, budget) in PIECES.items():
                nodes = sorted(k for k in A if re.fullmatch(pattern.format(letter), k)); p, f = join(A, nodes, budget); name = f"kidney_{key}_{side}"
                r = parts[name] = save(name, sex, place(p), f, nodes[0], NOTE); r["source_nodes"] = [prefix + (n.replace("pyramid_R_", "pyramid_") if sex == "male" else n) for n in nodes]
    for path, data in ((female_path, female), (male_path, male)): path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")


if __name__ == "__main__":
    main()
