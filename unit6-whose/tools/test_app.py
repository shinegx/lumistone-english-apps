# -*- coding: utf-8 -*-
"""End-to-end test for Super Minds 2 Unit 6 app: 390px phone width,
screenshots every screen, plays all 4 modes to completion, checks console
errors, audio playability, images, and star persistence."""
import asyncio, json, os, sys
from playwright.async_api import async_playwright

APP = os.path.expanduser("~/workspace/lumistone-apps/unit6-whose")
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
    await pg.wait_for_timeout(500)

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
        check("home title", "Whose" in await pg.locator(".home-title").inner_text())
        check("4 mode cards", await pg.locator(".mode-card").count() == 4)
        check("home stars 0", (await pg.locator("#homeStars").inner_text()) == "0")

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

        # --- images load ---
        imgs = await pg.evaluate("() => Array.from(document.images).map(i => i.complete && i.naturalWidth > 0)")
        # home has no <img> yet (SVGs); check after entering modes

        # ============ MODE 1: DETECTIVE ============
        await pg.click('.mode-card[data-mode="detective"]')
        await pg.wait_for_timeout(700)
        await shot(pg, "02_detective_start")
        imgs = await pg.evaluate("() => Array.from(document.images).filter(i=>i.complete&&i.naturalWidth>0).length + '/' + document.images.length")
        check("detective images loaded", imgs.split("/")[0] == imgs.split("/")[1], imgs)
        # round 1: click a WRONG owner first, verify feedback + dim, then correct
        wrong = pg.locator('.owner-card:not([data-correct="1"])').first
        await wrong.click(); await pg.wait_for_timeout(400)
        check("detective wrong dims card", "wrong" in (await wrong.get_attribute("class")))
        check("detective wrong feedback", "try again" in (await pg.locator("#feedback").inner_text()).lower())
        await pg.click('.owner-card[data-correct="1"]'); await pg.wait_for_timeout(600)
        await shot(pg, "03_detective_revealed")
        check("detective no star after wrong-first", (await pg.locator("#runStars").inner_text()) == "0")
        await click_next(pg)
        # rounds 2-8: correct first try
        for r in range(2, 9):
            await pg.click('.owner-card[data-correct="1"]'); await pg.wait_for_timeout(350)
            await click_next(pg)
        await pg.wait_for_timeout(700)
        await shot(pg, "04_detective_results")
        check("detective results 7/8", "7 of 8" in await pg.locator("#resScore").inner_text(),
              await pg.locator("#resScore").inner_text())
        await pg.click("#homeBtn"); await pg.wait_for_timeout(400)
        check("home stars after detective = 7", (await pg.locator("#homeStars").inner_text()) == "7")

        # ============ MODE 2: MATERIALS SORT ============
        await pg.click('.mode-card[data-mode="sort"]')
        await pg.wait_for_timeout(700)
        await shot(pg, "05_sort_start")
        # round 1: two wrongs -> hint appears, then correct
        wrongs = pg.locator('.bin:not([data-correct="1"])')
        await wrongs.nth(0).click(); await pg.wait_for_timeout(300)
        await wrongs.nth(1).click(); await pg.wait_for_timeout(300)
        check("sort hint after 2 wrongs", await pg.locator('.bin.hint').count() == 1)
        await pg.click('.bin[data-correct="1"]'); await pg.wait_for_timeout(500)
        await shot(pg, "06_sort_correct")
        check("sort sentence shown", await pg.locator("#sortSent.show").count() == 1)
        check("sort sentence text", "made of" in await pg.locator("#sortSent").inner_text())
        await click_next(pg)
        for r in range(2, 11):
            await pg.click('.bin[data-correct="1"]'); await pg.wait_for_timeout(300)
            await click_next(pg)
        await pg.wait_for_timeout(700)
        await shot(pg, "07_sort_results")
        check("sort results 9/10", "9 of 10" in await pg.locator("#resScore").inner_text(),
              await pg.locator("#resScore").inner_text())
        await pg.click("#homeBtn"); await pg.wait_for_timeout(400)

        # ============ MODE 3: SENTENCE BUILDER ============
        await pg.click('.mode-card[data-mode="builder"]')
        await pg.wait_for_timeout(700)
        await shot(pg, "08_builder_start")
        # item 1: one wrong tile first (mistake=1, still earns star), then build Q and A
        wrong_tile = pg.locator('#tilePool .tile:not([data-next="1"])').first
        await wrong_tile.click(); await pg.wait_for_timeout(300)
        check("builder wrong feedback", "try again" in (await pg.locator("#feedback").inner_text()).lower())
        for item in range(6):
            guard = 0
            while guard < 60:
                if await pg.locator("#nextBtn").is_visible():
                    break
                if await pg.locator('#tilePool .tile[data-next="1"]').count() > 0:
                    await pg.click('#tilePool .tile[data-next="1"]')
                    await pg.wait_for_timeout(220)
                else:
                    await pg.wait_for_timeout(350)
                guard += 1
            if item == 0:
                await shot(pg, "09_builder_item_done")
            await click_next(pg)
        await pg.wait_for_timeout(700)
        await shot(pg, "10_builder_results")
        check("builder results 6/6", "6 of 6" in await pg.locator("#resScore").inner_text(),
              await pg.locator("#resScore").inner_text())
        await pg.click("#homeBtn"); await pg.wait_for_timeout(400)

        # ============ MODE 4: LISTEN & TAP ============
        await pg.click('.mode-card[data-mode="listen"]')
        await pg.wait_for_timeout(700)
        await shot(pg, "11_listen_start")
        check("listen 4 options", await pg.locator(".listen-card").count() == 4)
        # round 1 wrong then correct
        await pg.locator('.listen-card:not([data-correct="1"])').first.click()
        await pg.wait_for_timeout(350)
        check("listen wrong dims", await pg.locator(".listen-card.wrong").count() == 1)
        await pg.click('.listen-card[data-correct="1"]'); await pg.wait_for_timeout(500)
        await shot(pg, "12_listen_correct")
        check("listen word revealed", await pg.locator(".listen-card.show-word").count() == 1)
        await click_next(pg)
        for r in range(2, 9):
            await pg.click('.listen-card[data-correct="1"]'); await pg.wait_for_timeout(300)
            await click_next(pg)
        await pg.wait_for_timeout(700)
        await shot(pg, "13_listen_results")
        check("listen results 7/8", "7 of 8" in await pg.locator("#resScore").inner_text(),
              await pg.locator("#resScore").inner_text())
        await pg.click("#homeBtn"); await pg.wait_for_timeout(400)
        await shot(pg, "14_home_final")
        # total = 7 + 9 + 6 + 7 = 29
        check("home total stars = 29", (await pg.locator("#homeStars").inner_text()) == "29",
              await pg.locator("#homeStars").inner_text())

        # --- persistence across reload ---
        await pg.reload(); await pg.wait_for_timeout(800)
        check("stars persist after reload", (await pg.locator("#homeStars").inner_text()) == "29")

        # --- play again flow ---
        await pg.click('.mode-card[data-mode="listen"]'); await pg.wait_for_timeout(500)
        for r in range(8):
            await pg.click('.listen-card[data-correct="1"]'); await pg.wait_for_timeout(250)
            await click_next(pg)
        await pg.wait_for_timeout(600)
        check("listen perfect replay 8/8", "8 of 8" in await pg.locator("#resScore").inner_text(),
              await pg.locator("#resScore").inner_text())
        await pg.click("#againBtn"); await pg.wait_for_timeout(600)
        check("play again restarts", await pg.locator("#screen-game.active").count() == 1)
        await shot(pg, "15_play_again")
        await pg.click("#backBtn"); await pg.wait_for_timeout(400)
        check("back to home", await pg.locator("#screen-home.active").count() == 1)
        check("home total updated = 30", (await pg.locator("#homeStars").inner_text()) == "30",
              await pg.locator("#homeStars").inner_text())

        check("zero console/page errors", not errors, "; ".join(errors[:5]))
        await b.close()
    print("\n=== RESULT:", "ALL PASS" if not fails else f"{len(fails)} FAILURES: {fails}")
    sys.exit(1 if fails else 0)

asyncio.run(main())
