#!/usr/bin/env python3
"""Mesure, sur les maillages de chaque corps, les repères du mouvement du cœur et de la respiration (V33).

Cœur : milieu des deux valves entre oreillettes et ventricules, pointe des ventricules, toit des oreillettes, rayon.
Respiration : sommet et base des poumons, dôme du diaphragme, face avant des vertèbres thoraciques, sternum, bassin.
Écrit data/motion_v33.json, lu par scripts/living.gd et transmis aux shaders.

Usage : python3 scripts/build_motion.py
"""
import json
import numpy as np
from build_female import ROOT
from build_female_native import part

BEATING = ["ventricle_left", "ventricle_right", "atrium_left", "atrium_right"]


def main():
    data = {}
    for sex in ("male", "female"):
        P = {n: part(n, sex)[0] for n in BEATING + ["valve_mitral", "valve_tricuspid", "lung_droit", "lung_gauche", "muscle_diaphragm", "t8", "sternum", "l4"]}
        middle = lambda n: (P[n].min(0) + P[n].max(0)) / 2
        base = (middle("valve_mitral") + middle("valve_tricuspid")) / 2; walls = np.concatenate([P["ventricle_left"], P["ventricle_right"]])
        far = walls[np.argsort(-np.linalg.norm(walls - base, axis=1))[:200]].mean(0); axis = (far - base) / np.linalg.norm(far - base)
        s = (walls - base) @ axis; radius = np.percentile(np.linalg.norm(walls - base - s[:, None] * axis, axis=1), 95); up = (np.concatenate([P["atrium_left"], P["atrium_right"]]) - base) @ axis
        lungs = np.concatenate([P["lung_droit"], P["lung_gauche"]])
        data[sex] = {"heart_base": base, "heart_axis": axis, "heart_apex": s.max(), "heart_roof": -np.percentile(up, 2), "heart_radius": radius, "lung_top": lungs[:, 1].max(), "dome": np.percentile(P["muscle_diaphragm"][:, 1], 99),
            "diaphragm_low": P["muscle_diaphragm"][:, 1].min(), "spine_front": P["t8"][:, 2].max(), "chest_front": np.percentile(P["sternum"][:, 2], 95), "chest_side": np.percentile(np.abs(lungs[:, 0]), 99), "belly_low": P["l4"][:, 1].min()}
        data[sex] = {k: [round(float(x), 5) for x in v] if np.ndim(v) else round(float(v), 5) for k, v in data[sex].items()}; print(sex, data[sex])
    (ROOT / "data/motion_v33.json").write_text(json.dumps(data, indent=1) + "\n")


if __name__ == "__main__":
    main()
