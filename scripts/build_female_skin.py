"""Refait la tête, le cou, les mains, avant-bras, chevilles et pieds de la peau féminine, et lisse le corps.
Usage (après build_female_native.py et build_super_meshes.py) :
 blender -b --python scripts/build_female_skin.py -- . <peau V17 : models/female/skin.glb du commit 3321b76> <FMA7163.stl>
Le tronc, les bras, les jambes et les oreilles viennent toujours de l'atlas féminin (HuBMAP). La tête, le cou et les extrémités viennent de la peau
masculine source (BodyParts3D FMA7163), portée aux proportions féminines par le même déplacement que les os et
les muscles voisins (écart entre models/male et models/female). Seuls les traits du visage sont adoucis (soft_features).
Produit models/female/skin.glb (toutes plateformes) et models/super_female/skin.chd (PC).
"""
import sys, json, struct, zlib, hashlib
from pathlib import Path
import bpy, bmesh
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree

ROOT = Path(sys.argv[sys.argv.index("--") + 1]).resolve()
SOURCE = Path(sys.argv[sys.argv.index("--") + 2]).resolve()
STL = Path(sys.argv[sys.argv.index("--") + 3])
STANDARD = 96000   # triangles, téléphone compris (76 064 avant)
FOREARM = (-.215, -.13)  # raccord : distance au poignet le long de l'avant-bras
ANKLE = (.20, .12)       # raccord : hauteur
smoothstep = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1))


def glb(path):
    raw = path.read_bytes(); size = struct.unpack_from("<I", raw, 12)[0]
    doc = json.loads(raw[20:20 + size]); data = raw[28 + size:]; points, faces, base = [], [], 0
    def read(index):
        a = doc["accessors"][index]; v = doc["bufferViews"][a["bufferView"]]; width = {"SCALAR": 1, "VEC3": 3}[a["type"]]
        return np.frombuffer(data, {5126: "<f4", 5123: "<u2", 5125: "<u4"}[a["componentType"]], a["count"] * width, v.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, width)
    for mesh in doc["meshes"]:
        for prim in mesh["primitives"]:
            p = read(prim["attributes"]["POSITION"]); points.append(p); faces.append(read(prim["indices"]).reshape(-1, 3).astype(np.int64) + base); base += len(p)
    return np.concatenate(points).astype(float), np.concatenate(faces)


def compact(points, faces):
    used, back = np.unique(faces, return_inverse=True)
    return points[used], back.reshape(-1, 3)


def weld(points, faces):
    _, first, same = np.unique(points.round(6), axis=0, return_index=True, return_inverse=True)
    faces = same.ravel()[faces]; faces = faces[(faces[:, 0] != faces[:, 1]) & (faces[:, 1] != faces[:, 2]) & (faces[:, 0] != faces[:, 2])]
    return compact(points[first], faces)


def neighbours(faces, n):
    e = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]]); a = np.r_[e[:, 0], e[:, 1]]; b = np.r_[e[:, 1], e[:, 0]]
    degree = np.maximum(np.bincount(a, minlength=n), 1)[:, None]
    return lambda v: np.stack([np.bincount(a, v[b, k], n) for k in range(v.shape[1])], 1) / degree


def taubin(points, faces, rounds, weight=1.):
    mean = neighbours(faces, len(points)); points = points.copy()
    for _ in range(rounds):
        for step in (.5, -.53): points += step * weight * (mean(points) - points)
    return points


def largest(points, faces):
    label = np.arange(len(points)); e = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]]])
    while True:
        low = np.minimum(label[e[:, 0]], label[e[:, 1]]); new = label.copy()
        np.minimum.at(new, e[:, 0], low); np.minimum.at(new, e[:, 1], low); new = new[new]
        if (new == label).all(): break
        label = new
    return compact(points, faces[label[faces[:, 0]] == np.argmax(np.bincount(label[faces[:, 0]]))])


def mesh_of(points, faces, name="m"):
    mesh = bpy.data.meshes.new(name); mesh.from_pydata(points.tolist(), [], faces.tolist()); return mesh


def arrays(bm):
    bmesh.ops.triangulate(bm, faces=bm.faces[:]); bm.verts.index_update()
    return np.array([v.co[:] for v in bm.verts]), np.array([[v.index for v in f.verts] for f in bm.faces])


def cut(points, faces, region, origin, normal):
    """Coupe les faces de la région par un plan et garde le côté opposé à la normale."""
    bm = bmesh.new(); bm.from_mesh(mesh_of(points, faces)); bm.faces.ensure_lookup_table()
    pick = [bm.faces[i] for i in np.flatnonzero(region[faces].any(1))]
    geom = list({e for f in pick for e in f.edges} | {v for f in pick for v in f.verts} | set(pick))
    bmesh.ops.bisect_plane(bm, geom=geom, dist=1e-7, plane_co=origin, plane_no=normal, clear_outer=True)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
    out = arrays(bm); bm.free(); return out


def slice_level(points, faces, value, level, above):
    """Coupe le long de la ligne value = level et garde un seul côté."""
    value = value - level; value = np.where(abs(value) < 1e-7, 1e-7, value)
    edge = np.sort(np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]]), 1); edge = np.unique(edge, axis=0)
    edge = edge[value[edge[:, 0]] * value[edge[:, 1]] < 0]; share = value[edge[:, 0]] / (value[edge[:, 0]] - value[edge[:, 1]])
    extra = points[edge[:, 0]] + (points[edge[:, 1]] - points[edge[:, 0]]) * share[:, None]
    index = {(int(a), int(b)): len(points) + i for i, (a, b) in enumerate(edge)}; keep = value > 0 if above else value < 0
    out = [faces[keep[faces].all(1)]]; new = []
    for tri in faces[keep[faces].any(1) & ~keep[faces].all(1)]:
        ring = []
        for a, b in zip(tri, np.roll(tri, -1)):
            if keep[a]: ring.append(int(a))
            if keep[a] != keep[b]: ring.append(index[(int(min(a, b)), int(max(a, b)))])
        new += [[ring[0], ring[i], ring[i + 1]] for i in range(1, len(ring) - 1)]
    return weld(np.concatenate([points, extra]), np.concatenate(out + [np.array(new, int).reshape(-1, 3)]))


def refine(points, faces):
    """Deux fois plus fin, sans changer la forme ; le lissage suit."""
    bm = bmesh.new(); bm.from_mesh(mesh_of(points, faces)); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=1, use_grid_fill=True)
    out = arrays(bm); bm.free(); return out


def pull(points, faces, weight, target, rounds=60):
    """Amène progressivement les points de poids non nul sur une autre surface.
    Le déplacement est lissé puis recalé plusieurs fois, sinon la surface se plisse."""
    near = neighbours(faces, len(points)); touched = np.flatnonzero(weight > 0); soft = np.zeros_like(points); first = None
    for turn in range(5):
        gap = np.zeros_like(points)
        for i in touched: q = points[i] + soft[i]; gap[i] = np.array(target.find_nearest(q)[0]) - q
        if first is None: first = gap.copy()
        soft += gap
        for _ in range(max(4, rounds >> turn)): soft[touched] = (.5 * soft + .5 * near(soft))[touched]
    out = points + weight[:, None] * soft; exact = smoothstep(.80, .97, weight)
    for i in np.flatnonzero(exact > 0): out[i] += exact[i] * (np.array(target.find_nearest(out[i])[0]) - out[i])
    return out, first


def rims(faces):
    """Bords libres, chacun comme une boucle ordonnée dans le sens des faces."""
    e = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]]); _, back, count = np.unique(np.sort(e, 1), axis=0, return_inverse=True, return_counts=True)
    after = dict(e[count[back.ravel()] == 1].tolist()); found = []
    while after:
        start, ring = next(iter(after)), []
        while start in after: ring.append(start); start = after.pop(start)
        found.append(ring)
    return sorted(found, key=len, reverse=True)


def sew(points, faces, other, other_faces, value, level, zone=lambda p: np.ones(len(p), bool)):
    """Coud les bords de deux pièces qui longent value = level, puis adoucit la couture."""
    pick = lambda p, f: next(r for r in rims(f) if zone(p[r]).all() and abs(value(p[r]) - level).max() < .004)
    a, b = pick(points, faces), [i + len(points) for i in pick(other, other_faces)][::-1]
    points = np.concatenate([points, other]); faces = np.concatenate([faces, other_faces + len(points) - len(other)])
    near = int(np.argmin(np.linalg.norm(points[b] - points[a[0]], axis=1))); b = b[near:] + b[:near]; a.append(a[0]); b.append(b[0]); i = j = 0; new = []
    while i < len(a) - 1 or j < len(b) - 1:
        first = j == len(b) - 1 or i < len(a) - 1 and np.linalg.norm(points[a[i + 1]] - points[b[j]]) < np.linalg.norm(points[b[j + 1]] - points[a[i]])
        if first: new.append([a[i + 1], a[i], b[j]]); i += 1
        else: new.append([b[j], b[j + 1], a[i]]); j += 1
    longest = np.linalg.norm(points[[t[0] for t in new]] - points[[t[2] for t in new]], axis=1).max()
    print("couture", len(a) - 1, len(b) - 1, "plus long pont mm", round(float(longest * 1000), 1), flush=True); assert longest < .02
    faces = np.concatenate([faces, np.array(new)]); near = smoothstep(.012, .003, abs(value(points) - level)) * zone(points)
    return taubin(points, faces, 25, near[:, None]), faces


# Repères du visage adapté (mètres), lus sur les os et les muscles.
MOUTH = np.array([0, 1.449, .110])
NECK = 1.315                      # raccord cou-tronc : cône autour du cou, hauteur - rayon / 2
neck_level = lambda p: p[:, 1] - .5 * np.hypot(p[:, 0], p[:, 2] + .02)
EAR = np.array([.080, 1.478, -.013])  # centre de l'oreille sur la tête HuBMAP
EAR_MOVE = np.array([0, .013, .004])  # ramène le conduit derrière la mâchoire adaptée
EAR_SCALE = 1.12                      # l'atlas réduit trop la hauteur de la tête
EAR_SIZE = np.array([.026, .038])     # demi-largeur et demi-hauteur de la pièce découpée


def soft_features(p, f):
    """Traits féminins moyens : arcade et front adoucis, nez moins saillant, mâchoire et menton plus étroits,
    lèvres un peu plus pleines. Choix de dessin, signalé dans la fiche : ce n'est le visage de personne."""
    bump = lambda c, s: np.exp(-(((p - c) / s) ** 2).sum(1))
    front = smoothstep(.02, .06, p[:, 2])
    brow = smoothstep(1.514, 1.526, p[:, 1]) * smoothstep(1.60, 1.57, p[:, 1]) * front
    mean = neighbours(f, len(p)); q = p.copy()
    for _ in range(50): q += .5 * brow[:, None] * (mean(q) - q)
    skull = smoothstep(1.53, 1.56, p[:, 1]) + smoothstep(.0, -.03, p[:, 2]) * smoothstep(1.46, 1.49, p[:, 1])
    q = taubin(q, f, 40, np.clip(skull, 0, 1)[:, None]); p = q
    nose = smoothstep(1.455, 1.468, p[:, 1]) * smoothstep(1.508, 1.476, p[:, 1]) * smoothstep(.026, .014, abs(p[:, 0])) * front
    base = .098; p[:, 2] -= nose * .24 * np.maximum(p[:, 2] - base, 0); p[:, 0] *= 1 - .10 * nose
    p[:, 1] += .0025 * bump([0, 1.476, .125], [.016, .012, .016])  # pointe légèrement relevée
    jaw = smoothstep(1.475, 1.425, p[:, 1]) * smoothstep(1.385, 1.410, p[:, 1]) * smoothstep(-.02, .03, p[:, 2]); p[:, 0] *= 1 - .06 * jaw
    neck = smoothstep(1.415, 1.395, p[:, 1]) * smoothstep(1.33, 1.36, p[:, 1]); p = taubin(p, f, 40, neck[:, None])
    for _ in range(25): p = p + .5 * (neck * .5)[:, None] * (mean(p) - p)
    for x in (-.026, .026):
        corner = .5 * bump([x, MOUTH[1], .095], [.008, .007, .02])[:, None]
        for _ in range(12): p = p + corner * (mean(p) - p)
    lips = np.exp(-((p[:, 0] / .020) ** 4 + ((p[:, 1] - MOUTH[1]) / .011) ** 4)) * smoothstep(.09, .10, p[:, 2])
    return p + normals(p, f) * (.0011 * lips)[:, None]


def build_head(corners, base, move, body, body_faces):
    """Tête et cou : surface source la plus fine, portée comme les os et muscles voisins ; oreilles de HuBMAP."""
    p, f = weld(corners, np.arange(len(corners)).reshape(-1, 3)); p, f = compact(p, f[(p[f][:, :, 1] > 1.36).all(1)])
    # La face externe est une surface à part : celle qui porte le sommet du crâne.
    label = np.arange(len(p)); e = np.concatenate([f[:, [0, 1]], f[:, [1, 2]]])
    while True:
        low = np.minimum(label[e[:, 0]], label[e[:, 1]]); new = label.copy()
        np.minimum.at(new, e[:, 0], low); np.minimum.at(new, e[:, 1], low); new = new[new]
        if (new == label).all(): break
        label = new
    p, f = compact(p, f[label[f[:, 0]] == label[np.argmax(p[:, 1])]]); print("tête externe", len(f), "triangles")
    tree = KDTree(len(base))
    for i, q in enumerate(base.tolist()): tree.insert(q, i)
    tree.balance(); shift = np.empty_like(p)
    for i, q in enumerate(p.tolist()):
        near = tree.find_n(q, 16); w = np.array([1 / (d + .004) ** 2 for _, _, d in near]); shift[i] = w @ move[[j for _, j, _ in near]] / w.sum()
    mean = neighbours(f, len(p))
    for _ in range(40): shift = .4 * shift + .6 * mean(shift)
    p, f = refine(p + shift, f); p = taubin(p, f, 6); p = soft_features(p, f)
    # Raccord au tronc.
    level = neck_level(p); target = BVHTree.FromPolygons(body.tolist(), body_faces.tolist(), all_triangles=True)
    keep = level > NECK - .06; p, f = largest(p, f[keep[f].all(1)]); level = neck_level(p)
    p, gap = pull(p, f, smoothstep(NECK + .045, NECK + .003, level), target)
    print("cou : écart au raccord mm", round(float(np.linalg.norm(gap[abs(level - NECK) < .004], axis=1).mean() * 1000), 1))
    p, f = largest(*slice_level(p, f, neck_level(p), NECK + .0012, True))
    # Oreilles : absentes de la source masculine.
    for sg in (1, -1):
        radius = lambda q, sg=sg: np.where(q[:, 0] * sg > .035, np.hypot((q[:, 2] - EAR[2] - EAR_MOVE[2]) / EAR_SIZE[0], (q[:, 1] - EAR[1] - EAR_MOVE[1]) / EAR_SIZE[1]), 9) * .035
        middle = EAR * [sg, 1, 1]; ear = (body - middle) * EAR_SCALE + middle + EAR_MOVE; near = radius(ear); ear, ef = largest(ear, body_faces[(near[body_faces] < .052).all(1)]); ear, ef = refine(ear, ef)
        side = BVHTree.FromPolygons(p.tolist(), f.tolist(), all_triangles=True); rim = smoothstep(.022, .0335, radius(ear))
        # La pièce suit d'abord la tempe d'un bloc, puis son bord rejoint exactement la peau.
        line = np.flatnonzero(abs(radius(ear) - .034) < .002); step = np.mean([np.array(side.find_nearest(ear[i])[0]) - ear[i] for i in line], 0); ear = ear + step * [1, 0, 0]
        ear, gap = pull(ear, ef, rim, side); print("oreille", sg, "décalage", step.round(4), "bord mm", round(float(np.linalg.norm(gap[line], axis=1).mean() * 1000), 1))
        ear, ef = largest(*slice_level(ear, ef, radius(ear), .0338, False)); p, f = largest(*slice_level(p, f, radius(p), .035, True))
        p, f = sew(p, f, ear, ef, radius, .0344)
    return p, f


def main():
    records = json.loads((ROOT / "data/female_manifest.json").read_text(encoding="utf-8")); parts = records["parts"]
    system = {p["id"]: p["system"] for p in json.loads((ROOT / "data/catalog.json").read_text(encoding="utf-8"))}
    # Déplacement homme -> femme connu sur chaque os et chaque muscle.
    base, move, high = [], [], [[], []]
    for name, record in parts.items():
        if record["origin"] != "adapted" or system[name] not in ("skeleton", "muscles"): continue
        a, _ = glb(ROOT / f"models/male/{name}.glb"); b, _ = glb(ROOT / f"models/female/{name}.glb")
        keep = (abs(a[:, 0]) > .17) | (a[:, 1] < .40); base.append(a[keep]); move.append((b - a)[keep])
        keep = a[:, 1] > 1.28; high[0].append(a[keep][::2]); high[1].append((b - a)[keep][::2])
    base, move = np.concatenate(base), np.concatenate(move)
    high = [np.concatenate(h) for h in high]
    tree = KDTree(len(base))
    for i, p in enumerate(base.tolist()): tree.insert(p, i)
    tree.balance()
    bone = lambda n: glb(ROOT / f"models/female/{n}.glb")[0]
    def tip(p, share): return p[p[:, 1] < p[:, 1].min() + share * np.ptp(p[:, 1])].mean(0)

    raw = STL.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == json.loads((ROOT / "data/bodyparts3d_manifest.json").read_text(encoding="utf-8"))["parts"]["skin"]["sha256_stl"]["FMA7163"]
    corners = np.frombuffer(raw, np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]), offset=84)["v"].reshape(-1, 3).astype(float)
    dense = np.stack([corners[:, 0], corners[:, 2], -corners[:, 1] - 85], 1) * .001075  # comme import_bodyparts3d.py
    source = dense
    dense, tri = weld(dense, np.arange(len(dense)).reshape(-1, 3))
    limb = (abs(dense[:, 0]) > .15) & (dense[:, 1] > .55) & (dense[:, 1] < 1.25) | (dense[:, 1] < .32)
    whole = BVHTree.FromPolygons(dense.tolist(), tri.tolist(), all_triangles=True)
    dense, tri = compact(dense, tri[limb[tri].all(1)])
    # La peau source a une face interne : ne garder que ce qui voit l'extérieur.
    c = dense[tri]; middle = c.mean(1); nor = np.cross(c[:, 1] - c[:, 0], c[:, 2] - c[:, 0]); nor /= np.maximum(np.linalg.norm(nor, axis=1), 1e-30)[:, None]
    k = np.arange(48) + .5; phi = np.arccos(1 - 2 * k / 48); th = np.pi * (1 + 5 ** .5) * k
    rays = np.stack([np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)], 1)
    seen = np.zeros(len(tri), bool)
    for i in range(len(tri)):
        start = Vector(middle[i] + nor[i] * 2e-4); order = np.argsort(-(rays @ nor[i]))[:20]
        for j in order:
            if whole.ray_cast(start, Vector(rays[j]))[0] is None: seen[i] = True; break
    print("visibles", seen.sum(), flush=True)
    # Refermer les quelques triangles visibles mal classés.
    for _ in range(3):
        share = np.bincount(tri.ravel(), np.repeat(seen, 3), len(dense)) / np.maximum(np.bincount(tri.ravel(), minlength=len(dense)), 1)
        seen = share[tri].mean(1) > .5
    print("face externe", seen.sum(), "/", len(seen), flush=True)
    dense, tri = compact(dense, tri[seen])
    shift = np.empty_like(dense)
    for i, p in enumerate(dense.tolist()):
        near = tree.find_n(p, 24); w = np.array([1 / (d + .004) ** 2 for _, _, d in near]); shift[i] = w @ move[[j for _, j, _ in near]] / w.sum()
    mean = neighbours(tri, len(dense))
    for _ in range(60): shift = .4 * shift + .6 * mean(shift)
    own = dense + shift

    body, faces = weld(*glb(SOURCE)); target = BVHTree.FromPolygons(body.tolist(), faces.tolist(), all_triangles=True)
    pieces, seams = [], []
    for side, sg in (("gauche", 1), ("droit", -1)):
        wrist = (tip(bone(f"radius_{side}"), .05) + tip(bone(f"ulna_{side}"), .05)) / 2; elbow = tip(bone(f"humerus_{side}"), .06)
        axis = (wrist - elbow) / np.linalg.norm(wrist - elbow)
        arm = lambda p, axis=axis, wrist=wrist, sg=sg: ((p - wrist) @ axis, (p[:, 0] * sg > np.interp(p[:, 1], [.90, .97], [.178, .150])) & (p[:, 1] > .55))
        foot = lambda p, sg=sg: (-p[:, 1], (p[:, 0] * sg > 0) & (p[:, 1] < .32))
        for label, where, (a, b), normal, spot in (("avant-bras " + side, arm, FOREARM, axis, wrist), ("cheville " + side, foot, (-ANKLE[0], -ANKLE[1]), np.array([0, -1., 0]), np.zeros(3))):
            t, zone = where(own); p, f = largest(*compact(own, tri[zone[tri].all(1) & (t[tri] > a - .03).all(1)])); t, _ = where(p)
            bm = bmesh.new(); bm.from_mesh(mesh_of(p, f)); bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if e.is_boundary], sides=80); p, f = arrays(bm); bm.free()
            p = taubin(p, f, 6); t, _ = where(p); print(label, len(f), "triangles", flush=True)
            # Près du raccord, l'extrémité rejoint progressivement la peau de l'atlas.
            w = smoothstep(b, a, t); gap = np.zeros_like(p)
            for i in np.flatnonzero(w > 0): gap[i] = np.array(target.find_nearest(p[i])[0]) - p[i]
            print(label, "écart au raccord mm", round(float(np.linalg.norm(gap[abs(t - a) < .01], axis=1).mean() * 1000), 1), flush=True)
            near = neighbours(f, len(p)); touched = (w > 0)[:, None]
            soft = gap.copy()
            for _ in range(15): soft = np.where(touched, .5 * soft + .5 * near(soft), 0)
            blend = smoothstep(a + .03, a + .008, t)[:, None]; p = p + w[:, None] * (soft * (1 - blend) + gap * blend)
            p, f = cut(p, f, np.ones(len(p), bool), spot + normal * (a + .0012), -normal); p, f = largest(p, f)
            t, zone = where(body); body, faces = cut(body, faces, zone & (t > a - .02), spot + normal * a, normal)
            pieces.append((p, f)); seams.append((where, a))
    head, head_faces = build_head(source, high[0], high[1], *weld(*glb(SOURCE)))
    body, faces = largest(*slice_level(body, faces, neck_level(body), NECK, False))
    # Lisser le corps, sans toucher au bord des coupes.
    bm = bmesh.new(); bm.from_mesh(mesh_of(body, faces))
    bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=1, use_grid_fill=True)
    body, faces = arrays(bm); bm.free()
    edge = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]]); key, count = np.unique(np.sort(edge, 1), axis=0, return_counts=True)
    weight = np.ones((len(body), 1)); weight[key[count == 1].ravel()] = 0; 
    body = taubin(body, faces, 30, weight)
    # Coudre chaque extrémité.
    points, tris = body, faces
    for (p, f), (where, a) in zip(pieces, seams): points, tris = sew(points, tris, p, f, lambda q: where(q)[0], a, lambda q: where(q)[1])
    points, tris = sew(points, tris, head, head_faces, neck_level, NECK)
    volume = np.einsum("ij,ij->i", points[tris[:, 0]], np.cross(points[tris[:, 1]], points[tris[:, 2]])).sum() / 6
    assert volume > 0, "faces retournées"
    save(points, tris, records)


def normals(points, faces):
    cross = np.cross(points[faces[:, 1]] - points[faces[:, 0]], points[faces[:, 2]] - points[faces[:, 0]])
    total = np.stack([sum(np.bincount(faces[:, c], cross[:, k], len(points)) for c in range(3)) for k in range(3)], 1)
    length = np.linalg.norm(total, axis=1, keepdims=True); return total / np.where(length > 0, length, 1)


def clean(points, faces):
    area = np.linalg.norm(np.cross(points[faces[:, 1]] - points[faces[:, 0]], points[faces[:, 2]] - points[faces[:, 0]]), axis=1)
    return compact(points, faces[area > 1e-10])


def save(points, tris, records):
    def blob(kind, array):
        raw = struct.pack("<II", kind, len(array)) + array.tobytes(); packed = zlib.compress(raw, 9); return struct.pack("<II", len(raw), len(packed)) + packed
    p, f = clean(points, tris); n = normals(p, f); q = (np.round(p * 65536) / 65536).astype("<f4")
    out = ROOT / "models/super_female/skin.chd"
    out.write_bytes(b"CHD1" + struct.pack("<II", len(p), len(f)) + blob(36, q) + blob(36, (np.round(n * 128) / 128).astype("<f4")) + blob(30, f[:, [0, 2, 1]].astype("<i4").reshape(-1)))
    print("SUPER skin", len(f), "triangles", out.stat().st_size, "octets")
    obj = bpy.data.objects.new("skin", mesh_of(points, tris)); bpy.context.collection.objects.link(obj)
    mod = obj.modifiers.new("d", "DECIMATE"); mod.ratio = STANDARD / len(tris)
    bm = bmesh.new(); bm.from_mesh(obj.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()); p, f = arrays(bm)
    p, f = weld(p, f); p, f = clean(p, f); n = normals(p, f).astype("<f4"); p = p.astype("<f4")
    kind = ("<u4", 5125) if len(p) > 65535 else ("<u2", 5123); chunks = [p.tobytes(), n.tobytes(), f.astype(kind[0]).tobytes()]; views, at = [], 0
    for i, c in enumerate(chunks): views.append({"buffer": 0, "byteOffset": at, "byteLength": len(c), "target": 34963 if i == 2 else 34962}); at += len(c)
    doc = {"asset": {"version": "2.0", "generator": "build_female_skin.py"}, "scene": 0, "scenes": [{"nodes": [0]}], "nodes": [{"mesh": 0, "name": "skin"}],
        "meshes": [{"name": "skin", "primitives": [{"attributes": {"POSITION": 0, "NORMAL": 1}, "indices": 2}]}],
        "accessors": [{"bufferView": 0, "componentType": 5126, "count": len(p), "type": "VEC3", "min": p.min(0).tolist(), "max": p.max(0).tolist()},
            {"bufferView": 1, "componentType": 5126, "count": len(p), "type": "VEC3"}, {"bufferView": 2, "componentType": kind[1], "count": f.size, "type": "SCALAR"}],
        "bufferViews": views, "buffers": [{"byteLength": at}]}
    head = json.dumps(doc, separators=(",", ":")).encode(); head += b" " * (-len(head) % 4); body = b"".join(chunks); body += b"\0" * (-len(body) % 4)
    (ROOT / "models/female/skin.glb").write_bytes(struct.pack("<4sII", b"glTF", 2, 28 + len(head) + len(body)) + struct.pack("<I4s", len(head), b"JSON") + head + struct.pack("<I4s", len(body), b"BIN\0") + body)
    records["parts"]["skin"].update(triangles=len(f), bounds_min=p.min(0).tolist(), bounds_max=p.max(0).tolist(),
        note="Ajustée au corps adapté : silhouette affinée. La tête, le cou, les mains, les avant-bras, les chevilles et les pieds viennent de la peau adaptée du modèle masculin ; traits du visage adoucis par choix de dessin, oreilles de l'atlas féminin.")
    (ROOT / "data/female_manifest.json").write_text(json.dumps(records, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print("STANDARD skin", len(f), "triangles")


main()
