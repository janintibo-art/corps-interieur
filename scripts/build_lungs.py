#!/usr/bin/env python3
"""Découpe les poumons de l'application en lobes et en segments, et l'arbre bronchique par lobe, pour les deux corps.

Lobes : pièces séparées de BodyParts3D (CC BY-SA 2.1 JP), réunies jusqu'ici dans chaque poumon.
Segments : l'atlas HuBMAP (CC BY 4.0) ne donne que leur dessin à la surface. Chaque lobe de l'atlas est ajusté au lobe de
l'application, puis ce dessin est prolongé vers l'entrée de la bronche : un segment est une pyramide dont la pointe est au hile.
Bronches : chaque face de l'arbre bronchique va au lobe qui la contient ; le reste forme les bronches principales.

Usage : python3 scripts/build_lungs.py <3d-vh-m-united.glb> <3d-vh-f-united.glb>
À lancer après build_female.py et build_larynx.py.
"""
import json, re, sys
import numpy as np
import trimesh
from scipy import ndimage as nd
from scipy.interpolate import RBFInterpolator
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
import build_heart
from build_female import ROOT
from build_female_native import atlas, part, simplify
from build_kidneys import sample
from build_ligaments import save

STEP = build_heart.STEP = .002
LOBES = {("upper", "droit"): "FMA7333", ("middle", "droit"): "FMA7383", ("lower", "droit"): "FMA7337", ("upper", "gauche"): "FMA7370", ("lower", "gauche"): "FMA7371"}
BASAL = {"superior": "superior", "basal_medial": "medial_basal", "basal_anterior": "anterior_basal", "basal_lateral": "lateral_basal", "basal_posterior": "pos\\w+_basal"}
SEGMENTS = {("upper", "droit"): {"apical": "apical", "posterior": "posterior", "anterior": "anterior"}, ("middle", "droit"): {"lateral": "lateral", "medial": "medial"}, ("lower", "droit"): BASAL,
    ("upper", "gauche"): {"apical": "apical", "posterior": "posterior", "anterior": "anterior", "lingular_superior": "lingula_superior", "lingular_inferior": "lingula_inferior"}, ("lower", "gauche"): BASAL}
LOBE_NOTE = "Lobe séparé de la source."
SEGMENT_NOTE = "Lobe de BodyParts3D divisé d'après le dessin des segments de l'atlas HuBMAP, %s ; les limites internes sont approchées."
BRONCHI_NOTE = "Partie de l'arbre bronchique de BodyParts3D, découpée selon les lobes."


def compact(p, f):
    k, i = np.unique(f, return_inverse=True); return p[k], i.reshape(-1, 3)


def shells(p, f):
    """Morceaux séparés d'un maillage, y compris quand les sommets sont dupliqués."""
    m = trimesh.Trimesh(p, f); return [(np.asarray(c.vertices), np.asarray(c.faces)) for c in m.split(only_watertight=False)]


def lobes(sex):
    """Lobes de l'application. Position relative dans le poumon : lobe supérieur, moyen (à droite) et inférieur."""
    out = {}
    for side in ("droit", "gauche"):
        whole = shells(*part("lung_" + side, sex)[:2]); big = sorted(whole, key=lambda c: -len(c[1]))[:3 if side == "droit" else 2]
        y = [c[0][:, 1].mean() for c in big]; order = np.argsort(y); names = ("lower", "middle", "upper") if side == "droit" else ("lower", "upper")
        if side == "droit":  # le lobe moyen est le plus petit et le plus en avant
            mid = int(np.argmin([np.prod(np.ptp(c[0], axis=0)) for c in big])); order = [i for i in order if i != mid]; order.insert(1, mid)
        # Les miettes de quelques triangles, sans volume, sont laissées de côté.
        for name, i in zip(names, order): out[name, side] = big[i]
    return out


def fit(a, na, b, nb):
    """Place les points a sur la surface b : boîte englobante, transformation affine, puis déformation douce."""
    s = np.ptp(b, axis=0) / np.ptp(a, axis=0); M = np.diag(s); t = (b.max(0) + b.min(0)) / 2 - M @ (a.max(0) + a.min(0)) / 2
    def match(r, L, reach):
        n = na @ np.linalg.inv(L); n /= np.linalg.norm(n, axis=1)[:, None]
        d, i = cKDTree(b).query(r); e, j = cKDTree(r).query(b); k = (d < reach) & ((n * nb[i]).sum(1) > .4); l = (e < reach) & ((n[j] * nb).sum(1) > .4)
        return np.r_[np.where(k)[0], j[l]], np.r_[i[k], np.where(l)[0]]
    for step in range(50):
        i, j = match(a @ M.T + t, M, .05 if step < 20 else .03); S = np.linalg.lstsq(np.c_[a[i], np.ones(len(i))], b[j], rcond=None)[0]; M, t = S[:3].T, S[3]
    r = a @ M.T + t
    for reach in (.03, .02):
        i, j = match(r, M, reach); pick = np.random.default_rng(1).permutation(len(i))[:700]
        warp = RBFInterpolator(r[i[pick]], b[j[pick]] - r[i[pick]], kernel="thin_plate_spline", smoothing=.05, degree=1); r = r + warp(r)
    return r


def split(lobe, patches, entry):
    """Volume du lobe partagé entre ses segments."""
    p, f = lobe; low = p.min(0) - 5 * STEP; shape = tuple(np.ceil((p.max(0) + 5 * STEP - low) / STEP).astype(int)); solid = build_heart.voxels(p, f, low, shape)
    b, nb = sample(p, f, 9000); A, N, L = [], [], []
    for k, (q, g) in enumerate(patches): s, n = sample(np.asarray(q, float), np.asarray(g), max(400, int(9000 * trimesh.Trimesh(q, g).area / sum(trimesh.Trimesh(*x).area for x in patches)))); A.append(s); N.append(n); L.append(np.full(len(s), k))
    a, na, own = np.concatenate(A), np.concatenate(N), np.concatenate(L); placed = fit(a, na, b, nb); gap = cKDTree(b).query(placed)[0] * 1000
    # Dessin reporté sur la surface du lobe, vote des voisins.
    i = cKDTree(placed).query(b, k=9)[1]; votes = np.stack([(own[i] == k).sum(1) for k in range(len(patches))]); label = votes.argmax(0)
    def polar(x): d = x - entry; r = np.linalg.norm(d, axis=1) + 1e-6; return np.c_[d / r[:, None], .25 * np.log(r)]
    cells = np.argwhere(solid); i = cKDTree(polar(b)).query(polar(low + (cells + .5) * STEP), k=7)[1]
    votes = np.stack([(label[i] == k).sum(1) for k in range(len(patches))]); owner = np.full(shape, -1); owner[tuple(cells.T)] = votes.argmax(0)
    near = nd.distance_transform_edt(owner < 0, return_distances=False, return_indices=True); full = owner[tuple(near)]
    score = np.stack([nd.gaussian_filter((full == k).astype(np.float32), 2.6) for k in range(len(patches))])
    skin = np.where(solid, nd.distance_transform_edt(solid) - .5, .5 - nd.distance_transform_edt(~solid)).astype(np.float32); surface = cKDTree(b); out = []
    for k in range(len(patches)):
        field = np.minimum(skin, (score[k] - np.delete(score, k, 0).max(0)) * 4 - .2); q, g, _, _ = marching_cubes(np.pad(field, 1, constant_values=-1), 0); q = low + (q - .5) * STEP
        m = trimesh.Trimesh(q, g[:, ::-1]); m = max(m.split(only_watertight=False), key=lambda x: len(x.faces)); trimesh.smoothing.filter_taubin(m, iterations=8)
        if m.volume < 0: m.invert()
        # La face externe revient exactement sur la surface du lobe.
        v = np.asarray(m.vertices).copy(); d, i = surface.query(v); push = ((b[i] - v) * nb[i]).sum(1); facing = np.clip(((np.asarray(m.vertex_normals) * nb[i]).sum(1) - .2) / .6, 0, 1); v += (push * facing * ((d < 2.5 * STEP) & (abs(push) < 1.5 * STEP)))[:, None] * nb[i]
        out.append((v, np.asarray(m.faces), m.volume))
    return out, gap, solid.sum() * STEP ** 3


def inside(points, lobe):
    p, f = lobe; low = p.min(0) - 3 * STEP; shape = tuple(np.ceil((p.max(0) + 3 * STEP - low) / STEP).astype(int)); solid = build_heart.voxels(p, f, low, shape)
    i = np.floor((points - low) / STEP).astype(int); ok = ((i >= 0) & (i < shape)).all(1); out = np.zeros(len(points), bool); out[ok] = solid[tuple(i[ok].T)]; return out


def main():
    source = json.loads((ROOT / "data/bodyparts3d_manifest.json").read_text())["parts"]; female_path = ROOT / "data/female_manifest.json"; female = json.loads(female_path.read_text())
    derived = {"dataset": "BodyParts3D 3.0", "license": "CC BY-SA 2.1 Japan", "segments": "HuBMAP 3D Reference Organ Set v1.5, CC BY 4.0", "parts": {}}
    for sex, path, parts in (("male", sys.argv[1], derived["parts"]), ("female", sys.argv[2], female["parts"])):
        A = {k.removeprefix("VH_M_").removeprefix("VH_F_"): v for k, v in atlas(path).items()}; body = lobes(sex)
        def record(name, p, f, note, fma, organ, nodes=()):
            r = save(name, sex, p, f, "", note); r.pop("source_nodes"); r.update(origin="derived", fma=[fma], sha256_stl={fma: source[organ]["sha256_stl"][fma]})
            if nodes: r["source_nodes"] = [("VH_M_" if sex == "male" else "VH_F_") + n for n in nodes]
            parts[name] = r
        tree, faces = part("bronchi", sex)[:2]; middle = tree[faces].mean(1); left = np.ones(len(faces), bool)
        for (name, side), lobe in body.items():
            mine = inside(middle, lobe) & left; left &= ~mine; record(f"lung_lobe_{name}_{side}", *lobe, LOBE_NOTE, LOBES[name, side], "lung_" + side)
            record(f"bronchi_{name}_{side}", *compact(tree, faces[mine]), BRONCHI_NOTE, "FMA7409", "bronchi")
            twigs = middle[mine]; entry = twigs[np.argsort(np.linalg.norm(twigs - middle[abs(middle[:, 0]) < .012].mean(0), axis=1))[:40]].mean(0)
            word = "right_" if side == "droit" else "left_"; nodes = []
            for pattern in SEGMENTS[name, side].values(): nodes.append(next(k for k in A if re.fullmatch(f"({word})?{pattern}_bronchopulmonary_segm\\w*", k) and (k.startswith(word) or side == "gauche" and k.startswith("lingula"))))
            pieces, gap, volume = split(lobe, [A[n][:2] for n in nodes], entry)
            print(sex, name, side, "%.0f ml, écart médian %.1f mm, 90 %% %.1f mm |" % (volume * 1e6, *np.percentile(gap, [50, 90])), ", ".join("%s %.0f" % (k, v * 1e6) for k, (_, _, v) in zip(SEGMENTS[name, side], pieces)))
            for key, node, (p, f, _) in zip(SEGMENTS[name, side], nodes, pieces): record(f"lung_segment_{key}_{side}", *simplify(p, f, 4000), SEGMENT_NOTE % ("femme" if sex == "female" else "homme"), LOBES[name, side], "lung_" + side, [node])
        for side, sign in (("droit", -1), ("gauche", 1)): record(f"bronchi_main_{side}", *compact(tree, faces[left & (np.sign(middle[:, 0]) == sign)]), BRONCHI_NOTE, "FMA7409", "bronchi")
    for path, data in ((female_path, female), (ROOT / "data/lungs_v28_manifest.json", derived)): path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    print("POUMONS_OK", len(derived["parts"]))


if __name__ == "__main__":
    main()
