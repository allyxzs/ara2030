import json, os, re, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from ara2030.core import analyze, chart_svg, demo, DEMO_INPUT
from ara2030.server import make_server
from ara2030.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestCore(unittest.TestCase):
    def test_demo_serves_trips(self):
        d = demo()
        self.assertEqual(len(d["items"]), 6)
        self.assertGreaterEqual(d["metrics"]["trips_served"], 5)
        self.assertGreater(d["metrics"]["loaded_km"], 0)

    def test_empty_share_consistent(self):
        d = demo(); m = d["metrics"]
        expected = m["empty_km"] / (m["empty_km"] + m["loaded_km"]) * 100
        self.assertAlmostEqual(m["empty_share_pct"], expected, delta=0.2)

    def test_nearest_vehicle_wins(self):
        r = analyze({"reserve_pct": 10, "vehicles": [
            {"id": "FAR", "x": 20, "y": 20, "battery_pct": 100},
            {"id": "NEAR", "x": 1, "y": 0, "battery_pct": 100}],
            "trips": [{"id": "X", "from": [0, 0], "to": [2, 0], "passengers": 1}]})
        self.assertIn("NEAR", r["items"][0]["name"])
        self.assertEqual(r["metrics"]["empty_km"], 1.0)

    def test_low_battery_trip_unserved(self):
        r = analyze({"reserve_pct": 50, "vehicles": [{"id": "LOW", "x": 0, "y": 0, "battery_pct": 52}],
                     "trips": [{"id": "X", "from": [0, 0], "to": [9, 9], "passengers": 1}]})
        self.assertEqual(r["metrics"]["trips_served"], 0)
        self.assertEqual(r["items"][0]["status"], "critical")

    def test_invalid_inputs(self):
        for bad in ({}, {"vehicles": [], "trips": [1]},
                    {"vehicles": [{"id": "A", "x": 0, "y": 0, "battery_pct": 140}],
                     "trips": [{"id": "T", "from": [0, 0], "to": [1, 1]}]}):
            with self.assertRaises((ValueError, KeyError, TypeError)):
                analyze(bad)

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo()), chart_svg(demo()))
        self.assertIn("ARA 2030", chart_svg(demo()))

class TestI18nAndApi(unittest.TestCase):
    def test_trilingual_page(self):
        for needle in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage", "ara2030-lang"):
            self.assertIn(needle, PAGE)
        keys = re.findall(r'"(m_[a-z_]+|title|subtitle|metrics|items|score|good|watch|critical|try|tryhint|run|demo|limits|ok|err|local)":', PAGE)
        counts = {k: keys.count(k) for k in set(keys)}
        self.assertGreaterEqual(len(counts), 15)
        for k, c in counts.items():
            self.assertEqual(c, 3, k)

    def test_readmes_cross_link(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                text = fh.read()
            for link in ("README.md", "README.pt-BR.md", "README.es.md", "assets/demo.gif", "assets/print.png", "assets/grafico.svg"):
                self.assertIn(link, text, f"{f} missing {link}")

    def test_api(self):
        server = make_server(0)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
                self.assertEqual(json.load(r), {"ok": True, "agente": "ara2030", "porta": 20300})
            req = urllib.request.Request(f"http://127.0.0.1:{port}/api/simulate",
                data=json.dumps(DEMO_INPUT).encode(), headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as r:
                self.assertEqual(r.status, 200)
                self.assertEqual(json.load(r)["agent"], "ara2030")
        finally:
            server.shutdown(); server.server_close()

if __name__ == "__main__":
    unittest.main()
