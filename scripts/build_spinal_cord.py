#!/usr/bin/env python3
"""Place la moelle épinière des atlas HuBMAP dans le canal vertébral des deux corps.

Sources, CC BY 4.0 : voir build_ligaments.py (Visible Human Male et Female, atlas v1.5).
Usage : python3 scripts/build_spinal_cord.py <3d-vh-m-united.glb> <3d-vh-f-united.glb>
À lancer après build_ligaments.py, dont il réutilise le manifeste masculin.

Le centre du canal est mesuré à chaque vertèbre, dans l'atlas et dans l'application : c'est le trou que
laisse la vertèbre projetée le long de la colonne. Chaque point de la moelle garde son niveau vertébral
et son écart au centre du canal. À hauteur de C1, c'est la moelle allongée qui sert de repère : les deux se rejoignent.
"""
import json, sys
import numpy as np
from scipy import ndimage as nd
from scipy.interpolate import CubicSpline
from skimage.draw import polygon
from build_female import ROOT
from build_female_native import atlas, part, simplify, smoothstep
from build_ligaments import Surface, save

ORDER = {"cervical": "first second third fourth fifth sixth seventh eighth".split(), "thoracic": "first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth".split(),
    "lumbar": "first second third fourth fifth".split(), "sacral": "first second third fourth fifth".split()}
SEGMENTS = [(f"{k[0]}{i}", f"C{i}_segment_of_cervical_spinal_cord" if k == "cervical" else f"{n}_{k}_spinal_cord_segment") for k, names in ORDER.items() for i, n in enumerate(names, 1)]
TYPO = {"eighth_thoracic_spinal_cord_segment": "eigth_thoracic_spinal_cord_segment"}  # orthographe de l'atlas féminin
VERTEBRAE = [("cervical", i) for i in range(1, 8)] + [("thoracic", i) for i in range(1, 13)] + [("lumbar", i) for i in range(1, 6)]
NOTE = "Placée dans le canal des vertèbres de l'application. Les racines et les nerfs ne sont pas représentés."


def canal(points, faces, axis, step=.0004):
    """Centre du trou vertébral, vu le long de axis."""
    axis = axis / np.linalg.norm(axis); x = np.array([1., 0, 0]); x -= axis * (x @ axis); x /= np.linalg.norm(x); z = np.cross(x, axis)
    flat = np.stack([points @ x, points @ z], 1); low = flat.min(0) - .004; grid = (flat - low) / step
    full = np.zeros(np.ceil(grid.max(0)).astype(int) + 12, bool)
    for t in grid[faces]: full[polygon(t[:, 0], t[:, 1], full.shape)] = True
    label, _ = nd.label(~nd.binary_closing(full)); depth = nd.distance_transform_edt((label > 0) & (label != label[0, 0]))
    middle = abs(np.arange(full.shape[0]) * step + low[0] - np.median(flat[:, 0])) < .012
    best = np.array(np.unravel_index(np.argmax(depth * middle[:, None]), full.shape)); q = best * step + low
    return x * q[0] + z * q[1] + axis * (points @ axis).mean(), depth[tuple(best)] * step


def canal_line(meshes, top):
    """Ligne du canal ; son premier point est le haut de la moelle, prolongé tout droit d'un cran."""
    centers = np.array([(p.min(0) + p.max(0)) / 2 for p, _ in meshes])
    for _ in range(2):
        slope = np.gradient(nd.gaussian_filter1d(centers, 1, axis=0, mode="nearest"), axis=0)
        found = [canal(p, f, t) for (p, f), t in zip(meshes, slope)]; centers = np.array([c for c, _ in found])
    centers = np.concatenate([[top], nd.gaussian_filter1d(centers, .6, axis=0, mode="nearest")[1:]])
    return CubicSpline(np.arange(-1, len(centers)), np.concatenate([[2 * centers[0] - centers[1]], centers]))


def frame(line, u):
    t = line(u, 1); t /= np.linalg.norm(t, axis=1)[:, None]; x = np.array([1., 0, 0]) - t * t[:, [0]]; x /= np.linalg.norm(x, axis=1)[:, None]
    return x, np.cross(x, t)


def level(line, p):
    fine = np.linspace(-1, 23, 2401); c = line(fine); u = np.interp(-p[:, 1], -c[:, 1], fine)
    for _ in range(8): t = line(u, 1); u = np.clip(u + np.einsum("ij,ij->i", p - line(u), t) / (t ** 2).sum(1), -1, 23)
    return u


def fill(p, f, widest=1.):
    """Bouche les trous du maillage source : chaque contour ouvert est fermé par un éventail vers son centre.
    Au-delà de widest mètres, le contour reste ouvert : ce sont les deux bouts du segment."""
    p, back = np.unique(np.round(p, 6), axis=0, return_inverse=True); f = back.reshape(-1)[f]
    f = f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 2] != f[:, 0])]
    edges = {(int(a), int(b)) for t in f for a, b in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0]))}
    follow, points, faces = {}, list(p), list(f)
    for a, b in edges:
        if (b, a) not in edges: follow.setdefault(b, []).append(a)
    while follow:
        start = next(iter(follow)); path = [start]
        while path[-1] in follow:
            here = path[-1]; path.append(follow[here].pop())
            if not follow[here]: del follow[here]
            if path[-1] in path[:-1]:
                k = path.index(path[-1]); loop = path[k:-1]; path = path[:k + 1]
                if len(loop) > 2 and np.ptp(p[loop], axis=0).max() < widest:
                    faces += [(loop[i], loop[(i + 1) % len(loop)], len(points)) for i in range(len(loop))]; points.append(p[loop].mean(0))
    return np.array(points), np.array(faces)


def main():
    female_path, male_path = ROOT / "data/female_manifest.json", ROOT / "data/hubmap_male_manifest.json"
    female, male = json.loads(female_path.read_text()), json.loads(male_path.read_text()); facing = {}
    for sex, source, parts in (("male", sys.argv[1], male["parts"]), ("female", sys.argv[2], female["parts"])):
        A = {k.removeprefix("VH_M_"): v for k, v in atlas(source).items()}; body = [part(f"{k[0]}{i}", sex) for k, i in VERTEBRAE]
        pieces, tubes = {}, []
        for name, node in SEGMENTS:
            node = node if node in A else TYPO.get(node)
            if node in A: pieces[name] = (*simplify(*fill(*A[node][:2]), 2500), node); tubes.append(simplify(*fill(*A[node][:2], .006 if len(tubes) > 1 else 1.), 2500))  # la jonction C1-C2 est fissurée dans la source : on ferme ces deux segments
        ends = pieces["c1"][0]; ends = ends[ends[:, 1] > ends[:, 1].max() - .0025]; ends = (ends.min(0) + ends.max(0)) / 2
        stalk = part("medulla", sex)[0]; foot = stalk[stalk[:, 1] < stalk[:, 1].min() + .003]; foot = (foot.min(0) + foot.max(0)) / 2 + [0, -.001, 0]
        old = canal_line([A[f"{k}_vertebra_{i}"] for k, i in VERTEBRAE], ends); new = canal_line(body, foot)
        size = np.median(np.linalg.norm(np.diff(new(np.arange(24)), axis=0), axis=1) / np.linalg.norm(np.diff(old(np.arange(24)), axis=0), axis=1))
        middle = np.concatenate([p for p, _, _ in pieces.values()]); u = level(old, middle); x, z = frame(old, u); off = middle - old(u)
        side = np.median(off @ x[len(x) // 2]); print(sex, "échelle %.3f" % size, "écart au centre du canal %.1f mm" % (side * 1000))
        def place(p):
            u = level(old, p); x, z = frame(old, u); d = p - old(u); X, Z = frame(new, u)
            a, b = np.einsum("ij,ij->i", d, x) - side * smoothstep(0, 1, u), np.einsum("ij,ij->i", d, z)
            return new(u) + X * (a * size)[:, None] + Z * (b * size)[:, None]
        bones, points, faces, n, worst = [Surface(m) for m in body], [], [], 0, 0
        for name, (p, f, node) in pieces.items():
            q = place(p)
            for s, (b, _) in zip(bones, body):
                if b[:, 1].min() > q[:, 1].max() + .01 or b[:, 1].max() < q[:, 1].min() - .01: continue
                d, _, far = s.signed(q); hit = (-d[(far < .01)]).max(initial=0); worst = max(worst, hit)
            light = simplify(q, f, 1000); parts["cord_" + name] = save("cord_" + name, sex, *light, node, NOTE)
            facing.setdefault(sex, {})[name] = "%s%d" % (lambda v: (v[0][0], v[1]))(VERTEBRAE[int(np.clip(round(float(level(new, q).mean())), 0, 23))])
        for p, f in tubes: points.append(place(p)); faces.append(f + n); n += len(p)
        whole = simplify(np.concatenate(points), np.concatenate(faces), 16000)
        parts["spinal"] = {**save("spinal", sex, *whole, "spinal_cord", NOTE), "source_nodes": [("VH_M_" if sex == "male" else "VH_F_") + p[2] for p in pieces.values()]}
        print("  %d segments ; dans un os : %.1f mm au plus ; fin en face de %s" % (len(pieces), worst * 1000, facing[sex][list(pieces)[-1]]))
    female_path.write_text(json.dumps(female, ensure_ascii=False, indent=1) + "\n"); male_path.write_text(json.dumps(male, ensure_ascii=False, indent=1) + "\n")
    (ROOT / "data/cord_levels_v21.json").write_text(json.dumps(facing, indent=1) + "\n"); print("MOELLE_OK", facing["male"])


if __name__ == "__main__":
    main()
