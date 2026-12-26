#!/usr/bin/env python3
"""Adapte les maillages masculins (models/male) aux proportions féminines.

Le champ de déplacement vient de human-muscle-rig 1.1.1 (Robin Neubauer, CC BY 4.0) :
ses figures masculine et féminine ont les mêmes sommets, et la seconde suit des
mesures publiées (anthropométrie, scanner du bassin, IRM des muscles).
Aucun triangle n'est ajouté ni retiré ; seules les positions et normales changent.

Usage : python3 scripts/build_female.py <human-muscle-rig.glb> <human-muscle-rig.female.glb>
Dépendances : numpy, scipy. Les pièces propres à la femme : build_female_native.py.
"""
import hashlib, json, struct, sys
from pathlib import Path
import numpy as np
from scipy.interpolate import RBFInterpolator
from scipy.spatial import cKDTree

ROOT = Path(__file__).resolve().parent.parent
SCALE = .001 / .001075  # repère de l'application -> mètres du mannequin
SHIFT = np.array([.00099, -.02964, .09013])  # recalage (écart médian 5 mm, réduction comprise)
EXCLUDED = {"skin", "bladder", "testis_droit", "testis_gauche", "prostate", "urethra_male", "epididymis_droit", "epididymis_gauche", "seminal_vesicle_droit", "seminal_vesicle_gauche"}
TYPES = {5126: np.float32, 5123: np.uint16, 5125: np.uint32}
SIZES = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}


def read_glb(path):
    data = Path(path).read_bytes()
    size = struct.unpack("<I", data[12:16])[0]
    return json.loads(data[20:20 + size]), bytearray(data[20 + size + 8:])


def write_glb(path, doc, blob):
    head = json.dumps(doc, separators=(",", ":"), ensure_ascii=False).encode()
    head += b" " * (-len(head) % 4)
    blob = bytes(blob) + b"\0" * (-len(blob) % 4)
    Path(path).write_bytes(struct.pack("<4sII", b"glTF", 2, 28 + len(head) + len(blob))
        + struct.pack("<I4s", len(head), b"JSON") + head + struct.pack("<I4s", len(blob), b"BIN\0") + blob)


def accessor(doc, blob, index):
    acc = doc["accessors"][index]; view = doc["bufferViews"][acc["bufferView"]]
    width = SIZES[acc["type"]]
    return np.frombuffer(blob, TYPES[acc["componentType"]], acc["count"] * width,
        view.get("byteOffset", 0) + acc.get("byteOffset", 0)).reshape(-1, width)


def all_positions(path):
    doc, blob = read_glb(path)
    return np.concatenate([accessor(doc, blob, p["attributes"]["POSITION"]) for m in doc["meshes"] for p in m["primitives"]]).astype(float)


def normals(points, faces):
    """Normales lissées, communes aux sommets dédoublés d'une même position."""
    cross = np.cross(points[faces[:, 1]] - points[faces[:, 0]], points[faces[:, 2]] - points[faces[:, 0]])
    _, same = np.unique(points.round(6), axis=0, return_inverse=True); same = same.ravel()
    total = np.zeros((same.max() + 1, 3))
    for k in range(3): np.add.at(total, same[faces[:, k]], cross)
    length = np.linalg.norm(total, axis=1, keepdims=True); length[length == 0] = 1
    return (total / length)[same]


class Field:
    def __init__(self, male, female):
        self.base = all_positions(male); self.move = all_positions(female) - self.base
        assert self.base.shape == self.move.shape
        self.tree = cKDTree(self.base)
        pick = np.random.default_rng(16).permutation(len(self.base))
        _, unique = np.unique((self.base[pick] / .012).round(), axis=0, return_index=True)
        pick = pick[unique]
        # Entre les parois, les viscères suivent un champ lisse.
        self.smooth = RBFInterpolator(self.base[pick], self.move[pick], kernel="linear", neighbors=160, smoothing=.002)

    def near(self, q):
        dist, index = self.tree.query(q, k=24)
        w = 1 / (dist + .004) ** 2; w /= w.sum(1, keepdims=True)
        return (self.move[index] * w[..., None]).sum(1)

    def __call__(self, points, solid):
        q = points * SCALE + SHIFT
        return (q + (self.near(q) if solid else self.smooth(q)) - SHIFT) / SCALE


def main():
    field = Field(*sys.argv[1:3])
    catalog = {p["id"]: p for p in json.loads((ROOT / "data/catalog.json").read_text())}
    manifest = json.loads((ROOT / "data/bodyparts3d_manifest.json").read_text())["parts"]
    target = ROOT / "models/female"; target.mkdir(parents=True, exist_ok=True)
    path = ROOT / "data/female_manifest.json"
    result = json.loads(path.read_text()) if path.exists() else {"parts": {}}
    result.update({"adapted": {"dataset": "BodyParts3D 3.0, porté aux proportions féminines avec human-muscle-rig 1.1.1",
        "license": "CC BY-SA 2.1 Japan (BodyParts3D) ; champ de déplacement CC BY 4.0 (Robin Neubauer)",
        "source": "https://github.com/robin38n/human-muscle-rig/releases/tag/v1.1.1"}})
    for part, record in manifest.items():
        if part in EXCLUDED: continue
        doc, blob = read_glb(ROOT / record["asset"])
        low, high, count = [], [], 0
        for mesh in doc["meshes"]:
            for prim in mesh["primitives"]:
                pos = accessor(doc, blob, prim["attributes"]["POSITION"])
                faces = accessor(doc, blob, prim["indices"]).reshape(-1, 3)
                new = field(pos.astype(float), catalog[part]["system"] in ("skeleton", "muscles")).astype(np.float32)
                nor = accessor(doc, blob, prim["attributes"]["NORMAL"])
                fresh = normals(new.astype(float), faces).astype(np.float32)
                pos[:] = new; nor[:] = fresh
                acc = doc["accessors"][prim["attributes"]["POSITION"]]
                acc["min"] = new.min(0).tolist(); acc["max"] = new.max(0).tolist()
                low.append(new.min(0)); high.append(new.max(0)); count += len(faces)
        assert all(set(n) <= {"mesh", "name", "children"} for n in doc["nodes"]), part
        asset = f"models/female/{part}.glb"
        write_glb(ROOT / asset, doc, blob)
        result["parts"][part] = {"origin": "adapted", "fma": record["fma"], "triangles": count,
            "bounds_min": np.min(low, 0).tolist(), "bounds_max": np.max(high, 0).tolist(), "asset": asset}
    path.write_text(json.dumps(result, ensure_ascii=False, indent=1) + "\n")
    print("FEMALE_ADAPTED", sum(p["origin"] == "adapted" for p in result["parts"].values()))


if __name__ == "__main__":
    main()
