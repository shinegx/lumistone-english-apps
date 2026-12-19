# -*- coding: utf-8 -*-
"""390px screenshot + interaction test for SM3 Unit 5.
Clicks through every mode (correct answers), captures screenshots to
tools/screenshots/, asserts no page errors and no horizontal overflow."""
import os
from playwright.sync_api import sync_playwright

APP = os.path.expanduser("~/workspace/lumistone-apps/sm3/unit5-under-the-sea")
URL = "file://" + os.path.join(APP, "index.html")
SHOTS = os.path.join(APP, "tools/screenshots")
os.makedirs(SHOTS, exist_ok=True)

JS_CLICK_CORRECT = """async (rounds) => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  for (let r = 0; r < rounds; r++) {
    const el = document.querySelector('[data-correct="1"]');
    if (el) el.click();
    await sleep(80);
    document.getElementById('nextBtn').click();
    await sleep(110);
  }
}"""

with sync_playwright() as pw:
    b = pw.chromium.launch(
        executable_path=os.path.expanduser("~/workspace/sm2_demo/browser/chrome-linux64/chrome"),
        args=["--no-sandbox", "--autoplay-policy=no-user-gesture-required"])
    page = b.new_page(viewport={"width": 390, "height": 844})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(URL)
    page.wait_for_timeout(500)
    page.screenshot(path=f"{SHOTS}/01_home.png", full_page=True)

    # vocab: all 4 tabs + detail
    page.evaluate("startMode('vocab')")
    page.wait_for_timeout(300)
    for i, tab in enumerate(["tasks", "time", "actions", "phonics"]):
        page.click(f'#vocabTabs .tab[data-tab="{tab}"]')
        page.wait_for_timeout(250)
        page.screenshot(path=f"{SHOTS}/02_vocab_{tab}.png", full_page=True)
        if tab == "tasks":
            page.click('.vocab-card[data-vid="octopus"]')
            page.wait_for_timeout(300)
            page.screenshot(path=f"{SHOTS}/03_vocab_detail_octopus.png", full_page=True)
    page.click("#vocabCheckBtn")
    page.wait_for_timeout(300)
    page.screenshot(path=f"{SHOTS}/04_vocab_check.png", full_page=True)
    page.evaluate(JS_CLICK_CORRECT, 6)
    page.wait_for_timeout(400)
    page.screenshot(path=f"{SHOTS}/05_results_vocab.png", full_page=True)

    # workshop: builder + spelling rounds
    page.evaluate("startMode('workshop')")
    page.wait_for_timeout(300)
    shot_builder = shot_spelling = False
    for r in range(14):
        if page.query_selector("#tilePool .tile"):
            if not shot_builder:
                page.screenshot(path=f"{SHOTS}/06_workshop_builder.png", full_page=True)
                shot_builder = True
            for _ in range(40):
                nx = page.query_selector('#tilePool .tile[data-next="1"]')
                if not nx:
                    break
                nx.click()
                page.wait_for_timeout(50)
        else:
            if not shot_spelling:
                page.screenshot(path=f"{SHOTS}/07_workshop_spelling.png", full_page=True)
                shot_spelling = True
            page.click('.opt[data-correct="1"]')
            page.wait_for_timeout(80)
        page.click("#nextBtn")
        page.wait_for_timeout(130)
    page.wait_for_timeout(400)
    page.screenshot(path=f"{SHOTS}/08_results_workshop.png", full_page=True)

    # story
    page.evaluate("startMode('story')")
    page.wait_for_timeout(350)
    page.screenshot(path=f"{SHOTS}/09_story.png", full_page=True)
    page.evaluate(JS_CLICK_CORRECT, 6)
    page.wait_for_timeout(400)

    # games menu + scramble + memory + listen
    page.evaluate("startMode('games')")
    page.wait_for_timeout(300)
    page.screenshot(path=f"{SHOTS}/10_games_menu.png", full_page=True)
    page.click('.game-card[data-game="scramble"]')
    page.wait_for_timeout(300)
    page.screenshot(path=f"{SHOTS}/11_scramble.png", full_page=True)
    page.evaluate("""async () => {
      const sleep = ms => new Promise(r => setTimeout(r, ms));
      for (let r = 0; r < 6; r++) {
        const target = document.querySelector('#scrDone span').textContent.toLowerCase();
        for (const ch of target) {
          document.querySelector(`.scr-tile[data-letter="${ch}"]:not(.used)`).click();
          await sleep(40);
        }
        await sleep(60);
        document.getElementById('nextBtn').click();
        await sleep(110);
      }
    }""")
    page.wait_for_timeout(300)
    page.click("#againBtn")
    page.wait_for_timeout(300)
    page.click('.game-card[data-game="memory"]')
    page.wait_for_timeout(300)
    # flip one pair open for the screenshot
    page.evaluate("""() => {
      const cards = [...document.querySelectorAll('.mem-card')];
      const a = cards.find(c => c.dataset.kind === 'icon');
      const b = cards.find(c => c.dataset.id === a.dataset.id && c.dataset.kind === 'word');
      a.click(); b.click();
    }""")
    page.wait_for_timeout(400)
    page.screenshot(path=f"{SHOTS}/12_memory.png", full_page=True)
    page.click("#backBtn")
    page.wait_for_timeout(300)
    page.evaluate("startMode('games')")
    page.wait_for_timeout(250)
    page.click('.game-card[data-game="listen"]')
    page.wait_for_timeout(300)
    page.screenshot(path=f"{SHOTS}/13_listen.png", full_page=True)
    page.evaluate(JS_CLICK_CORRECT, 6)
    page.wait_for_timeout(300)

    # quiz
    page.evaluate("startMode('quiz')")
    page.wait_for_timeout(350)
    page.screenshot(path=f"{SHOTS}/14_quiz.png", full_page=True)
    page.evaluate(JS_CLICK_CORRECT, 12)
    page.wait_for_timeout(500)
    page.screenshot(path=f"{SHOTS}/15_results_quiz.png", full_page=True)

    # home stars after everything + overflow check
    page.click("#homeBtn")
    page.wait_for_timeout(400)
    page.screenshot(path=f"{SHOTS}/16_home_stars.png", full_page=True)
    stars = page.inner_text("#homeStars")
    overflow = page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")

    # sm3 series index
    page.goto("file://" + os.path.expanduser("~/workspace/lumistone-apps/sm3/index.html"))
    page.wait_for_timeout(400)
    page.screenshot(path=f"{SHOTS}/17_sm3_index.png", full_page=True)
    b.close()

print("home stars:", stars, "/ 53")
print("horizontal overflow px:", overflow)
print("page errors:", errors)
assert not errors, errors[:3]
assert overflow <= 0, overflow
print("OK screenshots in", SHOTS)
