# -*- coding: utf-8 -*-
"""Playwright end-to-end test of RE2 Unit 4B app at 390px + JS-disabled check.
Answers are clicked by TEXT (options are shuffled at render time)."""
import os, re, sys
from playwright.sync_api import sync_playwright

APP = os.path.expanduser("~/workspace/lumistone-apps/re2/unit4b")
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
    check("title", "The Changing Face of Kung Fu" in page.title())
    check("brand visible", "LumiStone 光石语言学苑" in page.locator("header").inner_text())
    check("mascot header", page.locator("header .brand img").count() == 1)
    check("footer branding", "LumiStone语言学苑出品" in page.locator("footer").inner_text()
          and "Where Language Meets Heritage" in page.locator("footer").inner_text())
    check("star total 70", page.locator("#startotal").inner_text() == "70")
    check("passage A", page.locator("#para-A .ptext").inner_text().startswith("According to legend"))
    check("passage E", "the traditional way" in page.locator("#para-E .ptext").inner_text())
    check("headings", page.locator(".subhead").count() == 0)
    n_w = page.locator("button.w").count()
    check("tappable words >=40", n_w >= 40, str(n_w))
    page.screenshot(path=os.path.join(SHOTS, "01-read.png"))
    page.locator('button.w[data-w="basis"]').first.click(); page.wait_for_timeout(300)
    check("word popup", "基础" in page.locator("#popbody").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "02-popup.png"))
    page.locator("#popup .x").click()
    check("para buttons 5", page.locator(".play-para").count() == 5)
    # main idea A: wrong then right (by text)
    c = page.locator('.check[data-para="A"]')
    c.locator(".opt", has_text="lost many battles").click(); page.wait_for_timeout(200)
    check("mainidea wrong fb", "再读读" in c.locator(".fb").inner_text())
    c.locator(".opt", has_text="inspired by animal movements").click(); page.wait_for_timeout(200)
    check("mainidea right fb", "对" in c.locator(".fb").inner_text())
    # vocab
    page.locator('nav button[data-mode="vocab"]').click(); page.wait_for_timeout(300)
    check("word cards 20", page.locator(".wcard").count() == 20)
    page.screenshot(path=os.path.join(SHOTS, "03-vocab.png"))
    vm = page.locator("#vocmeaning .card").first
    vm.locator(".opt", has_text="series").click(); page.wait_for_timeout(200)
    check("vocmeaning wrong", "再想想" in vm.locator(".fb").inner_text())
    vm.locator(".opt", has_text="basis").first.click(); page.wait_for_timeout(200)
    check("vocmeaning right", "答对" in vm.locator(".fb").inner_text())
    vf = page.locator("#vocfill .card").first
    vf.locator(".chip", has_text="remind").click(); page.wait_for_timeout(200)
    check("vocfill right", "答对" in vf.locator(".fb").inner_text())
    page.locator("#matchwords .opt", has_text="basis").first.click()
    page.locator("#matchdefs .opt", has_text="foundation").click(); page.wait_for_timeout(200)
    check("match right", page.locator("#matchdefs .opt.right").count() >= 1)
    page.screenshot(path=os.path.join(SHOTS, "04-vocab-ex.png"))
    # chunks: rebuild first sentence in order (by text)
    page.locator('nav button[data-mode="chunk"]').click(); page.wait_for_timeout(300)
    check("chunk cards 8", page.locator("#chunks .card").count() == 8)
    page.screenshot(path=os.path.join(SHOTS, "05-chunk.png"))
    first = page.locator("#chunks .card").first
    for ch in ["According to legend,", "in the fifth century,",
               "an Indian master taught some monks at the Shaolin Temple",
               "a series of exercises, or forms,", "inspired by the movements of animals."]:
        first.locator(".pool button.chip", has_text=ch).click(); page.wait_for_timeout(150)
    check("chunk rebuild", "拼对" in first.locator(".fb").inner_text())
    # comprehension
    page.locator('nav button[data-mode="comp"]').click(); page.wait_for_timeout(300)
    check("readq count 8", page.locator("#readq .card").count() == 8)
    rq = page.locator("#readq .card").nth(1)
    rq.locator(".opt", has_text="Indian master").click(); page.wait_for_timeout(200)
    check("readq right", "答对" in rq.locator(".fb").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "06-comp.png"))
    # listening: locked before play, unlock after audio ends, Next after answer
    lq = page.locator("#listenq")
    check("listen locked before play", lq.locator(".opt").first.is_disabled())
    lq.locator("button.speak", has_text="播放").click()
    page.wait_for_function("() => !document.querySelector('#listenq .opt').disabled", timeout=40000)
    check("listen unlocked after audio", True)
    lq.locator(".opt", has_text="style of fighting known as kung fu").click(); page.wait_for_timeout(200)
    check("listen right + next visible", lq.locator("button.speak", has_text="下一题").is_visible())
    rows = page.locator("#numbers .numrow")
    check("number rows 6", rows.count() == 6)
    rows.nth(5).locator("button", has_text="50000").first.click(); page.wait_for_timeout(200)
    check("number 50000 right", "50000" in rows.nth(5).locator(".fb").inner_text())
    rows.nth(0).locator("button", has_text="16").first.click(); page.wait_for_timeout(200)
    check("number wrong fb", "再猜" in rows.nth(0).locator(".fb").inner_text())
    rows.nth(0).locator("button", has_text=re.compile(r"^5$")).first.click(); page.wait_for_timeout(200)
    check("number 5 right", "5" in rows.nth(0).locator(".fb").inner_text())
    check("number icons svg", page.locator("#numbers .numrow svg").count() == 6)
    for name in ["Century of the legend", "Miles from Dengfeng", "Kilometers from Dengfeng",
                 "Centuries monks", "Martial arts schools", "Students in Dengfeng"]:
        page.locator("#numrank button", has_text=name).click(); page.wait_for_timeout(120)
    check("number rank", "排序全对" in page.locator("#rankfb").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "07-numbers.png"))
    # skill: main idea vs supporting detail
    page.locator('nav button[data-mode="skill"]').click(); page.wait_for_timeout(300)
    check("skillfact cards 5", page.locator("#skillfact .card").count() == 5)
    check("skillsignal cards 4", page.locator("#skillsignal .card").count() == 4)
    sf = page.locator("#skillfact .card").first
    sf.locator(".opt", has_text="movie stars").click(); page.wait_for_timeout(200)
    check("skillfact wrong fb", "再想想" in sf.locator(".fb").inner_text())
    sf.locator(".opt", has_text="variety of reasons").click(); page.wait_for_timeout(200)
    check("skillfact right", "答对" in sf.locator(".fb").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "08-skill.png"))
    # self: answer all correctly by text
    page.locator('nav button[data-mode="self"]').click(); page.wait_for_timeout(300)
    check("tiers", "必须掌握" in page.locator("#tiers").inner_text())
    check("patterns 8", page.locator("#patterns .card").count() == 8)
    check("finish branding", "LumiStone语言学苑出品" in page.locator(".finish").inner_text())
    answers = ["animals", "60", "violence", "trees", "suffering", "attract"]
    for i, a in enumerate(answers):
        page.locator("#selfq .card").nth(i).locator(".opt", has_text=a).first.click(); page.wait_for_timeout(120)
    check("self score", "6 / 6" in page.locator("#selfscore").inner_text(), page.locator("#selfscore").inner_text())
    page.screenshot(path=os.path.join(SHOTS, "09-self.png"))
    stars = page.locator("#starnum").inner_text()
    check("stars > 0", int(stars) > 0, stars)
    ls = page.evaluate("localStorage.getItem('re2u4b_stars')")
    check("localStorage key", ls is not None and len(ls) > 2, str(ls)[:60])
    check("no console errors", len(errors) == 0, "; ".join(errors[:3]))
    import json as _j
    man = _j.load(open(os.path.join(APP, "assets/audio/manifest.json")))
    missing = [k for k in man if not os.path.exists(os.path.join(APP, "assets/audio", k + ".mp3"))]
    check("audio files exist", not missing, str(missing[:5]) + f" total={len(man)}")
    # FULL FLOW: fresh state, answer everything correctly first try -> 70 stars
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from build_app import (MAIN_IDEAS, VOC_MEANING, VOC_FILL, VOC_MATCH, CHUNKS,
                           READ_Q, NUMBERS, SKILL_FACT, SKILL_SIGNAL, LISTEN_Q, SELF_Q)
    page.evaluate("localStorage.clear()"); page.reload(); page.wait_for_timeout(600)
    for p in "ABCDE":
        page.locator(f'.check[data-para="{p}"] .opt', has_text=MAIN_IDEAS[p][1]).first.click(); page.wait_for_timeout(80)
    page.locator('nav button[data-mode="vocab"]').click(); page.wait_for_timeout(200)
    for i, v in enumerate(VOC_MEANING):
        page.locator("#vocmeaning .card").nth(i).locator(".opt", has_text=v[2]).first.click(); page.wait_for_timeout(80)
    for i, v in enumerate(VOC_FILL):
        page.locator("#vocfill .card").nth(i).locator(".chip", has_text=v[1]).first.click(); page.wait_for_timeout(80)
    for w, d in VOC_MATCH:
        page.locator("#matchwords .opt", has_text=w).first.click(); page.wait_for_timeout(80)
        page.locator("#matchdefs .opt", has_text=d).first.click(); page.wait_for_timeout(80)
    page.locator('nav button[data-mode="chunk"]').click(); page.wait_for_timeout(200)
    for i, c in enumerate(CHUNKS):
        for ch in c[1]:
            page.locator("#chunks .card").nth(i).locator(".pool button.chip", has_text=ch).first.click(); page.wait_for_timeout(80)
    page.locator('nav button[data-mode="comp"]').click(); page.wait_for_timeout(200)
    for i, v in enumerate(READ_Q):
        page.locator("#readq .card").nth(i).locator(".opt", has_text=v[3]).first.click(); page.wait_for_timeout(80)
    for i, v in enumerate(NUMBERS):
        label = str(v[1])
        page.locator("#numbers .numrow").nth(i).locator("button", has_text=re.compile("^"+label+"$")).first.click(); page.wait_for_timeout(80)
    for v in sorted(NUMBERS, key=lambda x: x[1]):
        page.locator("#numrank button", has_text=v[0]).first.click(); page.wait_for_timeout(80)
    for v in LISTEN_Q:
        page.locator("#listenq button.speak", has_text="播放").click()
        page.wait_for_function("() => !document.querySelector('#listenq .opt').disabled", timeout=40000)
        page.locator("#listenq .opt", has_text=v[3]).first.click(); page.wait_for_timeout(120)
        page.locator("#listenq button.speak", has_text="下一题").click(); page.wait_for_timeout(120)
    page.locator('nav button[data-mode="skill"]').click(); page.wait_for_timeout(200)
    for i, v in enumerate(SKILL_FACT):
        page.locator("#skillfact .card").nth(i).locator(".opt", has_text=v[2]).first.click(); page.wait_for_timeout(80)
    for i, v in enumerate(SKILL_SIGNAL):
        page.locator("#skillsignal .card").nth(i).locator(".opt", has_text=v[2]).first.click(); page.wait_for_timeout(80)
    page.locator('nav button[data-mode="self"]').click(); page.wait_for_timeout(200)
    for i, v in enumerate(SELF_Q):
        page.locator("#selfq .card").nth(i).locator(".opt", has_text=v[2]).first.click(); page.wait_for_timeout(80)
    stars70 = page.locator("#starnum").inner_text()
    check("FULL FLOW 70 stars", stars70 == "70", stars70)
    page.screenshot(path=os.path.join(SHOTS, "09b-full70.png"))
    ctx = b.new_context(java_script_enabled=False, viewport={"width": 390, "height": 800})
    p2 = ctx.new_page(); p2.goto(URL); p2.wait_for_timeout(500)
    body2 = p2.locator("body").inner_text()
    check("nojs passage text", "The Changing Face of Kung Fu" in body2 and "the traditional way" in body2)
    check("nojs modecards 6", p2.locator(".modecard").count() == 6)
    check("nojs diag visible", p2.locator("#diag").is_visible())
    check("nojs brand", "LumiStone" in p2.locator("body").inner_text())
    p2.screenshot(path=os.path.join(SHOTS, "10-nojs.png"))
    b.close()

fails = [c for c in checks if not c[1]]
print(f"TOTAL {len(checks)} PASS {len(checks)-len(fails)} FAIL {len(fails)}", [f[0] for f in fails])
sys.exit(1 if fails else 0)
