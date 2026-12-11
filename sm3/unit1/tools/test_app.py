# -*- coding: utf-8 -*-
"""End-to-end test for SM3 Unit 1 app: 390px, all 5 modes + 3 games,
screenshots every screen, console errors, audio playability, persistence."""
import asyncio, json, os, sys
from playwright.async_api import async_playwright

APP = os.path.expanduser("~/workspace/lumistone-apps/sm3/unit1")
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
        check("home title", "Our" in await pg.locator(".home-title").inner_text())
        check("5 mode cards", await pg.locator(".mode-card").count() == 5)
        check("home stars 0", (await pg.locator("#homeStars").inner_text()) == "0")
        check("slogan present", "Where Language Meets Heritage" in await pg.locator(".home-foot").inner_text())
        check("logo present", await pg.locator("#logoCorner svg").count() == 1)
        check("no grade labels", "Grade" not in await pg.locator("body").inner_text())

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
        await shot(pg, "02_vocab_subjects")
        check("vocab 9 subject cards", await pg.locator(".vocab-card").count() == 9)
        await pg.locator(".vocab-card").nth(3).click(); await pg.wait_for_timeout(500)
        await shot(pg, "03_vocab_detail")
        check("vocab detail shows example", "experiments" in await pg.locator("#vocabDetail").inner_text())
        check("vocab card marked seen", await pg.locator(".vocab-card.seen").count() == 1)
        await pg.click('.tab[data-tab="school"]'); await pg.wait_for_timeout(400)
        check("vocab 8 school-life cards", await pg.locator(".vocab-card").count() == 8)
        await pg.click('.tab[data-tab="activities"]'); await pg.wait_for_timeout(400)
        await shot(pg, "04_vocab_activities")
        check("vocab 12 activity cards", await pg.locator(".vocab-card").count() == 12)
        await pg.click('.tab[data-tab="letters"]'); await pg.wait_for_timeout(400)
        await shot(pg, "05_vocab_letters")
        check("26 letter tiles", await pg.locator(".letter-tile").count() == 26)
        await pg.click('.letter-tile[data-letter="A"]'); await pg.wait_for_timeout(400)
        check("letter note A is for Art", "A is for Art" in await pg.locator("#letterNote").inner_text())
        # check phase: round 1 wrong then correct, rest correct
        await pg.click("#vocabCheckBtn"); await pg.wait_for_timeout(700)
        await shot(pg, "06_vocab_check")
        await pg.locator('.listen-card:not([data-correct="1"])').first.click(); await pg.wait_for_timeout(350)
        check("vocab check wrong dims", await pg.locator(".listen-card.wrong").count() == 1)
        await pg.click('.listen-card[data-correct="1"]'); await pg.wait_for_timeout(500)
        await shot(pg, "07_vocab_check_correct")
        check("vocab check word revealed", await pg.locator(".listen-card.show-word").count() == 1)
        await click_next(pg)
        for r in range(2, 7):
            await pg.click('.listen-card[data-correct="1"]'); await pg.wait_for_timeout(300)
            await click_next(pg)
        await pg.wait_for_timeout(700)
        await shot(pg, "08_vocab_results")
        check("vocab results 5/6", "5 of 6" in await pg.locator("#resScore").inner_text(),
              await pg.locator("#resScore").inner_text())
        await pg.click("#homeBtn"); await pg.wait_for_timeout(400)
        check("home stars after vocab = 5", (await pg.locator("#homeStars").inner_text()) == "5")

        # ============ WORKSHOP ============
        await pg.click('.mode-card[data-mode="workshop"]')
        await pg.wait_for_timeout(700)
        await shot(pg, "09_workshop_builder")
        for rnd in range(16):
            if await pg.locator("#tilePool .tile").count() > 0:
                # builder round: one wrong tile on first builder round only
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
                    await shot(pg, "10_workshop_builder_done")
                    check("builder sentence shown", await pg.locator("#bldDone.show").count() == 1)
            elif await pg.locator(".opt").count() > 0:
                # spelling or before/after round: wrong first on first such round
                if rnd == 1:
                    await pg.locator('.opt:not([data-correct="1"])').first.click(); await pg.wait_for_timeout(350)
                    check("spelling wrong dims", await pg.locator(".opt.wrong").count() == 1)
                    await pg.click('.opt[data-correct="1"]'); await pg.wait_for_timeout(400)
                    await shot(pg, "11_workshop_spelling")
                    check("spelling rule shown", await pg.locator("#ruleBox.show").count() == 1)
                else:
                    await pg.click('.opt[data-correct="1"]'); await pg.wait_for_timeout(300)
                    if rnd == 5:
                        await shot(pg, "12_workshop_beforeafter")
                        check("before/after sentence shown", await pg.locator("#baDone.show").count() == 1)
            await click_next(pg)
        await pg.wait_for_timeout(700)
        await shot(pg, "13_workshop_results")
        # builder rnd0 had 1 mistake (still star), spelling rnd1 wrong-first (no star) -> 15/16
        check("workshop results 15/16", "15 of 16" in await pg.locator("#resScore").inner_text(),
              await pg.locator("#resScore").inner_text())
        await pg.click("#homeBtn"); await pg.wait_for_timeout(400)

        # ============ STORY ============
        await pg.click('.mode-card[data-mode="story"]')
        await pg.wait_for_timeout(900)
        await shot(pg, "14_story_p1")
        check("story lines present", await pg.locator(".story-line").count() == 3)
        check("story scene svg", await pg.locator(".story-scene svg").count() == 1)
        # page 1 wrong then correct
        await pg.locator('.opt:not([data-correct="1"])').first.click(); await pg.wait_for_timeout(350)
        check("story wrong dims", await pg.locator(".opt.wrong").count() == 1)
        await pg.click('.opt[data-correct="1"]'); await pg.wait_for_timeout(400)
        await shot(pg, "15_story_p1_correct")
        await click_next(pg)
        for pg_i in range(2, 7):
            if pg_i == 4:
                await pg.wait_for_timeout(600)
                await shot(pg, "16_story_dark")
            await pg.click('.opt[data-correct="1"]'); await pg.wait_for_timeout(300)
            await click_next(pg)
        await pg.wait_for_timeout(700)
        await shot(pg, "17_story_results")
        check("story results 5/6", "5 of 6" in await pg.locator("#resScore").inner_text(),
              await pg.locator("#resScore").inner_text())
        await pg.click("#homeBtn"); await pg.wait_for_timeout(400)

        # ============ GAMES ============
        await pg.click('.mode-card[data-mode="games"]')
        await pg.wait_for_timeout(700)
        await shot(pg, "18_games_menu")
        check("3 game cards", await pg.locator(".game-card").count() == 3)
        # scramble
        await pg.click('.game-card[data-game="scramble"]'); await pg.wait_for_timeout(700)
        await shot(pg, "19_scramble")
        for rnd in range(6):
            guard = 0
            # read needed letters from slots via correct spelling: click tiles matching word order using data
            # We know the target word from the done box text
            target = (await pg.locator("#scrDone span").inner_text()).replace(".", "")
            if rnd == 0:
                # one wrong tap: a tile whose letter != first needed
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
                await shot(pg, "20_scramble_done")
                check("scramble word shown", await pg.locator("#scrDone.show").count() == 1)
            await click_next(pg)
        await pg.wait_for_timeout(700)
        await shot(pg, "21_scramble_results")
        check("scramble results 5/6", "5 of 6" in await pg.locator("#resScore").inner_text(),
              await pg.locator("#resScore").inner_text())
        await pg.click("#againBtn"); await pg.wait_for_timeout(600)
        check("back to games menu", await pg.locator(".game-card").count() == 3)
        # memory
        await pg.click('.game-card[data-game="memory"]'); await pg.wait_for_timeout(700)
        await shot(pg, "22_memory")
        check("memory 12 cards", await pg.locator(".mem-card").count() == 12)
        # solve: for each subject id, click its icon card then word card
        ids = await pg.evaluate("() => [...new Set([...document.querySelectorAll('.mem-card')].map(c=>c.dataset.id))]")
        for sid in ids:
            await pg.click(f'.mem-card[data-id="{sid}"][data-kind="icon"]'); await pg.wait_for_timeout(350)
            await pg.click(f'.mem-card[data-id="{sid}"][data-kind="word"]'); await pg.wait_for_timeout(450)
        await pg.wait_for_timeout(1000)
        await shot(pg, "23_memory_results")
        check("memory results 3/3 (6 moves)", "3 of 3" in await pg.locator("#resScore").inner_text(),
              await pg.locator("#resScore").inner_text())
        await pg.click("#againBtn"); await pg.wait_for_timeout(600)
        # listen game
        await pg.click('.game-card[data-game="listen"]'); await pg.wait_for_timeout(700)
        await shot(pg, "24_listen_game")
        await pg.locator('.listen-card:not([data-correct="1"])').first.click(); await pg.wait_for_timeout(350)
        await pg.click('.listen-card[data-correct="1"]'); await pg.wait_for_timeout(400)
        await click_next(pg)
        for r in range(2, 9):
            await pg.click('.listen-card[data-correct="1"]'); await pg.wait_for_timeout(300)
            await click_next(pg)
        await pg.wait_for_timeout(700)
        await shot(pg, "25_listen_results")
        check("listen results 7/8", "7 of 8" in await pg.locator("#resScore").inner_text(),
              await pg.locator("#resScore").inner_text())
        await pg.click("#againBtn"); await pg.wait_for_timeout(600)
        await pg.click("#backBtn"); await pg.wait_for_timeout(400)

        # ============ QUIZ ============
        await pg.click('.mode-card[data-mode="quiz"]')
        await pg.wait_for_timeout(700)
        await shot(pg, "26_quiz")
        for qi in range(12):
            if qi == 0:
                await pg.locator('.opt:not([data-correct="1"])').first.click(); await pg.wait_for_timeout(350)
                check("quiz wrong dims", await pg.locator(".opt.wrong").count() == 1)
            if qi == 1:
                check("quiz audio question has listen btn", await pg.locator("#quizListenBtn").count() == 1)
                await shot(pg, "27_quiz_audio")
            await pg.click('.opt[data-correct="1"]'); await pg.wait_for_timeout(300)
            await click_next(pg)
        await pg.wait_for_timeout(700)
        await shot(pg, "28_quiz_results")
        check("quiz results 11/12", "11 of 12" in await pg.locator("#resScore").inner_text(),
              await pg.locator("#resScore").inner_text())
        await pg.click("#homeBtn"); await pg.wait_for_timeout(500)
        await shot(pg, "29_home_final")
        # total = vocab5 + workshop15 + story5 + scramble5 + memory3 + listen7 + quiz11 = 51
        check("home total stars = 51", (await pg.locator("#homeStars").inner_text()) == "51",
              await pg.locator("#homeStars").inner_text())

        # persistence
        await pg.reload(); await pg.wait_for_timeout(800)
        check("stars persist after reload", (await pg.locator("#homeStars").inner_text()) == "51")

        check("zero console/page errors", not errors, "; ".join(errors[:5]))
        await b.close()
    print("\n=== RESULT:", "ALL PASS" if not fails else f"{len(fails)} FAILURES: {fails}")
    sys.exit(1 if fails else 0)

asyncio.run(main())
