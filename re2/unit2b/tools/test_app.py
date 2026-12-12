# -*- coding: utf-8 -*-
"""Playwright end-to-end test of RE2 Unit 2B app at 390px + JS-disabled check.
Options are shuffled at render time, so correct answers are clicked by exact
text, never by position. Run with ~/workspace/.venv-img/bin/python."""
import json, os, sys
from playwright.sync_api import sync_playwright

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit2b")
URL = "file://" + os.path.join(APP, "index.html")
SHOTS = os.path.join(APP, "tools/screenshots")
os.makedirs(SHOTS, exist_ok=True)
errors = []
checks = []

def check(name, ok, detail=""):
    checks.append((name, ok, detail))
    print(("PASS" if ok else "FAIL"), name, detail, flush=True)

def click_exact(page, container, text):
    """Click the button inside container whose textContent equals text exactly."""
    ok = page.evaluate("""([sel, txt]) => {
      const c = document.querySelector(sel); if (!c) return false;
      const b = Array.from(c.querySelectorAll('button')).find(x => x.textContent === txt);
      if (!b) return false; b.click(); return true; }""", [container, text])
    page.wait_for_timeout(200)
    return ok

with sync_playwright() as pw:
    b = pw.chromium.launch(
        executable_path=os.path.expanduser("~/workspace/sm2_demo/browser/chrome-linux64/chrome"),
        args=["--no-sandbox", "--autoplay-policy=no-user-gesture-required"])
    page = b.new_page(viewport={"width": 390, "height": 800})
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(URL)
    page.wait_for_timeout(800)
    check("title", "1,000-Year Bird Song" in page.title(), page.title())
    check("header brand name", "LumiStone 光石语言学苑" in page.locator("header").inner_text())
    check("header mascot loaded",
          page.evaluate("() => {const i=document.querySelector('header .brand img');"
                        "return i && i.complete && i.naturalWidth > 0;}"))
    check("star total 70", page.locator("#startotal").inner_text() == "70")
    check("stars start 0", page.locator("#starnum").inner_text() == "0")
    check("passage visible", page.locator("#para-A .ptext").inner_text().startswith("Every summer"))
    check("7 paragraphs", page.locator(".para").count() == 7)
    check("para buttons", page.locator(".play-para").count() == 7)
    n_w = page.locator("button.w").count()
    check("tappable words >=60", n_w >= 60, str(n_w))
    check("footnotes + caption", "Delaware" in page.locator("#m-read").inner_text()
          and "set list" in page.locator("#m-read").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "01-read.png"))
    # word popup
    page.locator('button.w[data-w="conformist_bias"]').first.click()
    page.wait_for_timeout(300)
    check("word popup", "从众" in page.locator("#popbody").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "02-popup.png"))
    page.locator("#popup .x").click()
    # main idea A: wrong then right (no star), B: right first try (+1 star)
    c = page.locator('.check[data-para="A"]')
    click_exact(page, '.check[data-para="A"]', "Swamp sparrows learn a new song every summer.")
    check("mainidea wrong fb", "再读读" in c.locator(".fb").inner_text())
    click_exact(page, '.check[data-para="A"]',
                "Swamp sparrows have sung almost the same songs for centuries.")
    check("mainidea right fb", "对" in c.locator(".fb").inner_text())
    check("no star after retry", page.locator("#starnum").inner_text() == "0",
          page.locator("#starnum").inner_text())
    click_exact(page, '.check[data-para="B"]',
                "Baby sparrows learn songs by copying adults very accurately.")
    check("star increments first-try", page.locator("#starnum").inner_text() == "1",
          page.locator("#starnum").inner_text())
    # vocab
    page.locator('nav button[data-mode="vocab"]').click(); page.wait_for_timeout(300)
    check("word cards", page.locator(".wcard").count() == 20)
    page.screenshot(path=os.path.join(SHOTS, "03-vocab.png"))
    click_exact(page, "#vocmeaning .card", "cultural")
    vm = page.locator("#vocmeaning .card").first
    check("vocmeaning wrong", "再想想" in vm.locator(".fb").inner_text())
    click_exact(page, "#vocmeaning .card", "accurate")
    check("vocmeaning right", "答对" in vm.locator(".fb").inner_text())
    click_exact(page, "#vocfill .card", "mimic")
    vf = page.locator("#vocfill .card").first
    check("vocfill right", "答对" in vf.locator(".fb").inner_text())
    check("vocfill bank 8 chips", vf.locator("button.chip").count() == 8)
    click_exact(page, "#vocmatch", "accurate")
    click_exact(page, "#vocmatch", "correct in every detail; exact")
    check("match right", page.locator("#vocmatch .opt.right").count() >= 1)
    page.screenshot(path=os.path.join(SHOTS, "04-vocab-ex.png"))
    # chunks: rebuild first sentence in order (chips shuffled, click by text)
    page.locator('nav button[data-mode="chunk"]').click(); page.wait_for_timeout(300)
    check("chunk cards", page.locator("#chunks .card").count() == 7)
    page.screenshot(path=os.path.join(SHOTS, "05-chunk.png"))
    for ch in ["In fact,", "their musical set list", "probably hasn't changed much", "for centuries."]:
        click_exact(page, "#chunks .card .pool", ch)
    check("chunk rebuild", "拼对" in page.locator("#chunks .card").first.locator(".fb").inner_text())
    # comprehension
    page.locator('nav button[data-mode="comp"]').click(); page.wait_for_timeout(300)
    check("readq count", page.locator("#readq .card").count() == 10)
    click_exact(page, "#readq .card",
                "How swamp sparrows keep the same songs for a very long time.")
    check("readq right", "答对" in page.locator("#readq .card").first.locator(".fb").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "06-comp.png"))
    # numbers: first item answer 2; wrong then right on last item (2009)
    foods = page.locator("#numbers .food")
    check("number items", foods.count() == 5)
    check("number icons svg", page.locator("#numbers .food svg").count() == 5)
    click_exact(page, "#numbers .food", "2")
    check("number percent", "2" in foods.nth(0).locator(".fb").inner_text())
    page.evaluate("""() => { const f = document.querySelectorAll('#numbers .food')[4];
      Array.from(f.querySelectorAll('.grams button')).find(x => x.textContent === '615').click(); }""")
    page.wait_for_timeout(200)
    check("number wrong fb", "再猜" in foods.nth(4).locator(".fb").inner_text())
    page.evaluate("""() => { const f = document.querySelectorAll('#numbers .food')[4];
      Array.from(f.querySelectorAll('.grams button')).find(x => x.textContent === '2009').click(); }""")
    page.wait_for_timeout(200)
    check("number year", "2009" in foods.nth(4).locator(".fb").inner_text())
    for name in ["Male sparrows that sang a different song (only ___ percent)",
                 "Male swamp sparrows recorded in the study (___ birds)",
                 "Years ago the same song-types may have been heard (___ years ago)",
                 "The recording study began in the year ___",
                 "The recording study ended in the year ___"]:
        click_exact(page, "#numrank", name)
    check("number rank", "排序全对" in page.locator("#rankfb").inner_text())
    page.locator("#numbers").scroll_into_view_if_needed(); page.wait_for_timeout(300)
    page.screenshot(path=os.path.join(SHOTS, "07-numbers.png"))
    # skill: scanning + timed scanning
    page.locator('nav button[data-mode="skill"]').click(); page.wait_for_timeout(300)
    check("skill teach scanning", "Scanning for Details" in page.locator("#m-skill").inner_text())
    check("scanq count", page.locator("#scanq .card").count() == 4)
    click_exact(page, "#scanq .card", "2 percent")
    check("scanq right", "答对" in page.locator("#scanq .card").first.locator(".fb").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "08-skill.png"))
    timed = page.locator("#timedscan .card").first
    timed.locator("button.speak").first.click(); page.wait_for_timeout(400)
    check("timed para shows", timed.locator(".scanpara").is_visible())
    timed.locator("button", has_text="我找到了").click(); page.wait_for_timeout(300)
    check("timed opts show", timed.locator(".timedopts").is_visible())
    click_exact(page, "#timedscan .card .timedopts", "Andrew Farnsworth")
    check("timed right", "扫描成功" in timed.locator(".fb").inner_text())
    # self: answer all correctly by exact text
    page.locator('nav button[data-mode="self"]').click(); page.wait_for_timeout(300)
    check("tiers", "必须掌握" in page.locator("#tiers").inner_text())
    check("patterns", page.locator("#patterns .card").count() == 8)
    answers = ["wetlands", "mimic", "commoner", "conformist bias", "615", "2",
               "1,000", "stable", "isolated", "loss", "evolve", "cultural"]
    for i, a in enumerate(answers):
        page.evaluate("""([i, txt]) => { const c = document.querySelectorAll('#selfq .card')[i];
          Array.from(c.querySelectorAll('.opt')).find(x => x.textContent === txt).click(); }""",
                      [i, a])
        page.wait_for_timeout(120)
    check("self score", "12 / 12" in page.locator("#selfscore").inner_text(),
          page.locator("#selfscore").inner_text())
    check("completion element visible", page.locator("#completion").is_visible())
    comp = page.locator("#completion").inner_text()
    check("completion branding", "LumiStone语言学苑出品" in comp
          and "语言之中，遇见文化根脉" in comp
          and "Where Language Meets Heritage" in comp, comp.replace("\n", " | "))
    check("completion mascot loaded",
          page.evaluate("() => {const i=document.querySelector('#completion img');"
                        "return i && i.complete && i.naturalWidth > 0;}"))
    page.locator("#completion").scroll_into_view_if_needed(); page.wait_for_timeout(300)
    page.screenshot(path=os.path.join(SHOTS, "09-self.png"))
    foot = page.locator("footer").inner_text()
    check("footer branding", "LumiStone语言学苑出品" in foot
          and "语言之中，遇见文化根脉 / Where Language Meets Heritage" in foot)
    stars = page.locator("#starnum").inner_text()
    check("stars accumulated", int(stars) >= 15, stars)
    check("localStorage key", page.evaluate(
        "() => localStorage.getItem('re2u2b_stars') !== null"))
    check("no console errors", len(errors) == 0, "; ".join(errors[:3]))
    man = json.load(open(os.path.join(APP, "assets/audio/manifest.json")))
    missing = [k for k in man if not os.path.exists(os.path.join(APP, "assets/audio", k + ".mp3"))]
    check("audio files exist", not missing, str(missing[:5]))
    check("mascot file exists", os.path.exists(os.path.join(APP, "assets/mascot.png")))
    # JS-disabled render: passage + branding are static HTML
    ctx = b.new_context(java_script_enabled=False, viewport={"width": 390, "height": 800})
    p2 = ctx.new_page(); p2.goto(URL); p2.wait_for_timeout(500)
    body = p2.locator("body").inner_text()
    check("nojs passage text", "swamp sparrows can be heard" in body)
    check("nojs branding", "LumiStone 光石语言学苑" in body
          and "LumiStone语言学苑出品" in body)
    p2.screenshot(path=os.path.join(SHOTS, "10-nojs.png"))
    b.close()

fails = [c for c in checks if not c[1]]
print(f"TOTAL {len(checks)} PASS {len(checks)-len(fails)} FAIL {len(fails)}", [f[0] for f in fails])
sys.exit(1 if fails else 0)
