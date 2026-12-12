# -*- coding: utf-8 -*-
"""Playwright end-to-end test of RE2 Unit 2A app at 390px + JS-disabled check.
Answers are clicked by TEXT (options are shuffled at render time)."""
import os, sys
from playwright.sync_api import sync_playwright

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit2a")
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
    check("title", "Song of the Humpback" in page.title())
    check("brand visible", "LumiStone 光石语言学苑" in page.locator("header").inner_text())
    check("mascot header", page.locator("header .brand img").count() == 1)
    check("footer branding", "LumiStone语言学苑出品" in page.locator("footer").inner_text()
          and "Where Language Meets Heritage" in page.locator("footer").inner_text())
    check("star total 70", page.locator("#startotal").inner_text() == "70")
    check("passage A", page.locator("#para-A .ptext").inner_text().startswith("Herman Melville"))
    check("passage G", "goes both ways" in page.locator("#para-G .ptext").inner_text())
    check("headings", page.locator(".subhead").count() == 2)
    n_w = page.locator("button.w").count()
    check("tappable words >=60", n_w >= 60, str(n_w))
    page.screenshot(path=os.path.join(SHOTS, "01-read.png"))
    page.locator('button.w[data-w="aware"]').first.click(); page.wait_for_timeout(300)
    check("word popup", "意识到" in page.locator("#popbody").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "02-popup.png"))
    page.locator("#popup .x").click()
    check("para buttons 7", page.locator(".play-para").count() == 7)
    # main idea A: wrong then right (by text)
    c = page.locator('.check[data-para="A"]')
    c.locator(".opt", has_text="largest animals").click(); page.wait_for_timeout(200)
    check("mainidea wrong fb", "再读读" in c.locator(".fb").inner_text())
    c.locator(".opt", has_text="cheerful, active, intelligent").click(); page.wait_for_timeout(200)
    check("mainidea right fb", "对" in c.locator(".fb").inner_text())
    # vocab
    page.locator('nav button[data-mode="vocab"]').click(); page.wait_for_timeout(300)
    check("word cards 20", page.locator(".wcard").count() == 20)
    page.screenshot(path=os.path.join(SHOTS, "03-vocab.png"))
    vm = page.locator("#vocmeaning .card").first
    vm.locator(".opt", has_text="dangerous").click(); page.wait_for_timeout(200)
    check("vocmeaning wrong", "再想想" in vm.locator(".fb").inner_text())
    vm.locator(".opt", has_text="lighthearted").click(); page.wait_for_timeout(200)
    check("vocmeaning right", "答对" in vm.locator(".fb").inner_text())
    vf = page.locator("#vocfill .card").first
    vf.locator(".chip", has_text="recording").click(); page.wait_for_timeout(200)
    check("vocfill right", "答对" in vf.locator(".fb").inner_text())
    page.locator("#matchwords .opt", has_text="aware").first.click()
    page.locator("#matchdefs .opt", has_text="knowing that something is there").click(); page.wait_for_timeout(200)
    check("match right", page.locator("#matchdefs .opt.right").count() >= 1)
    page.screenshot(path=os.path.join(SHOTS, "04-vocab-ex.png"))
    # chunks: rebuild first sentence in order (by text)
    page.locator('nav button[data-mode="chunk"]').click(); page.wait_for_timeout(300)
    check("chunk cards 7", page.locator("#chunks .card").count() == 7)
    page.screenshot(path=os.path.join(SHOTS, "05-chunk.png"))
    first = page.locator("#chunks .card").first
    for ch in ["Herman Melville,", "the writer of the famous whale story Moby Dick,",
               "once wrote that humpback whales were", '"the most lighthearted of all the whales."']:
        first.locator(".pool button.chip", has_text=ch).click(); page.wait_for_timeout(150)
    check("chunk rebuild", "拼对" in first.locator(".fb").inner_text())
    # comprehension
    page.locator('nav button[data-mode="comp"]').click(); page.wait_for_timeout(300)
    check("readq count 8", page.locator("#readq .card").count() == 8)
    rq = page.locator("#readq .card").nth(1)
    rq.locator(".opt", has_text="Inside his head and bones.").click(); page.wait_for_timeout(200)
    check("readq right", "答对" in rq.locator(".fb").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "06-comp.png"))
    rows = page.locator("#numbers .numrow")
    check("number rows 5", rows.count() == 5)
    rows.nth(3).locator("button", has_text="25").first.click(); page.wait_for_timeout(200)
    check("number 25 right", "25" in rows.nth(3).locator(".fb").inner_text())
    rows.nth(0).locator("button", has_text="30").first.click(); page.wait_for_timeout(200)
    check("number wrong fb", "再猜" in rows.nth(0).locator(".fb").inner_text())
    rows.nth(0).locator("button", has_text="2").first.click(); page.wait_for_timeout(200)
    check("number 2 right", "2" in rows.nth(0).locator(".fb").inner_text())
    check("number icons svg", page.locator("#numbers .numrow svg").count() == 5)
    for name in ["Ideas scientists have", "Years until a young humpback",
                 "Length of the giant whale", "Years Darling has studied",
                 "Minutes a humpback song"]:
        page.locator("#numrank button", has_text=name).click(); page.wait_for_timeout(120)
    check("number rank", "排序全对" in page.locator("#rankfb").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "07-numbers.png"))
    # skill: pronoun reference
    page.locator('nav button[data-mode="skill"]').click(); page.wait_for_timeout(300)
    check("skill cards 5", page.locator("#skillq .card").count() == 5)
    sk = page.locator("#skillq .card").first
    sk.locator(".opt", has_text="humpback whales").click(); page.wait_for_timeout(200)
    check("skill right", "答对" in sk.locator(".fb").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "08-skill.png"))
    # timed challenge 1: start, finish early, answer
    tc = page.locator("#skilltimed .card").first
    tc.locator("button.speak").click(); page.wait_for_timeout(300)
    tc.locator("button.speak").click(); page.wait_for_timeout(300)
    tc.locator(".timed-opts .opt", has_text="Jim Darling").click(); page.wait_for_timeout(200)
    check("skill timed right", "找对" in tc.locator(".fb").inner_text())
    # self: answer all correctly by text
    page.locator('nav button[data-mode="self"]').click(); page.wait_for_timeout(300)
    check("tiers", "必须掌握" in page.locator("#tiers").inner_text())
    check("patterns 8", page.locator("#patterns .card").count() == 8)
    check("finish branding", "LumiStone语言学苑出品" in page.locator(".finish").inner_text())
    answers = ["lighthearted", "breaching", "25", "head", "13", "30",
               "male", "did not respond", "different", "puzzles", "eye", "ten"]
    for i, a in enumerate(answers):
        page.locator("#selfq .card").nth(i).locator(".opt", has_text=a).first.click(); page.wait_for_timeout(120)
    check("self score", "12 / 12" in page.locator("#selfscore").inner_text(), page.locator("#selfscore").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "09-self.png"))
    stars = page.locator("#starnum").inner_text()
    check("stars > 0", int(stars) > 0, stars)
    ls = page.evaluate("localStorage.getItem('re2u2a_stars')")
    check("localStorage key", ls is not None and len(ls) > 2, str(ls)[:60])
    check("no console errors", len(errors) == 0, "; ".join(errors[:3]))
    import json as _j
    man = _j.load(open(os.path.join(APP, "assets/audio/manifest.json")))
    missing = [k for k in man if not os.path.exists(os.path.join(APP, "assets/audio", k + ".mp3"))]
    check("audio files exist", not missing, str(missing[:5]) + f" total={len(man)}")
    ctx = b.new_context(java_script_enabled=False, viewport={"width": 390, "height": 800})
    p2 = ctx.new_page(); p2.goto(URL); p2.wait_for_timeout(500)
    check("nojs passage text", "most lighthearted of all the whales" in p2.locator("body").inner_text())
    check("nojs brand", "LumiStone" in p2.locator("body").inner_text())
    p2.screenshot(path=os.path.join(SHOTS, "10-nojs.png"))
    b.close()

fails = [c for c in checks if not c[1]]
print(f"TOTAL {len(checks)} PASS {len(checks)-len(fails)} FAIL {len(fails)}", [f[0] for f in fails])
sys.exit(1 if fails else 0)
