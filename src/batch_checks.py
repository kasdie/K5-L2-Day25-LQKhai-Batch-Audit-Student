"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to,
plus peer stats (`ctx.name`, `ctx.stats`, `ctx.peers`) computed in a first pass.

Whole-lot rules (peer-compared across the other lots, min_n=8, >=3 peer lots):
  batch_rule_base (L-Z)   : |d_rel_base| > 0.25 m and |d_top_gap| > 0.20 m with opposite signs.
  batch_rule_size (L-SIZE): all three l/w/h ratios vs peers < 0.92 or all > 1.08.
  batch_rule_shift (L-XY) : pooled XY grid search [-0.6, 0.6] step 0.05 m; flag if shift > 0.20 m
                            and point gain > 1.15.
  batch_rule_yaw (L-YAW)  : Cyclist reversed vs nearest Car (<=8 m, >135 deg) with n>=10,
                            frac > 0.6 and frac - peer > 0.3; or Car PCA median axis dev > 30 deg.
  batch_rule_rates (L-NONE): evidence-only box-rule E-code rates per class (never flags).
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes, name=None):
        self.lot_dir = Path(lot_dir)
        self.name = name if name is not None else self.lot_dir.name
        self.peers = {}
        self.stats = {}
        self.box_flags = None
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}
        self._ground_cache = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def _local_crop(self, box, margin=0.0, z_min=None, z_max=None):
        """Return (sub_pts, u_signed, v_signed) for points within box footprint enlarged by margin."""
        pts = self.points(box["frame"])
        hl, hw = box["l"] / 2 + margin, box["w"] / 2 + margin
        radius = math.hypot(hl, hw)
        mask = (np.abs(pts[:, 0] - box["x"]) <= radius) & (np.abs(pts[:, 1] - box["y"]) <= radius)
        if z_min is not None:
            mask &= pts[:, 2] >= z_min
        if z_max is not None:
            mask &= pts[:, 2] <= z_max
        sub = pts[mask]
        if len(sub) == 0:
            empty = np.empty(0, dtype=np.float64)
            return sub, empty, empty
        dx = sub[:, 0].astype(np.float64) - box["x"]
        dy = sub[:, 1].astype(np.float64) - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        u = c * dx + s * dy
        v = -s * dx + c * dy
        inside = (np.abs(u) <= hl) & (np.abs(v) <= hw)
        return sub[inside], u[inside], v[inside]

    def points_in(self, box):
        sub, _, _ = self._local_crop(box, 0.0, box["z"] - box["h"] / 2, box["z"] + box["h"] / 2)
        return sub

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        key = (box["frame"], box["x"], box["y"], box["z"], box["l"], box["w"], box["h"], box["yaw"])
        if key in self._ground_cache:
            return self._ground_cache[key]
        sub, u, v = self._local_crop(box, 4.0)
        hl, hw = box["l"] / 2, box["w"] / 2
        au, av = np.abs(u), np.abs(v)
        z = sub[(au > hl) | (av > hw), 2]
        if len(z) < 12:
            ground = None
        else:
            ground = float(np.percentile(z, 5))
            if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
                ground = None
        self._ground_cache[key] = ground
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Peer statistics & helpers ----

def _clean_json(obj):
    """Convert numpy types to JSON-serialisable Python primitives, rounding floats to 3 decimals."""
    if obj is None or isinstance(obj, str):
        return obj
    if isinstance(obj, (bool, np.bool_)):
        return bool(obj)
    if isinstance(obj, (int, np.integer)):
        return int(obj)
    if isinstance(obj, (float, np.floating)):
        val = float(obj)
        return round(val, 3) if math.isfinite(val) else None
    if isinstance(obj, dict):
        return {str(k): _clean_json(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_clean_json(v) for v in obj]
    return obj


def _yaw_diff_deg(a, b):
    """Shortest angular difference between two yaws in degrees [0, 180]."""
    return math.degrees(abs((a - b + math.pi) % math.tau - math.pi))


def _axis_diff_deg(a, b):
    """Axis deviation between two orientations modulo 180 deg, in [0, 90]."""
    return math.degrees(abs((a - b + math.pi / 2) % math.pi - math.pi / 2))


def _top_gap(box, ctx):
    """98th percentile z in widened window (z+0.5, h+1.0) minus box top, for >=10 points."""
    top = box["z"] + box["h"] / 2
    sub, _, _ = ctx._local_crop(box, 0.0, base(box), top + 1.0)
    if len(sub) < 10:
        return None
    return float(np.percentile(sub[:, 2], 98)) - top


def _cyclist_reversed(lot, ctx):
    """Count Cyclists whose nearest Car within 8 m has yaw diff > 135 deg."""
    rev = total = 0
    for b in lot:
        if b["label"] != "Cyclist":
            continue
        cars = [o for o in ctx.neighbors(b, 8.0) if o["label"] == "Car"]
        if not cars:
            continue
        nearest = min(cars, key=lambda o: math.hypot(o["x"] - b["x"], o["y"] - b["y"]))
        total += 1
        if _yaw_diff_deg(b["yaw"], nearest["yaw"]) > 135.0:
            rev += 1
    return rev, total, (rev / total if total else None)


def lot_stats(boxes, ctx):
    """Per-class summary statistics for one lot (classes with n >= 1)."""
    stats = {}
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        n = len(group)
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rel_bases = []
        top_gaps = []
        for b in group:
            g = ctx.ground_z(b)
            if g is not None:
                rel_bases.append(base(b) - g)
            tg = _top_gap(b, ctx)
            if tg is not None:
                top_gaps.append(tg)
        entry = {
            "n": n,
            "l": statistics.median(b["l"] for b in group),
            "w": statistics.median(b["w"] for b in group),
            "h": statistics.median(b["h"] for b in group),
            "frac_in_table": inside / n,
            "base": statistics.median(base(b) for b in group),
            "rel_base": statistics.median(rel_bases) if rel_bases else None,
            "n_rel_base": len(rel_bases),
            "top_gap": statistics.median(top_gaps) if top_gaps else None,
            "n_top_gap": len(top_gaps),
        }
        if cls == "Cyclist":
            rev_count, rev_n, rev_frac = _cyclist_reversed(boxes, ctx)
            entry["rev_count"] = rev_count
            entry["rev_n"] = rev_n
            entry["rev_frac"] = rev_frac
        stats[cls] = entry
    return stats


def peer_median(ctx, cls, key, min_n=8):
    """Median of `key` over OTHER lots whose `cls` has n >= min_n (None if < 3 peers)."""
    vals = []
    for peer in getattr(ctx, "peers", {}).values():
        st = peer.get(cls)
        if not st or st.get("n", 0) < min_n:
            continue
        val = st.get(key)
        if val is not None:
            vals.append(val)
    return statistics.median(vals) if len(vals) >= 3 else None


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

def batch_rule_base(lot, ctx):
    """L-Z: compare per-class rel_base and top_gap against peers; require opposite signs."""
    stats = getattr(ctx, "stats", None) or lot_stats(lot, ctx)
    per_class = {}
    flagged_classes = []
    flagged_d_rels = []
    evidence = {}
    for cls, st in stats.items():
        if st["n"] < 8:
            continue
        peer_rel = peer_median(ctx, cls, "rel_base", min_n=8)
        peer_top = peer_median(ctx, cls, "top_gap", min_n=8)
        d_rel = (st["rel_base"] - peer_rel) if (st["rel_base"] is not None and peer_rel is not None) else None
        d_top = (st["top_gap"] - peer_top) if (st["top_gap"] is not None and peer_top is not None) else None
        per_class[cls] = {
            "n": st["n"],
            "median_base": st["base"],
            "ref_base": REF_BASE[cls],
            "median_rel_base": st["rel_base"],
            "peer_rel_base": peer_rel,
            "median_top_gap": st["top_gap"],
            "peer_top_gap": peer_top,
            "d_rel": d_rel,
            "d_top": d_top,
        }
        evidence[f"median_base_{cls.lower()}"] = st["base"]
        if (d_rel is not None and d_top is not None
                and st["n_rel_base"] >= 5 and st["n_top_gap"] >= 5
                and abs(d_rel) > 0.25 and abs(d_top) > 0.2 and (d_rel * d_top < 0)):
            flagged_classes.append(cls)
            flagged_d_rels.append(d_rel)
    flag = bool(flagged_classes)
    evidence["per_class"] = per_class
    evidence["classes"] = flagged_classes
    if flag:
        evidence["suggest_dz"] = round(round(-statistics.mean(flagged_d_rels) / 0.05) * 0.05, 2)
    return {"flag": flag, "type": "L-Z" if flag else "L-NONE", "evidence": evidence}


def batch_rule_size(lot, ctx):
    """L-SIZE: flag class if median l, w, h ratios vs peers are all < 0.92 or all > 1.08."""
    stats = getattr(ctx, "stats", None) or lot_stats(lot, ctx)
    per_class = {}
    flagged_classes = []
    flagged_ratios = []
    for cls, st in stats.items():
        if st["n"] < 8:
            continue
        peers_dim = [peer_median(ctx, cls, k, min_n=8) for k in "lwh"]
        if any(p is None or p <= 0 for p in peers_dim):
            continue
        ratios = {k: st[k] / p for k, p in zip("lwh", peers_dim)}
        peer_fit = peer_median(ctx, cls, "frac_in_table", min_n=8)
        scale = round(1.0 / statistics.mean(ratios.values()), 2)
        per_class[cls] = {
            "n": st["n"],
            "ratio_l": ratios["l"],
            "ratio_w": ratios["w"],
            "ratio_h": ratios["h"],
            "frac_in_table": st["frac_in_table"],
            "peer_frac_in_table": peer_fit,
            "suggest_scale": scale,
        }
        if all(r < 0.92 for r in ratios.values()) or all(r > 1.08 for r in ratios.values()):
            flagged_classes.append(cls)
            flagged_ratios.extend(ratios.values())
    flag = bool(flagged_classes)
    evidence = {"per_class": per_class, "classes": flagged_classes}
    if flag:
        evidence["suggest_scale"] = round(1.0 / statistics.mean(flagged_ratios), 2)
    return {"flag": flag, "type": "L-SIZE" if flag else "L-NONE", "evidence": evidence}


_SHIFT_STEPS = np.round(np.arange(-0.6, 0.6001, 0.05), 2)
_SHIFT_GX, _SHIFT_GY = np.meshgrid(_SHIFT_STEPS, _SHIFT_STEPS, indexing="ij")
_SHIFT_DX = _SHIFT_GX.ravel()
_SHIFT_DY = _SHIFT_GY.ravel()
_SHIFT_R2 = _SHIFT_DX * _SHIFT_DX + _SHIFT_DY * _SHIFT_DY
_SHIFT_ZERO_IDX = int(np.argmin(_SHIFT_R2))


def _pick_best_shift(counts):
    best_idx = max(range(len(_SHIFT_DX)), key=lambda i: (int(counts[i]), -float(_SHIFT_R2[i])))
    dx, dy = float(_SHIFT_DX[best_idx]), float(_SHIFT_DY[best_idx])
    best = int(counts[best_idx])
    at_zero = int(counts[_SHIFT_ZERO_IDX])
    gain = (best / at_zero) if at_zero > 0 else (999.0 if best > 0 else 1.0)
    return dx, dy, math.hypot(dx, dy), at_zero, best, gain


def batch_rule_shift(lot, ctx):
    """L-XY: pooled XY shift grid search maximising LiDAR points inside boxes (excl. bottom 0.2 m)."""
    n_grid = len(_SHIFT_DX)
    total_counts = np.zeros(n_grid, dtype=np.int64)
    class_counts = {}
    class_n = {}
    n_boxes_used = 0
    for b in lot:
        _, u0, v0 = ctx._local_crop(b, 0.8, base(b) + 0.2, b["z"] + b["h"] / 2)
        if len(u0) < 20:
            continue
        c, s = math.cos(b["yaw"]), math.sin(b["yaw"])
        du = c * _SHIFT_DX + s * _SHIFT_DY
        dv = -s * _SHIFT_DX + c * _SHIFT_DY
        hl, hw = b["l"] / 2, b["w"] / 2
        counts = np.zeros(n_grid, dtype=np.int64)
        for start in range(0, len(u0), 1024):
            uc = u0[start:start + 1024, None]
            vc = v0[start:start + 1024, None]
            counts += ((np.abs(uc - du) <= hl) & (np.abs(vc - dv) <= hw)).sum(axis=0)
        total_counts += counts
        n_boxes_used += 1
        cls = b["label"]
        if cls not in class_counts:
            class_counts[cls] = np.zeros(n_grid, dtype=np.int64)
            class_n[cls] = 0
        class_counts[cls] += counts
        class_n[cls] += 1

    if n_boxes_used == 0:
        best_dx = best_dy = shift_m = 0.0
        at_zero = best = 0
        gain = 1.0
    else:
        best_dx, best_dy, shift_m, at_zero, best, gain = _pick_best_shift(total_counts)

    per_class = {}
    for cls, cnts in class_counts.items():
        if class_n[cls] < 8:
            continue
        cdx, cdy, cshift, czero, cbest, cgain = _pick_best_shift(cnts)
        per_class[cls] = {
            "n_boxes_used": class_n[cls],
            "best_dx": cdx,
            "best_dy": cdy,
            "shift_m": cshift,
            "points_at_zero": czero,
            "points_best": cbest,
            "gain": cgain,
        }

    # Every class with >= 8 boxes must move the same way: a shrunken Car class (L-SIZE) also
    # "gains" points when shifted towards its visible face, but its Cyclists stay put.
    disagree = [cls for cls, c in per_class.items()
                if c["shift_m"] <= 0.2 or math.hypot(c["best_dx"] - best_dx, c["best_dy"] - best_dy) > 0.2]
    flag = (n_boxes_used > 0) and (shift_m > 0.2) and (gain > 1.15) and not disagree
    evidence = {
        "classes_disagree": disagree,
        "best_dx": best_dx,
        "best_dy": best_dy,
        "shift_m": shift_m,
        "points_at_zero": at_zero,
        "points_best": best,
        "gain": gain,
        "n_boxes_used": n_boxes_used,
        "per_class": per_class,
        "suggest_dx": best_dx,
        "suggest_dy": best_dy,
    }
    return {"flag": flag, "type": "L-XY" if flag else "L-NONE", "evidence": evidence}


def batch_rule_yaw(lot, ctx):
    """L-YAW: (a) Cyclist reversed vs nearest Car <=8 m; (b) Car PCA main axis deviation."""
    stats = getattr(ctx, "stats", None) or {}
    cyc = stats.get("Cyclist")
    if cyc and "rev_n" in cyc:
        rev_count, rev_n, rev_frac = cyc["rev_count"], cyc["rev_n"], cyc["rev_frac"]
    else:
        rev_count, rev_n, rev_frac = _cyclist_reversed(lot, ctx)

    peer_revs = [
        p["Cyclist"]["rev_frac"]
        for p in getattr(ctx, "peers", {}).values()
        if "Cyclist" in p and p["Cyclist"].get("rev_n", 0) >= 5 and p["Cyclist"].get("rev_frac") is not None
    ]
    if len(peer_revs) < 3:
        peer_revs = [
            p["Cyclist"]["rev_frac"]
            for p in getattr(ctx, "peers", {}).values()
            if "Cyclist" in p and p["Cyclist"].get("rev_n", 0) >= 1 and p["Cyclist"].get("rev_frac") is not None
        ]
    peer_rev = statistics.median(peer_revs) if len(peer_revs) >= 3 else None
    flag_cyc = (rev_n >= 10 and rev_frac is not None and peer_rev is not None
                and rev_frac > 0.6 and (rev_frac - peer_rev) > 0.3)

    devs = []
    for b in lot:
        if b["label"] != "Car":
            continue
        sub, _, _ = ctx._local_crop(b, 0.5, base(b) + 0.2, b["z"] + b["h"] / 2 + 0.3)
        if len(sub) < 30:
            continue
        xy = sub[:, :2].astype(np.float64)
        xy -= xy.mean(axis=0)
        cov = (xy.T @ xy) / len(xy)
        vals, vecs = np.linalg.eigh(cov)
        if vals[1] > 1e-9 and vals[1] > 2.0 * max(vals[0], 0.0):
            axis = math.atan2(float(vecs[1, 1]), float(vecs[0, 1]))
            devs.append(_axis_diff_deg(b["yaw"], axis))

    car_pca_n = len(devs)
    car_pca_med = statistics.median(devs) if devs else None
    car_pca_gt30 = (sum(d > 30.0 for d in devs) / car_pca_n) if devs else None
    flag_pca = (car_pca_n >= 5 and car_pca_med is not None and car_pca_med > 30.0)

    flag = flag_cyc or flag_pca
    evidence = {
        "cyclist_rev_n": rev_n,
        "cyclist_rev_count": rev_count,
        "cyclist_rev_frac": rev_frac,
        "peer_cyclist_rev_frac": peer_rev,
        "car_pca_n": car_pca_n,
        "car_pca_median_deg": car_pca_med,
        "car_pca_frac_gt30": car_pca_gt30,
        "flag_cyclist_rev": flag_cyc,
        "flag_car_pca": flag_pca,
    }
    return {"flag": flag, "type": "L-YAW" if flag else "L-NONE", "evidence": evidence}


def batch_rule_rates(lot, ctx):
    """Evidence only (never flags): fraction of boxes per class flagged with each E code."""
    box_flags = getattr(ctx, "box_flags", None)
    if box_flags is None:
        box_rules = [f for n, f in globals().items() if n.startswith("rule_") and callable(f)]
        box_flags = [(b["label"], {code for rule in box_rules for code in rule(b, ctx)}) for b in lot]

    counts = {}
    totals = {}
    all_codes = {"E2", "E3", "E6"}
    for cls, codes in box_flags:
        totals[cls] = totals.get(cls, 0) + 1
        bucket = counts.setdefault(cls, {})
        for code in codes:
            all_codes.add(code)
            bucket[code] = bucket.get(code, 0) + 1

    sorted_codes = sorted(all_codes)
    per_class = {}
    for cls in SIZES:
        n = totals.get(cls, 0)
        if not n:
            continue
        bucket = counts.get(cls, {})
        row = {"n": n}
        for code in sorted_codes:
            row[code] = bucket.get(code, 0) / n
        per_class[cls] = row
    return {"flag": False, "type": "L-NONE", "evidence": per_class}


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []

    # First pass: load boxes and compute per-lot, per-class stats for peer comparison.
    lot_data = {}
    all_stats = {}
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes, name=name)
        ctx.stats = lot_stats(boxes, ctx)
        lot_data[name] = (boxes, ctx)
        all_stats[name] = ctx.stats
    for name, (_, ctx) in lot_data.items():
        ctx.peers = {other: st for other, st in all_stats.items() if other != name}

    # Second pass: run box rules and whole-lot rules.
    for name, (boxes, ctx) in lot_data.items():
        box_flags = []
        for box in boxes:
            codes_seen = set()
            for rule_name, rule in box_rules:
                for code in rule(box, ctx):
                    flags.append((name, box["frame"], box["box_id"], box["label"], code, rule_name))
                    codes_seen.add(code)
            box_flags.append((box["label"], codes_seen))
        ctx.box_flags = box_flags

        entries = []
        all_evidence = {}
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            evidence = _clean_json(result.get("evidence", {}))
            all_evidence[rule_name] = evidence
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"],
                                "evidence": evidence, "rule": rule_name})
        report.extend(entries or [{"lot": name, "flag": False, "type": "L-NONE", "evidence": all_evidence}])
        table.extend(class_table(name, boxes))
        ctx._points.clear()
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
