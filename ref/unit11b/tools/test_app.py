# -*- coding: utf-8 -*-
"""Playwright QC for REF 11B: option-position distribution + full completion at 390px."""
import os, json, collections
from playwright.sync_api import sync_playwright

APP = os.path.expanduser("~/workspace/lumistone-apps/ref/unit11b")
URL = "file://" + os.path.join(APP, "index.html")
SHOTS = os.path.join(APP, "tools/screenshots")
os.makedirs(SHOTS, exist_ok=True)
errors, checks = [], []
def check(name, ok, detail=""):
    checks.append((name, bool(ok), str(detail)))
    print(("PASS" if ok else "FAIL"), name, detail, flush=True)

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.path.expanduser("~/workspace/sm2_demo/browser/chrome-linux64/chrome"),
                           args=["--no-sandbox", "--autoplay-policy=no-user-gesture-required"])
    page = b.new_page(viewport={"width": 390, "height": 800})
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append(str(e)))

    # ---- option position distribution: 40 fresh renders ----
    positions = []
    for _ in range(40):
        page.goto(URL)
        page.wait_for_timeout(120)
        positions += [p for p in page.evaluate("window.__posLog") if p >= 0]
    dist = collections.Counter(positions)
    total = len(positions)
    pct = {k: round(v/total*100, 1) for k, v in sorted(dist.items())}
    print("POSITION DIST", total, dict(sorted(dist.items())), pct)
    check("position samples >=1500", total >= 1500, total)
    check("all 4 positions used", set(dist) == {0, 1, 2, 3}, dict(dist))
    check("no position >50%", max(dist.values())/total <= 0.5, pct)
    check("no position <10%", min(dist.values())/total >= 0.10, pct)
    json.dump({"renders": 40, "samples": total, "counts": {str(k): v for k, v in sorted(dist.items())},
               "percent": {str(k): v for k, v in pct.items()},
               "note": "correct-option index per choice render, 40 fresh page loads"},
              open(os.path.join(APP, "tools/option_position_verification.json"), "w"), indent=1)

    # ---- full completion ----
    page.goto(URL); page.evaluate("localStorage.clear()"); page.reload(); page.wait_for_timeout(200)
    check("title", "Monsters of the Deep" in page.title(), page.title())
    # answer every choice question by trying options until right
    def answer_all(selector):
        groups = page.query_selector_all(selector)
        for g in groups:
            for btn in g.query_selector_all("button.opt"):
                if "right" in (btn.get_attribute("class") or ""):
                    break
                btn.click(); page.wait_for_timeout(30)
                if "right" in (btn.get_attribute("class") or ""):
                    break
    for mode in range(6):
        page.query_selector_all("#nav button")[mode].click(); page.wait_for_timeout(150)
        page.screenshot(path=os.path.join(SHOTS, f"mode{mode+1}.png"))
    page.query_selector_all("#nav button")[0].click(); page.wait_for_timeout(100)
    answer_all("#m-read .check")
    page.query_selector_all("#nav button")[1].click(); page.wait_for_timeout(100)
    answer_all("#vocab1 > div"); answer_all("#vocab2 > div")
    # matching
    words = page.query_selector_all("#match .chip")
    defs = page.query_selector_all("#match button.opt")
    for w in words:
        w.click(); page.wait_for_timeout(30)
        for d in defs:
            if "right" in (d.get_attribute("class") or ""):
                continue
            d.click(); page.wait_for_timeout(30)
            if "right" in (d.get_attribute("class") or ""):
                break
    # rebuild: click chips in correct chunk order
    page.query_selector_all("#nav button")[2].click(); page.wait_for_timeout(100)
    rebuild = page.evaluate("DATA.rebuild.map(r=>r[0])")
    cards = page.query_selector_all("#rebuild .card")
    for card, chunks in zip(cards, rebuild):
        chips = card.query_selector_all(".chip")
        for c in chunks:
            for ch in chips:
                if ch.inner_text() == c and "used" not in (ch.get_attribute("class") or ""):
                    ch.click(); page.wait_for_timeout(30); break
    page.query_selector_all("#nav button")[3].click(); page.wait_for_timeout(100)
    answer_all("#reading > div"); answer_all("#numbers > div")
    # listening: options locked until audio ends, Next after correct
    for _ in range(5):
        locked = page.evaluate("[...document.querySelectorAll('#listen button.opt')].every(b=>b.disabled)")
        check("listen options locked before audio", locked)
        page.query_selector("#listen button.act").click()
        page.wait_for_function("[...document.querySelectorAll('#listen button.opt')].every(b=>!b.disabled)", timeout=30000)
        for btn in page.query_selector_all("#listen button.opt"):
            btn.click(); page.wait_for_timeout(40)
            if "right" in (btn.get_attribute("class") or ""):
                break
        nxt = page.query_selector_all("#listen button.act")[-1]
        nxt.click(); page.wait_for_timeout(100)

    order = page.evaluate("DATA.order")
    obtns = page.query_selector_all("#order button.opt")
    for t in order:
        for btn in obtns:
            if btn.inner_text() == t:
                btn.click(); page.wait_for_timeout(30); break
    page.query_selector_all("#nav button")[4].click(); page.wait_for_timeout(100)
    page.screenshot(path=os.path.join(SHOTS, "skill.png"), full_page=True)
    answer_all("#skill > div")
    for start in page.query_selector_all("#speed button.act"):
        start.click(); page.wait_for_timeout(50)
        answer_all("#speed > div")  # answer each before its 10s timer expires
    page.query_selector_all("#nav button")[5].click(); page.wait_for_timeout(100)
    answer_all("#final > div")
    stars = page.inner_text("#starCount")
    check("all 75 stars earned", stars.strip() == "75", stars)
    page.reload(); page.wait_for_timeout(200)
    check("stars persist after refresh", page.inner_text("#starCount").strip() == "75")
    check("stars storage count=75 for account report", page.evaluate("JSON.parse(localStorage.getItem('ref11b_stars')).count") == 75)
    # word popup + audio element playable
    page.query_selector("button.w").click(); page.wait_for_timeout(200)
    check("word popup opens", page.is_visible("#popup"))
    audio_ok = page.evaluate("""async () => { const a=new Audio('assets/audio/s_a1.mp3');
      return await new Promise(r=>{a.oncanplaythrough=()=>r(true);a.onerror=()=>r(false);setTimeout(()=>r(a.readyState>=2),3000);}); }""")
    check("audio playable", audio_ok)
    check("zero console errors", not errors, errors[:3])
    # scripts-off
    ctx = b.new_context(java_script_enabled=False, viewport={"width": 390, "height": 800})
    p2 = ctx.new_page(); p2.goto(URL)
    txt = p2.inner_text("body")
    check("scripts-off passage readable", "Monsters of the Deep" in txt and "ichthyosaurs" in txt and "课文精读" in txt and "技能攻略" in txt)
    p2.screenshot(path=os.path.join(SHOTS, "scripts_off.png"))
    b.close()

fails = [c for c in checks if not c[1]]
print(f"\n{len(checks)-len(fails)}/{len(checks)} PASS")
raise SystemExit(1 if fails else 0)
