#!/usr/bin/env python3
"""Pose la peau, les seins et l'appareil génital de l'atlas féminin HuBMAP sur le corps adapté.

Source : Browne K., Schlehlein H., 3D Reference Organ Set for Female v1.5 (HuBMAP,
d'après le Visible Human Female), CC BY 4.0, https://doi.org/10.48539/HBM352.BTSQ.586

Usage : python3 scripts/build_female_native.py <3d-vh-f-united.glb> <rig.glb> <rig.female.glb>
À lancer après build_female.py. Dépendances : numpy, scipy, scikit-image, fast-simplification, trimesh.
"""
import json, sys
import numpy as np
import fast_simplification
from scipy import ndimage as nd
from scipy.interpolate import PchipInterpolator, RBFInterpolator
from scipy.spatial import cKDTree
from trimesh.intersections import slice_faces_plane
from skimage.measure import marching_cubes
from build_female import ROOT, Field, accessor, normals, read_glb, write_glb

VOXEL = .0017
NECK = (1.372, 1.432)  # hauteur du raccord devant (sous le menton) et derrière (nuque)
ARM_GAP = ([-.05, .10, .24, .34, .37], [.30, .25, .19, .168, .166])  # hauteur, écart bras-tronc dans l'atlas
smoothstep = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1))
center = lambda p: (p.min(0) + p.max(0)) / 2


def part(name, sex="female"):
    doc, blob = read_glb(ROOT / f"models/{sex}/{name}.glb"); points, faces, n = [], [], 0
    for mesh in doc["meshes"]:
        for prim in mesh["primitives"]:
            p = accessor(doc, blob, prim["attributes"]["POSITION"]).astype(float)
            points.append(p); faces.append(accessor(doc, blob, prim["indices"]).reshape(-1, 3).astype(int) + n); n += len(p)
    return np.concatenate(points), np.concatenate(faces)


def atlas(path):
    doc, blob = read_glb(path); found = {}
    def visit(index, parent):
        node = doc["nodes"][index]; local = np.eye(4)
        if "matrix" in node: local = np.array(node["matrix"]).reshape(4, 4).T
        else:
            x, y, z, w = node.get("rotation", [0, 0, 0, 1])
            local[:3, :3] = np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)],
                [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]]) * np.array(node.get("scale", [1, 1, 1]))
            local[:3, 3] = node.get("translation", [0, 0, 0])
        world = parent @ local
        if "mesh" in node:
            points, faces, n = [], [], 0
            for prim in doc["meshes"][node["mesh"]]["primitives"]:
                p = accessor(doc, blob, prim["attributes"]["POSITION"]).astype(float) @ world[:3, :3].T + world[:3, 3]
                points.append(p); faces.append(accessor(doc, blob, prim["indices"]).reshape(-1, 3).astype(int) + n); n += len(p)
            found[node["name"].removeprefix("VH_F_")] = (np.concatenate(points), np.concatenate(faces))
        for child in node.get("children", []): visit(child, world)
    for root in doc["scenes"][0]["nodes"]: visit(root, np.eye(4))
    return found


def end(points, top, share=.05):
    y = points[:, 1]; cut = share * np.ptp(y)
    return points[y > y.max() - cut].mean(0) if top else points[y < y.min() + cut].mean(0)


def segment(a, b, c, d, radial):
    """Transformation affine qui amène le segment a-b sur c-d, avec une échelle radiale."""
    u, v = b - a, d - c; lu, lv = np.linalg.norm(u), np.linalg.norm(v); u, v = u / lu, v / lv
    axis = np.cross(u, v); K = np.array([[0, -axis[2], axis[1]], [axis[2], 0, -axis[0]], [-axis[1], axis[0], 0]])
    turn = np.eye(3) + K + K @ K / (1 + u @ v)
    M = turn @ (radial * np.eye(3) + (lv / lu - radial) * np.outer(u, u))
    return lambda p: (p - a) @ M.T + c


def trunk_points():
    manifest = json.loads((ROOT / "data/female_manifest.json").read_text())["parts"]
    names = [p["id"] for p in json.loads((ROOT / "data/catalog.json").read_text()) if p["system"] in ("muscles", "skeleton") and p["id"] in manifest]
    points = np.concatenate([part(n)[0] for n in names if manifest[n]["bounds_max"][1] < 1.42 and manifest[n]["bounds_min"][1] > .60
        and max(abs(manifest[n]["bounds_min"][0]), abs(manifest[n]["bounds_max"][0])) < .19 or "oblique" in n and "abdom" not in n and "capitis" not in n])
    return points


def pose_skin(H, male_skin):
    skin, faces = H["skin"]; ys = skin[:, 1]; out = {}
    J = lambda name: part(name)[0]
    # --- tronc : hauteur par les vertèbres, largeur et profondeur par des mesures moyennes
    src = [center(H["sacrum"][0])[1], *(center(H[n][0])[1] for n in ("lumbar_vertebra_6", "lumbar_vertebra_1", "thoracic_vertebra_9", "thoracic_vertebra_5", "thoracic_vertebra_1", "cervical_vertebra_4", "cervical_vertebra_1"))]
    dst = [center(J("sacrum"))[1], *(center(J(n))[1] for n in ("l5", "l1", "t9", "t5", "t1", "c4", "c1"))]
    src, dst = np.array([-.10, *src]), np.array([.735, *dst])
    up = PchipInterpolator(src, dst, extrapolate=True)
    base = np.arange(-.2, .75, .01); width, back, front = [], [], []
    for y in base:
        s = skin[abs(ys - y) < .006]; limit = np.interp(y, ARM_GAP[0], ARM_GAP[1]) if y < .365 else .145
        s = s[abs(s[:, 0] + .006) < limit]; core = s[abs(s[:, 0] + .006) < .10]
        width.append(np.quantile(abs(s[:, 0] + .006), .995)); back.append(core[:, 2].min()); front.append(core[:, 2].max())
    soft = lambda v, s=2: nd.gaussian_filter1d(np.array(v), s, mode="nearest")
    width, back, front = map(soft, (width, back, front))
    goal_y = [.64, .74, .80, .86, .93, 1.00, 1.05, 1.10, 1.16, 1.22, 1.28, 1.34, 1.40, 1.46]
    half   = [.170, .173, .172, .163, .146, .131, .128, .133, .141, .146, .148, .150, .150, .150]
    depth  = [.185, .210, .222, .212, .198, .188, .186, .190, .212, .226, .205, .170, .125, .125]
    m = male_skin[abs(male_skin[:, 0]) < .10]
    behind = [m[abs(m[:, 1] - y) < .012][:, 2].min() - .005 for y in goal_y]
    # Le tronc doit contenir les os et les muscles, avec une couche de graisse par-dessus.
    T = trunk_points()
    for i, y in enumerate(goal_y[1:-1], 1):
        s = T[abs(T[:, 1] - y) < .02]; behind[i] = min(behind[i], np.quantile(s[:, 2], .003) - .006)
        half[i] = max(half[i], min(.166 if y > 1.12 else 1, np.quantile(abs(s[:, 0]), .999) + .014))
        fat = .016 + .030 * np.exp(-((y - 1.21) / .045) ** 2)
        depth[i] = max(depth[i], np.quantile(s[:, 2], .997) + fat - behind[i])
    print("tronc", *(f"{y:.2f}:{a:.3f}/{d:.3f}" for y, a, d in zip(goal_y, half, depth)))
    G = lambda v: PchipInterpolator(goal_y, soft(v, .6), extrapolate=False)
    yy = up(base); clipy = np.clip(yy, goal_y[0], goal_y[-1])
    sx = G(half)(clipy) / width; sx[base > .40] = np.interp(base[base > .40], [.40, .56, .75], [sx[base <= .40][-1], .93, .93])
    sz = G(depth)(clipy) / (front - back); zb = G(behind)(clipy)
    f = lambda v: PchipInterpolator(base, soft(v, 3), extrapolate=True)
    fx, fz, fb, fz0 = f(sx), f(sz), f(zb), f(back)
    yc = np.clip(ys, base[0], base[-1])
    def place(p):
        h = np.clip(p[:, 1], base[0], base[-1])
        return np.stack([(p[:, 0] + .006) * fx(h), up(np.clip(p[:, 1], -.2, .75)) + np.where(p[:, 1] < -.2, p[:, 1] + .2, 0), fb(h) + (p[:, 2] - fz0(h)) * fz(h)], 1)
    trunk = place(skin); out["trunk"] = place
    # --- tête : œil sur œil, sommet du crâne et première vertèbre
    eyes = [center(np.concatenate([v[0] for k, v in H.items() if k.startswith("cornea") or k.startswith("sclera")])), center(J("eyeballs"))]
    crown = [np.array([-.006, ys.max(), eyes[0][2] - .085]), np.array([0, J("parietal_gauche")[:, 1].max() + .008, eyes[1][2] - .085])]
    print("yeux", *eyes, "sommets", crown)
    k = (crown[1][1] - eyes[1][1]) / (crown[0][1] - eyes[0][1]); print("échelle tête", k)
    kk = np.array([1.08, k, 1.10]); head = (skin - eyes[0]) * kk + eyes[1] + [0, 0, .007]
    w = smoothstep(.625, .70, ys + .35 * np.clip(skin[:, 2] + .05, -.05, .1))[:, None]
    body = trunk * (1 - w) + head * w
    # --- membres : chaque segment suit l'os correspondant
    for side, L, sg in (("gauche", "L", 1), ("droit", "R", -1)):
        own = lambda n: J(f"{n}_{side}")
        femur, tibia = H[f"femur_{L}"][0], H[f"tibia_{L}"][0]
        a = [end(femur, True, .10), (end(femur, False) + end(tibia, True)) / 2, end(tibia, False)]
        b = [end(own("femur"), True, .10), (end(own("femur"), False) + end(own("tibia"), True)) / 2, end(own("tibia"), False)]
        thigh, shin = segment(a[0], a[1], b[0], b[1], .95), segment(a[1], a[2], b[1], b[2], 1.04)
        knee = smoothstep(a[1][1] + .06, a[1][1] - .06, ys)[:, None]
        leg = thigh(skin) * (1 - knee) + shin(skin) * knee
        hip = smoothstep(.02, -.17, ys) * smoothstep(-.012, .012, (skin[:, 0] + .006) * sg)
        body = body * (1 - hip[:, None]) + leg * hip[:, None]
        # Le bras n'a pas d'os dans l'atlas : son axe est mesuré sur la peau.
        g = skin.copy(); g[:, 0] = (g[:, 0] + .006) * sg; arm = g[g[:, 1] > -.12]
        line = [center(arm[abs(arm[:, 0] - x) < .005])[[0, 1, 2]] for x in np.arange(.29, .43, .01)]
        shoulder = np.array([.163, .545, -.115]); tip = arm[np.argmax(arm[:, 0])]
        poly = np.array([shoulder, *line, tip]); run = np.r_[0, np.cumsum(np.linalg.norm(np.diff(poly, axis=0), axis=1))]
        hum, rad, uln, last = own("humerus"), own("radius"), own("ulna"), own("ph_hand_%s_3_2" % side) if False else J(f"ph_hand_{side}_3_2")
        c = [end(hum, True, .12), end(hum, False, .06), (end(rad, False, .05) + end(uln, False, .05)) / 2, end(last, False, .1)]
        size = np.array([np.linalg.norm(c[i + 1] - c[i]) for i in range(3)]); stops = np.r_[0, np.cumsum(size)] * run[-1] / size.sum()
        a = [np.array([np.interp(s, run, poly[:, i]) for i in range(3)]) * [sg, 1, 1] - [.006, 0, 0] for s in stops]
        print(side, "bras", *(q.round(3) for q in a), "->", *(q.round(3) for q in c))
        upper, fore, hand = segment(a[0], a[1], c[0], c[1], .92), segment(a[1], a[2], c[1], c[2], .88), segment(a[2], a[3], c[2], c[3], .92)
        t = lambda i: (skin - a[i]) @ (a[i + 1] - a[i]) / np.linalg.norm(a[i + 1] - a[i])
        e = smoothstep(-.045, .045, t(1))[:, None]; h = smoothstep(-.025, .025, t(2))[:, None]
        limb = upper(skin) * (1 - e) + (fore(skin) * (1 - h) + hand(skin) * h) * e
        along = t(0); unit = (a[1] - a[0]) / np.linalg.norm(a[1] - a[0])
        away = np.linalg.norm(skin - a[0] - np.outer(along, unit), axis=1)
        w = smoothstep(-.03, .09, along) * smoothstep(.105, .070, away)
        # Sous l'aisselle, le bras est séparé du tronc : tout ce qui est au-delà de cet espace est le bras.
        outside = (skin[:, 0] + .006) * sg; gap = np.interp(ys, *ARM_GAP)
        w = np.where(ys < .37, outside > gap, w * (outside > .09)).astype(float)
        w = relax(w, faces, 25)[:, None]
        body = body * (1 - w) + limb * w
        out[side] = c
    return body, faces, out


def relax(values, faces, rounds):
    values = values.astype(float).copy()
    pairs = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]]); n = len(values)
    count = np.bincount(pairs.ravel(), minlength=n).clip(1)
    if values.ndim == 1: values = values[:, None]; flat = True
    else: flat = False
    for _ in range(rounds):
        total = np.stack([np.bincount(pairs[:, 0], values[pairs[:, 1], k], n) + np.bincount(pairs[:, 1], values[pairs[:, 0], k], n) for k in range(values.shape[1])], 1)
        values = .5 * values + .5 * total / count[:, None]
    return values[:, 0] if flat else values


class Grid:
    def __init__(self, low, high):
        self.low = np.array(low); self.shape = tuple(np.ceil((np.array(high) - low) / VOXEL).astype(int))

    def solid(self, points, faces, close=1):
        """Volume plein délimité par une surface, même si elle a des parois internes."""
        a, b, c = (points[faces[:, i]] for i in range(3))
        n = np.ceil(np.maximum.reduce([np.linalg.norm(b - a, axis=1), np.linalg.norm(c - b, axis=1), np.linalg.norm(a - c, axis=1)]) / (VOXEL * .6)).astype(int).clip(1, 200)
        mask = np.zeros(self.shape, bool)
        for k in np.unique(n):
            pick = n == k; i, j = np.meshgrid(range(k + 1), range(k + 1)); keep = i + j <= k; u, v = i[keep] / k, j[keep] / k
            for part_ in np.array_split(np.flatnonzero(pick), max(1, pick.sum() * len(u) // 5_000_000)):
                p = a[part_, None] + (b - a)[part_, None] * u[None, :, None] + (c - a)[part_, None] * v[None, :, None]
                ix = ((p.reshape(-1, 3) - self.low) / VOXEL).round().astype(int)
                ok = ((ix >= 0) & (ix < self.shape)).all(1); mask[tuple(ix[ok].T)] = True
        if close: mask = nd.binary_closing(np.pad(mask, 4), iterations=close)[4:-4, 4:-4, 4:-4]
        return nd.binary_fill_holes(mask)

    def distance(self, mask):
        d = nd.distance_transform_edt(~mask).astype(np.float32) - nd.distance_transform_edt(mask).astype(np.float32)
        return nd.gaussian_filter((d + np.where(mask, .5, -.5).astype(np.float32)) * VOXEL, 1.1)

    def axis(self, k): return self.low[k] + np.arange(self.shape[k]) * VOXEL


NOTES = {
    "skin": "Ajustée au corps adapté : silhouette affinée. Les mains, les avant-bras et les pieds viennent de la peau adaptée du modèle masculin.",
    "mammary_gland": "Ajustée au thorax adapté. La graisse du sein n'est pas représentée.",
    "uterus": "Pièces de l'atlas réunies, profondeur réduite pour tenir dans le bassin adapté.",
}
NOTES.update({n: NOTES["uterus"] for n in ("vagina", "bladder", "uterine_tube", "ovary")})


def save(name, points, faces, manifest, source, origin="native"):
    points = points.astype(np.float32); nor = normals(points.astype(float), faces).astype(np.float32)
    kind = (np.uint32, 5125) if len(points) > 65535 else (np.uint16, 5123); index = faces.astype(kind[0])
    chunks = [points.tobytes(), nor.tobytes(), index.tobytes()]; views, at = [], 0
    for i, raw in enumerate(chunks): views.append({"buffer": 0, "byteOffset": at, "byteLength": len(raw), "target": 34963 if i == 2 else 34962}); at += len(raw)
    doc = {"asset": {"version": "2.0", "generator": "build_female_native.py"}, "scene": 0, "scenes": [{"nodes": [0]}], "nodes": [{"mesh": 0, "name": name}],
        "meshes": [{"name": name, "primitives": [{"attributes": {"POSITION": 0, "NORMAL": 1}, "indices": 2}]}],
        "accessors": [{"bufferView": 0, "componentType": 5126, "count": len(points), "type": "VEC3", "min": points.min(0).tolist(), "max": points.max(0).tolist()},
            {"bufferView": 1, "componentType": 5126, "count": len(points), "type": "VEC3"}, {"bufferView": 2, "componentType": kind[1], "count": index.size, "type": "SCALAR"}],
        "bufferViews": views, "buffers": [{"byteLength": at}]}
    asset = f"models/female/{name}.glb"; write_glb(ROOT / asset, doc, b"".join(chunks))
    manifest["parts"][name] = {"origin": origin, "note": NOTES[name.removesuffix("_droit").removesuffix("_gauche")], "source_nodes": source, "triangles": len(faces), "bounds_min": points.min(0).tolist(), "bounds_max": points.max(0).tolist(), "asset": asset}
    print(name, len(faces), "triangles")


def simplify(points, faces, target):
    _, first, same = np.unique(points.round(6), axis=0, return_index=True, return_inverse=True)
    points, faces = points[first], same.ravel()[faces]
    faces = faces[(faces[:, 0] != faces[:, 1]) & (faces[:, 1] != faces[:, 2]) & (faces[:, 0] != faces[:, 2])]
    if len(faces) > target: points, faces = fast_simplification.simplify(points.astype(np.float32), faces.astype(np.int32), target_count=target)
    area = np.linalg.norm(np.cross(points[faces[:, 1]] - points[faces[:, 0]], points[faces[:, 2]] - points[faces[:, 0]]), axis=1); faces = faces[area > 1e-10]
    used, back = np.unique(faces, return_inverse=True)
    return np.asarray(points, float)[used], back.reshape(-1, 3)


def report(grid, skin, inner):
    print("Os et muscles hors de la peau, par hauteur (mm, voxels) :")
    for a in range(0, grid.shape[1], 40):
        s = skin[:, a:a + 40][inner[:, a:a + 40]]
        if len(s): print("  %.2f" % (grid.low[1] + a * VOXEL), round(float(s.max()) * 1000, 1), int((s > 0).sum()))


def build_skin(H, field, manifest):
    male, male_faces = part("skin", "male"); male = field(male, True)
    posed, faces, arms = pose_skin(H, male); place = arms.pop("trunk")
    low = np.minimum(posed.min(0), male.min(0)) - .02; high = np.maximum(posed.max(0), male.max(0)) + .02
    grid = Grid(low, high); print("grille", grid.shape)
    skin = grid.distance(grid.solid(posed, faces)); print("peau féminine"); own = grid.distance(grid.solid(male, male_faces, 2)); print("peau adaptée")
    X, Y, Z = (grid.axis(k).astype(np.float32) for k in range(3)); shape = [(-1, 1, 1), (1, -1, 1), (1, 1, -1)]
    X, Y, Z = (v.reshape(s) for v, s in zip((X, Y, Z), shape))
    # Mains et pieds viennent de la peau adaptée, qui suit exactement leurs os.
    w = np.broadcast_to(smoothstep(.17, .10, Y), grid.shape).astype(np.float32).copy()
    for c in arms.values():
        u = (c[2] - c[1]) / np.linalg.norm(c[2] - c[1]); t = (X - c[2][0]) * u[0] + (Y - c[2][1]) * u[1] + (Z - c[2][2]) * u[2]
        w = np.maximum(w, smoothstep(-.20, -.11, t) * (X * np.sign(c[2][0]) > .200) * (Y > .60)).astype(np.float32)
    skin = skin * (1 - w) + own * w; del own; female = skin.copy()
    # Rien ne doit traverser la peau : muscles et os gardent au moins quelques millimètres.
    catalog = json.loads((ROOT / "data/catalog.json").read_text()); inner = np.zeros(grid.shape, bool); loud = []
    for p in catalog:
        if p["system"] in ("muscles", "skeleton") and p["id"] in manifest["parts"] and manifest["parts"][p["id"]]["origin"] == "adapted":
            q, f = part(p["id"]); 
            a = np.floor((q.min(0) - grid.low) / VOXEL).astype(int) - 3; b = np.ceil((q.max(0) - grid.low) / VOXEL).astype(int) + 4
            a = a.clip(0); sub = Grid(grid.low + a * VOXEL, grid.low + b * VOXEL); box = tuple(slice(i, i + n) for i, n in zip(a, sub.shape)); m = sub.solid(q, f, 0)
            over = skin[box][m[tuple(slice(0, n) for n in skin[box].shape)]]
            if len(over) and over.max() > (.004 if q[:, 1].min() < 1.38 else -.001): loud.append((round(float(over.max()) * 1000, 1), p["id"]))
            if p["region"].startswith("Visage") or p["id"].startswith("nasal"): continue  # muscles peauciers : ils tapissent la peau
            view = inner[box]; view |= m[tuple(slice(0, n) for n in view.shape)]
    print("dépassent :", sorted(loud, reverse=True)[:45])
    inner = nd.binary_closing(inner, iterations=4)
    high = smoothstep(1.38, 1.42, Y); cover = grid.distance(inner); cover = cover * high + nd.gaussian_filter(cover, 4.5) * (1 - high)
    cover -= (.0045 * (1 - w * .6) * (1 - high) + .0002 * high).astype(np.float32); report(grid, skin, inner)
    k = (.009 - .008 * smoothstep(1.40, 1.44, Y)).astype(np.float32); h = np.clip(.5 + .5 * (skin - cover) / k, 0, 1); skin = skin * (1 - h) + cover * h - k * h * (1 - h)  # union lissée
    v, f, _, _ = marching_cubes(skin, 0, spacing=(VOXEL,) * 3); v += grid.low
    lab, _ = nd.label(np.zeros(1)); from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    n, comp = connected_components(coo_matrix((np.ones(len(f) * 2), (f[:, [0, 1]].ravel(), f[:, [1, 2]].ravel())), (len(v),) * 2)); big = np.argmax(np.bincount(comp)); f = f[comp[f[:, 0]] == big]
    if (np.einsum("ij,ij->i", v[f[:, 0]], np.cross(v[f[:, 1]], v[f[:, 2]]))).sum() < 0: f = f[:, ::-1]
    v = relax(v, f, 6)
    # La tête garde le maillage d'origine, plus fin que la grille ; les deux se rejoignent au cou.
    point, normal = np.array([0, NECK[0], .08]), np.array([0, .13, NECK[1] - NECK[0]]); normal /= np.linalg.norm(normal)
    top_v, top_f = simplify(posed, faces[(posed[faces, 1] > NECK[0] - .05).any(1)], 45000)
    gap, index = cKDTree(v).query(top_v); near = smoothstep(.040, .004, (top_v - point) @ normal)[:, None]
    top_v = top_v + relax((v[index] - top_v) * near, top_f, 3)
    low_v, low_f = simplify(v, f, 55000); low_v, low_f, _ = slice_faces_plane(low_v, low_f, -normal, point)
    top_v, top_f, _ = slice_faces_plane(top_v, top_f, normal, point - normal * .0015)  # léger recouvrement
    n, comp = connected_components(coo_matrix((np.ones(len(top_f) * 2), (top_f[:, [0, 1]].ravel(), top_f[:, [1, 2]].ravel())), (len(top_v),) * 2)); top_f = top_f[comp[top_f[:, 0]] == comp[np.argmax(top_v[:, 1])]]
    v = np.concatenate([low_v, top_v]); f = np.concatenate([low_f, top_f + len(low_v)]); v, f = simplify(v, f, 10 ** 7)
    save("skin", v, f, manifest, ["VH_F_skin"])
    return place


def join(H, names, target, move):
    points, faces, n = [], [], 0
    for name in names:
        p, f = H[name][:2]; points.append(p); faces.append(f + n); n += len(p)
    p, f = simplify(np.concatenate(points), np.concatenate(faces), target)
    return move(p), f


def build_breasts(H, place, manifest):
    """Glandes mammaires : même déformation que la peau du tronc. La graisse n'est pas reprise."""
    for side, L in (("gauche", "L"), ("droit", "R")):
        names = [f"{n}_{L}" for n in ("mammary_lobes", "main_lactiferous_ducts", "main_lactiferous_sinuses", "areola", "nipple")]
        save(f"mammary_gland_{side}", *join(H, names, 24000, place), manifest, ["VH_F_" + n for n in names])


def pelvis_map(p):
    """Vessie, utérus et annexes d'un seul bloc : largeur et hauteur presque conservées,
    profondeur réduite pour tenir entre la symphyse et le rectum du corps adapté."""
    return np.stack([(p[:, 0] + .0145) * .95, .787 + (p[:, 1] + .018) * .90, -.016 + (p[:, 2] + .083) * .74], 1)


ORGANS = {
    "uterus": (["anterior_wall_of_uterus", "posterior_wall_of_uterus", "body_of_uterus", "fundus_of_uterus", "lower_uterine_segment", "cervix", "cornua"], 12000),
    "vagina": (["vagina", "cervicovaginal_junction"], 6000),
    "bladder": (["fundus_of_urinary_bladder_base", "fundus_of_urinary_bladder_dome", "trigone_of_urinary_bladder", "urinary_bladder_neck_smooth_muscle"], 9000),
    **{f"ovary_{s}": ([f"{e}_ovary"], 2000) for s, e in (("gauche", "left"), ("droit", "right"))},
    **{f"uterine_tube_{s}": ([f"isthmus_of_fallopian_tube_{L}", f"ampulla_of_uterine_tube_{L}", f"uterine_tube_infundibulum_{L}", f"fibria_of_uterine_tube_{L}"], 7000) for s, L in (("gauche", "L"), ("droit", "R"))},
}


def build_pelvis(H, manifest):
    for name, (nodes, target) in ORGANS.items():
        save(name, *join(H, nodes, target, pelvis_map), manifest, ["VH_F_" + n for n in nodes])


def main():
    H = atlas(sys.argv[1]); field = Field(*sys.argv[2:4]); path = ROOT / "data/female_manifest.json"; manifest = json.loads(path.read_text())
    manifest["native"] = {"dataset": "3D Reference Organ Set for Female v1.5, HuBMAP (Visible Human Female)", "authors": "Kristen Browne, Heidi Schlehlein",
        "license": "CC BY 4.0", "doi": "https://doi.org/10.48539/HBM352.BTSQ.586"}
    place = build_skin(H, field, manifest)
    build_breasts(H, place, manifest)
    build_pelvis(H, manifest)
    path.write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + "\n")


if __name__ == "__main__":
    main()
