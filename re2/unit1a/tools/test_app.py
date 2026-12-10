# -*- coding: utf-8 -*-
"""Playwright end-to-end test of RE2 Unit 1A app at 390px + JS-disabled render check."""
import os, sys
from playwright.sync_api import sync_playwright

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit1a")
URL = "file://" + os.path.join(APP, "index.html")
SHOTS = os.path.join(APP, "tools/screenshots")
os.makedirs(SHOTS, exist_ok=True)
errors = []
checks = []

def check(name, ok, detail=""):
    checks.append((name, ok, detail))
    print(("PASS" if ok else "FAIL"), name, detail, flush=True)

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.path.expanduser("~/workspace/sm2_demo/browser/chrome-linux64/chrome"), args=["--no-sandbox", "--autoplay-policy=no-user-gesture-required"])
    page = b.new_page(viewport={"width": 390, "height": 800})
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(URL)
    page.wait_for_timeout(800)
    check("title", "Sweet Love" in page.title())
    check("passage visible", page.locator("#para-A .ptext").inner_text().startswith("Many scientists"))
    n_w = page.locator("button.w").count()
    check("tappable words >=60", n_w >= 60, str(n_w))
    page.screenshot(path=os.path.join(SHOTS, "01-read.png"))
    # word popup
    page.locator('button.w[data-w="addiction"]').first.click()
    page.wait_for_timeout(300)
    check("word popup", "成瘾" in page.locator("#popbody").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "02-popup.png"))
    page.locator("#popup .x").click()
    # sentence + paragraph audio elements exist and are playable (src reachable)
    check("para buttons", page.locator(".play-para").count() == 5)
    # main idea: wrong then right
    c = page.locator('.check[data-para="A"]')
    c.locator(".opt").nth(1).click(); page.wait_for_timeout(200)
    check("mainidea wrong fb", "再读读" in c.locator(".fb").inner_text())
    c.locator(".opt").nth(0).click(); page.wait_for_timeout(200)
    check("mainidea right fb", "对" in c.locator(".fb").inner_text())
    # vocab
    page.locator('nav button[data-mode="vocab"]').click(); page.wait_for_timeout(300)
    check("word cards", page.locator(".wcard").count() == 20)
    page.screenshot(path=os.path.join(SHOTS, "03-vocab.png"))
    vm = page.locator("#vocmeaning .card").first
    vm.locator(".opt").nth(1).click(); page.wait_for_timeout(200)
    check("vocmeaning wrong", "再想想" in vm.locator(".fb").inner_text())
    vm.locator(".opt").nth(0).click(); page.wait_for_timeout(200)
    check("vocmeaning right", "答对" in vm.locator(".fb").inner_text())
    vf = page.locator("#vocfill .card").first
    vf.locator(".chip", has_text="addiction").click(); page.wait_for_timeout(200)
    check("vocfill right", "答对" in vf.locator(".fb").inner_text())
    # match: select word then its definition
    page.locator("#vocmatch .opt", has_text="culprit").first.click()
    page.locator("#vocmatch .opt", has_text="the cause of a problem").click(); page.wait_for_timeout(200)
    check("match right", page.locator("#vocmatch .opt.right").count() >= 1)
    page.screenshot(path=os.path.join(SHOTS, "04-vocab-ex.png"))
    # chunks: rebuild first sentence in order via JS click sequence
    page.locator('nav button[data-mode="chunk"]').click(); page.wait_for_timeout(300)
    page.screenshot(path=os.path.join(SHOTS, "05-chunk.png"))
    first = page.locator("#chunks .card").first
    order = ["When we eat or drink sugary foods,", "the sugar enters our blood", "and affects the parts of our brain", "that make us feel good."]
    for ch in order:
        first.locator("button.chip", has_text=ch).click(); page.wait_for_timeout(150)
    check("chunk rebuild", "拼对" in first.locator(".fb").inner_text())
    # comprehension
    page.locator('nav button[data-mode="comp"]').click(); page.wait_for_timeout(300)
    check("readq count", page.locator("#readq .card").count() == 10)
    page.screenshot(path=os.path.join(SHOTS, "06-comp.png"))
    # sugar: yogurt 11g right; bread wrong then right
    foods = page.locator("#sugar .food")
    foods.nth(0).locator("button", has_text="11 g").click(); page.wait_for_timeout(200)
    check("sugar yogurt", "11 克" in foods.nth(0).locator(".fb").inner_text())
    foods.nth(4).locator("button", has_text="25 g").click(); page.wait_for_timeout(200)
    check("sugar wrong fb", "再猜" in foods.nth(4).locator(".fb").inner_text())
    foods.nth(4).locator("button", has_text="3 g").click(); page.wait_for_timeout(200)
    check("sugar bread", "3 克" in foods.nth(4).locator(".fb").inner_text())
    check("food icons svg", page.locator("#sugar .food svg").count() == 5)
    # ranking
    for name in ["2 slices of wheat bread", "2 small chocolate cookies", "100 g of low-fat fruit yogurt", "100 g of tomato ketchup", "1 cupcake with frosting"]:
        page.locator("#sugarrank button", has_text=name).click(); page.wait_for_timeout(120)
    check("sugar rank", "排序全对" in page.locator("#rankfb").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "07-sugar.png"))
    # skill
    page.locator('nav button[data-mode="skill"]').click(); page.wait_for_timeout(300)
    ts = page.locator("#topicsent .card").first
    ts.locator(".opt").nth(0).click(); page.wait_for_timeout(200)
    check("topic sentence A", "就是它" in ts.locator(".fb").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "08-skill.png"))
    # self: answer all correctly via known answers order (first option is correct by construction? no—click by text)
    page.locator('nav button[data-mode="self"]').click(); page.wait_for_timeout(300)
    check("tiers", "必须掌握" in page.locator("#tiers").inner_text())
    check("patterns", page.locator("#patterns .card").count() == 8)
    answers = ["an addiction", "high blood pressure", "fat", "killing us", "it is in so many foods",
               "large amounts of sugar", "healthier options", "eat or drink less of something",
               "culprit", "Sugar is hard to avoid today.", "15", "1 cupcake with frosting"]
    for i, a in enumerate(answers):
        page.locator("#selfq .card").nth(i).locator(".opt", has_text=a).first.click(); page.wait_for_timeout(120)
    check("self score", "12 / 12" in page.locator("#selfscore").inner_text(), page.locator("#selfscore").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "09-self.png"))
    stars = page.locator("#starnum").inner_text()
    check("stars > 0", int(stars) > 0, stars)
    check("no console errors", len(errors) == 0, "; ".join(errors[:3]))
    # audio files reachable
    import json as _j
    man = _j.load(open(os.path.join(APP, "assets/audio/manifest.json")))
    missing = [k for k in man if not os.path.exists(os.path.join(APP, "assets/audio", k + ".mp3"))]
    check("audio files exist", not missing, str(missing[:5]))
    # JS-disabled render
    ctx = b.new_context(java_script_enabled=False, viewport={"width": 390, "height": 800})
    p2 = ctx.new_page(); p2.goto(URL); p2.wait_for_timeout(500)
    check("nojs passage text", "Many scientists believe" in p2.locator("body").inner_text())
    check("nojs icons present", p2.locator("#sugar").count() == 1)
    p2.screenshot(path=os.path.join(SHOTS, "10-nojs.png"))
    b.close()

fails = [c for c in checks if not c[1]]
print(f"TOTAL {len(checks)} PASS {len(checks)-len(fails)} FAIL {len(fails)}", [f[0] for f in fails])
sys.exit(1 if fails else 0)
