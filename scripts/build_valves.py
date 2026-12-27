#!/usr/bin/env python3
"""V36 : reconstruit les quatre valves du cœur, fermées et ouvertes, avec leurs cordages, pour les deux corps.

Pourquoi : BodyParts3D n'a qu'un feuillet de la valve mitrale sur deux et deux feuillets de la tricuspide sur trois.
Les atlas HuBMAP ont des feuillets complets, mais figés à moitié ouverts ; les étirer donne des surfaces froissées.

Mesuré : le contour de chaque passage, la place et le rayon des valves de sortie, les pointes des muscles papillaires.
Reconstitué : la forme des feuillets fermés et ouverts, leur épaisseur, et les cordages. Le nombre de feuillets et leur
répartition suivent l'anatomie usuelle et, pour la tricuspide, l'atlas HuBMAP masculin.

Le maillage est enregistré fermé. Le chemin de chaque sommet vers la position ouverte est rangé dans TEXCOORD_0 et
TEXCOORD_1 (mètres x 20), la normale ouverte dans COLOR_0 ; shaders/living.gdshaderinc les lit.

Usage : python3 scripts/build_valves.py <dossier>, où <dossier>/<male|female>/valve_*.glb sont les valves d'avant la V36
(version 6f5873b du dépôt), qui donnent la place des valves de sortie. À lancer après build_heart.py et build_female.py. Dépendances : celles de build_female_native.py.
"""
import json, sys
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
from build_female import ROOT, normals, write_glb
from build_female_native import part

UNIT = 20
BINS = 180
THICK = .00035  # demi-épaisseur d'un feuillet
NU, NV = 33, 9  # points le long d'un feuillet, et de l'anneau au bord libre
GRID = np.linspace(-np.pi, np.pi, BINS, endpoint=False)
unit = lambda v: v / np.linalg.norm(v)
middle = lambda p: (p.min(0) + p.max(0)) / 2
NOTE = "Valve reconstituée à la taille du cœur de l'application : la forme des feuillets, ouverts ou fermés, est un dessin pédagogique."
CORDS = " Les cordages sont eux aussi reconstitués, jusqu'aux muscles papillaires de BodyParts3D."


def basis(axis, toward):
    x = unit(toward - axis * (toward @ axis)); return np.stack([x, np.cross(axis, x), axis])


def around(values, theta):
    return np.interp((theta + np.pi) % (2 * np.pi) - np.pi, np.r_[GRID, np.pi], np.r_[values, values[0]])


def per_angle(theta, value, pick, sigma):
    """Une valeur par angle, trous comblés, lissée."""
    k = ((theta + np.pi) / (2 * np.pi) * BINS).astype(int) % BINS; out = np.full(BINS, np.nan)
    for i in range(BINS):
        near = value[np.minimum((k - i) % BINS, (i - k) % BINS) <= 1]
        if len(near): out[i] = pick(near)
    good = np.where(~np.isnan(out))[0]; out = np.interp(np.arange(BINS), np.r_[good - BINS, good, good + BINS], np.tile(out[good], 3))
    freq = np.arange(BINS // 2 + 1); return np.fft.irfft(np.fft.rfft(out) * np.exp(-.5 * (freq * sigma * 2 * np.pi / BINS) ** 2), BINS)


def polar(q): return np.hypot(q[:, 0], q[:, 1]), np.arctan2(q[:, 1], q[:, 0])


def passage(sex, atrium, others, center, axis, toward):
    """Contour intérieur du passage entre une oreillette et son ventricule, là où les deux pièces se touchent."""
    A = part(atrium, sex)[0]; B = np.concatenate([part(o, sex)[0] for o in others]); joint = A[cKDTree(B).query(A)[0] < .0016]
    center, axis = np.array(center), unit(np.array(axis))
    for _ in range(12):
        R = basis(axis, toward - center); q = (joint - center) @ R.T; q = q[abs(q[:, 2]) < .02]; r, t = polar(q)
        ring = per_angle(t, r, np.min, 5); keep = r < around(ring, t) + .003; height = per_angle(t[keep], q[keep, 2], np.median, 8)
        world = center + np.stack([ring * np.cos(GRID), ring * np.sin(GRID), height], 1) @ R
        center = world.mean(0); normal = np.linalg.svd(world - center)[2][2]; axis = unit(axis + .3 * normal * np.sign(normal @ axis))
    return center, R, ring, height


def tube_of(points, axis, toward):
    """Centre, repère et rayon moyen d'une valve de sortie déjà placée."""
    center, axis = middle(points), unit(np.array(axis))
    for _ in range(8):
        R = basis(axis, toward - center); r, t = polar((points - center) @ R.T); wall = per_angle(t, r, np.max, 8)
        center = center + np.array([(wall * np.cos(GRID)).mean() * 2, (wall * np.sin(GRID)).mean() * 2, 0]) @ R * .5
    return center, R, wall


def leaflet(a, b, ring, height, inlet, bow, scallops):
    """Surface moyenne d'un feuillet entre deux commissures : grille fermée et grille ouverte, dans le repère de la valve."""
    size = np.median(ring); span = (b - a) % (2 * np.pi); u, v = np.meshgrid(np.linspace(0, 1, NU), np.linspace(0, 1, NV), indexing="ij")
    th = a + u * span; R = around(ring, th); belly = np.sin(np.pi * u); hinge = np.stack([R * np.cos(th), R * np.sin(th), around(height, th)], -1)
    ends = [np.array([np.cos(c), np.sin(c)]) * around(ring, c) * .94 for c in (a, b)]; own = np.array([np.cos(a + span / 2), np.sin(a + span / 2)])
    if bow is None:
        # Trois feuillets : chaque bord suit deux branches d'une étoile qui se rejoignent au centre.
        reach = np.sqrt((1 - 2 * u) ** 2 + .004) - .063 * (1 - (1 - 2 * u) ** 2); line = np.where((u < .5)[..., None], ends[0], ends[1]) * np.clip(reach, 0, 1)[..., None]
    else:
        # Deux feuillets : une seule ligne courbe, commune aux deux.
        line = ends[0] * (1 - u)[..., None] + ends[1] * u[..., None] + np.array([-1, 0]) * (bow * size * belly ** 1.0)[..., None]
    line = line + own * (THICK * .8)
    if inlet:
        cleft = 1 - .16 * scallops * np.exp(-((np.abs(u - .5) - .17) / .045) ** 2)
        shut_z = size * (.10 + .24 * belly); open_z = size * (.14 + .80 * belly ** .8) * cleft; open_r = R * (.93 - .16 * belly)
        shut = np.concatenate([line, shut_z[..., None]], -1); opened = np.stack([open_r * np.cos(th), open_r * np.sin(th), open_z], -1)
        # Fermé, le feuillet se bombe un peu vers l'oreillette, puis plonge au contact de l'autre.
        S = hinge + (shut - hinge) * v[..., None]; S[..., 2] += size * belly * (-.13 * np.sin(np.pi * v ** .8) + .10 * np.maximum(v - .8, 0) / .2)
        O = hinge + (opened - hinge) * v[..., None]; grow = 1 + .05 * np.sin(np.pi * v) * belly; O[..., 0] *= grow; O[..., 1] *= grow
    else:
        # Valve de sortie : l'attache monte vers les commissures et dessine une couronne à trois pointes.
        rise = size * .92; hinge[..., 2] += rise * np.abs(2 * u - 1) ** 2.2; top = around(height, th) + rise
        shut = np.concatenate([line, (top - size * (.05 + .22 * belly))[..., None]], -1)
        S = hinge + (shut - hinge) * v[..., None]; S[..., 2] -= size * .24 * belly * np.sin(np.pi * v) ** .9
        open_r = R * (.94 - .10 * belly); O = hinge + (np.stack([open_r * np.cos(th), open_r * np.sin(th), top + size * .02 * belly], -1) - hinge) * v[..., None]
    return S, O


def sheet(M):
    """Feuille épaisse et fermée autour d'une grille."""
    du, dv = np.gradient(M, axis=0), np.gradient(M, axis=1); n = np.cross(du, dv); n /= np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-12)
    return np.concatenate([(M + n * THICK).reshape(-1, 3), (M - n * THICK).reshape(-1, 3)])


def sheet_faces(nu, nv):
    i = np.arange(nu * nv).reshape(nu, nv); quad = lambda a, b, c, d: np.concatenate([np.stack([a, b, c], -1).reshape(-1, 3), np.stack([a, c, d], -1).reshape(-1, 3)])
    top = quad(i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]); n = nu * nv; rim = np.r_[i[:-1, 0], i[-1, :-1], i[:0:-1, -1], i[0, :0:-1]]; after = np.roll(rim, -1)
    return np.concatenate([top, top[:, ::-1] + n, quad(after, rim, rim + n, after + n)])


def tube(S, O, radius, sides, closed):
    """Tube autour d'une ligne, dans ses deux positions."""
    out = []
    for line in (S, O):
        d = np.roll(line, -1, 0) - np.roll(line, 1, 0) if closed else np.gradient(line, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True)
        side = np.cross(d, [.3, .5, .81]); side /= np.linalg.norm(side, axis=1, keepdims=True); w = np.linspace(0, 2 * np.pi, sides, endpoint=False)
        out.append((line[:, None] + radius * (np.cos(w)[None, :, None] * side[:, None] + np.sin(w)[None, :, None] * np.cross(d, side)[:, None])).reshape(-1, 3))
    n = len(S); i = np.arange(n if closed else n - 1)[:, None]; j = (i + 1) % n; k = np.arange(sides)[None]; m = (k + 1) % sides
    a, b, c, e = (x.ravel() for x in np.broadcast_arrays(i * sides + k, i * sides + m, j * sides + m, j * sides + k)); f = np.concatenate([np.stack([a, b, c], 1), np.stack([a, c, e], 1)])
    if not closed:
        for start, flip in ((0, 1), ((n - 1) * sides, -1)): f = np.concatenate([f, np.array([[start, start + q + 1, start + q] for q in range(1, sides - 1)])[:, ::flip]])
    return out[0], out[1], f


def tips(sex, muscle, center):
    """Pointe de chaque muscle papillaire, un peu sous sa surface."""
    p, f = part(muscle, sex)[:2]; e = np.concatenate([f[:, [0, 1]], f[:, [1, 2]]]); label = connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(len(p),) * 2))[1]; out = []
    for k in np.unique(label):
        q = p[label == k]
        if len(q) < 60: continue
        far = np.linalg.norm(q - center, axis=1); near = q[far < far.min() + .003].mean(0); out.append(near + unit(q.mean(0) - near) * .0015)
    return np.array(out)


def valve(center, R, ring, height, commissures, inlet, bow=None, scallops=(0, 0, 0), papillary=None):
    S, O, F = [], [], []; at = 0
    def add(s, o, f):
        nonlocal at
        # Les faces regardent vers l'extérieur.
        t = s[f]; f = f if np.einsum("ij,ij->i", t[:, 0] - s.mean(0), np.cross(t[:, 1] - s.mean(0), t[:, 2] - s.mean(0))).sum() > 0 else f[:, ::-1]
        S.append(s); O.append(o); F.append(f + at); at += len(s)
    points = (papillary - center) @ R.T if papillary is not None else None; edges = []
    for k, a in enumerate(commissures):
        b = commissures[(k + 1) % len(commissures)]; s, o = leaflet(a, b, ring, height, inlet, bow, scallops[k]); edges.append((s, o)); add(sheet(s), sheet(o), sheet_faces(NU, NV))
    # Anneau, ou couronne d'attache des valves de sortie.
    line = np.concatenate([s[:-1, 0] for s, _ in edges]); add(*tube(line, line, .0008, 6, True))
    if papillary is not None:
        angle = np.arctan2(points[:, 1], points[:, 0])
        for k, (s, o) in enumerate(edges):
            for u in np.linspace(.07, .93, 9):
                i = int(round(u * (NU - 1))); place = commissures[k] if u < .5 else commissures[(k + 1) % len(commissures)]
                m = int(np.argmin(np.abs(np.angle(np.exp(1j * (angle - place)))))); end = points[m] + .0007 * np.array([np.cos(9 * u + k), np.sin(9 * u + k), 0]); w = np.linspace(0, 1, 7)[:, None]
                add(*tube(s[i, -1] * (1 - w) + end * w, o[i, -1] * (1 - w) + end * w, .00028, 5, False))
    S, O, F = np.concatenate(S), np.concatenate(O), np.concatenate(F); return center + S @ R, center + O @ R, F


def save(name, sex, S, O, F, note):
    S = S.astype(np.float32); O = O.astype(np.float32); n, m = normals(S.astype(float), F).astype(np.float32), normals(O.astype(float), F).astype(np.float32); path = ((O - S) * UNIT).astype(np.float32)
    assert len(S) < 65536; color = np.c_[np.round((m * .5 + .5) * 255), np.full(len(m), 255)].astype(np.uint8); index = F.astype(np.uint16)
    arrays = [(S, "VEC3", 5126), (n, "VEC3", 5126), (path[:, :2], "VEC2", 5126), (np.c_[path[:, 2], np.zeros(len(S))].astype(np.float32), "VEC2", 5126), (color, "VEC4", 5121), (index, "SCALAR", 5123)]
    views, access, chunks, at = [], [], [], 0
    for i, (x, kind, code) in enumerate(arrays):
        x = np.ascontiguousarray(x); raw = x.tobytes(); views.append({"buffer": 0, "byteOffset": at, "byteLength": len(raw), "target": 34963 if i == 5 else 34962})
        access.append({"bufferView": i, "componentType": code, "count": x.size if i == 5 else len(x), "type": kind}); raw += b"\0" * (-len(raw) % 4); chunks.append(raw); at += len(raw)
    access[0].update(min=S.min(0).tolist(), max=S.max(0).tolist()); access[4]["normalized"] = True
    doc = {"asset": {"version": "2.0", "generator": "build_valves.py"}, "scene": 0, "scenes": [{"nodes": [0]}], "nodes": [{"mesh": 0, "name": name}],
        "meshes": [{"name": name, "primitives": [{"attributes": {"POSITION": 0, "NORMAL": 1, "TEXCOORD_0": 2, "TEXCOORD_1": 3, "COLOR_0": 4}, "indices": 5}]}], "accessors": access, "bufferViews": views, "buffers": [{"byteLength": at}]}
    asset = f"models/{sex}/{name}.glb"; write_glb(ROOT / asset, doc, b"".join(chunks))
    return {"origin": "rebuilt", "note": note, "triangles": len(F), "bounds_min": S.min(0).tolist(), "bounds_max": S.max(0).tolist(), "asset": asset}


def build(old):
    """Positions fermée et ouverte des quatre valves, par corps."""
    even = np.radians([-120, 0, 120]); a, b = part("heart", "male")[0], part("heart", "female")[0]; assert len(a) == len(b); result = {}
    # Le cœur féminin a les mêmes sommets : une transformation affine y place les repères de départ, puis tout est mesuré sur place.
    fit = np.linalg.lstsq(np.c_[a, np.ones(len(a))], b, rcond=None)[0]
    for sex in ("male", "female"):
        place = (lambda p: np.array(p, float)) if sex == "male" else (lambda p: np.r_[p, 1] @ fit)
        turn = (lambda v: unit(np.array(v, float))) if sex == "male" else (lambda v: unit(np.linalg.solve(fit[:3], np.array(v, float))))  # normale d'un plan
        before = lambda name: old(name, sex); aortic, lung = middle(before("valve_aortic")), middle(before("valve_pulmonary")); out = result[sex] = {}
        def inlet(name, atrium, ventricle, center, axis, angles, muscle, **shape):
            c, R, ring, h = passage(sex, atrium, [ventricle, "ventricular_septum"], place(center), turn(axis), aortic); print(sex, name, "rayon %.1f mm" % (np.median(ring) * 1e3))
            out[name] = valve(c, R, ring, h, np.radians(angles), True, papillary=tips(sex, muscle, c), **shape)
        def outlet(name, axis, toward, base):
            p = before(name); c, R, wall = tube_of(p, axis, toward); ring = (np.full(BINS, np.median(wall)) * .6 + wall * .4) * .92; print(sex, name, "rayon %.1f mm" % (np.median(ring) * 1e3))
            out[name] = valve(c, R, ring, np.full(BINS, ((p - c) @ R.T)[:, 2].min() + base), even, False)
        inlet("valve_mitral", "atrium_left", "ventricle_left", (.0262, 1.330, .0159), (.669, -.234, .705), [-68, 68], "papillary_gauche", bow=.62, scallops=(0, 1))
        inlet("valve_tricuspid", "atrium_right", "ventricle_right", (-.0072, 1.3248, .0465), (.735, -.297, .61), [-120, 6, 96], "papillary_droit")
        outlet("valve_pulmonary", turn((.312, .95, .024)), aortic, .0025)
        outlet("valve_aortic", (-.54, .84, 0), lung, .003)
    return result


def reader(folder):
    """Lit les valves d'avant la V36, dans le projet ou dans un dossier <corps>/<nom>.glb."""
    def read(name, sex):
        if folder is None: return part(name, sex)[0]
        import trimesh; return np.asarray(trimesh.load(Path(folder) / sex / (name + ".glb"), force="mesh", process=False).vertices)
    return read


if __name__ == "__main__":
    result = build(reader(sys.argv[1] if len(sys.argv) > 1 else None)); records = {}
    for sex, valves in result.items(): records[sex] = {n: save(n, sex, *v, NOTE + (CORDS if n in ("valve_mitral", "valve_tricuspid") else "")) for n, v in valves.items()}
    (ROOT / "data/valves_v36_manifest.json").write_text(json.dumps({"dataset": "Reconstruction de l'application, d'après BodyParts3D 3.0 et les atlas HuBMAP v1.5", "license": "CC BY-SA 2.1 Japan", "parts": records["male"]}, ensure_ascii=False, indent=1) + "\n")
    path = ROOT / "data/female_manifest.json"; female = json.loads(path.read_text()); female["parts"].update(records["female"]); path.write_text(json.dumps(female, ensure_ascii=False, indent=1) + "\n")
    print("VALVES_OK", {n: r["triangles"] for n, r in records["male"].items()})
