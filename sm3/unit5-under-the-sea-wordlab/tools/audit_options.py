# -*- coding: utf-8 -*-
"""Option-position audit for SM3 Unit 5 'Under the sea' (one-round-at-a-time modes).
Fresh page load x20; each load clicks through vocab check, workshop,
story, games (scramble/memory/listen) and quiz, recording the DISPLAY
position of the correct answer per question type. Options/tiles/cards are
Fisher-Yates shuffled at every render and judged by identity, so positions
must be uniform. Saves tools/option_position_verification.json."""
import json, os, sys
from playwright.sync_api import sync_playwright

APP = os.path.expanduser("~/workspace/lumistone-apps/sm3/unit5-under-the-sea")
URL = "file://" + os.path.join(APP, "index.html")
LOADS = 20

JS = r"""
async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const out = [];
  const rec = (kind, pos, n) => out.push([kind, pos, n]);
  const posOf = (sel, correctSel) => {
    const els = [...document.querySelectorAll(sel)];
    const i = els.findIndex(e => e.matches(correctSel));
    return [i, els.length];
  };
  async function clickNext(){ await sleep(60); document.getElementById('nextBtn').click(); await sleep(90); }
  async function choiceRounds(kind, rounds, sel){
    for(let r=0;r<rounds;r++){
      const [i,n] = posOf(sel, '[data-correct="1"]');
      rec(kind, i, n);
      document.querySelector(sel + '[data-correct="1"]').click();
      await sleep(60);
      await clickNext();
    }
  }
  // vocab check (6 x 4 picture cards)
  startMode('vocab'); await sleep(120);
  document.getElementById('vocabCheckBtn').click(); await sleep(120);
  await choiceRounds('vocab_check', 6, '.listen-card');
  // workshop (14: builders + spelling)
  startMode('workshop'); await sleep(120);
  for(let r=0;r<14;r++){
    if(document.querySelector('#tilePool .tile')){
      const [i,n] = posOf('#tilePool .tile', '[data-next="1"]');
      rec('workshop_builder_first_tile_of_' + n, i, n);
      let guard = 0;
      while(guard++ < 40){
        const nx = document.querySelector('#tilePool .tile[data-next="1"]');
        if(!nx) break;
        nx.click(); await sleep(40);
      }
    }else{
      const [i,n] = posOf('.opt', '[data-correct="1"]');
      rec('workshop_spelling', i, n);
      document.querySelector('.opt[data-correct="1"]').click(); await sleep(60);
    }
    await clickNext();
  }
  // story (6 x 3)
  startMode('story'); await sleep(150);
  await choiceRounds('story', 6, '.opt');
  // games: scramble first-letter tile position (6 rounds)
  startMode('games'); await sleep(120);
  document.querySelector('.game-card[data-game="scramble"]').click(); await sleep(120);
  for(let r=0;r<6;r++){
    const target = document.querySelector('#scrDone span').textContent.toLowerCase();
    const tiles = [...document.querySelectorAll('.scr-tile')];
    rec('scramble_first_letter_of_' + tiles.length,
        tiles.findIndex(t => t.dataset.letter === target[0]), tiles.length);
    for(const ch of target){
      document.querySelector(`.scr-tile[data-letter="${ch}"]:not(.used)`).click();
      await sleep(40);
    }
    await clickNext();
  }
  // games: memory — display position of the 'anchor' word card (12 slots)
  document.getElementById('againBtn').click(); await sleep(150);
  document.querySelector('.game-card[data-game="memory"]').click(); await sleep(120);
  const cards = [...document.querySelectorAll('.mem-card')];
  rec('memory_anchor_word_card', cards.findIndex(c => c.dataset.id==='anchor' && c.dataset.kind==='word'), cards.length);
  document.getElementById('backBtn').click(); await sleep(120);
  // games: listen (6 x 4)
  startMode('games'); await sleep(120);
  document.querySelector('.game-card[data-game="listen"]').click(); await sleep(120);
  await choiceRounds('games_listen', 6, '.listen-card');
  // quiz (12 x 3)
  startMode('quiz'); await sleep(120);
  await choiceRounds('quiz', 12, '.opt');
  // replay quiz in the SAME load: options must be reshuffled
  startMode('quiz'); await sleep(120);
  await choiceRounds('quiz_replay', 12, '.opt');
  return out;
}
"""

counts = {}
def record(kind, pos, n_opts):
    c = counts.setdefault(kind, {"n_options": n_opts, "positions": {}, "samples": 0})
    assert c["n_options"] == n_opts, (kind, n_opts, c)
    c["positions"][str(pos)] = c["positions"].get(str(pos), 0) + 1
    c["samples"] += 1

with sync_playwright() as pw:
    b = pw.chromium.launch(
        executable_path=os.path.expanduser("~/workspace/sm2_demo/browser/chrome-linux64/chrome"),
        args=["--no-sandbox", "--autoplay-policy=no-user-gesture-required"])
    page = b.new_page(viewport={"width": 390, "height": 844})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    replay_diff = 0
    for load in range(LOADS):
        page.goto(URL)
        page.wait_for_timeout(350)
        rows = page.evaluate(JS)
        for kind, pos, n in rows:
            record(kind, pos, n)
        q1 = [pos for kind, pos, n in rows if kind == "quiz"]
        q2 = [pos for kind, pos, n in rows if kind == "quiz_replay"]
        if q1 != q2:
            replay_diff += 1
        print("load", load + 1, "done", flush=True)
    b.close()

assert not errors, errors[:3]
for kind, v in counts.items():
    exp = v["samples"] / v["n_options"]
    v["expected_per_position"] = round(exp, 1)
    v["max_deviation_ratio"] = round(
        max(abs(v["positions"].get(str(i), 0) - exp) for i in range(v["n_options"])) / exp, 3)
    # chi-square vs uniform
    v["chi2"] = round(sum((v["positions"].get(str(i), 0) - exp) ** 2 / exp
                          for i in range(v["n_options"])), 2)
    v["df"] = v["n_options"] - 1

out = {"loads": LOADS,
       "reshuffle_on_replay": {"quiz_replay_sequence_differs_in_loads": replay_diff,
                               "of_loads": LOADS},
       "method": "Playwright fresh load x20, click through every mode; correct-answer display position per round, aggregated by type. Fisher-Yates shuffle at every render, judged by option identity.",
       "types": counts}
json.dump(out, open(os.path.join(APP, "tools/option_position_verification.json"), "w"),
          indent=1, ensure_ascii=False)
for kind, v in sorted(counts.items()):
    print(kind, "n_opts", v["n_options"], "samples", v["samples"],
          "positions", [v["positions"].get(str(i), 0) for i in range(v["n_options"])],
          "expected", v["expected_per_position"], "chi2", v["chi2"], "df", v["df"])
print("reshuffle on replay: quiz position sequence differed in",
      replay_diff, "of", LOADS, "loads")
print("saved tools/option_position_verification.json")
