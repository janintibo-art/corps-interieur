#!/usr/bin/env python3
"""Place les conduits déférents et éjaculateurs et les zones de la prostate de l'atlas HuBMAP masculin.

Source, CC BY 4.0 : voir build_ligaments.py (Visible Human Male, atlas v1.5).
Usage : python3 scripts/build_ducts.py <3d-vh-m-united.glb>
À lancer après build_ligaments.py et build_spinal_cord.py, dont il complète le manifeste masculin.

Prostate : autour d'un même point de l'urètre, chaque direction est étirée pour que l'enveloppe de
l'atlas remplisse celle de l'application. Conduit déférent : son axe suit l'os coxal au milieu de son
trajet, l'épididyme à un bout et la vésicule séminale à l'autre, puis il est écarté de ce qu'il traverse.
"""
import json, sys
import numpy as np
import trimesh
from scipy import ndimage as nd
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree
from build_female import ROOT
from build_female_native import atlas, part, simplify, smoothstep
from build_ligaments import Surface, dense, fit, save
from build_spinal_cord import fill

ZONES = {"prostate_peripheral_zone": ("peripheral_zone_of_prostate_R", "peripheral_zone_of_prostate_L"),
    "prostate_central_zone": ("central_zone_of_prostate_R", "central_zone_of_prostate_L"),
    "prostate_transition_zone": ("transition_zone_of_prostate_R", "transition_zone__of_prostate_L")}
RADIUS = .0012  # le conduit de l'atlas est trop fin : on lui rend son diamètre habituel, 2 à 3 mm
ZONE_NOTE = "Pièce de l'atlas étirée pour remplir la prostate de l'application."
DUCT_NOTE = "Trajet de l'atlas ajusté à l'épididyme, au bassin et à la vésicule séminale de l'application ; épaisseur ramenée à celle d'un adulte."
join = lambda meshes: trimesh.util.concatenate([trimesh.Trimesh(p, f, process=False) for p, f in meshes])


def radius(hull, direction):
    """Distance du centre (origine) à la surface d'une enveloppe convexe, dans chaque direction."""
    reach = hull.face_normals @ direction.T; offset = np.einsum("ij,ij->i", hull.face_normals, hull.triangles[:, 0])
    return np.where(reach > 1e-9, offset[:, None] / np.maximum(reach, 1e-9), np.inf).min(0)


def prostate_map(A):
    old, new = join([A[n][:2] for names in ZONES.values() for n in names]), join([part("prostate", "male")[:2]])
    def frame(mesh, urethra):
        low, high = mesh.bounds; near = urethra[(urethra[:, 1] > low[1]) & (urethra[:, 1] < high[1])]
        middle = near[abs(near[:, 1] - (low[1] + high[1]) / 2) < .004].mean(0); half = (high - low) / 2
        return middle, half, trimesh.Trimesh((mesh.vertices - middle) / half, mesh.faces, process=False).convex_hull
    c0, h0, hull0 = frame(old, A["prostatic_urethra"][0]); c1, h1, hull1 = frame(new, dense(part("urethra_male", "male")[:2], 40000)[0])
    print("prostate : étirement", (h1 / h0).round(2))
    def move(p, fill=.985):
        q = (p - c0) / h0; r = np.linalg.norm(q, axis=1).clip(1e-9); d = q / r[:, None]
        return c1 + d * (r * radius(hull1, d) / radius(hull0, d) * fill)[:, None] * h1
    return move


def axis_of(p, f, rings=70):
    """Axe d'un tube ouvert aux deux bouts : moyenne des sommets par distance le long du tube."""
    p, f = simplify(p, f, 10 ** 7); e = np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]])
    G = coo_matrix((np.linalg.norm(p[e[:, 0]] - p[e[:, 1]], axis=1), (e[:, 0], e[:, 1])), shape=(len(p),) * 2)
    walk = lambda i: dijkstra(G, directed=False, indices=i); s = walk(int(np.argmin(p[:, 1]))); s[~np.isfinite(s)] = 0
    u = s / s.max(); t = np.linspace(0, 1, rings); w = np.exp(-((u[None] - t[:, None]) / (.6 / rings)) ** 2)
    return p, f, u, t, (w @ p) / w.sum(1)[:, None]


def frames(line):
    """Repère sans torsion le long d'une ligne."""
    T = np.gradient(line, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; N = np.empty_like(T); n = np.cross(T[0], [1., 0, 0])
    for i, t in enumerate(T): n = n - t * (n @ t); n /= np.linalg.norm(n); N[i] = n
    return N, np.cross(T, N)


def deferens(A, side, node, bones, avoid, gate):
    sign = -1 if side == "droit" else 1
    p, f, u, t, line = axis_of(*A[node][:2]); T, shift, error = bones
    middle = line @ T.T + shift
    tail = part(f"epididymis_{side}", "male")[0]; tail = tail[np.argsort(tail[:, 1])[:max(4, len(tail) // 12)]].mean(0)
    vesicle = part(f"seminal_vesicle_{side}", "male")[0]
    # Ampoule : le dernier tronçon longe le bord médial de la vésicule jusqu'au canal éjaculateur.
    goal = middle + (tail - middle[0]) * (1 - smoothstep(0, .45, t))[:, None] + (gate - middle[-1]) * smoothstep(.6, 1, t)[:, None]
    fine = goal
    for turn in range(80):
        push = np.zeros_like(fine)
        for surface in avoid:
            s, n, d = surface.signed(fine); push += n * np.where(d < .015, np.clip(RADIUS + .0005 - s, 0, .002), 0)[:, None]
        push *= (np.minimum(t, 1 - t) > .02)[:, None]; fine = fine + push
        ends = fine[[0, -1]].copy(); fine = .75 * fine + .25 * nd.gaussian_filter1d(fine, 1, axis=0, mode="nearest"); fine[[0, -1]] = ends
    worst = max((-s[d < .015]).max(initial=0) for s, _, d in (x.signed(fine[2:-2]) for x in avoid))
    n0, b0 = frames(line); n1, b1 = frames(fine); at = lambda c: np.stack([np.interp(u, t, c[:, k]) for k in range(3)], 1)
    off = p - at(line); r = np.linalg.norm(off, axis=1); local = np.array([np.median(r[abs(u - x) < .02]) for x in t])
    off *= np.interp(u, t, np.maximum(1, RADIUS / local))[:, None]
    q = at(fine) + at(n1) * np.einsum("ij,ij->i", off, at(n0))[:, None] + at(b1) * np.einsum("ij,ij->i", off, at(b0))[:, None]
    print(f"déférent {side} : os à {error:.1f} mm, axe {np.linalg.norm(np.diff(fine, axis=0), axis=1).sum() * 100:.0f} cm, rayon {np.median(np.linalg.norm(off, axis=1)) * 1000:.1f} mm, traverse au plus {worst * 1000:.1f} mm")
    assert sign * fine[:, 0].mean() > 0 and len(vesicle)
    return fill(q, f)


def main():
    path = ROOT / "data/hubmap_male_manifest.json"; male = json.loads(path.read_text()); parts = male["parts"]
    A = {k.removeprefix("VH_M_"): v for k, v in atlas(sys.argv[1]).items()}; move = prostate_map(A)
    for name, nodes in ZONES.items():
        m = join([A[n][:2] for n in nodes]); parts[name] = save(name, "male", move(np.asarray(m.vertices)), np.asarray(m.faces), nodes[0], ZONE_NOTE)
        parts[name]["source_nodes"] = ["VH_M_" + n for n in nodes]
    ducts = trimesh.Trimesh(*A["ejaculatory_duct"][:2], process=False).split(only_watertight=False); gates = {}
    urethra = dense(part("urethra_male", "male")[:2], 40000)[0]
    for m in ducts:
        side = "droit" if m.vertices[:, 0].mean() < np.mean([d.vertices[:, 0].mean() for d in ducts]) else "gauche"
        p, f = simplify(np.asarray(m.vertices), np.asarray(m.faces), 1500); q = move(p)
        # Le haut du canal rejoint le bas de la vésicule séminale de l'application.
        v = part(f"seminal_vesicle_{side}", "male")[0]; foot = v[np.argsort(v[:, 1])[:25]].mean(0); top = q[np.argsort(-q[:, 1])[:12]].mean(0)
        w = smoothstep(.35, 1, (q[:, 1] - q[:, 1].min()) / np.ptp(q[:, 1])); q = q + (foot - top) * w[:, None]; gates[side] = foot
        # Le bas du canal débouche dans l'urètre.
        low = q[np.argsort(q[:, 1])[:12]].mean(0); mouth = urethra[np.argmin(np.linalg.norm(urethra - low, axis=1))]
        q = q + (mouth - low) * (1 - smoothstep(0, .5, (q[:, 1] - q[:, 1].min()) / np.ptp(q[:, 1])))[:, None]
        parts[f"ejaculatory_duct_{side}"] = save(f"ejaculatory_duct_{side}", "male", q, f, "ejaculatory_duct", ZONE_NOTE)
    pelvis = [Surface(part(k, "male")[:2]) for k in ("pelvis_droit", "pelvis_gauche", "bladder", "prostate", "ligament_inguinal_droit", "ligament_inguinal_gauche")]
    for node in ("vas_deferens_L", "vas_deferens_R"):  # noms inversés dans l'atlas : la position décide
        side = "droit" if A[node][0][:, 0].mean() < 0 else "gauche"
        near = [n for n in A if n.startswith(("pubis_compact_bone", "ilium_compact_bone")) and (A[n][0][:, 0].mean() < 0) == (side == "droit")]
        m = join([A[n][:2] for n in near]); hip = dense((np.asarray(m.vertices), np.asarray(m.faces)), 9000)[0]
        bones = fit(hip, dense(part(f"pelvis_{side}", "male")[:2], 9000)[0])
        q, f = deferens(A, side, node, bones, [pelvis[0 if side == "droit" else 1], *pelvis[2:], Surface(part(f"seminal_vesicle_{side}", "male")[:2])], gates[side])
        parts[f"vas_deferens_{side}"] = save(f"vas_deferens_{side}", "male", q, f, node, DUCT_NOTE)
    path.write_text(json.dumps(male, ensure_ascii=False, indent=1) + "\n"); print("CONDUITS_OK", {k: parts[k]["triangles"] for k in (*ZONES, "ejaculatory_duct_droit", "vas_deferens_droit", "vas_deferens_gauche")})


if __name__ == "__main__":
    main()
