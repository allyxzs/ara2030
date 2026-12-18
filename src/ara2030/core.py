"""ARA 2030 — Robotaxi Fleet Simulator core (stdlib only)."""
import math

DEMO_INPUT = {'reserve_pct': 18, 'chargers': 2, 'vehicles': [{'id': 'RT-01', 'x': 1, 'y': 2, 'battery_pct': 86}, {'id': 'RT-02', 'x': 6, 'y': 5, 'battery_pct': 64}, {'id': 'RT-03', 'x': 3, 'y': 8, 'battery_pct': 41}, {'id': 'RT-04', 'x': 9, 'y': 1, 'battery_pct': 92}], 'trips': [{'id': 'T1', 'from': [2, 3], 'to': [7, 6], 'passengers': 1}, {'id': 'T2', 'from': [8, 2], 'to': [5, 9], 'passengers': 2}, {'id': 'T3', 'from': [3, 7], 'to': [1, 1], 'passengers': 1}, {'id': 'T4', 'from': [6, 6], 'to': [9, 9], 'passengers': 3}, {'id': 'T5', 'from': [0, 5], 'to': [4, 4], 'passengers': 1}, {'id': 'T6', 'from': [9, 8], 'to': [2, 8], 'passengers': 2}]}
ENERGY_PCT_PER_KM = 1.2   # battery percentage points per km
SPEED_KMH = 30.0

def _r2(v):
    return round(v + 0.0, 2)

def _status(score):
    return "good" if score >= 70 else "watch" if score >= 45 else "critical"

def _dist(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])  # Manhattan km on the grid

def analyze(data):
    if not isinstance(data, dict):
        raise ValueError("input must be an object")
    vehicles_in = data.get("vehicles")
    trips = data.get("trips")
    if not vehicles_in or not trips:
        raise ValueError("need non-empty vehicles and trips")
    reserve = float(data.get("reserve_pct", 15))
    chargers = int(data.get("chargers", 1))
    if not 0 <= reserve < 90 or chargers < 0:
        raise ValueError("reserve_pct must be 0-89 and chargers >= 0")
    vehicles = []
    for v in vehicles_in:
        if not v.get("id") or not 0 <= float(v["battery_pct"]) <= 100:
            raise ValueError(f"invalid vehicle {v!r}")
        vehicles.append({"id": str(v["id"]), "x": float(v["x"]), "y": float(v["y"]),
                         "battery": float(v["battery_pct"]), "busy_km": 0.0})
    items, empty_km, loaded_km, served, waits = [], 0.0, 0.0, 0, []
    for t in trips:
        if not t.get("id") or len(t.get("from", [])) != 2 or len(t.get("to", [])) != 2:
            raise ValueError(f"invalid trip {t!r}")
        origin = [float(t["from"][0]), float(t["from"][1])]
        dest = [float(t["to"][0]), float(t["to"][1])]
        loaded = _dist(origin, dest)
        best = None
        for v in vehicles:
            empty = _dist([v["x"], v["y"]], origin)
            need = (empty + loaded) * ENERGY_PCT_PER_KM
            if v["battery"] - need >= reserve and (best is None or empty < best[1]):
                best = (v, empty, need)
        if best is None:
            items.append({"name": f"Trip {t['id']}", "score": 0.0, "status": "critical",
                          "detail": f"no vehicle with battery above reserve {reserve:.0f}% for {loaded:.1f} km loaded"})
            continue
        v, empty, need = best
        v["x"], v["y"] = dest
        v["battery"] -= need
        v["busy_km"] += empty + loaded
        empty_km += empty; loaded_km += loaded; served += 1
        wait = empty / SPEED_KMH * 60
        waits.append(wait)
        share = empty / (empty + loaded) * 100 if empty + loaded else 0
        score = max(0.0, min(100.0, 100 - share * 0.9 - max(0.0, wait - 8) * 2))
        items.append({"name": f"Trip {t['id']} · {v['id']}", "score": _r2(score), "status": _status(score),
                      "detail": f"empty {empty:.1f} km + loaded {loaded:.1f} km · wait proxy {wait:.1f} min · battery after {v['battery']:.0f}%"})
    to_charge = [v for v in vehicles if v["battery"] < reserve + 15]
    total = empty_km + loaded_km
    items.sort(key=lambda it: it["score"])
    return {
        "agent": "ara2030", "reference_date": "2026-12-18",
        "metrics": {
            "trips_served": served,
            "empty_km": _r2(empty_km),
            "loaded_km": _r2(loaded_km),
            "empty_share_pct": _r2(empty_km / total * 100) if total else 0.0,
            "avg_wait_proxy_min": _r2(sum(waits) / len(waits)) if waits else 0.0,
            "vehicles_to_charge": len(to_charge),
        },
        "items": items,
        "notes": [f"{len(to_charge)} vehicle(s) below charge threshold for {chargers} charger(s): "
                  + (", ".join(v["id"] for v in to_charge) or "none"),
                  "Greedy nearest-vehicle dispatch on a Manhattan grid; energy use is a fixed scenario constant."],
    }

def demo():
    return analyze(DEMO_INPUT)

def chart_svg(result):
    height = 90 + len(result["items"]) * 44
    lines = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 {height}" font-family="sans-serif">',
             f'<rect width="760" height="{height}" rx="24" fill="#0b0f1a"/>',
             '<text x="28" y="42" font-size="24" font-weight="bold" fill="#f8fafc">ARA 2030 — Robotaxi Fleet Simulator</text>']
    import html as _html
    for i, it in enumerate(result["items"]):
        y = 66 + i * 44
        lines.append(f'<text x="28" y="{y+16}" font-size="14" fill="#cbd5e1">{_html.escape(it["name"])}</text>')
        lines.append(f'<rect x="250" y="{y}" width="420" height="18" rx="9" fill="#1e293b"/>')
        lines.append(f'<rect x="250" y="{y}" width="{it["score"]*4.2:.1f}" height="18" rx="9" fill="#22d3ee"/>')
        lines.append(f'<text x="682" y="{y+16}" font-size="14" fill="#f8fafc">{it["score"]:.1f}</text>')
    lines.append("</svg>")
    return "\n".join(lines) + "\n"
