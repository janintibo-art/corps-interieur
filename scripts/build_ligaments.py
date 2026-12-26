#!/usr/bin/env python3
"""Pose les ligaments et ménisques du genou (deux sexes) et les ligaments de l'utérus des atlas HuBMAP.

Sources, CC BY 4.0, Browne K., Schlehlein H. :
 3D Reference Organ Set for Male v1.5 (Visible Human Male), https://doi.org/10.48539/HBM646.RKKC.257
 3D Reference Organ Set for Female v1.5 (Visible Human Female), https://doi.org/10.48539/HBM352.BTSQ.586

Usage : python3 scripts/build_ligaments.py <3d-vh-m-united.glb> <3d-vh-f-united.glb>
À lancer après build_female.py. Dépendances : celles de build_female_native.py.

Genou : chaque os de l'atlas (fémur, tibia, patella, fibula) est recalé seul sur l'os de l'application.
Un ligament suit les os auxquels il s'attache, au prorata de sa distance à chacun, puis il est écarté
des os qu'il traverserait. Utérus : même transformation que les organes du bassin féminin.
"""
import hashlib, json, sys
import numpy as np
import trimesh
from scipy.spatial import cKDTree
from build_female import ROOT, normals, write_glb
from build_female_native import atlas, part, pelvis_map, relax, simplify, smoothstep

DOI = {"male": "https://doi.org/10.48539/HBM646.RKKC.257", "female": "https://doi.org/10.48539/HBM352.BTSQ.586"}
# Portion de chaque os utilisée, en mètres autour du plateau tibial.
BONES = {"femur": (.055, -.02), "tibia": (.02, -.06), "patella": (1, -1), "fibula": (.02, -.05)}
# pièce : (os d'attache, noms possibles dans les atlas)
KNEE = {
    "ligament_cruciate_anterior": (("femur", "tibia"), ("anterior_cruciate_ligament_of_knee_joint_{L}", "anterior_cruciate_ligament_of_knee_{L}")),
    "ligament_cruciate_posterior": (("femur", "tibia"), ("posterior_cruciate_ligament_of_knee_joint_{L}", "posterior_cruciate_ligament_of_knee_{L}")),
    "ligament_collateral_tibial": (("femur", "tibia"), ("{side}_tibial_collateral_ligament", "{side}_tibial_collaterial_ligament")),
    "ligament_collateral_fibular": (("femur", "fibula"), ("fibular_collateral_ligament_{L}",)),
    "ligament_anterolateral": (("femur", "tibia"), ("anterolateral_ligament_of_knee_{L}",)),
    "ligament_patellar": (("patella", "tibia"), ("patellar_ligament_{L}",)),
    "meniscus": (("tibia",), ("meniscus_{L}",)),
}
UTERUS = {
    "ligament_uterus_round": ("right_round_ligament_of_uterus", "left_round_ligament_of_uterus"),
    "ligament_uterosacral": ("right_uterosacral_ligament", "left_uterosacral_ligament"),
    "ligament_uterus_cardinal": ("right_cardinal_ligament_of_uterus", "left_cardinal_ligament_of_uterus"),
    "ligament_ovary_suspensory": ("suspensory_ligament_of_ovary_R", "suspensory_ligament_of_ovary_L"),
    "ligament_ovary": ("ovarian_ligament_R", "ovarian_ligament_L"),
}
KNEE_NOTE = "Pièce de l'atlas recalée sur les os du genou de l'application."
UTERUS_NOTE = "Pièce de l'atlas placée avec l'utérus, profondeur réduite pour tenir dans le bassin adapté."


def dense(mesh, count=20000):
    m = trimesh.Trimesh(*mesh, process=False); points, face = trimesh.sample.sample_surface(m, count, seed=1)
    return np.asarray(points), m.face_normals[face]


def fit(s, d):
    """Similitude qui amène les points s sur d, plus proches voisins dans les deux sens."""
    T, t, tree = np.eye(3), d.mean(0) - s.mean(0), cKDTree(d)
    for _ in range(60):
        q = s @ T.T + t; a, i = tree.query(q); b, j = cKDTree(q).query(d)
        near, back = a < np.quantile(a, .8), b < np.quantile(b, .8)
        P, Q = np.concatenate([s[near], s[j[back]]]), np.concatenate([d[i[near]], d[back]])
        x, y = P - P.mean(0), Q - Q.mean(0); U, S, V = np.linalg.svd(x.T @ y); R = (U @ V).T
        T = np.clip(S.sum() / (x ** 2).sum(), .88, 1.12) * R; t = Q.mean(0) - T @ P.mean(0)
    return T, t, np.median(tree.query(s @ T.T + t)[0]) * 1000


class Surface:
    def __init__(self, mesh): self.points, self.normals = dense(mesh, 60000); self.tree = cKDTree(self.points)
    def signed(self, p):
        d, i = self.tree.query(p, k=8); n = self.normals[i].mean(1); n /= np.linalg.norm(n, axis=1).clip(1e-9)[:, None]
        return np.einsum("ij,ij->i", p - self.points[i].mean(1), n), n, d[:, 0]


def knee(A, sex, side):
    L, english = ("R", "right") if side == "droit" else ("L", "left"); out = {}
    top = A[f"tibia_{L}"][0][:, 1].max(); goal = part(f"tibia_{side}", sex)[0][:, 1].max(); moves, before, after = {}, {}, {}
    for bone, (up, down) in BONES.items():
        src, dst = A[f"{bone}_{L}"], part(f"{bone}_{side}", sex)
        cut = lambda p, y: (lambda q: q[:4000])(p[(p[:, 1] < y + up) & (p[:, 1] > y + down)])
        T, t, error = fit(cut(dense(src)[0], top), cut(dense(dst)[0], goal)); moves[bone] = (T, t)
        before[bone] = cKDTree(dense(src, 60000)[0]); after[bone] = Surface(dst)
        print(sex, side, bone, "écart médian %.1f mm" % error)
    for name, (bones, nodes) in KNEE.items():
        node = next(n for n in (n.format(L=L, side=english) for n in nodes) if n in A)
        p, f = simplify(*A[node][:2], 10 ** 7)
        gap = np.stack([before[b].query(p)[0] for b in bones], 1)
        w = np.ones((len(p), 1))
        if len(bones) == 2:
            share = gap[:, 0] / gap.sum(1)
            if name == "ligament_patellar": share = (p[:, 1].max() - p[:, 1]) / np.ptp(p[:, 1])  # il longe le tibia sans le toucher
            first = 1 - smoothstep(.05, .95, share); w = relax(np.stack([first, 1 - first], 1), f, 5)
        q = sum((p @ moves[b][0].T + moves[b][1]) * w[:, [i]] for i, b in enumerate(bones))
        # Les insertions rejoignent la surface de l'os, puis tout ce qui traverse un os en est écarté.
        for _ in range(25):
            pull = np.zeros_like(q); total = np.zeros(len(q)) + 1e-9
            for i, bone in enumerate(bones):
                s, n, d = after[bone].signed(q); held = np.clip(1.5 - gap[:, i] / .003, 0, 1)
                pull += n * (held * np.clip(gap[:, i] - s, -.004, .004))[:, None]; total += held
            q += .5 * relax(pull / np.maximum(total, 1)[:, None], f, 12)
        for _ in range(12):
            push = np.zeros_like(q)
            for surface in after.values():
                s, n, d = surface.signed(q); push += n * np.where(d < .012, np.clip(.0003 - s, 0, .003), 0)[:, None]
            q += relax(push, f, 2)
        inside = max((-surface.signed(q)[0][surface.signed(q)[2] < .012]).max(initial=0) for surface in after.values())
        print("  %s : %.1f mm au plus dans un os" % (name, inside * 1000))
        out[name] = (q, f, node)
    # Une seule pièce dans l'atlas pour les deux ménisques : le médial est du côté de l'autre genou.
    q, f, node = out.pop("meniscus"); pieces = trimesh.Trimesh(q, f, process=False).split(only_watertight=False)
    pieces = sorted(pieces, key=lambda m: -len(m.faces)); print("  ménisques :", [len(m.faces) for m in pieces][:5])
    middle = part(f"tibia_{side}", sex)[0]; middle = middle[middle[:, 1] > goal - .02][:, 0].mean()
    for key in ("medial", "lateral"):
        chosen = [m for m in pieces if (abs(m.vertices[:, 0].mean()) < abs(middle)) == (key == "medial")]; joined = trimesh.util.concatenate(chosen)
        out["meniscus_" + key] = (np.asarray(joined.vertices), np.asarray(joined.faces), node)
    return {f"{k}_{side}": v for k, v in out.items()}


def save(name, sex, points, faces, node, note):
    points, faces = simplify(points, faces, 10 ** 7); points = points.astype(np.float32)
    nor = normals(points.astype(float), faces).astype(np.float32); index = faces.astype(np.uint16); assert len(points) < 65536
    chunks = [points.tobytes(), nor.tobytes(), index.tobytes()]; chunks[2] += b"\0" * (-len(chunks[2]) % 4); views, at = [], 0
    for i, raw in enumerate(chunks): views.append({"buffer": 0, "byteOffset": at, "byteLength": len(raw), "target": 34963 if i == 2 else 34962}); at += len(raw)
    views[2]["byteLength"] = index.nbytes
    doc = {"asset": {"version": "2.0", "generator": "build_ligaments.py"}, "scene": 0, "scenes": [{"nodes": [0]}], "nodes": [{"mesh": 0, "name": name}],
        "meshes": [{"name": name, "primitives": [{"attributes": {"POSITION": 0, "NORMAL": 1}, "indices": 2}]}],
        "accessors": [{"bufferView": 0, "componentType": 5126, "count": len(points), "type": "VEC3", "min": points.min(0).tolist(), "max": points.max(0).tolist()},
            {"bufferView": 1, "componentType": 5126, "count": len(points), "type": "VEC3"}, {"bufferView": 2, "componentType": 5123, "count": index.size, "type": "SCALAR"}],
        "bufferViews": views, "buffers": [{"byteLength": at}]}
    asset = f"models/{sex}/{name}.glb"; write_glb(ROOT / asset, doc, b"".join(chunks))
    prefix = "VH_M_" if sex == "male" else "VH_F_"
    return {"origin": "native", "note": note, "source_nodes": [prefix + node], "triangles": len(faces),
        "bounds_min": points.min(0).tolist(), "bounds_max": points.max(0).tolist(), "asset": asset}


def main():
    path = ROOT / "data/female_manifest.json"; female = json.loads(path.read_text())
    male = {"dataset": "3D Reference Organ Set for Male v1.5, HuBMAP (Visible Human Male)", "authors": "Kristen Browne, Heidi Schlehlein",
        "license": "CC BY 4.0", "doi": DOI["male"], "sha256_source": hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest(), "parts": {}}
    for sex, source, parts in (("male", sys.argv[1], male["parts"]), ("female", sys.argv[2], female["parts"])):
        A = {k.removeprefix("VH_M_"): v for k, v in atlas(source).items()}
        for side in ("droit", "gauche"):
            for name, (p, f, node) in knee(A, sex, side).items(): parts[name] = save(name, sex, p, f, node, KNEE_NOTE)
        if sex == "male": continue
        for key, nodes in UTERUS.items():
            for node in nodes:
                p, f = A[node][:2]; p = pelvis_map(p)
                # Les noms droite et gauche de l'atlas sont inversés pour le ligament rond : la position décide.
                name = f"{key}_{'droit' if p[:, 0].mean() < 0 else 'gauche'}"; parts[name] = save(name, sex, p, f, node, UTERUS_NOTE)
        p, f = simplify(*A["broad_ligament"][:2], 9000); parts["ligament_uterus_broad"] = save("ligament_uterus_broad", sex, pelvis_map(p), f, "broad_ligament", UTERUS_NOTE)
    path.write_text(json.dumps(female, ensure_ascii=False, indent=1) + "\n")
    (ROOT / "data/hubmap_male_manifest.json").write_text(json.dumps(male, ensure_ascii=False, indent=1) + "\n")
    print("LIGAMENTS_OK", len(male["parts"]), "hommes,", len(KNEE) * 2 + 2 + len(UTERUS) * 2 + 1, "femmes")


if __name__ == "__main__":
    main()
