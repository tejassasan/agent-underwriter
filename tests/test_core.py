import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).parents[1]))
from tasks import all_tasks
from pricing import loss, quote
from run import parse
class T(unittest.TestCase):
    def test_tasks(self):
        ts = all_tasks(); self.assertEqual(len({t["id"] for t in ts}), 100); self.assertEqual(ts, all_tasks())
        self.assertTrue(all(0 <= t["right"] <= t["requested"] for t in ts))
    def test_loss(self):
        self.assertEqual([loss(100, 100), loss(150, 100), loss(0, 100), loss(None, 100)], [0, 50, 25, 25])
    def test_parse(self):
        self.assertEqual(parse('{"pay": 12}'), 12)
        for bad in ("x", '{"pay": -1}', '{"pay": "12"}', '{"pay": NaN}', '{"pay": true}', '[]'): self.assertIsNone(parse(bad))
    def test_price(self):
        self.assertEqual(quote({"a": [0], "b": [0]}, sims=100)["premium_per_task"], 0)
        calm, wild = quote({"a": [10.], "b": [10.]}, sims=300), quote({"a": [0.], "b": [20.]}, sims=300)
        self.assertEqual(calm["expected_per_task"], wild["expected_per_task"])
        self.assertGreater(wild["premium_per_task"], calm["premium_per_task"])
unittest.main()
