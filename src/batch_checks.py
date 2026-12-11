"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
The starter ships three box rules from Day 24 and ONE lot rule (median box base per class).
The other lot rules, and the thresholds, are the group's work: write them from audit_plan.md.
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

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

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

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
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


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

MIN_CLASS_SAMPLES = 12


def batch_rule_base(lot, ctx):
    """Flag lot-wide height shift when median box base deviates from both REF_BASE and local ground_z."""
    evidence, flag = {}, False
    for cls, ref in REF_BASE.items():
        boxes = [b for b in lot if b["label"] == cls]
        if len(boxes) < MIN_CLASS_SAMPLES:
            continue
        values = [base(b) for b in boxes]
        median = round(statistics.median(values), 3)
        evidence[f"median_base_{cls.lower()}"] = median
        evidence[f"n_{cls.lower()}"] = len(values)
        gz_diffs = [base(b) - gz for b in boxes if (gz := ctx.ground_z(b)) is not None]
        med_gz_diff = round(statistics.median(gz_diffs), 3) if len(gz_diffs) >= 10 else None
        if med_gz_diff is not None:
            evidence[f"median_base_minus_ground_{cls.lower()}"] = med_gz_diff
            evidence[f"n_ground_{cls.lower()}"] = len(gz_diffs)
        ref_exceeded = abs(median - ref) > 0.30
        ground_exceeded = med_gz_diff is None or abs(med_gz_diff) > 0.30
        if ref_exceeded and ground_exceeded:
            flag = True
            evidence[f"ref_{cls.lower()}"] = ref
    return {"flag": flag, "type": "L-Z" if flag else "L-NONE", "evidence": evidence}


def batch_rule_size(lot, ctx):
    """Flag class-wide size medians outside Table 4.3 for classes with sufficient boxes."""
    evidence, flagged = {}, False
    for cls in SIZES:
        boxes = [b for b in lot if b["label"] == cls]
        if len(boxes) < MIN_CLASS_SAMPLES:
            continue
        values = {k: statistics.median(b[k] for b in boxes) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in boxes)
        evidence[f"median_size_{cls.lower()}"] = {k: round(v, 3) for k, v in values.items()}
        evidence[f"within_table_{cls.lower()}"] = round(inside / len(boxes), 3)
        evidence[f"n_size_{cls.lower()}"] = len(boxes)
        if any(not low <= values[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])):
            flagged = True
    return {"flag": flagged, "type": "L-SIZE" if flagged else "L-NONE", "evidence": evidence}


def _xy_shift_score(samples, dx, dy):
    total = 0.0
    for box, pts in samples:
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        rx = pts[:, 0] - (box["x"] + dx)
        ry = pts[:, 1] - (box["y"] + dy)
        u = np.abs(c * rx + s * ry)
        v = np.abs(-s * rx + c * ry)
        total += float(np.count_nonzero((u <= box["l"] / 2) & (v <= box["w"] / 2))) / len(pts)
    return float(total / len(samples))


def batch_rule_xy(lot, ctx):
    """Detect consistent world-XY shift via LiDAR containment grid search, avoiding single-side bias."""
    evidence, flagged = {}, False
    for cls in ("Car",):
        samples = []
        for box in lot:
            if box["label"] != cls:
                continue
            gz = ctx.ground_z(box)
            pts = ctx.points(box["frame"])
            z_low = (gz + 0.30) if gz is not None else (base(box) + 0.30)
            z_high = box["z"] + box["h"] / 2 + 0.30
            r = math.hypot(box["l"], box["w"]) / 2 + 1.5
            mask = ((np.abs(pts[:, 0] - box["x"]) <= r)
                    & (np.abs(pts[:, 1] - box["y"]) <= r)
                    & (pts[:, 2] >= z_low) & (pts[:, 2] <= z_high))
            cand = pts[mask, :2]
            if len(cand) >= 15:
                samples.append((box, cand))
        if len(samples) < MIN_CLASS_SAMPLES:
            continue
        base_score = _xy_shift_score(samples, 0.0, 0.0)
        best_score, best_dx, best_dy = base_score, 0.0, 0.0
        for dx in np.linspace(-0.8, 0.8, 17):
            for dy in np.linspace(-0.8, 0.8, 17):
                sc = _xy_shift_score(samples, float(dx), float(dy))
                if sc > best_score:
                    best_score, best_dx, best_dy = sc, float(dx), float(dy)
        # Fine search around optimum
        for dx in np.linspace(best_dx - 0.1, best_dx + 0.1, 5):
            for dy in np.linspace(best_dy - 0.1, best_dy + 0.1, 5):
                sc = _xy_shift_score(samples, float(dx), float(dy))
                if sc > best_score:
                    best_score, best_dx, best_dy = sc, float(dx), float(dy)
        mag = math.hypot(best_dx, best_dy)
        gain = best_score - base_score
        # Require consistency on both sides of ego (x>2 and x<-2) to reject pure visibility/size bias
        pos_side = [s for s in samples if s[0]["x"] > 2.0]
        neg_side = [s for s in samples if s[0]["x"] < -2.0]
        both_sides_improve = True
        if len(pos_side) >= 5 and len(neg_side) >= 5:
            g_pos = _xy_shift_score(pos_side, best_dx, best_dy) - _xy_shift_score(pos_side, 0.0, 0.0)
            g_neg = _xy_shift_score(neg_side, best_dx, best_dy) - _xy_shift_score(neg_side, 0.0, 0.0)
            both_sides_improve = bool(g_pos >= 0.04 and g_neg >= 0.04)
        evidence[f"xy_grid_{cls.lower()}"] = {
            "fix_dx": round(best_dx, 3), "fix_dy": round(best_dy, 3),
            "magnitude": round(mag, 3), "mean_in_before": round(base_score, 3),
            "mean_in_after": round(best_score, 3), "gain": round(gain, 3),
            "both_sides_improve": both_sides_improve, "n": len(samples),
        }
        if mag > 0.30 and gain >= 0.10 and both_sides_improve:
            flagged = True
    return {"flag": flagged, "type": "L-XY" if flagged else "L-NONE", "evidence": evidence}


def batch_rule_yaw(lot, ctx):
    """Compare Cyclist heading with nearest confident Car on parallel axes (<45 deg vs >135 deg)."""
    evidence, flagged = {}, False
    cyclists = [b for b in lot if b["label"] == "Cyclist"]
    confident_cars = [b for b in lot if b["label"] == "Car" and (b["score"] is None or b["score"] >= 0.5)]
    cars_by_frame = {}
    for car in confident_cars:
        cars_by_frame.setdefault(car["frame"], []).append(car)
    same_count, reversed_count = 0, 0
    for cyclist in cyclists:
        cars = [c for c in cars_by_frame.get(cyclist["frame"], ())
                if math.hypot(c["x"] - cyclist["x"], c["y"] - cyclist["y"]) <= 15.0]
        if not cars:
            continue
        car = min(cars, key=lambda c: math.hypot(c["x"] - cyclist["x"], c["y"] - cyclist["y"]))
        delta = abs((cyclist["yaw"] - car["yaw"] + math.pi) % math.tau - math.pi)
        if delta > math.radians(135):
            reversed_count += 1
        elif delta < math.radians(45):
            same_count += 1
    parallel = same_count + reversed_count
    if parallel:
        share = reversed_count / parallel
        evidence.update(cyclist_car_parallel_pairs=parallel, same_pairs=same_count,
                        reverse_pairs=reversed_count, reverse_share=round(share, 3), threshold=0.6)
        flagged = parallel >= 5 and share >= 0.6
    return {"flag": flagged, "type": "L-YAW" if flagged else "L-NONE", "evidence": evidence}


def batch_rule_box_warnings(lot, ctx):
    """Summarise per-box rule rates. They are leads for review, not a lot diagnosis alone."""
    by_class = {}
    for cls in SIZES:
        boxes = [b for b in lot if b["label"] == cls]
        if len(boxes) < 5:
            continue
        counts = {code: 0 for code in ("E2", "E3", "E6")}
        for box in boxes:
            for code in rule_base(box, ctx) + rule_size(box, ctx) + rule_points(box, ctx):
                counts[code] += 1
        by_class[cls.lower()] = {"n": len(boxes), "rates": {code: round(n / len(boxes), 3)
                                                                  for code, n in counts.items()}}
    return {"flag": False, "type": "L-NONE", "evidence": {"box_warning_rates": by_class}}


def batch_rule_metadata(lot, ctx):
    """Track pp_id traceability metadata; only flag L-OTHER on heavy duplicate IDs, not absent pp_id."""
    ids = [str(b.get("pp_id") or "").strip() for b in lot]
    synthetic = [value for value in ids if value.startswith("CVAT-")]
    present = [value for value in ids if value and not value.startswith("CVAT-")]
    missing = len(ids) - len(present)
    duplicate = len(present) - len(set(present))
    ratio = missing / len(ids) if ids else 0.0
    flag = bool(ids) and (duplicate / len(ids) >= 0.2)
    evidence = {"boxes": len(ids), "missing_pp_id": missing,
                "synthetic_pp_id": len(synthetic), "missing_pp_id_share": round(ratio, 3),
                "duplicate_pp_id": duplicate}
    return {"flag": flag, "type": "L-OTHER" if flag else "L-NONE", "evidence": evidence}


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
                              box_id=f"p{n}", pp_id=raw.get("pp_id", "")))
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
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        for box in boxes:
            for rule_name, rule in box_rules:
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                             for code in rule(box, ctx))
        entries = []
        combined_evidence = {}
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            ev = result.get("evidence", {})
            combined_evidence.update(ev)
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"],
                                "evidence": ev, "rule": rule_name})
        if not entries:
            entries.append({"lot": name, "flag": False, "type": "L-NONE", "evidence": combined_evidence, "rule": "summary"})
        report.extend(entries)
        table.extend(class_table(name, boxes))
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
