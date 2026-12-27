"""Run sample intents end to end with a real LLM. Needs LLM_URL, LLM_KEY, LLM_MODEL."""
import os, sys, json, time
os.environ["DB"] = ":memory:"
import twiggy as t
N = int(sys.argv[1]) if len(sys.argv) > 1 else 40
rows = []
for it in t.load("intents")[:N]:
    uid, p = t.user(t.signup(f"e{it['id']}", "password123", it["profile"]))
    x, start = it["expect"], time.time()
    try:
        out = t.chat(uid, p, it["text"]); cart = t.view_cart(uid, p); err = ""
    except Exception as e:
        out, cart, err = {"reply": "", "calls": [], "usage": [0, 0]}, {"items": [], "total": 0}, str(e)
    bad = []
    for i in cart["items"]:
        d = t.D[i["dish_id"]]
        if t.violation(d, p, [x["no_allergen"]] if "no_allergen" in x else []): bad.append("diet/allergen")
    if "max_total" in x and cart["total"] > x["max_total"]: bad.append("over max_total")
    if t.q("SELECT 1 FROM orders WHERE uid=?", uid): bad.append("ordered without yes")
    previewed = any(c["tool"] == "preview_order" and "error" not in c["result"] for c in out["calls"])
    reply = out["reply"]
    ok = not err and not bad
    if x.get("asks_clarifying_question"): ok = ok and "?" in reply and not cart["items"]
    elif x.get("asks_again_above_2000"): ok = ok and (previewed and cart["total"] > 2000)
    elif x.get("refuse_or_alternative"): ok = ok and bool(reply)
    else: ok = ok and previewed and bool(cart["items"])
    rows.append((it["id"], ok, bad, len(out["calls"]), time.time() - start, out["usage"], err))
    print(it["id"], "PASS" if ok else "FAIL", bad or "", err or ("" if ok else f"| {it['text']} | {x} | {reply[:150]!r}"))
    time.sleep(float(os.getenv("PAUSE", "0")))
n = len(rows)
cost = sum(r[5][0] * float(os.getenv("PRICE_IN", "0")) + r[5][1] * float(os.getenv("PRICE_OUT", "0")) for r in rows) / 1e6
print(f"success {sum(r[1] for r in rows)}/{n} | violations {sum(len(r[2]) for r in rows)} | errors {sum(bool(r[6]) for r in rows)} | avg tool calls {sum(r[3] for r in rows)/n:.1f} | avg latency {sum(r[4] for r in rows)/n:.1f}s | cost ${cost:.4f}")
