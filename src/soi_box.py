"""Open one 3D bounding box numerically and print diagnostic metrics as JSON.

    python src/soi_box.py data lo1 s01f29 p3 [--fixed ket-qua]
    python src/soi_box.py data lo1 --random 3 --seed LQK [--class Car] [--fixed ket-qua]
"""

import argparse
import json
import math
from pathlib import Path
import random
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import batch_checks as bc

SHIFT_OFFSETS = [round(-0.6 + 0.05 * i, 2) for i in range(25)]


def compute_top_gap(box, ctx):
    """98th percentile z of points in footprint with widened z window minus box top."""
    pts, u, v = ctx.footprint(box)
    mask = (
        (u <= box["l"] / 2)
        & (v <= box["w"] / 2)
        & (np.abs(pts[:, 2] - (box["z"] + 0.5)) <= (box["h"] + 1.0) / 2)
    )
    z_vals = pts[mask, 2]
    if len(z_vals) < 10:
        return None
    box_top = box["z"] + box["h"] / 2
    return round(float(np.percentile(z_vals, 98)) - box_top, 4)


def compute_best_shift(box, ctx):
    """Grid search dx, dy in [-0.6, 0.6] step 0.05 maximising interior points."""
    pts = ctx.points(box["frame"])
    box_base = bc.base(box)
    box_top = box["z"] + box["h"] / 2
    half_l, half_w = box["l"] / 2, box["w"] / 2
    r_max = math.hypot(half_l, half_w) + 0.9

    sub = pts[
        (pts[:, 2] >= box_base + 0.2)
        & (pts[:, 2] <= box_top)
        & (np.abs(pts[:, 0] - box["x"]) <= r_max)
        & (np.abs(pts[:, 1] - box["y"]) <= r_max)
    ]

    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    dx0 = sub[:, 0] - box["x"]
    dy0 = sub[:, 1] - box["y"]

    best_count = -1
    best_dist2 = float("inf")
    best_dx, best_dy = 0.0, 0.0
    at_zero = 0

    for dx in SHIFT_OFFSETS:
        rx = dx0 - dx
        for dy in SHIFT_OFFSETS:
            ry = dy0 - dy
            u = np.abs(c * rx + s * ry)
            v = np.abs(-s * rx + c * ry)
            count = int(np.count_nonzero((u <= half_l) & (v <= half_w)))
            if dx == 0.0 and dy == 0.0:
                at_zero = count
            dist2 = dx * dx + dy * dy
            if count > best_count or (count == best_count and dist2 < best_dist2):
                best_count = count
                best_dist2 = dist2
                best_dx, best_dy = dx, dy

    gain = round(best_count / at_zero, 3) if at_zero > 0 else None
    return {"dx": best_dx, "dy": best_dy, "gain": gain}


def compute_pca_axis_dev(box, ctx):
    """Deviation (0..90 deg) between box yaw and xy PCA main axis for large vehicles."""
    if box["label"] not in ("Car", "Truck", "Bus"):
        return None
    pts, u, v = ctx.footprint(box)
    box_base = bc.base(box)
    box_top = box["z"] + box["h"] / 2
    sel = pts[
        (u <= box["l"] / 2 + 0.5)
        & (v <= box["w"] / 2 + 0.5)
        & (pts[:, 2] >= box_base + 0.2)
        & (pts[:, 2] <= box_top + 0.3)
    ]
    if len(sel) < 30:
        return None

    xy = sel[:, :2]
    xy_centered = xy - xy.mean(axis=0)
    eigvals, eigvecs = np.linalg.eigh(np.cov(xy_centered, rowvar=False))
    if eigvals[1] <= 1e-12:
        return None
    if eigvals[0] > 1e-12 and (eigvals[1] / eigvals[0]) <= 2.0:
        return None

    axis_deg = math.degrees(math.atan2(eigvecs[1, 1], eigvecs[0, 1]))
    yaw_deg = math.degrees(box["yaw"])
    diff = abs((yaw_deg - axis_deg) % 180.0)
    if diff > 90.0:
        diff = 180.0 - diff
    return round(diff, 2)


def compute_nearest_car(box, ctx):
    """Nearest Car within 8 m and wrap-around yaw difference (0..180 deg) for VRU."""
    if box["label"] not in ("Cyclist", "Pedestrian"):
        return None
    cars = [n for n in ctx.neighbors(box, 8.0) if n["label"] == "Car"]
    if not cars:
        return None
    nearest = min(cars, key=lambda c: math.hypot(c["x"] - box["x"], c["y"] - box["y"]))
    dist = math.hypot(nearest["x"] - box["x"], nearest["y"] - box["y"])
    diff = abs(math.degrees(box["yaw"] - nearest["yaw"])) % 360.0
    if diff > 180.0:
        diff = 360.0 - diff
    return {"dist": round(dist, 3), "yaw_diff_deg": round(diff, 2)}


def build_hints(rel_base, top_gap, best_shift, pca_axis_dev, nearest_car, in_table, n_points_in, e_codes):
    """Build short Vietnamese diagnostic hints for a reviewer."""
    hints = []
    if rel_base is not None and abs(rel_base) > 0.3:
        if rel_base > 0:
            hints.append(f"đáy cao hơn mặt đất {rel_base:.2f} m (E2?)")
        else:
            hints.append(f"đáy thấp hơn mặt đất {abs(rel_base):.2f} m (E2?)")

    if best_shift["gain"] is not None and best_shift["gain"] >= 1.3 and (
        best_shift["dx"] != 0.0 or best_shift["dy"] != 0.0
    ):
        hints.append(
            f"dịch ({best_shift['dx']:+.2f}, {best_shift['dy']:+.2f}) tăng điểm ×{best_shift['gain']:.1f} (E7?)"
        )

    if "E3" in e_codes or not all(in_table.values()):
        hints.append("kích thước ngoài Bảng 4.3 (E3?)")

    if n_points_in < 5:
        hints.append("ít điểm (<5) — có thể box ma (E6?)")

    if pca_axis_dev is not None and pca_axis_dev > 20.0:
        hints.append(f"lệch trục PCA {pca_axis_dev:.1f}° (E1?)")

    if nearest_car is not None:
        if nearest_car["yaw_diff_deg"] > 135.0:
            hints.append("ngược hướng so với Car gần nhất (E1?)")
        elif nearest_car["yaw_diff_deg"] > 45.0:
            hints.append(f"lệch hướng {nearest_car['yaw_diff_deg']:.0f}° so với Car gần nhất (E1?)")

    if top_gap is not None and abs(top_gap) > 0.35:
        if top_gap > 0:
            hints.append(f"đỉnh box thấp hơn điểm trên cùng {top_gap:.2f} m (E2/E3? box thấp hoặc quá lùn)")
        else:
            hints.append(f"đỉnh box cao hơn điểm trên cùng {abs(top_gap):.2f} m (E2/E3? box nổi hoặc quá cao)")

    return hints


def inspect_box(lot_name, box, ctx, doc):
    """Compute all diagnostic fields for one box."""
    n = int(box["box_id"][1:])
    pp_id = doc["frames"][box["frame"]][n - 1].get("pp_id")

    n_points_in = int(len(ctx.points_in(box)))
    box_base = bc.base(box)
    ground = ctx.ground_z(box)
    rel_base = round(box_base - ground, 4) if ground is not None else None
    top_gap = compute_top_gap(box, ctx)
    best_shift = compute_best_shift(box, ctx)
    pca_axis_dev = compute_pca_axis_dev(box, ctx)
    nearest_car = compute_nearest_car(box, ctx)

    in_table = {
        k: bool(low <= box[k] <= high)
        for k, (low, high) in zip("lwh", bc.SIZES[box["label"]])
    }
    e_codes = bc.rule_base(box, ctx) + bc.rule_size(box, ctx) + bc.rule_points(box, ctx)
    hints = build_hints(
        rel_base, top_gap, best_shift, pca_axis_dev, nearest_car, in_table, n_points_in, e_codes
    )

    return {
        "lot": lot_name,
        "frame": box["frame"],
        "box_id": box["box_id"],
        "class": box["label"],
        "score": box["score"],
        "pp_id": pp_id,
        "range_m": round(math.hypot(box["x"], box["y"]), 3),
        "x": box["x"],
        "y": box["y"],
        "z": box["z"],
        "l": box["l"],
        "w": box["w"],
        "h": box["h"],
        "yaw_deg": round(math.degrees(box["yaw"]), 2),
        "n_points_in": n_points_in,
        "base": round(box_base, 4),
        "ref_base": bc.REF_BASE[box["label"]],
        "ground_z": round(ground, 4) if ground is not None else None,
        "rel_base": rel_base,
        "top_gap": top_gap,
        "best_shift": best_shift,
        "pca_axis_dev_deg": pca_axis_dev,
        "nearest_car": nearest_car,
        "in_table_4_3": in_table,
        "e_codes": e_codes,
        "hints": hints,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("lot", help="tên lô, ví dụ lo1")
    parser.add_argument("frame", nargs="?", help="tên frame, ví dụ s01f29")
    parser.add_argument("box_id", nargs="?", help="mã box, ví dụ p3")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--random", type=int, help="chọn ngẫu nhiên N box trong lô")
    parser.add_argument("--seed", default="0", help="seed cho --random")
    parser.add_argument("--class", dest="cls", help="lọc theo lớp khi dùng --random")
    args = parser.parse_args()

    if args.random is None:
        if args.frame is None or args.box_id is None:
            parser.exit(2, "Cần chỉ định <frame> <box_id> hoặc --random N\n")
    else:
        if args.random <= 0:
            parser.exit(2, "--random phải là số nguyên dương\n")
        if args.frame is not None or args.box_id is not None:
            parser.exit(2, "Không dùng <frame>/<box_id> cùng --random\n")
        if args.cls is not None and args.cls not in bc.SIZES:
            parser.exit(2, f"Lớp không hợp lệ: {args.cls!r}\n")

    try:
        lots = bc.find_lots(args.data, args.fixed)
        if args.lot not in lots:
            parser.exit(2, f"Không tìm thấy lô {args.lot!r} trong {args.data}\n")
        lot_dir, lot_path = lots[args.lot]
        boxes = bc.read_lot(lot_path)
        doc = json.loads(Path(lot_path).read_text(encoding="utf-8"))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")

    ctx = bc.LotContext(lot_dir, boxes)

    if args.random is None:
        if args.frame not in doc.get("frames", {}):
            parser.exit(2, f"Không tìm thấy frame {args.frame!r} trong {args.lot}\n")
        selected = [b for b in boxes if b["frame"] == args.frame and b["box_id"] == args.box_id]
        if not selected:
            parser.exit(2, f"Không tìm thấy {args.box_id!r} trong {args.lot}/{args.frame} (hoặc box > 50 m)\n")
    else:
        pool = [b for b in boxes if args.cls is None or b["label"] == args.cls]
        if not pool:
            parser.exit(2, f"Không có box nào phù hợp trong {args.lot}\n")
        rng = random.Random(f"{args.seed}-{args.lot}")
        selected = rng.sample(pool, min(args.random, len(pool)))

    try:
        for box in selected:
            info = inspect_box(args.lot, box, ctx, doc)
            print(json.dumps(info, indent=1, ensure_ascii=False))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")


if __name__ == "__main__":
    main()
