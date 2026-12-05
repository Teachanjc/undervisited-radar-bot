import json
import math
import os
import statistics
import sys


def med(values):
    if not values:
        return 0.0
    return statistics.median(values)


def clip(value, low, high):
    if value < low:
        return low
    if value > high:
        return high
    return value


def game_score(game):
    daily = game.get("daily_visits") or []
    visits = game.get("visits") or 0
    nonzero = [v for v in daily if v > 0]
    mid = med(nonzero)
    clean = [min(v, 3 * mid) if mid else v for v in daily]
    last5 = [v for v in clean[-5:] if v > 0]
    level = med(last5)
    first4 = [v for v in clean[:4] if v > 0]
    last4 = [v for v in clean[-4:] if v > 0]
    if first4 and last4:
        rec = (math.log(med(last4)) - math.log(med(first4))) / 10.0
    else:
        rec = 0.0
    nz = [(i, v) for i, v in enumerate(clean) if v > 0]
    if len(nz) >= 4:
        slopes = []
        for a in range(len(nz)):
            for b in range(a + 1, len(nz)):
                slopes.append((math.log(max(1, nz[b][1])) - math.log(max(1, nz[a][1]))) / (nz[b][0] - nz[a][0]))
        ts = med(slopes)
    else:
        ts = 0.0
    favr = (game.get("favorites") or 0) / max(1, visits)
    sess = game.get("avg_session_min") or 0.0
    stay = 0.5 * clip((favr - 0.02) / 0.08, 0.0, 1.0) + 0.5 * clip((sess - 8.0) / 20.0, 0.0, 1.0)
    dur = 6.0 + 24.0 * stay
    s = clip(rec, -0.03, 0.15)
    total = 0.0
    cur = float(level)
    for t in range(30):
        if t < dur:
            cur *= 1.0 + s
        total += cur
    need = 100000 - visits
    ratio = total / max(1, need)
    return ratio, ts


def main():
    if len(sys.argv) >= 3:
        in_path = sys.argv[1]
        out_path = sys.argv[2]
    else:
        names = sorted(n for n in os.listdir("/input") if n.endswith(".in"))
        in_path = os.path.join("/input", names[0])
        os.makedirs("/output", exist_ok=True)
        out_path = os.path.join("/output", names[0][:-3] + ".out")
    with open(in_path, "r", encoding="utf-8") as fh:
        snap = json.load(fh)
    games = snap.get("games") or []
    scored = []
    slopes = []
    for game in games:
        if (game.get("visits") or 0) >= 25000:
            continue
        ratio, ts = game_score(game)
        scored.append((ratio, game.get("id")))
        slopes.append(ts)
    scored.sort(reverse=True)
    med_slope = med(slopes)
    top = scored[0][0] if scored else 0.0
    count = sum(1 for ratio, _ in scored if ratio > 1.0)
    k = min(10, count + 1)
    if med_slope < -0.007 and top < 1.5:
        k = 0
    ranked = [gid for _, gid in scored[:k]]
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump({"ranked": ranked}, fh)


if __name__ == "__main__":
    main()
