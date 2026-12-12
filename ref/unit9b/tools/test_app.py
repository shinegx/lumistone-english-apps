# -*- coding: utf-8 -*-
"""Playwright end-to-end test of REF Unit 9B app at 390px + JS-disabled check."""
import os, sys
from playwright.sync_api import sync_playwright

APP = os.path.expanduser("~/workspace/lumistone-apps/ref/unit9b")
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
    check("title", "Great Dome of Florence" in page.title())
    check("passage visible", page.locator("#para-A .ptext").inner_text().startswith("In 1419"))
    n_w = page.locator("button.w").count()
    check("tappable words >=40", n_w >= 40, str(n_w))
    check("slogan", "Where Language Meets Heritage" in page.locator("footer").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "01-read.png"))
    page.locator('button.w[data-w="solution"]').first.click()
    page.wait_for_timeout(300)
    check("word popup", "解决办法" in page.locator("#popbody").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "02-popup.png"))
    page.locator("#popup .x").click()
    check("para buttons", page.locator(".play-para").count() == 5)
    c = page.locator('.check[data-para="A"]')
    c.locator(".opt").nth(1).click(); page.wait_for_timeout(200)
    check("mainidea wrong fb", "再读读" in c.locator(".fb").inner_text())
    c.locator(".opt").nth(0).click(); page.wait_for_timeout(200)
    check("mainidea right fb", "对" in c.locator(".fb").inner_text())
    # vocab
    page.locator('nav button[data-mode="vocab"]').click(); page.wait_for_timeout(300)
    check("word cards", page.locator(".wcard").count() == 18)
    page.screenshot(path=os.path.join(SHOTS, "03-vocab.png"))
    vm = page.locator("#vocmeaning .card").first
    vm.locator(".opt").nth(1).click(); page.wait_for_timeout(200)
    check("vocmeaning wrong", "再想想" in vm.locator(".fb").inner_text())
    vm.locator(".opt").nth(0).click(); page.wait_for_timeout(200)
    check("vocmeaning right", "答对" in vm.locator(".fb").inner_text())
    vf = page.locator("#vocfill .card").first
    vf.locator(".chip", has_text="cathedral").click(); page.wait_for_timeout(200)
    check("vocfill right", "答对" in vf.locator(".fb").inner_text())
    page.locator("#vocmatch .opt", has_text="solution").first.click()
    page.locator("#vocmatch .opt", has_text="the answer to a problem").click(); page.wait_for_timeout(200)
    check("match right", page.locator("#vocmatch .opt.right").count() >= 1)
    page.screenshot(path=os.path.join(SHOTS, "04-vocab-ex.png"))
    # chunks
    page.locator('nav button[data-mode="chunk"]').click(); page.wait_for_timeout(300)
    page.screenshot(path=os.path.join(SHOTS, "05-chunk.png"))
    first = page.locator("#chunks .card").first
    for ch in ["For 1,500 years,", "the world's largest dome", "belonged to the Pantheon in Rome."]:
        first.locator("button.chip", has_text=ch).click(); page.wait_for_timeout(150)
    check("chunk rebuild", "拼对" in first.locator(".fb").inner_text())
    # comprehension + numbers
    page.locator('nav button[data-mode="comp"]').click(); page.wait_for_timeout(300)
    check("readq count", page.locator("#readq .card").count() == 10)
    page.screenshot(path=os.path.join(SHOTS, "06-comp.png"))
    foods = page.locator("#numbers .food")
    foods.nth(0).locator("button", has_text="16").first.click(); page.wait_for_timeout(200)
    check("number 16", "16" in foods.nth(0).locator(".fb").inner_text())
    foods.nth(4).locator("button", has_text="16").first.click(); page.wait_for_timeout(200)
    check("number wrong fb", "再猜" in foods.nth(4).locator(".fb").inner_text())
    foods.nth(4).locator("button", has_text="1,500").click(); page.wait_for_timeout(200)
    check("number 1500", "1,500" in foods.nth(4).locator(".fb").inner_text())
    check("number icons svg", page.locator("#numbers .food svg").count() == 5)
    for name in ["Years to build the dome (took ___ years)", "Width of Florence's dome (___ meters)",
                 "Height of the cathedral building (___ meters)",
                 "Years from cathedral start to dome finished (___ years later)",
                 "Years the Pantheon held the record (___ years)"]:
        page.locator("#numrank button", has_text=name).click(); page.wait_for_timeout(120)
    check("number rank", "排序全对" in page.locator("#rankfb").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "07-numbers.png"))
    # skill: infographics
    page.locator('nav button[data-mode="skill"]').click(); page.wait_for_timeout(300)
    check("timeline svg", page.locator("#timeline svg").count() == 1)
    check("domechart svg", page.locator("#domechart svg").count() == 1)
    iq = page.locator("#infoq .card").first
    iq.locator(".opt", has_text="Santa Maria del Fiore").click(); page.wait_for_timeout(200)
    check("infoq right", "答对" in iq.locator(".fb").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "08-skill.png"))
    # self check all correct
    page.locator('nav button[data-mode="self"]').click(); page.wait_for_timeout(300)
    check("tiers", "必须掌握" in page.locator("#tiers").inner_text())
    check("patterns", page.locator("#patterns .card").count() == 8)
    answers = ["1419", "Pantheon", "complete", "wider", "solution", "stone",
               "light bricks", "together", "lift", "16", "design", "St. Peter's"]
    for i, a in enumerate(answers):
        page.locator("#selfq .card").nth(i).locator(".opt", has_text=a).first.click(); page.wait_for_timeout(120)
    check("self score", "12 / 12" in page.locator("#selfscore").inner_text(), page.locator("#selfscore").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "09-self.png"))
    stars = page.locator("#starnum").inner_text()
    check("stars > 0", int(stars) > 0, stars)
    check("star total 70", page.locator("#startotal").inner_text() == "70")
    # persistence after refresh
    page.reload(); page.wait_for_timeout(600)
    check("stars persist", page.locator("#starnum").inner_text() == stars,
          page.locator("#starnum").inner_text() + " vs " + stars)
    check("no console errors", len(errors) == 0, "; ".join(errors[:3]))
    import json as _j
    man = _j.load(open(os.path.join(APP, "assets/audio/manifest.json")))
    missing = [k for k in man if not os.path.exists(os.path.join(APP, "assets/audio", k + ".mp3"))]
    check("audio files exist", not missing, str(missing[:5]))
    ctx = b.new_context(java_script_enabled=False, viewport={"width": 390, "height": 800})
    p2 = ctx.new_page(); p2.goto(URL); p2.wait_for_timeout(500)
    check("nojs passage text", "clockmaker named Filippo" in p2.locator("body").inner_text())
    p2.screenshot(path=os.path.join(SHOTS, "10-nojs.png"))
    b.close()

fails = [c for c in checks if not c[1]]
print(f"TOTAL {len(checks)} PASS {len(checks)-len(fails)} FAIL {len(fails)}", [f[0] for f in fails])
sys.exit(1 if fails else 0)
