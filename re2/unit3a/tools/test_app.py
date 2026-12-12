# -*- coding: utf-8 -*-
"""Playwright end-to-end test of RE2 Unit 3A app at 390px + JS-disabled check.
Answers are clicked by TEXT (options are shuffled at render time)."""
import os, sys
from playwright.sync_api import sync_playwright

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit3a")
URL = "file://" + os.path.join(APP, "index.html")
SHOTS = os.path.join(APP, "tools/screenshots")
os.makedirs(SHOTS, exist_ok=True)
errors, checks = [], []

def check(name, ok, detail=""):
    checks.append((name, ok, detail))
    print(("PASS" if ok else "FAIL"), name, detail, flush=True)

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.path.expanduser("~/workspace/sm2_demo/browser/chrome-linux64/chrome"),
                           args=["--no-sandbox", "--autoplay-policy=no-user-gesture-required"])
    page = b.new_page(viewport={"width": 390, "height": 800})
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(URL); page.wait_for_timeout(800)
    check("title", "Was King Tut Murdered?" in page.title())
    check("brand visible", "LumiStone 光石语言学苑" in page.locator("header").inner_text())
    check("mascot header", page.locator("header .brand img").count() == 1)
    check("footer branding", "LumiStone语言学苑出品" in page.locator("footer").inner_text()
          and "Where Language Meets Heritage" in page.locator("footer").inner_text())
    check("star total 70", page.locator("#startotal").inner_text() == "70")
    check("passage A", page.locator("#para-A .ptext").inner_text().startswith("King Tutankhamen"))
    check("passage F feature", "stunning gold mask" in page.locator("#para-F .ptext").inner_text())
    check("headings", page.locator(".subhead").count() == 4)
    n_w = page.locator("button.w").count()
    check("tappable words >=80", n_w >= 80, str(n_w))
    page.screenshot(path=os.path.join(SHOTS, "01-read.png"))
    page.locator('button.w[data-w="vulnerable"]').first.click(); page.wait_for_timeout(300)
    check("word popup", "脆弱" in page.locator("#popbody").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "02-popup.png"))
    page.locator("#popup .x").click()
    check("para buttons 6", page.locator(".play-para").count() == 6)
    # main idea A: wrong then right (by text)
    c = page.locator('.check[data-para="A"]')
    c.locator(".opt", has_text="ruled Egypt for centuries").click(); page.wait_for_timeout(200)
    check("mainidea wrong fb", "再读读" in c.locator(".fb").inner_text())
    c.locator(".opt", has_text="died young, and new technology").click(); page.wait_for_timeout(200)
    check("mainidea right fb", "对" in c.locator(".fb").inner_text())
    # vocab
    page.locator('nav button[data-mode="vocab"]').click(); page.wait_for_timeout(300)
    check("word cards 20", page.locator(".wcard").count() == 20)
    page.screenshot(path=os.path.join(SHOTS, "03-vocab.png"))
    vm = page.locator("#vocmeaning .card").first
    vm.locator(".opt", has_text="disease").click(); page.wait_for_timeout(200)
    check("vocmeaning wrong", "再想想" in vm.locator(".fb").inner_text())
    vm.locator(".opt", has_text="murder").click(); page.wait_for_timeout(200)
    check("vocmeaning right", "答对" in vm.locator(".fb").inner_text())
    vf = page.locator("#vocfill .card").first
    vf.locator(".chip", has_text="caused").click(); page.wait_for_timeout(200)
    check("vocfill right", "答对" in vf.locator(".fb").inner_text())
    page.locator("#matchwords .opt", has_text="skull").first.click()
    page.locator("#matchdefs .opt", has_text="the bones of the head").click(); page.wait_for_timeout(200)
    check("match right", page.locator("#matchdefs .opt.right").count() >= 1)
    page.screenshot(path=os.path.join(SHOTS, "04-vocab-ex.png"))
    # chunks: rebuild first sentence in order (by text)
    page.locator('nav button[data-mode="chunk"]').click(); page.wait_for_timeout(300)
    check("chunk cards 7", page.locator("#chunks .card").count() == 7)
    page.screenshot(path=os.path.join(SHOTS, "05-chunk.png"))
    first = page.locator("#chunks .card").first
    for ch in ["He ruled Egypt for ten years,", "the last king of a powerful family",
               "that had ruled the country for centuries."]:
        first.locator(".pool button.chip", has_text=ch).click(); page.wait_for_timeout(150)
    check("chunk rebuild", "拼对" in first.locator(".fb").inner_text())
    # comprehension
    page.locator('nav button[data-mode="comp"]').click(); page.wait_for_timeout(300)
    check("readq count 8", page.locator("#readq .card").count() == 8)
    rq = page.locator("#readq .card").nth(1)
    rq.locator(".opt", has_text="attached to its solid gold coffin").click(); page.wait_for_timeout(200)
    check("readq right", "答对" in rq.locator(".fb").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "06-comp.png"))
    rows = page.locator("#numbers .numrow")
    check("number rows 5", rows.count() == 5)
    rows.nth(4).locator("button", has_text="130").first.click(); page.wait_for_timeout(200)
    check("number 130 right", "130" in rows.nth(4).locator(".fb").inner_text())
    rows.nth(0).locator("button", has_text="10").first.click(); page.wait_for_timeout(200)
    check("number wrong fb", "再猜" in rows.nth(0).locator(".fb").inner_text())
    rows.nth(0).locator("button", has_text="3").first.click(); page.wait_for_timeout(200)
    check("number 3 right", "3" in rows.nth(0).locator(".fb").inner_text())
    check("number icons svg", page.locator("#numbers .numrow svg").count() == 5)
    for name in ["Mummy-shaped coffins", "Huge shrines", "Layers of wood",
                 "Years King Tut ruled", "Canes and walking sticks"]:
        page.locator("#numrank button", has_text=name).click(); page.wait_for_timeout(120)
    check("number rank", "排序全对" in page.locator("#rankfb").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "07-numbers.png"))
    # skill: timeline order (wrong first, then correct sequence by text)
    page.locator('nav button[data-mode="skill"]').click(); page.wait_for_timeout(300)
    check("skill order chips 5", page.locator("#tl-pool button").count() == 5)
    page.locator("#tl-pool button", has_text="analyzes Tut's DNA").click(); page.wait_for_timeout(200)
    check("skill order wrong fb", "还没到它" in page.locator("#tl-fb").inner_text())
    for ev in ["dies while he is still a teenager", "opens the tomb full of gold",
               "examine the mummy with simple X-rays", "more effective X-rays",
               "analyzes Tut's DNA"]:
        page.locator("#tl-pool button", has_text=ev).click(); page.wait_for_timeout(150)
    check("skill order done", "时间线排对了" in page.locator("#tl-fb").inner_text())
    check("skill years revealed", "1322 b.c." in page.locator("#tl-built").inner_text()
          and "2008" in page.locator("#tl-built").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "08-skill.png"))
    sy = page.locator("#skillyear .card").first
    sy.locator(".opt", has_text="1922").click(); page.wait_for_timeout(200)
    check("skill year right", "答对" in sy.locator(".fb").inner_text())
    # self: answer all correctly by text
    page.locator('nav button[data-mode="self"]').click(); page.wait_for_timeout(300)
    check("tiers", "必须掌握" in page.locator("#tiers").inner_text())
    check("patterns 8", page.locator("#patterns .card").count() == 8)
    check("finish branding", "LumiStone语言学苑出品" in page.locator(".finish").inner_text())
    answers = ["1322 b.c.", "ten", "1922", "removing", "chest", "leg",
               "embalmers", "bone", "brother and sister", "malaria", "three", "130"]
    for i, a in enumerate(answers):
        page.locator("#selfq .card").nth(i).locator(".opt", has_text=a).first.click(); page.wait_for_timeout(120)
    check("self score", "12 / 12" in page.locator("#selfscore").inner_text(), page.locator("#selfscore").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "09-self.png"))
    stars = page.locator("#starnum").inner_text()
    check("stars > 0", int(stars) > 0, stars)
    ls = page.evaluate("localStorage.getItem('re2u3a_stars')")
    check("localStorage key", ls is not None and len(ls) > 2, str(ls)[:60])
    check("no console errors", len(errors) == 0, "; ".join(errors[:3]))
    import json as _j
    man = _j.load(open(os.path.join(APP, "assets/audio/manifest.json")))
    missing = [k for k in man if not os.path.exists(os.path.join(APP, "assets/audio", k + ".mp3"))]
    check("audio files exist", not missing, str(missing[:5]) + f" total={len(man)}")
    ctx = b.new_context(java_script_enabled=False, viewport={"width": 390, "height": 800})
    p2 = ctx.new_page(); p2.goto(URL); p2.wait_for_timeout(500)
    check("nojs passage text", "the most extreme possibility" in p2.locator("body").inner_text())
    check("nojs brand", "LumiStone" in p2.locator("body").inner_text())
    p2.screenshot(path=os.path.join(SHOTS, "10-nojs.png"))
    b.close()

fails = [c for c in checks if not c[1]]
print(f"TOTAL {len(checks)} PASS {len(checks)-len(fails)} FAIL {len(fails)}", [f[0] for f in fails])
sys.exit(1 if fails else 0)
