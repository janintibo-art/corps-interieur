#!/usr/bin/env python3
"""Divise le pancréas, l'intestin grêle et le côlon de l'application en parties, chez l'homme et chez la femme.

L'intestin grêle réunit déjà trois pièces de BodyParts3D : duodénum (FMA7206), jéjunum (FMA7207), iléon (FMA7208).
Le duodénum, le côlon (FMA14543nsn) et le pancréas (FMA7198nsn) sont coupés en travers de leur ligne centrale, à des
repères anatomiques : courbures, sommet de l'aile iliaque, passage devant la colonne. Les parties du pancréas suivent les
proportions des atlas HuBMAP (CC BY 4.0). Le corps féminin a les mêmes triangles : il reçoit exactement les mêmes coupes.

Usage : python3 scripts/build_digestive.py <3d-vh-m-united.glb>
À lancer après build_female.py.
"""
import json, sys
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components, dijkstra
from build_female import ROOT
from build_female_native import atlas, part
from build_kidneys import sample
from build_ligaments import save
from build_liver import PANCREAS, join
from build_lungs import fit
from build_spinal_cord import fill
from scipy.spatial import cKDTree

GAP = .0003  # demi-espace entre deux parties, pour que les coupes ne se superposent pas
COLON = ["colon_caecum", "colon_ascending", "colon_hepatic_flexure", "colon_transverse", "colon_splenic_flexure", "colon_descending", "colon_sigmoid"]
DUODENUM = ["duodenum_superior", "duodenum_descending", "duodenum_horizontal", "duodenum_ascending"]
PARTS = ["pancreas_tail", "pancreas_body", "pancreas_neck", "pancreas_head"]
# Distances en mètres depuis le fond du caecum, puis depuis le pylore, le long de la ligne centrale.
COLON_CUTS = [.062, .160, .205, .345, .405, .535]
DUODENUM_CUTS = [.050, .110, .152]
# Creux entre le corps du pancréas et le processus unciné (x, y, corps masculin), et direction de ce processus : il appartient à la tête.
NOTCH, UNCINATE = np.array([-.006, 1.133]), np.array([.62, -.78])
NOTE = "%s de BodyParts3D, coupé en travers à des repères anatomiques ; l'emplacement exact des limites est approché."


def along(p, f, start, step=.012):
    """Position de chaque sommet le long de la ligne centrale, en mètres depuis le sommet de départ."""
    e = np.unique(np.sort(np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), axis=1), axis=0); w = np.linalg.norm(p[e[:, 0]] - p[e[:, 1]], axis=1)
    g = dijkstra(coo_matrix((w, e.T), shape=(len(p),) * 2), directed=False, indices=start); k = (g / step).astype(int)
    line = np.array([p[k == i].mean(0) for i in range(k.max() + 1) if (k == i).any()])
    for _ in range(3): line[1:-1] = (line[:-2] + 2 * line[1:-1] + line[2:]) / 4
    t = np.linspace(0, len(line) - 1, len(line) * 20); fine = np.stack([np.interp(t, np.arange(len(line)), line[:, a]) for a in range(3)], 1); at = t * step
    s = np.empty(len(p))
    for i in range(len(p)):  # point le plus proche de la ligne, sans sauter à un autre passage de l'organe
        near = np.where(abs(at - g[i]) < .035)[0]; s[i] = at[near[np.linalg.norm(fine[near] - p[i], axis=1).argmin()]] if len(near) else g[i]
    return s, fine, at


def across(p, s, fine, at, level):
    """Distance signée au plan de coupe, perpendiculaire à la ligne centrale. Loin du plan, la position suffit."""
    i = np.searchsorted(at, level); a, b = (np.array([np.interp(level + d, at, fine[:, k]) for k in range(3)]) for d in (-.006, .006)); way = (b - a) / np.linalg.norm(b - a)
    return np.where((abs(s - level) < .03) & (np.linalg.norm(p - fine[i], axis=1) < .05), (p - fine[i]) @ way, s - level)


def clip(points, f, fields, k, level, above):
    """Garde un côté de la coupe. Les mêmes arêtes sont coupées au même endroit dans chacun des corps."""
    s = fields[k]; keep = s >= level if above else s <= level; points, fields, new, faces = [list(p) for p in points], [list(x) for x in fields], {}, []
    def cut(a, b):
        key = (min(a, b), max(a, b))
        if key not in new:
            t = (level - s[key[0]]) / (s[key[1]] - s[key[0]]); new[key] = len(points[0])
            for x in points + fields: x.append(x[key[0]] + t * (x[key[1]] - x[key[0]]))
        return new[key]
    for t in f:
        poly = []
        for a, b in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])):
            if keep[a]: poly.append(a)
            if keep[a] != keep[b]: poly.append(cut(a, b))
        faces += [(poly[0], poly[i], poly[i + 1]) for i in range(1, len(poly) - 1)]
    return [np.array(p) for p in points], np.array(faces), [np.array(x) for x in fields]


def pieces(points, f, line, cuts, uncinate=False):
    fields = [across(points[0], *line, level) for level in cuts]
    if uncinate:
        x = points[0][:, :2]; low = np.where(line[0] > cuts[1] - .02, np.minimum((x - NOTCH) @ UNCINATE, NOTCH[1] - .001 - x[:, 1]), -1)
        fields[1:] = [np.maximum(v, low) for v in fields[1:]]
    for i in range(len(cuts) + 1):
        q, g, r = points, f, fields
        if i: q, g, r = clip(q, g, r, i - 1, GAP, True)
        if i < len(cuts): q, g, r = clip(q, g, r, i, -GAP, False)
        used = np.unique(g); yield [fill(p[used], np.searchsorted(used, g)) for p in q]


def weld(male, female, f, largest=False):
    _, first, back = np.unique(np.round(male, 6), axis=0, return_index=True, return_inverse=True); f = back.reshape(-1)[f]
    f = f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 2] != f[:, 0])]
    if largest: e = np.concatenate([f[:, :2], f[:, 1:]]); group = connected_components(coo_matrix((np.ones(len(e)), e.T), shape=(len(first),) * 2))[1]; f = f[group[f[:, 0]] == np.bincount(group[f[:, 0]]).argmax()]  # une miette de 14 triangles flotte dans le pancréas
    used = np.unique(f); return [male[first[used]], female[first[used]]], np.searchsorted(used, f)


def main():
    source = json.loads((ROOT / "data/bodyparts3d_manifest.json").read_text())["parts"]; path = ROOT / "data/female_manifest.json"; female = json.loads(path.read_text())
    derived = {"dataset": "BodyParts3D 3.0", "license": "CC BY-SA 2.1 Japan", "proportions": "HuBMAP 3D Reference Organ Set v1.5, CC BY 4.0", "parts": {}}

    def write(name, organ, fma, meshes, note):
        for sex, (p, f), out in zip(("male", "female"), meshes, (derived["parts"], female["parts"])):
            r = out[name] = save(name, sex, p, f, "", note); del r["source_nodes"]; r.update(origin="derived", fma=[fma], sha256_stl={fma: source[organ]["sha256_stl"][fma]})

    def organ(name, faces=slice(None)):
        (p, f), (q, g) = (part(name, s)[:2] for s in ("male", "female")); assert np.array_equal(f, g), name; return np.asarray(p, float), np.asarray(q, float), np.asarray(f)[faces]

    p, q, f = organ("small_intestine"); third = len(f) // 3
    for k, (name, label) in enumerate((("jejunum", "Jéjunum"), ("ileum", "Iléon")), 1):
        points, g = weld(p, q, f[k * third:(k + 1) * third]); write(name, "small_intestine", source["small_intestine"]["fma"][k], [(x, g) for x in points], label + " de BodyParts3D, déjà séparé dans la source.")
    points, g = weld(p, q, f[:third]); x = points[0]; high = np.where(x[:, 1] > 1.14)[0]; line = along(x, g, high[x[high, 0].argmax()])
    for name, m in zip(DUODENUM, pieces(points, g, line, DUODENUM_CUTS)): write(name, "small_intestine", "FMA7206", m, NOTE % "Duodénum")

    p, q, f = organ("colon"); points, g = weld(p, q, f); x = points[0]; right = np.where(x[:, 0] < -.05)[0]; line = along(x, g, right[x[right, 1].argmin()], .02)
    for name, m in zip(COLON, pieces(points, g, line, COLON_CUTS)): write(name, "colon", "FMA14543nsn", m, NOTE % "Côlon")

    p, q, f = organ("pancreas"); points, g = weld(p, q, f, True)
    A = {k.removeprefix("VH_M_"): v for k, v in atlas(sys.argv[1]).items()}; a, na = sample(*join(A, PANCREAS), 5000); b, nb = sample(points[0], g, 5000)
    moved = fit(a, na, b, nb); label = cKDTree(np.concatenate([A[n][0] for n in PANCREAS])).query(a)[1]; label = np.searchsorted(np.cumsum([len(A[n][0]) for n in PANCREAS]), label, side="right")
    line = along(points[0], g, points[0][:, 0].argmax()); s = line[0]; at = s[cKDTree(points[0]).query(moved)[1]]
    # Entre deux parties voisines, la coupe qui range le mieux les points de l'atlas.
    levels = np.linspace(0, s.max(), 400); cuts = [levels[np.argmin([(at[label == far] < v).mean() + (at[label == near] > v).mean() for v in levels])] for near, far in ((3, 2), (2, 1), (1, 0))]
    print("pancréas : coupes à", (np.array(cuts) * 1000).round(), "mm sur %.0f" % (s.max() * 1000))
    for name, m in zip(PARTS, pieces(points, g, line, cuts, True)): write(name, "pancreas", "FMA7198nsn", m, NOTE % "Pancréas")

    path.write_text(json.dumps(female, ensure_ascii=False, indent=1) + "\n"); (ROOT / "data/digestive_v30_manifest.json").write_text(json.dumps(derived, ensure_ascii=False, indent=1) + "\n")
    for name, r in derived["parts"].items(): print(name, r["triangles"], (np.array(r["bounds_min"]) * 1000).round().tolist(), (np.array(r["bounds_max"]) * 1000).round().tolist())
    print("DIGESTIF_OK")


if __name__ == "__main__":
    main()
