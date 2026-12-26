#!/usr/bin/env python3
"""Découpe la paroi du cœur en quatre cavités et un septum, et place la valve aortique, pour les deux corps.

Cavités : BodyParts3D FMA7274 (CC BY-SA 2.1 JP) est une paroi creuse d'un seul tenant. Elle est mise en
voxels, l'intérieur est fermé par les vaisseaux et séparé aux valves, puis chaque point de la paroi va
à la cavité la plus proche. Les faces entre deux pièces sont des limites de découpe, pas des surfaces réelles.
Corps féminin : même déplacement que le cœur adapté. Valve aortique : atlas HuBMAP (voir build_ligaments.py).

Usage : python3 scripts/build_heart.py <FMA7274.stl> <3d-vh-m-united.glb> <3d-vh-f-united.glb>
À lancer après build_female.py, build_ligaments.py, build_spinal_cord.py et build_ducts.py.
"""
import hashlib, json, sys
import numpy as np
import trimesh
from scipy import ndimage as nd
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
from skimage.feature import peak_local_max
from skimage.measure import marching_cubes
from skimage.segmentation import watershed
from build_female import ROOT
from build_female_native import atlas, part, simplify
from build_ligaments import save

STEP = .0007
PIECES = ["ventricle_left", "ventricle_right", "atrium_right", "atrium_left", "ventricular_septum"]
# Un point au centre de chaque cavité, dans le repère de l'application.
CENTERS = {"ventricle_left": (.049, 1.325, .040), "ventricle_right": (.011, 1.313, .069), "atrium_right": (-.019, 1.337, .028), "atrium_left": (.012, 1.338, .001)}
# Recoins séparés par les feuillets des valves ou par un étranglement, rattachés à leur cavité.
CORNERS = [("ventricle_left", (.045, 1.306, .017)), ("ventricle_right", (-.002, 1.299, .046)), ("ventricle_right", (.001, 1.327, .042)), ("atrium_left", (.042, 1.367, .036))]
VESSELS = ["aorta", "vena_cava", "vena_cava_superior", "pulmonary_arteries", "pulmonary_veins"]
SEPTUM = .015  # épaisseur maximale de paroi entre les deux ventricules comptée comme septum
CHAMBER_NOTE = "Pièce découpée dans la paroi du cœur ; ses bords de découpe sont approchés."
VALVE_NOTE = "Valve de l'atlas placée à la racine de l'aorte de l'application."


def voxels(points, faces, low, shape):
    """Volume intérieur d'un maillage fermé, par comptage des traversées le long de z."""
    cross = np.zeros((shape[0], shape[1], shape[2] + 1), np.int16); T = (points[faces] - low) / STEP + [1e-4, 1.3e-4, 0]; a = T[:, :, :2]
    first, last = np.ceil(a.min(1) - .5).astype(int), np.floor(a.max(1) - .5).astype(int)
    e, g = a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]; area = e[:, 0] * g[:, 1] - e[:, 1] * g[:, 0]
    for i in np.where((last >= first).all(1) & (abs(area) > 1e-12))[0]:
        x0, y0 = np.maximum(first[i], 0); x1, y1 = np.minimum(last[i], [shape[0] - 1, shape[1] - 1])
        if x1 < x0 or y1 < y0: continue
        X, Y = np.meshgrid(np.arange(x0, x1 + 1) + .5, np.arange(y0, y1 + 1) + .5, indexing="ij"); A, B, C = a[i]
        u = ((B[0] - X) * (C[1] - Y) - (B[1] - Y) * (C[0] - X)) / area[i]; v = ((C[0] - X) * (A[1] - Y) - (C[1] - Y) * (A[0] - X)) / area[i]; w = 1 - u - v
        hit = (u >= 0) & (v >= 0) & (w >= 0)
        if not hit.any(): continue
        z = (u * T[i, 0, 2] + v * T[i, 1, 2] + w * T[i, 2, 2])[hit]
        np.add.at(cross, (X[hit].astype(int), Y[hit].astype(int), np.clip(np.ceil(z - .5), 0, shape[2]).astype(int)), 1 if area[i] > 0 else -1)
    return np.cumsum(cross, 2)[:, :, :-1] != 0


def chambers(stl):
    m = trimesh.load(stl); v = np.asarray(m.vertices); p = np.stack([v[:, 0], v[:, 2], -(v[:, 1] + 85)], 1) * .001075  # repère de import_bodyparts3d.py
    low = p.min(0) - .006; shape = tuple(np.ceil((p.max(0) + .006 - low) / STEP).astype(int)); solid = lambda k: voxels(*part(k, "male")[:2], low, shape)
    wall = voxels(p, np.asarray(m.faces), low, shape); print("paroi : %.0f ml, maillage %.0f ml" % (wall.sum() * STEP ** 3 * 1e6, m.volume * 1e6 * 1.075 ** 3 / 1e9))
    vessels = np.any([solid(k) for k in VESSELS], 0); veins = solid("pulmonary_veins")
    r = 3; shut = np.pad(wall | vessels | solid("valve_pulmonary"), r + 2)
    shut = (nd.distance_transform_edt(nd.distance_transform_edt(~shut) <= r) > r)[(slice(r + 2, -r - 2),) * 3]
    inside = nd.binary_fill_holes(shut) & ~wall & ~(vessels & ~veins); valves = solid("valve_mitral") | solid("valve_tricuspid")
    depth = nd.gaussian_filter(nd.distance_transform_edt(inside & ~nd.binary_dilation(valves)), 2)
    seeds = np.zeros(shape, int); peaks = peak_local_max(depth, min_distance=8, threshold_abs=4); places = low + peaks * STEP
    known = [(PIECES.index(k) + 1, c) for k, c in [*CENTERS.items(), *CORNERS]]; found = set()
    for n, (cell, place) in enumerate(zip(peaks, places)):
        gap = [np.linalg.norm(place - c) for _, c in known]; seeds[tuple(cell)] = known[int(np.argmin(gap))][0] if min(gap) < .004 else 90 + n; found.add(int(np.argmin(gap)) if min(gap) < .004 else -1)
    assert set(range(len(known))) <= found, "cavité introuvable"
    label = watershed(-depth, seeds, mask=inside); label[label > 4] = 0
    print("cavités (ml) :", {k: round(float((label == i + 1).sum() * STEP ** 3 * 1e6)) for i, k in enumerate(PIECES[:4])})
    far = np.stack([nd.gaussian_filter(nd.distance_transform_edt(label != i + 1) * STEP, 3) for i in range(4)])
    # Le septum reste à l'intérieur du cœur : en surface, les deux ventricules se touchent.
    deep = nd.gaussian_filter(nd.distance_transform_edt(wall | inside | vessels) * STEP, 2)
    owner = far.argmin(0); owner[(far[0] + far[1] < SEPTUM) & (owner < 2) & (deep > .006)] = 4
    score = np.stack([nd.gaussian_filter((owner == i).astype(np.float32), 2.5) for i in range(5)])
    skin = nd.gaussian_filter(np.where(wall, nd.distance_transform_edt(wall) - .5, .5 - nd.distance_transform_edt(~wall)).astype(np.float32), .6)
    out = {}
    for i, name in enumerate(PIECES):
        rest = np.delete(score, i, 0).max(0); field = np.minimum(skin, (score[i] - rest) * 4 - .5)  # un demi-millimètre entre deux pièces : deux faces confondues scintilleraient
        q, f, _, _ = marching_cubes(np.pad(field, 1, constant_values=-1), 0); q = low + (q - 1 + .5) * STEP
        m = trimesh.Trimesh(q, f[:, ::-1]); m = max(m.split(only_watertight=False), key=lambda x: len(x.faces))
        trimesh.smoothing.filter_taubin(m, iterations=6)
        if m.volume < 0: m.invert()
        out[name] = simplify(np.asarray(m.vertices), np.asarray(m.faces), 9000)
        print("  %s : %d triangles, %.0f ml" % (name, len(out[name][1]), m.volume * 1e6))
    return out


def root_of(points, faces):
    """Centre, direction du sang et rayon du disque qui ferme le bas de l'aorte."""
    m = trimesh.Trimesh(points, faces, process=False); low = m.triangles_center; aim = m.face_normals @ np.array([.54, -.84, 0])
    near = (low[:, 1] < low[:, 1].max() - .02) & (low[:, 2] > 0) & (aim > .97); spots = low[near]; area = m.area_faces[near]
    keep = np.linalg.norm(spots - np.average(spots, axis=0, weights=area), axis=1) < .03; spots, area = spots[keep], area[keep]
    normal = (m.face_normals[near][keep] * area[:, None]).sum(0); normal /= np.linalg.norm(normal)
    return np.average(spots, axis=0, weights=area), -normal, np.sqrt(area.sum() / np.pi)


def aortic_valve(A, sex):
    p, f = simplify(*A["aortic_valve"][:2], 10 ** 7)
    center, flow, size = root_of(*part("aorta", sex)[:2])
    # L'anneau où la valve touche l'aorte de l'atlas vient se poser sur le bas de l'aorte de l'application.
    e = np.sort(np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), 1); e, n = np.unique(e, axis=0, return_counts=True); e = e[n == 1]
    rims = connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(len(p),) * 2), directed=False)[1]
    rims = [p[np.unique(e[rims[e[:, 0]] == k])] for k in np.unique(rims[e[:, 0]])]; ring = max(rims, key=lambda q: np.linalg.norm(q - q.mean(0), axis=1).mean())
    middle = (ring.min(0) + ring.max(0)) / 2; axis = np.linalg.svd(ring - ring.mean(0), full_matrices=False)[2][2]
    axis *= np.sign(axis @ (middle - p.mean(0)))
    def frame(z, toward): x = toward - z * (toward @ z); x /= np.linalg.norm(x); return np.stack([x, np.cross(z, x), z])
    lung = lambda q: (q.min(0) + q.max(0)) / 2
    R = frame(flow, lung(part("valve_pulmonary", sex)[0]) - center).T @ frame(axis, lung(A["pulmonary_valve"][0]) - middle)
    scale = size / np.median(np.linalg.norm(ring - middle, axis=1)); q = (p - middle) @ R.T * scale + center
    print(sex, "valve aortique : échelle %.2f, rayon %.0f mm, anneau de %d points" % (scale, size * 1000, len(ring)))
    return q, f


def main():
    stl, male_atlas, female_atlas = sys.argv[1:4]; pieces = chambers(stl)
    source = {"fma": ["FMA7274"], "sha256_stl": {"FMA7274": hashlib.sha256(open(stl, "rb").read()).hexdigest()}}
    derived = {"dataset": "BodyParts3D 3.0", "license": "CC BY-SA 2.1 Japan", "parts": {}}
    female_path, male_path = ROOT / "data/female_manifest.json", ROOT / "data/hubmap_male_manifest.json"
    female, male = json.loads(female_path.read_text()), json.loads(male_path.read_text())
    before, after = part("heart", "male")[0], part("heart", "female")[0]; assert len(before) == len(after); tree = cKDTree(before)
    def record(name, sex, p, f):
        r = save(name, sex, p, f, "", CHAMBER_NOTE); r.pop("source_nodes"); return {**r, "origin": "derived", **source}
    for name, (p, f) in pieces.items():
        derived["parts"][name] = record(name, "male", p, f)
        gap, i = tree.query(p, k=16); w = 1 / (gap + .002) ** 2; w /= w.sum(1, keepdims=True)
        female["parts"][name] = record(name, "female", p + ((after - before)[i] * w[..., None]).sum(1), f)
    for sex, path, parts in (("male", male_atlas, male["parts"]), ("female", female_atlas, female["parts"])):
        A = {k.removeprefix("VH_M_"): v for k, v in atlas(path).items()}; parts["valve_aortic"] = save("valve_aortic", sex, *aortic_valve(A, sex), "aortic_valve", VALVE_NOTE)
    for path, data in ((female_path, female), (male_path, male), (ROOT / "data/heart_v24_manifest.json", derived)): path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    print("COEUR_OK")


if __name__ == "__main__":
    main()
