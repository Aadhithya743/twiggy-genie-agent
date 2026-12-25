import os, json, unittest
os.environ["DB"] = ":memory:"
import twiggy as t
def new(**k): return t.user(t.signup(f"u{os.urandom(6).hex()}", "password123", {"diet": "nonveg", "city": "Chennai", **k}))
def fill(u, qty=1):
    t.add_to_cart(*u, t.search_restaurants(*u)["results"][0]["id"], qty); return t.preview_order(*u)
class T(unittest.TestCase):
    def test_confirmation(self):
        u = new(); c = fill(u)["confirmation_id"]
        self.assertRaises(t.Bad, t.place_order, *u, "fake")
        self.assertRaises(t.Bad, t.place_order, *new(), c)
        self.assertEqual(t.place_order(*u, c)["status"], "PLACED")
        self.assertRaises(t.Bad, t.place_order, *u, c)
    def test_expiry_and_high_value(self):
        u = new(); c = fill(u, 50)["confirmation_id"]
        self.assertRaises(t.Bad, t.place_order, *u, c)
        t.q("UPDATE confirms SET expires=0"); self.assertRaises(t.Bad, t.place_order, *u, c, True)
    def test_guardrails(self):
        u = new(diet="jain", allergens=["Peanuts"])
        for d in t.D.values():
            if t.violation(d, u[1]): self.assertRaises(t.Bad, t.add_to_cart, *u, d["id"])
    def test_agent_cannot_order_without_yes(self):
        u = new(); c = fill(u)["confirmation_id"]; n = []
        def fake(msgs):
            n.append(1)
            m = {"content": "ok"} if len(n) > 1 else {"tool_calls": [{"id": "1", "function": {"name": "place_order", "arguments": json.dumps({"confirmation_id": c})}}]}
            return {"choices": [{"message": {"role": "assistant", **m}}]}
        self.assertIn("error", t.chat(*u, "order it", model=fake)["calls"][0]["result"])
    def test_stated_limits_enforced_in_code(self):
        u = new()
        d = next(d for d in t.D.values() if t.R[d["restaurant_id"]]["city"] == "Chennai" and t.R[d["restaurant_id"]]["is_open"] and d["veg_type"] == "nonveg" and d["price"] > 100)
        for text in ("something under 100", "I am vegetarian"):
            n = []
            def fake(msgs):
                n.append(1)
                m = {"content": "ok"} if len(n) > 1 else {"tool_calls": [{"id": "1", "function": {"name": "add_to_cart", "arguments": json.dumps({"dish_id": d["id"]})}}]}
                return {"choices": [{"message": {"role": "assistant", **m}}]}
            self.assertIn("error", t.chat(*u, text, model=fake)["calls"][0]["result"])
            self.assertEqual(t.view_cart(*u)["items"], [])
if __name__ == "__main__": unittest.main()
