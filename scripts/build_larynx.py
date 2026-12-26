#!/usr/bin/env python3
"""Place les cartilages et les muscles du larynx des atlas HuBMAP dans le cou de l'application.

Repères : le cartilage thyroïde (FMA55099) et le haut de la trachée (FMA7394, qui comprend le cricoïde), présents dans
l'application. Transformation affine puis déformation douce, la même pour toutes les pièces.
L'atlas féminin n'a pas les muscles du larynx : ceux de l'atlas masculin sont ajustés au larynx féminin.

Usage : python3 scripts/build_larynx.py <3d-vh-m-united.glb> <3d-vh-f-united.glb>
À lancer après build_female.py, build_ligaments.py, build_spinal_cord.py, build_ducts.py, build_heart.py, build_eyes.py et build_kidneys.py.
"""
import json, sys
import numpy as np
from scipy.interpolate import RBFInterpolator
from scipy.spatial import cKDTree
from build_female import ROOT
from build_female_native import atlas, part, simplify
from build_kidneys import sample
from build_ligaments import save

# pièce : (nœud de l'atlas ; {0} = lettre du côté, nombre de triangles)
CARTILAGES = {"cricoid": ("cricoid_cartilage", 3000), "epiglottis": ("epiglottic_cartilage", 3000), "arytenoid": ("arytenoid_cartilage_{0}", 2000), "corniculate": ("corniculate_cartilage_{0}", 800)}
MUSCLES = {"cricothyroid": ("cricothyroid_{0}", 2000), "posterior_cricoarytenoid": ("posterior_cricoarytenoid_{0}", 2200), "lateral_cricoarytenoid": ("lateral_cricoarytenoid_{0}", 1600),
    "thyroarytenoid": ("thyroarytenoid_{0}", 1400), "vocalis": ("vocalis", 1100), "interarytenoid": ("arytenoid", 2200), "thyroepiglottic": ("thyroepiglottideus", 1000)}
CRICOID = .15  # part haute de la trachée de l'application qui représente le cricoïde
NOTE = "Pièce de l'atlas placée d'après le cartilage thyroïde et le haut de la trachée de l'application."
ADAPTED = "Muscle de l'atlas masculin ajusté au larynx féminin : l'atlas féminin ne le contient pas."


def fit(A, sex):
    trachea, faces = part("trachea", sex)[:2]; c = trachea[faces].mean(1)[:, 1]; top = trachea[:, 1].max()
    pairs = [(sample(*A["thyroid_cartilage"][:2], 5000), sample(*part("laryngeal_cartilage", sex)[:2], 5000)),
        (sample(*A["cricoid_cartilage"][:2], 3000), sample(trachea, faces[c > top - CRICOID * np.ptp(trachea[:, 1])], 3000))]
    a, b = pairs[0][0][0], pairs[0][1][0]; s = np.ptp(b, axis=0) / np.ptp(a, axis=0); M = np.diag(s); t = (b.max(0) + b.min(0)) / 2 - M @ (a.max(0) + a.min(0)) / 2
    def match(reach):
        P, Q = [], []
        for (p, n), (q, m) in pairs:
            r = p @ M.T + t; n = n @ np.linalg.inv(M); n /= np.linalg.norm(n, axis=1)[:, None]
            d, i = cKDTree(q).query(r); e, j = cKDTree(r).query(q); k = (d < reach) & ((n * m[i]).sum(1) > .6); l = (e < reach) & ((n[j] * m).sum(1) > .6)
            P += [p[k], p[j[l]]]; Q += [q[i[k]], q[l]]
        return np.concatenate(P), np.concatenate(Q)
    for step in range(80):
        p, q = match(.012 if step < 30 else .006); S = np.linalg.lstsq(np.c_[p, np.ones(len(p))], q, rcond=None)[0]; M, t = S[:3].T, S[3]
    p, q = match(.005); p = p @ M.T + t; pick = np.random.default_rng(1).permutation(len(p))[:900]
    warp = RBFInterpolator(p[pick], q[pick] - p[pick], kernel="thin_plate_spline", smoothing=.02, degree=1); place = lambda x: (lambda r: r + warp(r))(np.asarray(x, float) @ M.T + t)
    for name, ((x, _), (y, _)) in zip(("thyroïde", "cricoïde"), pairs): print(sex, name, "écart médian %.1f mm, 90 %% %.1f mm" % tuple(np.percentile(cKDTree(place(x)).query(y)[0] * 1000, [50, 90])))
    print("  échelles", np.linalg.svd(M)[1].round(2), "volume %.2f" % np.linalg.det(M)); return place


def main():
    female_path, male_path = ROOT / "data/female_manifest.json", ROOT / "data/hubmap_male_manifest.json"
    female, male = json.loads(female_path.read_text()), json.loads(male_path.read_text())
    clean = lambda source: {k.removeprefix("VH_M_").removeprefix("VH_F_").replace("epiglotic", "epiglottic"): v for k, v in atlas(source).items()}
    man, woman = clean(sys.argv[1]), clean(sys.argv[2])
    for sex, A, pieces, parts, note in (("male", man, {**CARTILAGES, **MUSCLES}, male["parts"], NOTE), ("female", woman, CARTILAGES, female["parts"], NOTE), ("female", man, MUSCLES, female["parts"], ADAPTED)):
        place = fit(A, sex)
        for key, (node, budget) in pieces.items():
            for side, letter in ((("_droit", "R"), ("_gauche", "L")) if "{0}" in node else (("", ""),)):
                n = node.format(letter); p, f = place(A[n][0]), np.asarray(A[n][1])
                if len(f) > budget: p, f = simplify(p, f, budget)
                name = f"larynx_{key}{side}"; r = parts[name] = save(name, sex, p, f, n if sex == "male" or A is man else n.replace("epiglottic", "epiglotic"), note)
                if note == ADAPTED: r["origin"] = "male_atlas"; r["source_nodes"] = ["VH_M_" + n]
    for path, data in ((female_path, female), (male_path, male)): path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")


if __name__ == "__main__":
    main()
