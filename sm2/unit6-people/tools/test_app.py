# -*- coding: utf-8 -*-
"""End-to-end test for SM2 Unit 6 'People' app: 390px, all 5 modes + 3 games,
screenshots every screen, console errors, audio playability, persistence,
icon contact sheet, scripts-off fallback."""
import asyncio, json, os, sys
from playwright.async_api import async_playwright

APP = os.path.expanduser("~/workspace/lumistone-apps/sm2/unit6-people")
URL = "file://" + APP + "/index.html"
EXE = os.path.expanduser("~/workspace/sm2_demo/browser/chrome-linux64/chrome")
SHOTS = os.path.join(APP, "tools/screenshots")
os.makedirs(SHOTS, exist_ok=True)

fails = []
def check(name, ok, extra=""):
    print(("PASS" if ok else "FAIL"), name, extra, flush=True)
    if not ok: fails.append(name)

async def shot(pg, name):
    await pg.screenshot(path=os.path.join(SHOTS, name + ".png"))

async def click_next(pg):
    await pg.wait_for_selector("#nextBtn", state="visible", timeout=8000)
    await pg.click("#nextBtn")
    await pg.wait_for_timeout(450)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=EXE, args=["--no-sandbox", "--autoplay-policy=no-user-gesture-required"])
        pg = await b.new_page(viewport={"width": 390, "height": 844})
        errors = []
        pg.on("pageerror", lambda e: errors.append("pageerror: " + str(e)))
        pg.on("console", lambda m: errors.append("console: " + m.text) if m.type == "error" else None)
        await pg.goto(URL)
        await pg.wait_for_timeout(900)

        # --- home ---
        await shot(pg, "01_home")
        check("home title People", "People" in await pg.locator(".home-title").inner_text())
        check("brand row mascot + text", await pg.locator(".brand img").count() == 1
              and "LumiStone 光石语言学苑" in await pg.locator(".brand").inner_text())
        check("mascot hero", await pg.locator("#mascotBtn img").count() == 1)
        check("5 mode cards", await pg.locator(".mode-card").count() == 5)
        check("home stars 0 / 53", (await pg.locator("#homeStars").inner_text()) == "0"
              and "/ 53 stars" in await pg.locator(".stars-row").inner_text())
        foot = await pg.locator(".site-foot").inner_text()
        check("footer branding", "LumiStone语言学苑出品" in foot
              and "语言之中，遇见文化根脉 / Where Language Meets Heritage" in foot
              and await pg.locator(".site-foot img").count() == 1)
        body_text = await pg.locator("body").inner_text()
        check("no grade labels", "Grade" not in body_text and "年级" not in body_text)
        check("no finance slogan", "撑伞" not in body_text and "点灯" not in body_text
              and "Shelter" not in body_text)

        # --- icon contact sheet (enlarge-inspect every icon) ---
        await pg.evaluate("""() => {
          const names = Object.keys(SVG).filter(k => !k.startsWith('icon') && k!=='star' && k!=='starGrey' && k!=='spk');
          const div = document.createElement('div');
          div.id = 'iconSheet';
          div.style.cssText = 'position:fixed;inset:0;background:#fff;z-index:999;overflow:auto;padding:10px;display:grid;grid-template-columns:1fr 1fr;gap:10px;';
          div.innerHTML = names.map(n =>
            `<div style="text-align:center;border:1px solid #ddd;border-radius:12px;padding:8px">
               <div style="width:150px;height:150px;margin:0 auto">${SVG[n]}</div>
               <div style="font-weight:900;font-size:15px">${n}</div></div>`).join('');
          document.body.appendChild(div);
        }""")
        await pg.wait_for_timeout(500)
        await pg.screenshot(path=os.path.join(SHOTS, "00_icons_1.png"))
        await pg.evaluate("() => { document.getElementById('iconSheet').scrollTop = 1400; }")
        await pg.wait_for_timeout(300)
        await pg.screenshot(path=os.path.join(SHOTS, "00_icons_2.png"))
        await pg.evaluate("() => { document.getElementById('iconSheet').scrollTop = 2800; }")
        await pg.wait_for_timeout(300)
        await pg.screenshot(path=os.path.join(SHOTS, "00_icons_3.png"))
        await pg.evaluate("() => { document.getElementById('iconSheet').scrollTop = 4200; }")
        await pg.wait_for_timeout(300)
        await pg.screenshot(path=os.path.join(SHOTS, "00_icons_4.png"))
        await pg.evaluate("() => document.getElementById('iconSheet').remove()")

        # --- audio: every manifest clip can play ---
        manifest = json.load(open(os.path.join(APP, "assets/audio/manifest.json")))
        audio_results = await pg.evaluate("""async (ids) => {
          const out = {};
          for (const id of ids) {
            out[id] = await new Promise(res => {
              const a = new Audio('assets/audio/' + id + '.mp3');
              a.oncanplaythrough = () => res('ok');
              a.onerror = () => res('error');
              setTimeout(() => res('timeout'), 4000);
            });
          }
          return out;
        }""", list(manifest.keys()))
        bad_audio = [k for k, v in audio_results.items() if v != "ok"]
        check(f"all {len(manifest)} audio clips playable", not bad_audio, str(bad_audio[:8]))

        # ============ VOCAB ============
        await pg.click('.mode-card[data-mode="vocab"]')
        await pg.wait_for_timeout(700)
        await shot(pg, "02_vocab_face")
        check("vocab 9 face cards", await pg.locator(".vocab-card").count() == 9)
        await pg.locator(".vocab-card").nth(4).click(); await pg.wait_for_timeout(500)
        await shot(pg, "03_vocab_detail_nose")
        check("vocab detail nose example", "Touch your nose" in await pg.locator("#vocabDetail").inner_text())
        check("vocab card marked seen", await pg.locator(".vocab-card.seen").count() == 1)
        await pg.click('.tab[data-tab="feelings"]'); await pg.wait_for_timeout(400)
        await shot(pg, "04_vocab_feelings")
        check("vocab 6 feelings cards", await pg.locator(".vocab-card").count() == 6)
        await pg.click('.tab[data-tab="months"]'); await pg.wait_for_timeout(400)
        await shot(pg, "05_vocab_months")
        check("vocab 12 month cards", await pg.locator(".vocab-card").count() == 12)
        await pg.click('.tab[data-tab="phonics"]'); await pg.wait_for_timeout(400)
        await shot(pg, "06_vocab_phonics")
        check("vocab 9 phonics cards", await pg.locator(".vocab-card").count() == 9)
        await pg.locator(".vocab-card").nth(3).click(); await pg.wait_for_timeout(500)
        check("phonics detail pattern chip", "ai" in await pg.locator("#vocabDetail").inner_text())
        await shot(pg, "07_vocab_phonics_detail")
        # check phase: round 1 wrong then correct, rest correct -> 5/6
        await pg.click("#vocabCheckBtn"); await pg.wait_for_timeout(700)
        await shot(pg, "08_vocab_check")
        await pg.locator('.listen-card:not([data-correct="1"])').first.click(); await pg.wait_for_timeout(350)
        check("vocab check wrong dims", await pg.locator(".listen-card.wrong").count() == 1)
        await pg.click('.listen-card[data-correct="1"]'); await pg.wait_for_timeout(500)
        await shot(pg, "09_vocab_check_correct")
        check("vocab check word revealed", await pg.locator(".listen-card.show-word").count() == 1)
        await click_next(pg)
        for r in range(2, 7):
            await pg.click('.listen-card[data-correct="1"]'); await pg.wait_for_timeout(300)
            await click_next(pg)
        await pg.wait_for_timeout(700)
        await shot(pg, "10_vocab_results")
        check("vocab results 5/6", "5 of 6" in await pg.locator("#resScore").inner_text(),
              await pg.locator("#resScore").inner_text())
        check("results finish branding", "LumiStone语言学苑出品" in await pg.locator(".finish").inner_text()
              and await pg.locator(".finish img").count() == 1)
        await pg.click("#homeBtn"); await pg.wait_for_timeout(400)
        check("home stars after vocab = 5", (await pg.locator("#homeStars").inner_text()) == "5")

        # ============ WORKSHOP (14) ============
        await pg.click('.mode-card[data-mode="workshop"]')
        await pg.wait_for_timeout(700)
        await shot(pg, "11_workshop_first")
        spelling_seen = 0
        for rnd in range(14):
            if await pg.locator("#tilePool .tile").count() > 0:
                if rnd == 0:
                    wrong = pg.locator('#tilePool .tile:not([data-next="1"])').first
                    await wrong.click(); await pg.wait_for_timeout(300)
                    check("builder wrong feedback", "try again" in (await pg.locator("#feedback").inner_text()).lower())
                guard = 0
                while guard < 60:
                    if await pg.locator("#nextBtn").is_visible():
                        break
                    if await pg.locator('#tilePool .tile[data-next="1"]').count() > 0:
                        await pg.click('#tilePool .tile[data-next="1"]')
                        await pg.wait_for_timeout(200)
                    else:
                        await pg.wait_for_timeout(300)
                    guard += 1
                if rnd == 0:
                    await shot(pg, "12_workshop_builder_done")
                    check("builder sentence shown", await pg.locator("#bldDone.show").count() == 1)
                if await pg.locator(".bld-clue").count() > 0 and spelling_seen >= 0:
                    await shot(pg, "13_workshop_birthday_done")
            elif await pg.locator(".opt").count() > 0:
                spelling_seen += 1
                if spelling_seen == 1:
                    await shot(pg, "14_workshop_spelling")
                    await pg.locator('.opt:not([data-correct="1"])').first.click(); await pg.wait_for_timeout(350)
                    check("spelling wrong dims", await pg.locator(".opt.wrong").count() == 1)
                    await pg.click('.opt[data-correct="1"]'); await pg.wait_for_timeout(400)
                    check("spelling rule shown", await pg.locator("#ruleBox.show").count() == 1)
                    await shot(pg, "15_workshop_spelling_done")
                else:
                    await pg.click('.opt[data-correct="1"]'); await pg.wait_for_timeout(300)
            await click_next(pg)
        await pg.wait_for_timeout(700)
        await shot(pg, "16_workshop_results")
        # builder rnd0 1 mistake (still star), first spelling wrong-first (no star) -> 13/14
        check("workshop results 13/14", "13 of 14" in await pg.locator("#resScore").inner_text(),
              await pg.locator("#resScore").inner_text())
        await pg.click("#homeBtn"); await pg.wait_for_timeout(400)

        # ============ STORY ============
        await pg.click('.mode-card[data-mode="story"]')
        await pg.wait_for_timeout(900)
        await shot(pg, "17_story_p1")
        check("story lines present", await pg.locator(".story-line").count() == 3)
        check("story scene svg", await pg.locator(".story-scene svg").count() == 1)
        await pg.locator('.opt:not([data-correct="1"])').first.click(); await pg.wait_for_timeout(350)
        check("story wrong dims", await pg.locator(".opt.wrong").count() == 1)
        await pg.click('.opt[data-correct="1"]'); await pg.wait_for_timeout(400)
        await click_next(pg)
        for pg_i in range(2, 7):
            if pg_i in (2, 4):
                await pg.wait_for_timeout(600)
                await shot(pg, f"18_story_p{pg_i}")
            await pg.click('.opt[data-correct="1"]'); await pg.wait_for_timeout(300)
            await click_next(pg)
        await pg.wait_for_timeout(700)
        await shot(pg, "19_story_results")
        check("story results 5/6", "5 of 6" in await pg.locator("#resScore").inner_text(),
              await pg.locator("#resScore").inner_text())
        await pg.click("#homeBtn"); await pg.wait_for_timeout(400)

        # ============ GAMES ============
        await pg.click('.mode-card[data-mode="games"]')
        await pg.wait_for_timeout(700)
        await shot(pg, "20_games_menu")
        check("3 game cards", await pg.locator(".game-card").count() == 3)
        # scramble
        await pg.click('.game-card[data-game="scramble"]'); await pg.wait_for_timeout(700)
        await shot(pg, "21_scramble")
        for rnd in range(6):
            target = (await pg.locator("#scrDone span").inner_text()).lower()
            if rnd == 0:
                tiles = pg.locator(".scr-tile")
                for i in range(await tiles.count()):
                    if await tiles.nth(i).get_attribute("data-letter") != target[0]:
                        await tiles.nth(i).click(); await pg.wait_for_timeout(300)
                        break
                check("scramble wrong feedback", "try again" in (await pg.locator("#feedback").inner_text()).lower())
            for ch in target:
                await pg.locator(f'.scr-tile[data-letter="{ch}"]:not(.used)').first.click()
                await pg.wait_for_timeout(180)
            await pg.wait_for_timeout(400)
            if rnd == 0:
                await shot(pg, "22_scramble_done")
                check("scramble word shown", await pg.locator("#scrDone.show").count() == 1)
            await click_next(pg)
        await pg.wait_for_timeout(700)
        check("scramble results 5/6", "5 of 6" in await pg.locator("#resScore").inner_text(),
              await pg.locator("#resScore").inner_text())
        await pg.click("#againBtn"); await pg.wait_for_timeout(600)
        check("back to games menu", await pg.locator(".game-card").count() == 3)
        # memory
        await pg.click('.game-card[data-game="memory"]'); await pg.wait_for_timeout(700)
        await shot(pg, "23_memory")
        check("memory 12 cards", await pg.locator(".mem-card").count() == 12)
        ids = await pg.evaluate("() => [...new Set([...document.querySelectorAll('.mem-card')].map(c=>c.dataset.id))]")
        # one deliberate mismatch first (still <=14 moves for 3 stars)
        await pg.click(f'.mem-card[data-id="{ids[0]}"][data-kind="icon"]'); await pg.wait_for_timeout(350)
        await shot(pg, "24_memory_open")
        await pg.click(f'.mem-card[data-id="{ids[1]}"][data-kind="word"]'); await pg.wait_for_timeout(1200)
        for sid in ids:
            await pg.click(f'.mem-card[data-id="{sid}"][data-kind="icon"]'); await pg.wait_for_timeout(350)
            await pg.click(f'.mem-card[data-id="{sid}"][data-kind="word"]'); await pg.wait_for_timeout(450)
        await pg.wait_for_timeout(1000)
        await shot(pg, "25_memory_results")
        check("memory results 3/3", "3 of 3" in await pg.locator("#resScore").inner_text(),
              await pg.locator("#resScore").inner_text())
        await pg.click("#againBtn"); await pg.wait_for_timeout(600)
        # listen game (6)
        await pg.click('.game-card[data-game="listen"]'); await pg.wait_for_timeout(700)
        await shot(pg, "26_listen_game")
        await pg.locator('.listen-card:not([data-correct="1"])').first.click(); await pg.wait_for_timeout(350)
        await pg.click('.listen-card[data-correct="1"]'); await pg.wait_for_timeout(400)
        await click_next(pg)
        for r in range(2, 7):
            await pg.click('.listen-card[data-correct="1"]'); await pg.wait_for_timeout(300)
            await click_next(pg)
        await pg.wait_for_timeout(700)
        check("listen results 5/6", "5 of 6" in await pg.locator("#resScore").inner_text(),
              await pg.locator("#resScore").inner_text())
        await pg.click("#againBtn"); await pg.wait_for_timeout(600)
        await pg.click("#backBtn"); await pg.wait_for_timeout(400)

        # ============ QUIZ (12) ============
        await pg.click('.mode-card[data-mode="quiz"]')
        await pg.wait_for_timeout(700)
        await shot(pg, "27_quiz_pic")
        check("quiz q1 has picture", await pg.locator(".quiz-pic svg").count() == 1)
        for qi in range(12):
            if qi == 0:
                await pg.locator('.opt:not([data-correct="1"])').first.click(); await pg.wait_for_timeout(350)
                check("quiz wrong dims", await pg.locator(".opt.wrong").count() == 1)
            if qi == 1:
                check("quiz audio question has listen btn", await pg.locator("#quizListenBtn").count() == 1)
                await shot(pg, "28_quiz_audio")
            await pg.click('.opt[data-correct="1"]'); await pg.wait_for_timeout(300)
            await click_next(pg)
        await pg.wait_for_timeout(700)
        await shot(pg, "29_quiz_results")
        check("quiz results 11/12", "11 of 12" in await pg.locator("#resScore").inner_text(),
              await pg.locator("#resScore").inner_text())
        await pg.click("#homeBtn"); await pg.wait_for_timeout(500)
        await shot(pg, "30_home_final")
        # vocab5 + workshop13 + story5 + scramble5 + memory3 + listen5 + quiz11 = 47
        check("home total stars = 47", (await pg.locator("#homeStars").inner_text()) == "47",
              await pg.locator("#homeStars").inner_text())
        await pg.reload(); await pg.wait_for_timeout(800)
        check("stars persist after reload (sm2u6_progress_v1)",
              (await pg.locator("#homeStars").inner_text()) == "47")
        check("zero console/page errors", not errors, "; ".join(errors[:5]))
        await b.close()

        # --- scripts-off fallback ---
        b2 = await p.chromium.launch(executable_path=EXE, args=["--no-sandbox"])
        ctx = await b2.new_context(viewport={"width": 390, "height": 844},
                                    java_script_enabled=False)
        pg2 = await ctx.new_page()
        await pg2.goto(URL)
        await pg2.wait_for_timeout(600)
        await pg2.screenshot(path=os.path.join(SHOTS, "31_scripts_off.png"))
        noscript_text = await pg2.locator("noscript").inner_text()
        check("noscript fallback text", "JavaScript" in noscript_text, noscript_text.strip()[:60])
        check("scripts-off still shows title/branding",
              "People" in await pg2.locator(".home-title").inner_text()
              and "LumiStone语言学苑出品" in await pg2.locator(".site-foot").inner_text())
        await b2.close()
    print("\n=== RESULT:", "ALL PASS" if not fails else f"{len(fails)} FAILURES: {fails}")
    sys.exit(1 if fails else 0)

asyncio.run(main())
