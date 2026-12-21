# -*- coding: utf-8 -*-
"""Build index.html for SM3 Unit 6 'Gadgets' app from content.py (single source of truth).
Cloned from SM2 Unit 7 (newest architecture: static mode cards, diagnostic
banner, inline onclick, branding, speaker capture-phase intercept,
Fisher-Yates shuffle) with SM3 Unit 1 visual style; only content changes."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import (TASKS, TIME, ACTIONS, PHONICS, TIME_BUILDER,
                     ADVERB_BUILDER, SPELLING, STORY, VOCAB_CHECK, SCRAMBLE,
                     MEMORY_TASKS, LISTEN_GAME, QUIZ, LETTERS, tiles_of,
                     word_audio_id)

APP = os.path.expanduser("~/workspace/lumistone-apps/sm3/unit6-gadgets")

def builder_data(items, prefix):
    out = []
    for i, b in enumerate(items):
        tiles = tiles_of(b["sent"])
        wa = [word_audio_id(t) if t not in ".,!?" else None for t in tiles]
        dist = {"tile": b["distractor"], "audio": word_audio_id(b["distractor"])}
        item = {"pic": b.get("pic"), "clue": b.get("clue"), "sent": b["sent"],
                "tiles": tiles, "wordAudio": wa, "audio": f"{prefix}_{i}",
                "distractor": dist}
        if b.get("clue"):
            item["clueAudio"] = f"clue_{i}"
        out.append(item)
    return out

DATA = {
    "tasks": TASKS, "time": TIME, "actions": ACTIONS,
    "phonics": PHONICS,
    "timeBuilder": builder_data(TIME_BUILDER, "tm"),
    "adverbBuilder": builder_data(ADVERB_BUILDER, "av"),
    "spelling": SPELLING, "story": STORY, "vocabCheck": VOCAB_CHECK,
    "scramble": SCRAMBLE, "memoryTasks": MEMORY_TASKS,
    "listenGame": LISTEN_GAME, "quiz": QUIZ, "letters": LETTERS,
}

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<title>Super Minds 3 · Unit 6 — Gadgets</title>
<style>
:root{
  --ink:#26324D; --coral:#FF6B6B; --teal:#2EC4B6; --yellow:#FFC93C;
  --purple:#7B61C9; --blue:#4EA8FF; --green:#5BCB77; --pink:#FF8FAB;
  --card:#FFFFFF; --soft:#F2F7FF; --radius:22px;
  --shadow:0 6px 0 rgba(38,50,77,.10), 0 14px 28px rgba(38,50,77,.12);
}
*{box-sizing:border-box; -webkit-tap-highlight-color:transparent;}
html,body{margin:0;padding:0;}
body{
  font-family:"Baloo 2","Comic Sans MS","Chalkboard SE","Segoe UI Rounded",system-ui,-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;
  color:var(--ink);
  background:radial-gradient(420px 300px at 110% -60px, rgba(255,201,60,.55), rgba(255,201,60,0) 70%),radial-gradient(380px 280px at -80px 320px, rgba(78,168,255,.35), rgba(78,168,255,0) 70%),linear-gradient(180deg,#FFF3D6 0%,#FFF9EE 45%,#FFF6E3 100%);
  min-height:100vh;
}
#app{max-width:480px;margin:0 auto;padding:14px 14px 34px;position:relative;}
.screen{display:none;}
.screen.active{display:block;animation:fadeIn .35s ease;}
@keyframes fadeIn{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
@keyframes shake{0%,100%{transform:translateX(0)}20%{transform:translateX(-7px)}40%{transform:translateX(7px)}60%{transform:translateX(-5px)}80%{transform:translateX(5px)}}
@keyframes pop{0%{transform:scale(.4);opacity:0}70%{transform:scale(1.15)}100%{transform:scale(1);opacity:1}}
@keyframes bounceSoft{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}
@keyframes pulseHint{0%,100%{box-shadow:0 0 0 0 rgba(255,201,60,0)}50%{box-shadow:0 0 0 8px rgba(255,201,60,.45)}}
@keyframes starPop{0%{transform:scale(0) rotate(-30deg);opacity:0}70%{transform:scale(1.3) rotate(8deg)}100%{transform:scale(1) rotate(0);opacity:1}}
@keyframes fallDown{0%{transform:translateY(-10vh) rotate(0)}100%{transform:translateY(105vh) rotate(720deg)}}
@keyframes flipIn{from{transform:rotateY(90deg)}to{transform:rotateY(0)}}
.shake{animation:shake .45s ease;}
.pop{animation:pop .4s ease both;}
.btn{
  border:none;cursor:pointer;font-family:inherit;font-weight:800;color:#fff;
  background:var(--coral);border-radius:999px;padding:14px 26px;font-size:19px;
  box-shadow:0 5px 0 rgba(0,0,0,.15);transition:transform .08s, box-shadow .08s;
}
.btn:active{transform:translateY(3px);box-shadow:0 2px 0 rgba(0,0,0,.15);}
.btn.teal{background:var(--teal);} .btn.purple{background:var(--purple);}
.btn.ghost{background:#fff;color:var(--ink);box-shadow:0 5px 0 rgba(38,50,77,.12);}
.btn.small{padding:10px 18px;font-size:16px;}
.spk{
  flex:0 0 auto;width:46px;height:46px;border-radius:50%;border:none;cursor:pointer;
  background:var(--yellow);display:inline-flex;align-items:center;justify-content:center;
  box-shadow:0 4px 0 rgba(0,0,0,.15);transition:transform .08s;
}
.spk:active{transform:translateY(2px);}
.spk svg{width:26px;height:26px;fill:#fff;}
.spk.small{width:36px;height:36px;} .spk.small svg{width:20px;height:20px;}
.spk.playing{background:var(--teal);animation:bounceSoft .5s ease infinite;}
.chip{
  display:inline-flex;align-items:center;gap:6px;background:#fff;border-radius:999px;
  padding:7px 14px;font-weight:800;font-size:16px;box-shadow:var(--shadow);
}
.chip svg{width:20px;height:20px;}
.home-top{text-align:center;padding-top:8px;}
.home-sub{font-size:15px;font-weight:800;letter-spacing:2px;color:var(--purple);margin-top:4px;}
.home-title{font-size:42px;font-weight:900;margin:2px 0 0;line-height:1.08;}
.home-title .hl{color:var(--coral);}
.home-cn{font-size:16px;color:#6B7A99;font-weight:700;margin-top:4px;}
.stars-row{display:flex;justify-content:center;margin:14px 0 18px;}
.mode-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px;}
.mode-card{
  background:var(--card);border-radius:var(--radius);box-shadow:var(--shadow);
  padding:16px 12px 14px;text-align:center;cursor:pointer;position:relative;
  border:3px solid transparent;transition:transform .1s;
}
.mode-card:active{transform:scale(.97);}
.mode-card.wide{grid-column:1 / -1;}
.mode-card .m-icon{width:74px;height:74px;margin:0 auto 8px;border-radius:20px;display:flex;align-items:center;justify-content:center;}
.mode-card .m-icon svg{width:52px;height:52px;}
.mode-card h3{margin:0;font-size:19px;font-weight:900;line-height:1.15;}
.mode-card .m-cn{font-size:14px;color:#7A88A6;font-weight:700;margin-top:3px;}
.mode-card .m-stars{margin-top:8px;font-size:14px;font-weight:800;color:#B07D10;display:flex;align-items:center;justify-content:center;gap:4px;}
.mode-card .m-stars svg{width:16px;height:16px;}
.mode-card .spk{position:absolute;top:8px;right:8px;}
.home-foot{text-align:center;color:#93A3C0;font-size:13px;font-weight:700;margin-top:22px;line-height:1.7;}
.home-foot .slogan{color:#B07D10;font-size:14px;}
.game-head{display:flex;align-items:center;gap:10px;margin-bottom:10px;}
.back-btn{
  border:none;background:#fff;border-radius:999px;padding:9px 16px;font-family:inherit;
  font-weight:800;font-size:16px;color:var(--ink);box-shadow:var(--shadow);cursor:pointer;
}
.game-title{font-size:20px;font-weight:900;flex:1;text-align:center;}
.progress-wrap{margin:6px 2px 14px;}
.progress-bar{height:14px;background:#fff;border-radius:999px;box-shadow:inset 0 2px 5px rgba(38,50,77,.12);overflow:hidden;}
.progress-fill{height:100%;width:0;background:linear-gradient(90deg,var(--teal),var(--green));border-radius:999px;transition:width .45s ease;}
.progress-meta{display:flex;justify-content:space-between;font-size:14px;font-weight:800;color:#6B7A99;margin-top:5px;}
.panel{background:var(--card);border-radius:var(--radius);box-shadow:var(--shadow);padding:16px;}
.q-row{display:flex;align-items:center;gap:10px;}
.q-text{font-size:23px;font-weight:900;line-height:1.25;}
.feedback{min-height:34px;text-align:center;font-size:20px;font-weight:900;margin:12px 0 4px;}
.feedback.good{color:#2E9E4F;} .feedback.bad{color:var(--coral);}
.next-row{display:flex;justify-content:center;margin-top:14px;min-height:54px;}
.tabs{display:flex;gap:8px;margin-bottom:14px;flex-wrap:wrap;}
.tab{
  flex:1;border:none;cursor:pointer;font-family:inherit;font-weight:900;font-size:14px;
  background:#fff;color:#6B7A99;border-radius:999px;padding:10px 6px;box-shadow:var(--shadow);
  min-width:70px;
}
.tab.on{background:var(--purple);color:#fff;}
.vocab-grid{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;}
.vocab-card{
  background:#fff;border-radius:18px;box-shadow:var(--shadow);padding:12px 6px 10px;
  text-align:center;cursor:pointer;position:relative;border:3px solid transparent;transition:transform .1s;
}
.vocab-card:active{transform:scale(.96);}
.vocab-card.on{border-color:var(--teal);background:#EFFBFA;}
.vocab-card .v-icon{width:64px;height:64px;margin:0 auto;display:flex;align-items:center;justify-content:center;}
.vocab-card .v-icon svg{width:58px;height:58px;}
.vocab-card .v-word{font-size:16px;font-weight:900;margin-top:4px;line-height:1.15;}
.vocab-card .v-cn{font-size:12px;color:#93A3C0;font-weight:700;}
.vocab-card .v-check{
  position:absolute;top:6px;right:6px;width:24px;height:24px;border-radius:50%;
  background:var(--green);color:#fff;font-weight:900;font-size:14px;display:none;
  align-items:center;justify-content:center;
}
.vocab-card.seen .v-check{display:flex;}
.vocab-detail{
  margin-top:14px;background:var(--soft);border-radius:18px;padding:14px;text-align:center;
}
.vocab-detail .d-icon{width:110px;height:110px;margin:0 auto;}
.vocab-detail .d-icon svg{width:100%;height:100%;}
.vocab-detail .d-word{font-size:28px;font-weight:900;margin-top:4px;display:flex;gap:10px;align-items:center;justify-content:center;}
.vocab-detail .d-cn{font-size:15px;color:#6B7A99;font-weight:800;}
.vocab-detail .d-ex{
  margin-top:10px;background:#fff;border-radius:14px;padding:10px 12px;font-size:18px;font-weight:800;
  display:flex;gap:10px;align-items:center;justify-content:center;
}
.letter-grid{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;}
.letter-tile{
  border:none;cursor:pointer;font-family:inherit;background:#fff;border-radius:16px;
  box-shadow:var(--shadow);padding:12px 0;font-size:26px;font-weight:900;color:var(--purple);
  transition:transform .08s;
}
.letter-tile:active{transform:scale(.94);}
.letter-tile.on{background:var(--yellow);color:#5a3d00;}
.letter-note{margin-top:12px;text-align:center;font-size:18px;font-weight:900;min-height:26px;}
.bld-pic{display:flex;align-items:center;justify-content:center;gap:14px;background:var(--soft);border-radius:18px;padding:12px;min-height:140px;}
.bld-pic .picbox{width:118px;height:118px;}
.bld-pic .picbox svg{width:100%;height:100%;}
.bld-phase{font-size:15px;font-weight:900;color:var(--purple);letter-spacing:1px;text-align:center;margin:14px 0 8px;}
.sent-line{
  min-height:64px;border:3px dashed #C9D8F2;border-radius:16px;padding:9px;
  display:flex;flex-wrap:wrap;gap:8px;align-items:center;background:#FBFDFF;
}
.sent-line .placeholder{color:#A9BAD6;font-weight:800;font-size:16px;margin:auto;}
.tile{
  border:none;cursor:pointer;font-family:inherit;font-weight:900;font-size:20px;color:var(--ink);
  background:#fff;border-radius:14px;padding:11px 16px;box-shadow:0 4px 0 rgba(38,50,77,.14);
  transition:transform .08s, background .15s;
}
.tile:active{transform:translateY(2px);}
.tile.placed{background:var(--teal);color:#fff;box-shadow:0 4px 0 rgba(0,0,0,.12);animation:pop .3s ease;cursor:default;}
.tile.used{visibility:hidden;}
.tile-pool{display:flex;flex-wrap:wrap;gap:9px;justify-content:center;margin-top:14px;min-height:56px;}
.bld-done{
  display:none;align-items:center;gap:10px;justify-content:center;margin-top:12px;
  background:#EFFBEF;border-radius:14px;padding:10px 12px;font-size:19px;font-weight:900;color:#2E7D46;
}
.bld-done.show{display:flex;animation:pop .35s ease;}
.opt-list{display:flex;flex-direction:column;gap:10px;margin-top:14px;}
.opt{
  display:flex;align-items:center;gap:10px;background:#fff;border:3px solid transparent;
  border-radius:16px;box-shadow:var(--shadow);padding:13px 14px;cursor:pointer;
  font-size:19px;font-weight:900;transition:transform .1s, opacity .2s;
}
.opt:active{transform:scale(.98);}
.opt .o-text{flex:1;}
.opt.wrong{opacity:.38;pointer-events:none;}
.opt.right{border-color:var(--green);background:#EFFBEF;}
.rule-box{
  display:none;margin-top:12px;background:#FFF6E3;border-radius:14px;padding:11px 14px;
  font-size:17px;font-weight:800;color:#8A5A00;text-align:center;
}
.rule-box.show{display:block;animation:pop .35s ease;}
.story-scene{background:var(--soft);border-radius:18px;padding:14px;display:flex;justify-content:center;}
.story-scene svg{width:210px;height:150px;}
.story-title{text-align:center;font-size:22px;font-weight:900;margin:12px 0 8px;}
.story-line{
  display:flex;align-items:center;gap:10px;background:#FBFDFF;border-radius:14px;
  padding:10px 12px;margin-top:8px;font-size:18px;font-weight:800;line-height:1.35;
}
.story-line .s-text{flex:1;}
.listen-top{display:flex;flex-direction:column;align-items:center;gap:8px;padding:6px 0 4px;}
.listen-big{
  width:104px;height:104px;border-radius:50%;border:none;cursor:pointer;background:var(--purple);
  display:flex;align-items:center;justify-content:center;box-shadow:0 6px 0 rgba(0,0,0,.16);
  transition:transform .08s;
}
.listen-big:active{transform:translateY(3px);}
.listen-big svg{width:56px;height:56px;fill:#fff;}
.listen-big.playing{animation:bounceSoft .5s ease infinite;background:var(--teal);}
.listen-hint{font-size:17px;font-weight:800;color:#6B7A99;text-align:center;}
.listen-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:14px;}
.listen-card{
  background:#fff;border-radius:18px;box-shadow:var(--shadow);padding:14px 8px 10px;
  text-align:center;cursor:pointer;border:3px solid transparent;transition:transform .1s, opacity .2s;
}
.listen-card:active{transform:scale(.96);}
.listen-card .lc-icon{width:104px;height:104px;margin:0 auto;display:flex;align-items:center;justify-content:center;}
.listen-card .lc-icon svg{width:96px;height:96px;}
.listen-card .lc-letter{font-size:64px;font-weight:900;color:var(--purple);line-height:104px;}
.listen-card .l-word{font-size:19px;font-weight:900;margin-top:4px;min-height:24px;visibility:hidden;}
.listen-card.show-word .l-word{visibility:visible;}
.listen-card.wrong{opacity:.38;pointer-events:none;}
.listen-card.right{border-color:var(--green);background:#EFFBEF;}
.scr-stage{text-align:center;}
.scr-icon{width:120px;height:120px;margin:0 auto;}
.scr-icon svg{width:100%;height:100%;}
.scr-slots{display:flex;gap:7px;justify-content:center;margin:16px 0 6px;flex-wrap:wrap;}
.scr-slot{
  width:44px;height:54px;border-radius:12px;border:3px dashed #C9D8F2;background:#FBFDFF;
  display:flex;align-items:center;justify-content:center;font-size:26px;font-weight:900;color:var(--teal);
}
.scr-slot.filled{border-style:solid;border-color:var(--teal);background:#EFFBFA;animation:pop .3s ease;}
.scr-pool{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-top:14px;}
.scr-tile{
  width:52px;height:60px;border:none;cursor:pointer;font-family:inherit;background:#fff;
  border-radius:14px;box-shadow:0 4px 0 rgba(38,50,77,.14);font-size:26px;font-weight:900;color:var(--ink);
}
.scr-tile:active{transform:translateY(2px);}
.scr-tile.used{visibility:hidden;}
.mem-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:6px;}
.mem-card{
  aspect-ratio:3/4;border-radius:16px;cursor:pointer;position:relative;
  display:flex;align-items:center;justify-content:center;text-align:center;
  background:linear-gradient(160deg,#7B61C9,#4EA8FF);box-shadow:var(--shadow);
  border:3px solid transparent;transition:transform .12s;overflow:hidden;
}
.mem-card:active{transform:scale(.96);}
.mem-card .mem-q{font-size:34px;font-weight:900;color:#fff;}
.mem-card .mem-face{display:none;flex-direction:column;align-items:center;justify-content:center;padding:6px;width:100%;height:100%;background:#fff;}
.mem-card.open .mem-face{display:flex;animation:flipIn .3s ease;}
.mem-card.open .mem-q{display:none;}
.mem-card.matched{border-color:var(--green);pointer-events:none;}
.mem-card.matched .mem-face{background:#EFFBEF;}
.mem-face svg{width:54px;height:54px;}
.mem-face .mem-word{font-size:16px;font-weight:900;margin-top:3px;}
.mem-moves{text-align:center;font-size:17px;font-weight:900;color:#6B7A99;margin-bottom:8px;}
.game-menu{display:flex;flex-direction:column;gap:12px;}
.game-card{
  display:flex;align-items:center;gap:14px;background:#fff;border-radius:18px;box-shadow:var(--shadow);
  padding:14px;cursor:pointer;position:relative;border:3px solid transparent;
}
.game-card:active{transform:scale(.98);}
.game-card .g-icon{width:66px;height:66px;border-radius:18px;display:flex;align-items:center;justify-content:center;flex:0 0 auto;}
.game-card .g-icon svg{width:46px;height:46px;}
.game-card h3{margin:0;font-size:20px;font-weight:900;}
.game-card .g-cn{font-size:14px;color:#7A88A6;font-weight:700;}
.game-card .g-stars{margin-left:auto;font-size:15px;font-weight:800;color:#B07D10;display:flex;align-items:center;gap:4px;}
.game-card .g-stars svg{width:17px;height:17px;}
.results{text-align:center;padding-top:26px;}
.res-stars{display:flex;justify-content:center;gap:6px;flex-wrap:wrap;margin:14px 0 6px;min-height:54px;}
.res-stars svg{width:40px;height:40px;animation:starPop .5s ease both;}
.res-title{font-size:34px;font-weight:900;margin:4px 0;}
.res-score{font-size:21px;font-weight:800;color:#6B7A99;}
.res-cn{font-size:17px;font-weight:800;color:var(--coral);margin-top:6px;}
.res-btns{display:flex;gap:12px;justify-content:center;margin-top:26px;flex-wrap:wrap;}
.confetti{position:fixed;top:0;left:0;width:100%;height:100%;pointer-events:none;overflow:hidden;z-index:50;}
.confetti i{position:absolute;top:-4vh;display:block;animation:fallDown linear both;}
.brand{display:flex;align-items:center;justify-content:center;gap:10px;font-weight:900;font-size:19px;color:var(--ink);}
.brand img{width:46px;height:46px;border-radius:50%;object-fit:cover;}
.mascot-hero{width:150px;height:150px;margin:2px auto 0;cursor:pointer;animation:bounceSoft 3.2s ease-in-out infinite;}
.mascot-hero img{width:100%;height:100%;border-radius:50%;object-fit:cover;box-shadow:var(--shadow);}
.finish{margin-top:30px;text-align:center;color:#6B7A99;font-weight:800;font-size:15px;line-height:1.7;}
.finish img{width:72px;height:72px;border-radius:50%;object-fit:cover;}
.finish p{margin:2px 0;}
.site-foot{text-align:center;color:#93A3C0;font-size:14px;font-weight:800;margin:6px auto 26px;line-height:1.7;max-width:480px;padding:0 14px;}
.site-foot img{width:56px;height:56px;border-radius:50%;object-fit:cover;}
.site-foot p{margin:2px 0;}
.bld-clue{font-size:26px;font-weight:900;text-align:center;}
.quiz-pic{display:flex;justify-content:center;background:var(--soft);border-radius:18px;padding:10px;margin-bottom:12px;}
.quiz-pic .picbox{width:118px;height:118px;}
.quiz-pic .picbox svg{width:100%;height:100%;}
.pat-chip{display:inline-block;background:#FFF3D6;color:#8A5A00;border-radius:999px;padding:3px 14px;font-weight:900;font-size:17px;}
.diag-banner{max-width:560px;margin:0 auto 16px;padding:12px 18px;border-radius:16px;background:#FFF3D6;border:2px dashed #E8A90C;color:#8A5A00;font-weight:800;font-size:15px;line-height:1.6;text-align:center;word-break:break-word;}
.diag-banner.err{background:#FFE3E3;border-color:#FF6B6B;color:#B3261E;}
</style>
</head>
<body>
<div id="app">
  <section id="screen-home" class="screen active">
    <div class="home-top">
      <div class="brand"><img src="assets/mascot.png" alt="LumiStone mascot"><span>LumiStone 光石语言学苑</span></div>
      <div class="mascot-hero" id="mascotBtn" title="Tap me!"><img src="assets/mascot.png" alt="LumiStone mascot"></div>
      <div class="home-sub">SUPER MINDS 3 · UNIT 6</div>
      <h1 class="home-title"><span class="hl">Gadgets</span></h1>
      <div class="home-cn" style="font-size:15px">电子小玩意 · Which gadget is the most interesting? <button class="spk small" data-audio="q_big" aria-label="Listen" style="vertical-align:middle"><svg viewBox="0 0 24 24"><path d="M3 9v6h4l6 5V4L7 9H3z"/><path d="M16 8.5a5 5 0 010 7M18.5 6a8.5 8.5 0 010 12" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/></svg></button></div>
      <div class="stars-row">
        <span class="chip"><span id="homeStarIcon"><svg viewBox="0 0 24 24"><path fill="#FFC93C" stroke="#E8A90C" stroke-width="1.4" d="M12 2.2l2.9 6.2 6.8.8-5 4.7 1.3 6.7L12 17.3l-6 3.3 1.3-6.7-5-4.7 6.8-.8z"/></svg></span><span id="homeStars">0</span>&nbsp;/ 53 stars</span>
      </div>
    </div>
    <div class="diag-banner" id="diagBanner">正在加载训练程序…如果长时间看到这行字，请截图发给老师。</div>
    <div class="mode-grid" id="modeGrid">
      <div class="mode-card" data-mode="vocab" onclick="if(event.target.closest&&event.target.closest('[data-audio]'))return;if(window.startMode)window.startMode('vocab')">
        <button class="spk small" data-audio="mode_vocab" aria-label="Listen"><svg viewBox="0 0 24 24"><path d="M3 9v6h4l6 5V4L7 9H3z"/><path d="M16 8.5a5 5 0 010 7M18.5 6a8.5 8.5 0 010 12" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/></svg></button>
        <div class="m-icon" style="background:#E3F0FF"><svg viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="16" rx="3" fill="#4EA8FF"/><text x="12" y="16.5" font-size="10" font-weight="bold" fill="#fff" text-anchor="middle">A</text></svg></div>
        <h3>Word Explorer</h3>
        <div class="m-cn">词汇点读</div>
        <div class="m-stars"><svg viewBox="0 0 24 24"><path fill="#FFC93C" stroke="#E8A90C" stroke-width="1.4" d="M12 2.2l2.9 6.2 6.8.8-5 4.7 1.3 6.7L12 17.3l-6 3.3 1.3-6.7-5-4.7 6.8-.8z"/></svg> 0 / 6</div>
      </div>
      <div class="mode-card" data-mode="workshop" onclick="if(event.target.closest&&event.target.closest('[data-audio]'))return;if(window.startMode)window.startMode('workshop')">
        <button class="spk small" data-audio="mode_workshop" aria-label="Listen"><svg viewBox="0 0 24 24"><path d="M3 9v6h4l6 5V4L7 9H3z"/><path d="M16 8.5a5 5 0 010 7M18.5 6a8.5 8.5 0 010 12" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/></svg></button>
        <div class="m-icon" style="background:#E3F6F3"><svg viewBox="0 0 24 24"><rect x="3" y="13" width="8" height="8" rx="2" fill="#FF6B6B"/><rect x="13" y="13" width="8" height="8" rx="2" fill="#2EC4B6"/><rect x="8" y="4" width="8" height="8" rx="2" fill="#FFC93C"/><text x="7" y="19.5" font-size="6" font-weight="bold" fill="#fff" text-anchor="middle">A</text><text x="17" y="19.5" font-size="6" font-weight="bold" fill="#fff" text-anchor="middle">B</text><text x="12" y="10.5" font-size="6" font-weight="bold" fill="#fff" text-anchor="middle">C</text></svg></div>
        <h3>Sentence Workshop</h3>
        <div class="m-cn">句型工坊</div>
        <div class="m-stars"><svg viewBox="0 0 24 24"><path fill="#FFC93C" stroke="#E8A90C" stroke-width="1.4" d="M12 2.2l2.9 6.2 6.8.8-5 4.7 1.3 6.7L12 17.3l-6 3.3 1.3-6.7-5-4.7 6.8-.8z"/></svg> 0 / 14</div>
      </div>
      <div class="mode-card" data-mode="story" onclick="if(event.target.closest&&event.target.closest('[data-audio]'))return;if(window.startMode)window.startMode('story')">
        <button class="spk small" data-audio="mode_story" aria-label="Listen"><svg viewBox="0 0 24 24"><path d="M3 9v6h4l6 5V4L7 9H3z"/><path d="M16 8.5a5 5 0 010 7M18.5 6a8.5 8.5 0 010 12" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/></svg></button>
        <div class="m-icon" style="background:#EFE9FF"><svg viewBox="0 0 24 24"><path d="M12 5 Q8 3 4 4 V19 Q8 18 12 20 Q16 18 20 19 V4 Q16 3 12 5Z" fill="#7B61C9"/><path d="M12 5 V20" stroke="#5E48A8" stroke-width="1.6"/><path d="M12 8 l1.2 2.6 2.8.3 -2.1 1.9.6 2.8 -2.5 -1.4 -2.5 1.4.6 -2.8 -2.1 -1.9 2.8 -.3z" fill="#FFC93C"/></svg></div>
        <h3>Story Time</h3>
        <div class="m-cn">故事时间</div>
        <div class="m-stars"><svg viewBox="0 0 24 24"><path fill="#FFC93C" stroke="#E8A90C" stroke-width="1.4" d="M12 2.2l2.9 6.2 6.8.8-5 4.7 1.3 6.7L12 17.3l-6 3.3 1.3-6.7-5-4.7 6.8-.8z"/></svg> 0 / 6</div>
      </div>
      <div class="mode-card" data-mode="games" onclick="if(event.target.closest&&event.target.closest('[data-audio]'))return;if(window.startMode)window.startMode('games')">
        <button class="spk small" data-audio="mode_games" aria-label="Listen"><svg viewBox="0 0 24 24"><path d="M3 9v6h4l6 5V4L7 9H3z"/><path d="M16 8.5a5 5 0 010 7M18.5 6a8.5 8.5 0 010 12" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/></svg></button>
        <div class="m-icon" style="background:#FFE3E3"><svg viewBox="0 0 24 24"><path d="M7 8h10a5 5 0 014.9 6.2c-.4 2-2.4 3-4.2 2.3L15 15H9l-2.7 1.5C4.5 17.2 2.5 16.2 2.1 14.2A5 5 0 017 8z" fill="#FF6B6B"/><path d="M8 10.5v3M6.5 12h3" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/><circle cx="16" cy="11" r="1.3" fill="#FFC93C"/><circle cx="18.2" cy="13.2" r="1.3" fill="#2EC4B6"/></svg></div>
        <h3>Game Zone</h3>
        <div class="m-cn">游戏区</div>
        <div class="m-stars"><svg viewBox="0 0 24 24"><path fill="#FFC93C" stroke="#E8A90C" stroke-width="1.4" d="M12 2.2l2.9 6.2 6.8.8-5 4.7 1.3 6.7L12 17.3l-6 3.3 1.3-6.7-5-4.7 6.8-.8z"/></svg> 0 / 15</div>
      </div>
      <div class="mode-card wide" data-mode="quiz" onclick="if(event.target.closest&&event.target.closest('[data-audio]'))return;if(window.startMode)window.startMode('quiz')">
        <button class="spk small" data-audio="mode_quiz" aria-label="Listen"><svg viewBox="0 0 24 24"><path d="M3 9v6h4l6 5V4L7 9H3z"/><path d="M16 8.5a5 5 0 010 7M18.5 6a8.5 8.5 0 010 12" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/></svg></button>
        <div class="m-icon" style="background:#FFF3D6"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9" fill="#FFC93C"/><path d="M9.5 9.2A2.8 2.8 0 1112 12.6v1.2" stroke="#26324D" stroke-width="2.2" fill="none" stroke-linecap="round"/><circle cx="12" cy="17.2" r="1.5" fill="#26324D"/></svg></div>
        <h3>Challenge Quiz</h3>
        <div class="m-cn">自查挑战</div>
        <div class="m-stars"><svg viewBox="0 0 24 24"><path fill="#FFC93C" stroke="#E8A90C" stroke-width="1.4" d="M12 2.2l2.9 6.2 6.8.8-5 4.7 1.3 6.7L12 17.3l-6 3.3 1.3-6.7-5-4.7 6.8-.8z"/></svg> 0 / 12</div>
      </div>
    </div>
    <div class="home-foot">
      <div class="slogan">语言之中，遇见文化根脉</div>
      <div>Where Language Meets Heritage</div>
      <div>LumiStone 光石语言学苑 · Super Minds 3 Unit 6</div>
    </div>
  </section>

  <section id="screen-game" class="screen">
    <div class="game-head">
      <button class="back-btn" id="backBtn">‹ Home</button>
      <div class="game-title" id="gameTitle">Game</div>
      <span class="chip"><span class="runStarIcon"><svg viewBox="0 0 24 24"><path fill="#FFC93C" stroke="#E8A90C" stroke-width="1.4" d="M12 2.2l2.9 6.2 6.8.8-5 4.7 1.3 6.7L12 17.3l-6 3.3 1.3-6.7-5-4.7 6.8-.8z"/></svg></span><span id="runStars">0</span></span>
    </div>
    <div class="progress-wrap">
      <div class="progress-bar"><div class="progress-fill" id="progFill"></div></div>
      <div class="progress-meta"><span id="progText">1 / 8</span><span id="progMode"></span></div>
    </div>
    <div class="panel" id="gameBody"></div>
    <div class="feedback" id="feedback"></div>
    <div class="next-row"><button class="btn teal" id="nextBtn" style="display:none">Next ›</button></div>
  </section>

  <section id="screen-results" class="screen">
    <div class="results">
      <div class="res-stars" id="resStars"></div>
      <div class="res-title" id="resTitle">Great job!</div>
      <div class="res-score" id="resScore">You got 8 of 8!</div>
      <div class="res-cn" id="resCn">太棒了！</div>
      <div class="res-btns">
        <button class="btn" id="againBtn">Play again</button>
        <button class="btn ghost" id="homeBtn">Home</button>
      </div>
      <div class="finish"><img src="assets/mascot.png" alt="LumiStone mascot">
      <p><b>LumiStone语言学苑出品</b></p><p>语言之中，遇见文化根脉 / Where Language Meets Heritage</p></div>
    </div>
  </section>
</div>
<footer class="site-foot"><img src="assets/mascot.png" alt="LumiStone mascot">
<p><b>LumiStone语言学苑出品</b></p><p>语言之中，遇见文化根脉 / Where Language Meets Heritage</p></footer>
<div class="confetti" id="confetti"></div>
<noscript><p style="padding:16px;text-align:center;font-weight:800">练习需要开启 JavaScript。Please turn on JavaScript to play.</p></noscript>
<script>
(function(){
  function show(msg){
    var b=document.getElementById("diagBanner");
    if(b){ b.className="diag-banner err"; b.style.display="block";
      b.textContent="程序出错了，请截图发给老师："+msg; }
  }
  window.__diagError=show;
  window.onerror=function(msg,src,line,col,err){
    show((err&&err.message)||msg||"unknown error");
    return false;
  };
  window.addEventListener("unhandledrejection",function(e){
    show((e.reason&&e.reason.message)||String(e.reason||"unknown error"));
  });
})();
</script>
<script>
"use strict";
(function(){ var b=document.getElementById("diagBanner"); if(b) b.style.display="none"; })();
const DATA = __DATA__;
__JS__
</script>
</body>
</html>
"""

# ---------------- JS (icons + engine) ----------------
JS = r"""
window.startMode=startMode;
/* ---- inline SVG icons (viewBox 200), SM3 style ---- */
function cloud(x,y,s){
  return `<g transform="translate(${x} ${y}) scale(${s})"><path d="M-38 14 q-16 0 -16 -12 q0 -11 13 -13 q4 -14 20 -14 q15 0 19 12 q14 -2 18 9 q12 3 10 12 q-2 8 -16 6z" fill="#DFF3FF"/></g>`;
}
function sunBall(cx,cy,r){
  return `<circle cx="${cx}" cy="${cy}" r="${r}" fill="#FFC93C"/><path d="M${cx} ${cy-r-12} v-9 M${cx} ${cy+r+12} v9 M${cx-r-12} ${cy} h-9 M${cx+r+12} ${cy} h9 M${cx-r-8} ${cy-r-8} l-7 -7 M${cx+r+8} ${cy+r+8} l7 7 M${cx+r+8} ${cy-r-8} l7 -7 M${cx-r-8} ${cy+r+8} l-7 7" stroke="#FF9F1C" stroke-width="6" stroke-linecap="round"/>`;
}
function kidFigure(x,y,color,lean){
  const dx = lean||0;
  return `<g stroke="${color}" stroke-width="9" stroke-linecap="round" fill="none">
    <path d="M${x} ${y+22} L${x+dx} ${y+62}"/>
    <path d="M${x+dx} ${y+62} L${x-16} ${y+98} M${x+dx} ${y+62} L${x+18} ${y+98}"/>
    <path d="M${x+dx/2} ${y+36} L${x+34} ${y+44} M${x+dx/2} ${y+36} L${x-30} ${y+50}"/>
  </g><circle cx="${x}" cy="${y}" r="17" fill="#FFD9B3"/>`;
}
function appleInner(cx,cy,r,fill){
  return `<path d="M${cx} ${cy-r*0.55} q-4 -${r*0.35} 6 -${r*0.55}" stroke="#96683C" stroke-width="${Math.max(4,r*0.14)}" fill="none" stroke-linecap="round"/>
  <path d="M${cx+4} ${cy-r*0.95} q${r*0.55} -${r*0.3} ${r*0.6} ${r*0.15} q-${r*0.5} ${r*0.35} -${r*0.6} -${r*0.15}z" fill="#2E9E4F"/>
  <path d="M${cx} ${cy-r*0.5} q-${r*0.45} -${r*0.4} -${r*0.85} ${r*0.05} q-${r*0.45} ${r*0.55} ${r*0.1} ${r*1.05} q${r*0.4} ${r*0.4} ${r*0.75} ${r*0.1} q${r*0.35} ${r*0.3} ${r*0.75} -${r*0.1} q${r*0.55} -${r*0.5} ${r*0.1} -${r*1.05} q-${r*0.4} -${r*0.45} -${r*0.85} -${r*0.05}z" fill="${fill}"/>
  <ellipse cx="${cx-r*0.42}" cy="${cy+r*0.05}" rx="${r*0.16}" ry="${r*0.3}" fill="#fff" opacity="0.45" transform="rotate(-18 ${cx-r*0.42} ${cy+r*0.05})"/>`;
}
function cheeseInner(){
  return `<path d="M22 138 L158 62 Q178 52 178 76 V138 Q178 152 164 152 H36 Q22 152 22 138Z" fill="#FFC93C"/>
  <path d="M22 138 L178 138 V152 H36 Q22 152 22 138Z" fill="#E8A90C"/>
  <circle cx="74" cy="122" r="14" fill="#F2B705"/><circle cx="128" cy="104" r="17" fill="#F2B705"/>
  <circle cx="104" cy="136" r="9" fill="#F2B705"/><circle cx="156" cy="128" r="8" fill="#F2B705"/>
  <circle cx="52" cy="140" r="7" fill="#F2B705"/>`;
}
function glassInner(fill,top){
  return `<path d="M58 44 H142 L134 166 Q133 178 121 178 H79 Q67 178 66 166Z" fill="#EAF6FF" stroke="#B9C7DE" stroke-width="6" stroke-linejoin="round"/>
  <path d="M63 ${top} H137 L132 162 Q131 170 122 170 H78 Q69 170 68 162Z" fill="${fill}"/>`;
}
function bowlInner(fill,rim){
  return `<path d="M24 92 H176 Q172 152 128 166 H72 Q28 152 24 92Z" fill="${fill}"/>
  <ellipse cx="100" cy="92" rx="76" ry="17" fill="${rim}"/>
  <path d="M58 176 h84" stroke="#B9C7DE" stroke-width="9" stroke-linecap="round"/>`;
}
function dogInner(x,y,s,ill){
  return `<g transform="translate(${x} ${y}) scale(${s})">
  <ellipse cx="0" cy="34" rx="42" ry="26" fill="#C98A4B"/>
  <circle cx="42" cy="12" r="24" fill="#C98A4B"/>
  <ellipse cx="30" cy="-8" rx="10" ry="18" fill="#96683C" transform="rotate(-18 30 -8)"/>
  <ellipse cx="60" cy="20" rx="15" ry="11" fill="#E8C39A"/>
  <circle cx="72" cy="16" r="5" fill="#26324D"/>
  <circle cx="46" cy="6" r="4.5" fill="#26324D"/>
  ${ill?`<path d="M40 0 l10 10 M50 0 L40 10" stroke="#26324D" stroke-width="4" stroke-linecap="round"/>`:""}
  <path d="M-40 24 q-22 -16 -14 -34" stroke="#C98A4B" stroke-width="11" fill="none" stroke-linecap="round"/>
  <path d="M-24 54 v22 M24 54 v22" stroke="#96683C" stroke-width="11" stroke-linecap="round"/>
  <path d="M28 30 q14 8 28 2" stroke="#FF6B6B" stroke-width="8" fill="none"/></g>`;
}
function treeInner(x,y,s,apples){
  let a="";
  if(apples){ [[-30,-46],[8,-66],[36,-34],[-6,-22],[26,-78]].forEach(p=>{
    a+=`<circle cx="${p[0]}" cy="${p[1]}" r="11" fill="#FFC93C" stroke="#E8A90C" stroke-width="3"/><path d="M${p[0]} ${p[1]-11} q2 -7 8 -8" stroke="#96683C" stroke-width="3.5" fill="none"/>`; }); }
  return `<g transform="translate(${x} ${y}) scale(${s})">
  <path d="M0 90 V-6 M0 30 L-34 -16 M0 18 L34 -26" stroke="#96683C" stroke-width="15" stroke-linecap="round" fill="none"/>
  <circle cx="0" cy="-52" r="46" fill="#2E9E4F"/><circle cx="-40" cy="-24" r="32" fill="#5BCB77"/>
  <circle cx="42" cy="-28" r="34" fill="#5BCB77"/>${a}</g>`;
}
function basketInner(x,y,s){
  return `<g transform="translate(${x} ${y}) scale(${s})">
  <path d="M-44 6 Q0 -52 44 6" stroke="#96683C" stroke-width="9" fill="none"/>
  <path d="M-52 4 H52 L42 58 Q41 68 31 68 H-31 Q-41 68 -42 58Z" fill="#D9A05B"/>
  <path d="M-52 4 H52 L49 22 H-49Z" fill="#B97F3C"/>
  <path d="M-30 24 L-26 66 M0 24 V68 M30 24 L26 66" stroke="#B97F3C" stroke-width="6"/>
  <circle cx="-22" cy="-4" r="13" fill="#FF6B6B"/><circle cx="8" cy="-10" r="14" fill="#FFC93C"/>
  <circle cx="32" cy="-2" r="12" fill="#5BCB77"/></g>`;
}
function clockInner(hx,hy,mx,my){
  return `<circle cx="100" cy="100" r="84" fill="#FFFFFF" stroke="#FF9F1C" stroke-width="12"/>
  <circle cx="100" cy="34" r="7" fill="#26324D"/><circle cx="166" cy="100" r="7" fill="#26324D"/>
  <circle cx="100" cy="166" r="7" fill="#26324D"/><circle cx="34" cy="100" r="7" fill="#26324D"/>
  <circle cx="133" cy="43" r="4.5" fill="#B9C7DE"/><circle cx="157" cy="67" r="4.5" fill="#B9C7DE"/>
  <circle cx="157" cy="133" r="4.5" fill="#B9C7DE"/><circle cx="133" cy="157" r="4.5" fill="#B9C7DE"/>
  <circle cx="67" cy="157" r="4.5" fill="#B9C7DE"/><circle cx="43" cy="133" r="4.5" fill="#B9C7DE"/>
  <circle cx="43" cy="67" r="4.5" fill="#B9C7DE"/><circle cx="67" cy="43" r="4.5" fill="#B9C7DE"/>
  <path d="M100 100 L${hx} ${hy}" stroke="#26324D" stroke-width="13" stroke-linecap="round"/>
  <path d="M100 100 L${mx} ${my}" stroke="#FF6B6B" stroke-width="9" stroke-linecap="round"/>
  <circle cx="100" cy="100" r="10" fill="#26324D"/>`;
}
const SVG = {
  star: '<svg viewBox="0 0 24 24"><path fill="#FFC93C" stroke="#E8A90C" stroke-width="1.4" d="M12 2.2l2.9 6.2 6.8.8-5 4.7 1.3 6.7L12 17.3l-6 3.3 1.3-6.7-5-4.7 6.8-.8z"/></svg>',
  starGrey: '<svg viewBox="0 0 24 24"><path fill="#DCE5F2" stroke="#B9C7DE" stroke-width="1.4" d="M12 2.2l2.9 6.2 6.8.8-5 4.7 1.3 6.7L12 17.3l-6 3.3 1.3-6.7-5-4.7 6.8-.8z"/></svg>',
  spk: '<svg viewBox="0 0 24 24"><path d="M3 9v6h4l6 5V4L7 9H3z"/><path d="M16 8.5a5 5 0 010 7M18.5 6a8.5 8.5 0 010 12" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/></svg>',
  gd_lift: `<svg viewBox="0 0 200 200"><rect width="200" height="200" rx="24" fill="#E3F0FF"/><rect x="46" y="22" width="108" height="156" rx="10" fill="#B9C7DE"/><rect x="56" y="34" width="40" height="132" fill="#EAF2FA"/><rect x="104" y="34" width="40" height="132" fill="#DCE5F2"/><path d="M76 58 l-12 16 h24z" fill="#2E9E4F"/><path d="M124 142 l12 -16 h-24z" fill="#FF6B6B"/><circle cx="100" cy="100" r="7" fill="#FFC93C"/></svg>`,
  gd_walkietalkie: `<svg viewBox="0 0 200 200"><rect width="200" height="200" rx="24" fill="#EFE9FF"/><path d="M76 62 L52 14" stroke="#26324D" stroke-width="10" stroke-linecap="round"/><circle cx="50" cy="12" r="8" fill="#FF6B6B"/><rect x="62" y="58" width="76" height="122" rx="16" fill="#26324D"/><rect x="76" y="74" width="48" height="34" rx="7" fill="#7ED6FF"/><g fill="#FFC93C"><circle cx="84" cy="128" r="7"/><circle cx="100" cy="128" r="7"/><circle cx="116" cy="128" r="7"/><circle cx="84" cy="148" r="7"/><circle cx="100" cy="148" r="7"/><circle cx="116" cy="148" r="7"/></g><path d="M146 84 q22 16 0 36 M158 72 q34 28 0 60" stroke="#7B61C9" stroke-width="8" fill="none" stroke-linecap="round"/></svg>`,
  gd_torch: `<svg viewBox="0 0 200 200"><rect width="200" height="200" rx="24" fill="#26324D"/><path d="M118 62 L188 30 V118 L118 96Z" fill="#FFE66D" opacity="0.85"/><rect x="30" y="66" width="66" height="40" rx="10" fill="#FF6B6B" transform="rotate(-8 63 86)"/><rect x="88" y="58" width="34" height="56" rx="8" fill="#FFC93C" transform="rotate(-8 105 86)"/><circle cx="112" cy="84" r="13" fill="#FFF3D6"/><path d="M44 140 h64" stroke="#FF8FAB" stroke-width="10" stroke-linecap="round"/></svg>`,
  gd_cdplayer: `<svg viewBox="0 0 200 200"><rect width="200" height="200" rx="24" fill="#E3F6F3"/><rect x="24" y="52" width="152" height="104" rx="18" fill="#2EC4B6"/><circle cx="84" cy="104" r="40" fill="#EAF6FF"/><circle cx="84" cy="104" r="24" fill="#BFE9FF"/><circle cx="84" cy="104" r="9" fill="#26324D"/><rect x="138" y="70" width="28" height="18" rx="5" fill="#26324D"/><circle cx="146" cy="118" r="9" fill="#FFC93C"/><circle cx="166" cy="118" r="9" fill="#FF6B6B"/><path d="M146 140 l16 10 l-16 10z" fill="#fff"/></svg>`,
  gd_mp3player: `<svg viewBox="0 0 200 200"><rect width="200" height="200" rx="24" fill="#FFE3E3"/><rect x="66" y="30" width="68" height="140" rx="18" fill="#FF6B6B"/><rect x="78" y="46" width="44" height="48" rx="8" fill="#EAF6FF"/><path d="M92 58 v24 l20 -12z" fill="#FF6B6B"/><circle cx="100" cy="128" r="24" fill="#fff"/><circle cx="100" cy="128" r="9" fill="#FFC93C"/><path d="M134 44 q34 10 28 44" stroke="#26324D" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="162" cy="94" r="13" fill="#26324D"/><circle cx="162" cy="94" r="6" fill="#7ED6FF"/></svg>`,
  gd_mobilephone: `<svg viewBox="0 0 200 200"><rect width="200" height="200" rx="24" fill="#E3F0FF"/><rect x="62" y="18" width="76" height="164" rx="18" fill="#26324D"/><rect x="72" y="36" width="56" height="118" rx="8" fill="#7ED6FF"/><circle cx="100" cy="80" r="18" fill="#FFC93C"/><path d="M82 138 q18 -20 36 0" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="100" cy="168" r="6" fill="#fff"/><path d="M146 52 q18 18 0 40 M160 38 q30 32 0 68" stroke="#4EA8FF" stroke-width="8" fill="none" stroke-linecap="round"/></svg>`,
  gd_electricfan: `<svg viewBox="0 0 200 200"><rect width="200" height="200" rx="24" fill="#E3F6F3"/><circle cx="100" cy="86" r="64" fill="#EAF6FF" stroke="#2EC4B6" stroke-width="8"/><path d="M100 86 q-8 -46 26 -52 q20 30 -26 52 M100 86 q44 14 40 48 q-36 8 -40 -48 M100 86 q-40 26 -66 4 q16 -34 66 -4" fill="#7ED6FF"/><circle cx="100" cy="86" r="14" fill="#FFC93C"/><path d="M100 150 v24 M66 184 h68" stroke="#26324D" stroke-width="11" stroke-linecap="round"/></svg>`,
  gd_laptop: `<svg viewBox="0 0 200 200"><rect width="200" height="200" rx="24" fill="#EFE9FF"/><rect x="36" y="36" width="128" height="92" rx="10" fill="#26324D"/><rect x="46" y="46" width="108" height="72" rx="6" fill="#7ED6FF"/><circle cx="82" cy="74" r="16" fill="#FFC93C"/><path d="M52 112 l34 -26 l24 18 l20 -14 l24 22z" fill="#2E9E4F"/><path d="M24 140 h152 l12 26 H12z" fill="#B9C7DE"/><rect x="82" y="146" width="36" height="10" rx="5" fill="#8A97AD"/></svg>`,
  gd_electrictoothbrush: `<svg viewBox="0 0 200 200"><rect width="200" height="200" rx="24" fill="#E3F6F3"/><rect x="84" y="66" width="34" height="112" rx="16" fill="#2EC4B6"/><rect x="94" y="24" width="14" height="50" rx="7" fill="#EAF6FF"/><rect x="86" y="14" width="30" height="26" rx="9" fill="#fff" stroke="#B9C7DE" stroke-width="5"/><path d="M92 20 v14 M101 20 v14 M110 20 v14" stroke="#4EA8FF" stroke-width="5" stroke-linecap="round"/><circle cx="101" cy="104" r="10" fill="#FFC93C"/><path d="M128 52 q18 -14 30 2 q-16 12 -30 -2 M140 84 q20 -6 26 12 q-18 6 -26 -12" fill="#BFE9FF"/></svg>`,
  gd_gamesconsole: `<svg viewBox="0 0 200 200"><rect width="200" height="200" rx="24" fill="#26324D"/><rect x="52" y="34" width="96" height="74" rx="12" fill="#7B61C9"/><rect x="64" y="46" width="72" height="50" rx="8" fill="#7ED6FF"/><path d="M84 84 l18 -24 l14 16 l10 -10 l14 18z" fill="#2E9E4F"/><circle cx="122" cy="60" r="8" fill="#FFC93C"/><path d="M58 132 h84 a26 26 0 0124 34 q-4 18 -24 12 l-16 -8 H74 l-16 8 q-20 6 -24 -12 a26 26 0 0124 -34z" fill="#FF6B6B"/><path d="M66 146 v22 M55 157 h22" stroke="#fff" stroke-width="8" stroke-linecap="round"/><circle cx="126" cy="150" r="8" fill="#FFC93C"/><circle cx="144" cy="164" r="8" fill="#2EC4B6"/></svg>`,
  gr_bigger: `<svg viewBox="0 0 200 200"><rect x="18" y="34" width="164" height="132" rx="20" fill="#FFF3D6" stroke="#FFC93C" stroke-width="7"/><text x="100" y="112" font-size="46" font-weight="bold" fill="#B07D10" text-anchor="middle">bigger</text><path d="M48 140 h104" stroke="#FFC93C" stroke-width="8" stroke-linecap="round"/><circle cx="70" cy="56" r="9" fill="#FF9F1C"/><circle cx="126" cy="52" r="15" fill="#FF6B6B"/></svg>`,
  gr_smaller: `<svg viewBox="0 0 200 200"><rect x="14" y="34" width="172" height="132" rx="20" fill="#E3F6F3" stroke="#2EC4B6" stroke-width="7"/><text x="100" y="112" font-size="44" font-weight="bold" fill="#1FA396" text-anchor="middle">smaller</text><path d="M44 140 h112" stroke="#2EC4B6" stroke-width="8" stroke-linecap="round"/><circle cx="70" cy="52" r="15" fill="#2EC4B6"/><circle cx="128" cy="56" r="8" fill="#FFC93C"/></svg>`,
  gr_cheaper: `<svg viewBox="0 0 200 200"><rect x="14" y="34" width="172" height="132" rx="20" fill="#EFFBEF" stroke="#5BCB77" stroke-width="7"/><text x="100" y="112" font-size="44" font-weight="bold" fill="#2E7D46" text-anchor="middle">cheaper</text><path d="M44 140 h112" stroke="#5BCB77" stroke-width="8" stroke-linecap="round"/><text x="100" y="64" font-size="30" font-weight="bold" fill="#2E9E4F" text-anchor="middle">$</text></svg>`,
  gr_moreexpensive: `<svg viewBox="0 0 200 200"><rect x="8" y="34" width="184" height="132" rx="20" fill="#FFE3E3" stroke="#FF6B6B" stroke-width="7"/><text x="100" y="98" font-size="36" font-weight="bold" fill="#D64545" text-anchor="middle">more</text><text x="100" y="140" font-size="36" font-weight="bold" fill="#D64545" text-anchor="middle">expensive</text><text x="100" y="64" font-size="28" font-weight="bold" fill="#D64545" text-anchor="middle">$$$</text></svg>`,
  gr_thebiggest: `<svg viewBox="0 0 200 200"><rect x="10" y="34" width="180" height="132" rx="20" fill="#EFE9FF" stroke="#7B61C9" stroke-width="7"/><text x="100" y="98" font-size="38" font-weight="bold" fill="#5E48A8" text-anchor="middle">the</text><text x="100" y="140" font-size="40" font-weight="bold" fill="#5E48A8" text-anchor="middle">biggest</text><path d="M100 40 l4 9 10 1 -7 7 2 10 -9 -5 -9 5 2 -10 -7 -7 10 -1z" fill="#FFC93C"/></svg>`,
  gr_themostexpensive: `<svg viewBox="0 0 200 200"><rect x="6" y="34" width="188" height="132" rx="20" fill="#FFF3D6" stroke="#FF9F1C" stroke-width="7"/><text x="100" y="86" font-size="32" font-weight="bold" fill="#B45F06" text-anchor="middle">the most</text><text x="100" y="128" font-size="34" font-weight="bold" fill="#B45F06" text-anchor="middle">expensive</text><text x="100" y="156" font-size="24" font-weight="bold" fill="#B45F06" text-anchor="middle">$$$$</text></svg>`,
  gd_camera: `<svg viewBox="0 0 200 200"><rect width="200" height="200" rx="24" fill="#E3F0FF"/><rect x="24" y="62" width="152" height="96" rx="18" fill="#26324D"/><rect x="72" y="42" width="56" height="28" rx="9" fill="#26324D"/><circle cx="100" cy="110" r="36" fill="#4EA8FF"/><circle cx="100" cy="110" r="22" fill="#12315E"/><circle cx="112" cy="98" r="8" fill="#BFE9FF"/><circle cx="152" cy="82" r="8" fill="#FFC93C"/><rect x="36" y="76" width="26" height="14" rx="6" fill="#FF6B6B"/></svg>`,
  gd_tablet: `<svg viewBox="0 0 200 200"><rect width="200" height="200" rx="24" fill="#EFE9FF"/><rect x="44" y="20" width="112" height="160" rx="16" fill="#26324D"/><rect x="56" y="34" width="88" height="126" rx="8" fill="#BFE9FF"/><circle cx="86" cy="72" r="17" fill="#FFC93C"/><path d="M60 146 l36 -42 l26 28 l16 -16 l22 30z" fill="#5BCB77"/><circle cx="100" cy="170" r="5" fill="#fff"/></svg>`,
  gd_headphones: `<svg viewBox="0 0 200 200"><rect width="200" height="200" rx="24" fill="#FFE3E3"/><path d="M42 138 V96 a58 58 0 01116 0 v42" fill="none" stroke="#26324D" stroke-width="16" stroke-linecap="round"/><rect x="26" y="116" width="38" height="62" rx="17" fill="#FF6B6B"/><rect x="136" y="116" width="38" height="62" rx="17" fill="#FF6B6B"/><rect x="38" y="132" width="14" height="30" rx="7" fill="#FFC93C"/><rect x="148" y="132" width="14" height="30" rx="7" fill="#FFC93C"/><path d="M154 178 q-6 14 -30 12" stroke="#26324D" stroke-width="8" fill="none" stroke-linecap="round"/></svg>`,
  gd_charger: `<svg viewBox="0 0 200 200"><rect width="200" height="200" rx="24" fill="#FFF3D6"/><path d="M78 30 v34 M122 30 v34" stroke="#8A97AD" stroke-width="13" stroke-linecap="round"/><rect x="58" y="62" width="84" height="66" rx="16" fill="#FFC93C"/><path d="M100 86 l-16 24 h14 l-8 20 l26 -28 h-15z" fill="#fff"/><path d="M100 128 q0 34 -34 38 q-30 4 -24 24" stroke="#26324D" stroke-width="9" fill="none" stroke-linecap="round"/><rect x="34" y="182" width="26" height="14" rx="6" fill="#26324D"/></svg>`,
  gd_price: `<svg viewBox="0 0 200 200"><rect width="200" height="200" rx="24" fill="#EFFBEF"/><path d="M42 42 h76 l44 44 -76 76 -44 -44z" fill="#5BCB77"/><circle cx="70" cy="70" r="12" fill="#fff"/><text x="108" y="132" font-size="58" font-weight="bold" fill="#fff" text-anchor="middle">$</text><path d="M58 42 q-22 -18 -34 0" stroke="#2E7D46" stroke-width="8" fill="none" stroke-linecap="round"/></svg>`,
  gd_size: `<svg viewBox="0 0 200 200"><rect width="200" height="200" rx="24" fill="#E3F0FF"/><rect x="24" y="118" width="152" height="42" rx="9" fill="#FFC93C"/><path d="M44 118 v22 M70 118 v30 M96 118 v22 M122 118 v30 M148 118 v22" stroke="#B07D10" stroke-width="7" stroke-linecap="round"/><path d="M36 76 h128 M36 76 l18 -14 M36 76 l18 14 M164 76 l-18 -14 M164 76 l-18 14" stroke="#4EA8FF" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>`,
  ph_train: `<svg viewBox="0 0 200 200"><rect width="200" height="200" rx="24" fill="#E3F0FF"/><rect x="34" y="30" width="132" height="104" rx="22" fill="#FF6B6B"/><rect x="48" y="46" width="104" height="44" rx="10" fill="#BFE9FF"/><path d="M100 46 v44" stroke="#FF6B6B" stroke-width="8"/><circle cx="66" cy="114" r="12" fill="#FFC93C"/><circle cx="134" cy="114" r="12" fill="#FFC93C"/><path d="M58 150 L34 188 M142 150 L166 188 M44 172 h112" stroke="#5B6B82" stroke-width="9" stroke-linecap="round"/></svg>`,
  ph_rain: `<svg viewBox="0 0 200 200"><rect width="200" height="200" rx="24" fill="#E3F0FF"/>${cloud(100,66,1.35)}<path d="M58 118 l-10 28 M96 118 l-10 28 M134 118 l-10 28 M76 150 l-10 28 M114 150 l-10 28 M152 150 l-10 28" stroke="#4EA8FF" stroke-width="10" stroke-linecap="round"/></svg>`,
  ph_tree: `<svg viewBox="0 0 200 200"><rect width="200" height="200" rx="24" fill="#EFFBEF"/><path d="M92 188 V112 h16 v76z" fill="#96683C"/><circle cx="100" cy="72" r="52" fill="#2E9E4F"/><circle cx="62" cy="96" r="34" fill="#5BCB77"/><circle cx="138" cy="96" r="34" fill="#5BCB77"/><g fill="#FF6B6B"><circle cx="78" cy="66" r="8"/><circle cx="118" cy="52" r="8"/><circle cx="132" cy="92" r="8"/><circle cx="66" cy="102" r="8"/></g></svg>`,
  ph_bee: `<svg viewBox="0 0 200 200"><rect width="200" height="200" rx="24" fill="#FFF3D6"/><ellipse cx="72" cy="58" rx="34" ry="20" fill="#BFE9FF" transform="rotate(-24 72 58)"/><ellipse cx="128" cy="58" rx="34" ry="20" fill="#BFE9FF" transform="rotate(24 128 58)"/><ellipse cx="100" cy="116" rx="52" ry="44" fill="#FFC93C"/><path d="M78 78 q-12 38 0 76 M108 74 q14 42 0 84" stroke="#26324D" stroke-width="15" fill="none"/><circle cx="84" cy="108" r="6" fill="#26324D"/><path d="M72 128 q12 10 26 2" stroke="#26324D" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M150 116 l26 8 -26 10z" fill="#26324D"/></svg>`,
  ph_boat: `<svg viewBox="0 0 200 200">${sunBall(166,32,15)}<path d="M0 156 q25 -16 50 0 q25 16 50 0 q25 -16 50 0 q25 16 50 0 V200 H0Z" fill="#4EA8FF"/><path d="M100 132 V34" stroke="#96683C" stroke-width="9" stroke-linecap="round"/><path d="M108 42 L158 118 H108Z" fill="#FFFFFF"/><path d="M92 56 L52 118 H92Z" fill="#FF8FAB"/><path d="M28 132 H172 L152 164 H52Z" fill="#D64545"/></svg>`,
  ph_coat: `<svg viewBox="0 0 200 200"><rect width="200" height="200" rx="24" fill="#EFE9FF"/><path d="M74 34 L38 58 L24 118 L50 126 L54 176 H146 L150 126 L176 118 L162 58 L126 34 Q100 56 74 34Z" fill="#7B61C9"/><path d="M74 34 Q100 56 126 34 L112 76 H88Z" fill="#5E48A8"/><path d="M100 76 V176" stroke="#5E48A8" stroke-width="7"/><g fill="#FFC93C"><circle cx="100" cy="96" r="6"/><circle cx="100" cy="122" r="6"/><circle cx="100" cy="148" r="6"/></g><rect x="62" y="138" width="26" height="20" rx="6" fill="#5E48A8"/><rect x="112" y="138" width="26" height="20" rx="6" fill="#5E48A8"/></svg>`,
  ph_moon: `<svg viewBox="0 0 200 200"><rect width="200" height="200" rx="24" fill="#26324D"/><path d="M132 26 Q66 44 66 104 Q66 164 132 180 Q92 146 92 102 Q92 58 132 26Z" fill="#FFE66D"/><g fill="#fff"><circle cx="150" cy="52" r="5"/><circle cx="166" cy="104" r="6"/><circle cx="142" cy="150" r="5"/><circle cx="44" cy="44" r="4"/></g><path d="M154 76 l3 8 8 1 -6 6 2 8 -7 -4 -7 4 2 -8 -6 -6 8 -1z" fill="#FFC93C"/></svg>`,
  ph_zoo: `<svg viewBox="0 0 200 200"><rect width="200" height="200" rx="24" fill="#EFFBEF"/><path d="M30 188 V78 Q100 30 170 78 V188" fill="none" stroke="#96683C" stroke-width="14"/><rect x="62" y="34" width="76" height="36" rx="10" fill="#FFC93C"/><text x="100" y="61" font-size="27" font-weight="bold" fill="#5a3d00" text-anchor="middle">ZOO</text><ellipse cx="100" cy="146" rx="46" ry="32" fill="#B9C7DE"/><circle cx="142" cy="122" r="24" fill="#B9C7DE"/><path d="M160 130 q16 24 2 44" stroke="#B9C7DE" stroke-width="15" fill="none" stroke-linecap="round"/><circle cx="148" cy="116" r="5" fill="#26324D"/><path d="M72 172 v16 M122 172 v16" stroke="#8A97AD" stroke-width="13" stroke-linecap="round"/></svg>`,
  scene_shop: `<svg viewBox="0 0 280 200"><rect width="280" height="200" fill="#FFF3D6"/><rect x="36" y="66" width="208" height="118" fill="#fff"/><path d="M24 70 L52 30 H228 L256 70 Q228 88 200 70 Q172 88 144 70 Q116 88 88 70 Q56 88 24 70Z" fill="#FF6B6B"/><rect x="58" y="96" width="70" height="62" rx="8" fill="#BFE9FF"/><rect x="150" y="96" width="52" height="88" rx="8" fill="#7B61C9"/><circle cx="93" cy="122" r="20" fill="#FFC93C"/><path d="M66 150 h54" stroke="#26324D" stroke-width="8" stroke-linecap="round"/>${kidFigure(226,104,"#FF8FAB",0)}</svg>`,
  scene_torch: `<svg viewBox="0 0 280 200"><rect width="280" height="200" fill="#26324D"/><path d="M96 66 L196 34 V104 L96 92Z" fill="#FFE66D" opacity="0.8"/><rect x="34" y="70" width="52" height="30" rx="9" fill="#FF6B6B"/><rect x="80" y="64" width="26" height="42" rx="7" fill="#FFC93C"/><path d="M150 150 L252 128 V186 L150 172Z" fill="#BFE9FF" opacity="0.75"/><rect x="66" y="140" width="74" height="40" rx="10" fill="#4EA8FF"/><rect x="132" y="132" width="32" height="54" rx="8" fill="#B9C7DE"/></svg>`,
  scene_laptop: `<svg viewBox="0 0 280 200"><rect width="280" height="200" fill="#EFE9FF"/><rect x="28" y="42" width="150" height="104" rx="12" fill="#26324D"/><rect x="40" y="54" width="126" height="80" rx="8" fill="#7ED6FF"/><circle cx="82" cy="84" r="18" fill="#FFC93C"/><path d="M44 128 l42 -34 l30 22 l24 -18 l26 30z" fill="#2E9E4F"/><path d="M16 158 h174 l12 24 H6z" fill="#B9C7DE"/><rect x="208" y="78" width="52" height="84" rx="9" fill="#26324D"/><rect x="216" y="88" width="36" height="58" rx="6" fill="#BFE9FF"/><path d="M196 52 h64 l24 24 -42 42 -24 -24z" fill="#5BCB77"/><text x="232" y="98" font-size="34" font-weight="bold" fill="#fff" text-anchor="middle">$</text></svg>`,
  scene_fan: `<svg viewBox="0 0 280 200"><rect width="280" height="200" fill="#E3F6F3"/><circle cx="140" cy="92" r="72" fill="#EAF6FF" stroke="#2EC4B6" stroke-width="9"/><path d="M140 92 q-10 -52 30 -60 q22 34 -30 60 M140 92 q50 16 46 54 q-42 10 -46 -54 M140 92 q-46 30 -76 4 q18 -40 76 -4" fill="#7ED6FF"/><circle cx="140" cy="92" r="16" fill="#FFC93C"/><path d="M140 164 v20 M100 192 h80" stroke="#26324D" stroke-width="11" stroke-linecap="round"/><path d="M26 60 q24 -14 44 0 M210 52 q24 -14 44 0" stroke="#4EA8FF" stroke-width="8" fill="none" stroke-linecap="round"/></svg>`,
  scene_console: `<svg viewBox="0 0 280 200"><rect width="280" height="200" fill="#26324D"/><rect x="30" y="30" width="130" height="96" rx="14" fill="#7B61C9"/><rect x="44" y="44" width="102" height="68" rx="9" fill="#7ED6FF"/><path d="M66 100 l26 -36 l20 22 l14 -14 l20 28z" fill="#2E9E4F"/><circle cx="124" cy="62" r="10" fill="#FFC93C"/><path d="M62 146 h76 a24 24 0 0122 32 q-4 16 -22 11 l-14 -7 H76 l-14 7 q-18 5 -22 -11 a24 24 0 0122 -32z" fill="#FF6B6B"/><circle cx="128" cy="160" r="8" fill="#FFC93C"/><rect x="202" y="52" width="52" height="104" rx="15" fill="#FF8FAB"/><rect x="212" y="66" width="32" height="38" rx="7" fill="#EAF6FF"/><circle cx="228" cy="128" r="15" fill="#fff"/></svg>`,
  scene_home: `<svg viewBox="0 0 280 200"><rect width="280" height="200" fill="#FFF3D6"/><path d="M0 172 h280" stroke="#FFE1A8" stroke-width="28"/>${kidFigure(86,72,"#4EA8FF",-6)}${kidFigure(150,72,"#FF8FAB",6)}<rect x="36" y="118" width="44" height="24" rx="8" fill="#FF6B6B"/><path d="M80 118 L126 104 V132 L80 138Z" fill="#FFE66D"/><rect x="196" y="96" width="40" height="66" rx="10" fill="#26324D"/><path d="M206 96 L188 58" stroke="#26324D" stroke-width="8" stroke-linecap="round"/><circle cx="186" cy="54" r="7" fill="#FF6B6B"/><rect x="205" y="108" width="22" height="18" rx="5" fill="#7ED6FF"/></svg>`,
  iconVocab: '<svg viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="16" rx="3" fill="#4EA8FF"/><text x="12" y="16.5" font-size="10" font-weight="bold" fill="#fff" text-anchor="middle">A</text></svg>',
  iconWorkshop: '<svg viewBox="0 0 24 24"><rect x="3" y="13" width="8" height="8" rx="2" fill="#FF6B6B"/><rect x="13" y="13" width="8" height="8" rx="2" fill="#2EC4B6"/><rect x="8" y="4" width="8" height="8" rx="2" fill="#FFC93C"/><text x="7" y="19.5" font-size="6" font-weight="bold" fill="#fff" text-anchor="middle">A</text><text x="17" y="19.5" font-size="6" font-weight="bold" fill="#fff" text-anchor="middle">B</text><text x="12" y="10.5" font-size="6" font-weight="bold" fill="#fff" text-anchor="middle">C</text></svg>',
  iconStory: '<svg viewBox="0 0 24 24"><path d="M12 5 Q8 3 4 4 V19 Q8 18 12 20 Q16 18 20 19 V4 Q16 3 12 5Z" fill="#7B61C9"/><path d="M12 5 V20" stroke="#5E48A8" stroke-width="1.6"/><path d="M12 8 l1.2 2.6 2.8.3 -2.1 1.9.6 2.8 -2.5 -1.4 -2.5 1.4.6 -2.8 -2.1 -1.9 2.8 -.3z" fill="#FFC93C"/></svg>',
  iconGames: '<svg viewBox="0 0 24 24"><path d="M7 8h10a5 5 0 014.9 6.2c-.4 2-2.4 3-4.2 2.3L15 15H9l-2.7 1.5C4.5 17.2 2.5 16.2 2.1 14.2A5 5 0 017 8z" fill="#FF6B6B"/><path d="M8 10.5v3M6.5 12h3" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/><circle cx="16" cy="11" r="1.3" fill="#FFC93C"/><circle cx="18.2" cy="13.2" r="1.3" fill="#2EC4B6"/></svg>',
  iconQuiz: '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9" fill="#FFC93C"/><path d="M9.5 9.2A2.8 2.8 0 1112 12.6v1.2" stroke="#26324D" stroke-width="2.2" fill="none" stroke-linecap="round"/><circle cx="12" cy="17.2" r="1.5" fill="#26324D"/></svg>',
  iconScramble: '<svg viewBox="0 0 24 24"><rect x="3" y="4" width="8" height="8" rx="2" fill="#FF6B6B"/><rect x="13" y="4" width="8" height="8" rx="2" fill="#2EC4B6"/><rect x="8" y="13" width="8" height="8" rx="2" fill="#FFC93C"/><text x="7" y="10.5" font-size="6.5" font-weight="bold" fill="#fff" text-anchor="middle">C</text><text x="17" y="10.5" font-size="6.5" font-weight="bold" fill="#fff" text-anchor="middle">A</text><text x="12" y="19.5" font-size="6.5" font-weight="bold" fill="#fff" text-anchor="middle">T</text></svg>',
  iconMemory: '<svg viewBox="0 0 24 24"><rect x="3" y="5" width="8" height="13" rx="2" fill="#7B61C9"/><rect x="13" y="5" width="8" height="13" rx="2" fill="#4EA8FF"/><path d="M7 9.2 l1 2.1 2.3.3 -1.7 1.6.5 2.3 -2.1 -1.1 -2.1 1.1.5 -2.3 -1.7 -1.6 2.3 -.3z" fill="#FFC93C"/><path d="M17 9.2 l1 2.1 2.3.3 -1.7 1.6.5 2.3 -2.1 -1.1 -2.1 1.1.5 -2.3 -1.7 -1.6 2.3 -.3z" fill="#FFC93C"/></svg>',
  iconListen: '<svg viewBox="0 0 24 24"><path d="M4 13a8 8 0 0116 0" stroke="#26324D" stroke-width="2.4" fill="none" stroke-linecap="round"/><rect x="2.5" y="12" width="5" height="8" rx="2.4" fill="#7B61C9"/><rect x="16.5" y="12" width="5" height="8" rx="2.4" fill="#7B61C9"/><path d="M9.5 17.5a3 3 0 005 0" stroke="#FF6B6B" stroke-width="2" fill="none" stroke-linecap="round"/></svg>'
};
const MODES = [
  {id:"vocab", name:"Word Explorer", cn:"词汇点读", icon:"iconVocab", color:"#E3F0FF", audio:"mode_vocab", max:6},
  {id:"workshop", name:"Sentence Workshop", cn:"句型工坊", icon:"iconWorkshop", color:"#E3F6F3", audio:"mode_workshop", max:14},
  {id:"story", name:"Story Time", cn:"故事时间", icon:"iconStory", color:"#EFE9FF", audio:"mode_story", max:6},
  {id:"games", name:"Game Zone", cn:"游戏区", icon:"iconGames", color:"#FFE3E3", audio:"mode_games", max:15},
  {id:"quiz", name:"Challenge Quiz", cn:"自查挑战", icon:"iconQuiz", color:"#FFF3D6", audio:"mode_quiz", max:12, wide:true}
];
const $ = s => document.querySelector(s);
function shuffle(a){ a=a.slice(); for(let i=a.length-1;i>0;i--){ const j=Math.floor(Math.random()*(i+1)); [a[i],a[j]]=[a[j],a[i]]; } return a; }
function spkBtn(audioId, small){ return `<button class="spk${small?" small":""}" data-audio="${audioId}" aria-label="Listen">${SVG.spk}</button>`; }
let curAudio=null, curBtn=null;
function stopAudio(){ if(curAudio){ try{curAudio.pause();}catch(e){} curAudio=null; } if(curBtn){curBtn.classList.remove("playing"); curBtn=null;} }
function play(id, btn, done){
  stopAudio();
  let a; try{ a=new Audio("assets/audio/"+id+".mp3"); }catch(e){ if(done) done(); return null; }
  curAudio=a;
  if(btn){ curBtn=btn; btn.classList.add("playing"); }
  let finished=false;
  const fin=()=>{ if(finished) return; finished=true; if(curBtn){curBtn.classList.remove("playing"); curBtn=null;} if(done) done(); };
  a.onended=fin; a.onerror=fin;
  try{ const pr=a.play(); if(pr&&pr.catch) pr.catch(fin); }catch(e){ fin(); }
  setTimeout(fin, 10000);
  return a;
}
function playSeq(ids, done){
  if(!ids.length){ if(done) done(); return; }
  play(ids[0], null, ()=>playSeq(ids.slice(1), done));
}
// capture phase: speaker taps must never bubble into option/card handlers
document.addEventListener("click", e=>{
  const b=e.target.closest("[data-audio]");
  if(b){ e.stopPropagation(); play(b.dataset.audio, b); }
}, true);
const LS_KEY="sm3u6_progress_v1";
let progress={best:{vocab:0,workshop:0,story:0,quiz:0}, games:{scramble:0,memory:0,listen:0}};
try{ const saved=JSON.parse(localStorage.getItem(LS_KEY));
  if(saved&&saved.best&&saved.games) progress={
    best:Object.assign({vocab:0,workshop:0,story:0,quiz:0},saved.best),
    games:Object.assign({scramble:0,memory:0,listen:0},saved.games)};
}catch(e){}
function saveProgress(){ try{ localStorage.setItem(LS_KEY, JSON.stringify(progress)); }catch(e){} }
function gamesStars(){ return progress.games.scramble+progress.games.memory+progress.games.listen; }
function modeStars(id){ return id==="games" ? gamesStars() : progress.best[id]; }
function totalStars(){ return progress.best.vocab+progress.best.workshop+progress.best.story+progress.best.quiz+gamesStars(); }
function showScreen(name){
  document.querySelectorAll(".screen").forEach(s=>s.classList.remove("active"));
  $("#screen-"+name).classList.add("active");
  window.scrollTo(0,0);
}
function renderHome(){
  $("#homeStarIcon").innerHTML=SVG.star;
  document.querySelectorAll(".runStarIcon").forEach(el=>el.innerHTML=SVG.star);
  $("#homeStars").textContent=totalStars();
  const grid=$("#modeGrid"); grid.innerHTML="";
  MODES.forEach(m=>{
    const card=document.createElement("div");
    card.className="mode-card"+(m.wide?" wide":""); card.dataset.mode=m.id;
    card.innerHTML=`
      ${spkBtn(m.audio,true)}
      <div class="m-icon" style="background:${m.color}">${SVG[m.icon]}</div>
      <h3>${m.name}</h3>
      <div class="m-cn">${m.cn}</div>
      <div class="m-stars">${SVG.star} ${modeStars(m.id)} / ${m.max}</div>`;
    card.setAttribute("onclick", "if(event.target.closest&&event.target.closest('[data-audio]'))return;if(window.startMode)window.startMode('"+m.id+"')");
    grid.appendChild(card);
  });
}
$("#mascotBtn").addEventListener("click", ()=>play("title", null));
$("#backBtn").addEventListener("click", ()=>{ stopAudio(); renderHome(); showScreen("home"); });
$("#homeBtn").addEventListener("click", ()=>{ renderHome(); showScreen("home"); });
$("#againBtn").addEventListener("click", ()=>startMode(run.mode));
let run=null;
function startMode(modeId){
  const mode=MODES.find(m=>m.id===modeId);
  run={mode:modeId, modeDef:mode, idx:0, stars:0, rounds:null, state:{}, total:0, onFinish:null, backTo:null};
  $("#gameTitle").textContent=mode.name;
  $("#progMode").textContent=mode.cn;
  showScreen("game");
  if(modeId==="vocab") startVocab();
  else if(modeId==="workshop") startWorkshop();
  else if(modeId==="story") startStory();
  else if(modeId==="games") renderGamesMenu();
  else if(modeId==="quiz") startQuiz();
}
function setProgress(idx,total){
  $("#progText").textContent=(idx+1)+" / "+total;
  $("#progFill").style.width=(idx/total*100)+"%";
  $("#runStars").textContent=run.stars;
}
function setFeedback(text, kind){
  const f=$("#feedback"); f.textContent=text||""; f.className="feedback "+(kind||"");
}
function showNext(cb, label){
  const b=$("#nextBtn"); b.style.display="inline-block";
  b.textContent = label || "Next ›";
  b.onclick=()=>{ b.style.display="none"; cb(); };
}
function hideNext(){ $("#nextBtn").style.display="none"; }
function awardStar(){
  run.stars++; $("#runStars").textContent=run.stars;
  const chip=$("#runStars").closest(".chip"); chip.classList.remove("pop"); void chip.offsetWidth; chip.classList.add("pop");
}
function finishRun(total, saveFn, backTo){
  saveFn(run.stars);
  saveProgress();
  const starsEl=$("#resStars"); starsEl.innerHTML="";
  for(let i=0;i<total;i++){
    const s=document.createElement("span");
    s.innerHTML = i<run.stars ? SVG.star : SVG.starGrey;
    s.firstChild.style.animationDelay=(i*0.09)+"s";
    starsEl.appendChild(s.firstChild);
  }
  $("#resTitle").textContent = run.stars===total ? "Perfect!" : (run.stars>=total*0.6 ? "Great job!" : "Good try!");
  $("#resScore").textContent=`You got ${run.stars} of ${total} stars!`;
  $("#resCn").textContent = run.stars===total ? "全部答对，太厉害了！" : "太棒了！";
  run.backTo = backTo || null;
  $("#againBtn").textContent = backTo==="games" ? "Games menu" : "Play again";
  showScreen("results");
  confettiBurst();
  play(run.stars===total ? "fb_perfect" : "fb_done");
}
$("#againBtn").addEventListener("click", ()=>{
  if(run && run.backTo==="games"){ run.backTo=null; $("#againBtn").textContent="Play again"; startMode("games"); }
});
function confettiBurst(){
  const box=$("#confetti"); box.innerHTML="";
  const colors=["#FF6B6B","#FFC93C","#2EC4B6","#4EA8FF","#7B61C9","#FF8FAB"];
  for(let i=0;i<46;i++){
    const p=document.createElement("i");
    const sz=6+Math.random()*8;
    p.style.cssText=`left:${Math.random()*100}%;width:${sz}px;height:${sz*0.5}px;background:${colors[i%colors.length]};border-radius:${Math.random()>.5?"50%":"2px"};animation-duration:${1.8+Math.random()*1.6}s;animation-delay:${Math.random()*0.5}s;`;
    box.appendChild(p);
  }
  setTimeout(()=>box.innerHTML="", 4200);
}
function iconOf(id){ return SVG[id] || SVG.gd_torch; }
function vocabItem(id){
  return DATA.tasks.find(s=>s.id===id) || DATA.time.find(s=>s.id===id)
      || DATA.actions.find(s=>s.id===id) || DATA.phonics.find(s=>s.id===id);
}
function iconForItem(v){
  return iconOf(v.icon);
}
function wordOf(id){
  const v=vocabItem(id); return v ? v.word : id;
}
/* ================= VOCAB ================= */
function startVocab(){
  run.state={tab:"tasks", seen:new Set(), phase:"explore"};
  run.stars=0; run.total=6;
  setProgress(0,6); setFeedback("Tap a card, listen and learn! 点卡片听一听","good"); hideNext();
  renderVocabExplore();
}
function vocabSet(tab){
  const src = DATA[tab];
  return src.map(s=>({id:s.id, word:s.word, cn:s.cn, pat:s.pat||null,
    icon: s.icon,
    wAudio:"w_"+s.id, ex:s.ex, xAudio:"x_"+s.id}));
}
function renderVocabExplore(){
  const st=run.state;
  const tabs=[["tasks","Gadgets 电子产品"],["time","Compare 比较"],["actions","More 更多"],["phonics","Phonics 拼读"]];
  let body=`
    <div class="tabs" id="vocabTabs">
      ${tabs.map(([id,label])=>`<button class="tab${st.tab===id?" on":""}" data-tab="${id}">${label}</button>`).join("")}
    </div>
    <div id="vocabMain"></div>
    <div style="display:flex;justify-content:center;margin-top:16px">
      <button class="btn" id="vocabCheckBtn">Start the check! 开始小测验</button>
    </div>`;
  $("#gameBody").innerHTML=body;
  document.querySelectorAll("#vocabTabs .tab").forEach(t=>{
    t.addEventListener("click", ()=>{ st.tab=t.dataset.tab; renderVocabExplore(); });
  });
  $("#vocabCheckBtn").addEventListener("click", startVocabCheck);
  const items=vocabSet(st.tab);
  const main=$("#vocabMain");
  main.innerHTML=`
    <div class="vocab-grid" id="vocabGrid">
      ${items.map(v=>`
        <div class="vocab-card${st.seen.has(v.id)?" seen":""}" data-vid="${v.id}">
          <div class="v-check">✓</div>
          <div class="v-icon">${iconOf(v.icon)}</div>
          <div class="v-word">${v.word}</div>
          <div class="v-cn">${v.cn}</div>
        </div>`).join("")}
    </div>
    <div id="vocabDetail"></div>`;
  document.querySelectorAll(".vocab-card").forEach(card=>{
    card.addEventListener("click", ()=>{
      const v=items.find(x=>x.id===card.dataset.vid);
      st.seen.add(v.id);
      document.querySelectorAll(".vocab-card").forEach(c=>c.classList.remove("on"));
      card.classList.add("on","seen");
      $("#vocabDetail").innerHTML=`
        <div class="vocab-detail pop">
          <div class="d-icon">${iconOf(v.icon)}</div>
          <div class="d-word"><span>${v.word}</span>${spkBtn(v.wAudio)}</div>
          <div class="d-cn">${v.cn}${v.pat?` · <span class="pat-chip">${v.pat}</span>`:""}</div>
          <div class="d-ex"><span>${v.ex}</span>${spkBtn(v.xAudio,true)}</div>
        </div>`;
      play(v.wAudio);
    });
  });
}
function startVocabCheck(){
  run.state.phase="check";
  run.idx=0; run.stars=0;
  renderVocabCheckRound();
}
function renderVocabCheckRound(){
  const r=DATA.vocabCheck[run.idx];
  const st={tried:false, done:false};
  run.state.round=st;
  setProgress(run.idx, 6); setFeedback(""); hideNext();
  const opts=shuffle(r.options);
  $("#gameBody").innerHTML=`
    <div class="listen-top">
      <button class="listen-big" id="listenBtn" aria-label="Listen">${SVG.spk}</button>
      <div class="listen-hint">Listen! Tap the right picture. 听一听，点对的图片</div>
    </div>
    <div class="listen-grid" id="listenGrid">
      ${opts.map(id=>{
        const v=vocabItem(id);
        return `<div class="listen-card" data-vid="${id}" ${id===r.target?'data-correct="1"':""}>
          <div class="lc-icon">${iconForItem(v)}</div>
          <div class="l-word">${wordOf(id)}</div>
        </div>`;
      }).join("")}
    </div>`;
  const btn=$("#listenBtn");
  btn.addEventListener("click", ()=>play(r.audio, btn));
  setTimeout(()=>play(r.audio, btn), 450);
  document.querySelectorAll(".listen-card").forEach(card=>{
    card.addEventListener("click", ()=>{
      if(st.done) return;
      if(card.dataset.vid===r.target){
        st.done=true;
        card.classList.add("right","show-word");
        if(!st.tried) awardStar();
        setFeedback(st.tried ? "Yes! You found it!" : "Yes! First try!", "good");
        play("x_"+r.target);
        showNext(()=>{
          run.idx++;
          if(run.idx>=6){ finishRun(6, s=>{ if(s>progress.best.vocab) progress.best.vocab=s; }); }
          else renderVocabCheckRound();
        }, run.idx>=5 ? "Finish ★" : "Next ›");
      }else{
        st.tried=true;
        card.classList.add("wrong","shake");
        setTimeout(()=>card.classList.remove("shake"),500);
        setFeedback("Try again!", "bad");
        play("fb_try");
      }
    });
  });
}
/* ================= WORKSHOP ================= */
function startWorkshop(){
  const fb=shuffle(DATA.timeBuilder).slice(0,5);
  const bb=shuffle(DATA.adverbBuilder).slice(0,4);
  const sp=shuffle(DATA.spelling).slice(0,5);
  const F=i=>({kind:"builder", item:fb[i], phase:"Comparatives 比较级"});
  const B=i=>({kind:"builder", item:bb[i], phase:"Superlatives 最高级"});
  const S=i=>({kind:"spelling", item:sp[i]});
  run.rounds=[F(0),S(0),B(0),F(1),S(1),B(1),F(2),S(2),B(2),F(3),S(3),B(3),F(4),S(4)];
  run.idx=0; run.stars=0; run.total=14;
  renderWorkshopRound();
}
function renderWorkshopRound(){
  const r=run.rounds[run.idx];
  setProgress(run.idx, 14); setFeedback(""); hideNext();
  if(r.kind==="builder") renderBuilderItem(r.item, r.phase);
  else renderSpellingItem(r.item);
}
function workshopNext(){
  run.idx++;
  if(run.idx>=14){ finishRun(14, s=>{ if(s>progress.best.workshop) progress.best.workshop=s; }); }
  else renderWorkshopRound();
}
function renderBuilderItem(item, phase){
  const st={pos:0, mistakes:0, done:false};
  run.state.round=st;
  const picHtml = `<div class="picbox">${iconOf(item.pic)}</div>`;
  $("#gameBody").innerHTML=`
    <div class="bld-pic">${picHtml}</div>
    <div class="bld-phase">${phase} · Tap the words in order!</div>
    <div class="sent-line" id="sentLine"><span class="placeholder">Tap the words in order! 按顺序点单词</span></div>
    <div class="tile-pool" id="tilePool"></div>
    <div class="bld-done" id="bldDone"><span>${item.sent}</span>${spkBtn(item.audio,true)}</div>`;
  const line=$("#sentLine"), pool=$("#tilePool");
  let tiles=item.tiles.map((t,i)=>({text:t, idx:i, audio:item.wordAudio[i], correct:true}));
  if(item.distractor) tiles.push({text:item.distractor.tile, idx:-1, audio:item.distractor.audio, correct:false});
  tiles=shuffle(tiles);
  tiles.forEach(t=>{
    const b=document.createElement("button");
    b.className="tile"; b.textContent=t.text;
    if(t.correct && t.idx===0) b.dataset.next="1";
    b.addEventListener("click", ()=>{
      if(st.done) return;
      if(t.correct && t.idx===st.pos){
        b.classList.add("used");
        if(st.pos===0) line.innerHTML="";
        const chip=document.createElement("span");
        chip.className="tile placed"; chip.textContent=t.text;
        line.appendChild(chip);
        if(t.audio) play(t.audio);
        st.pos++;
        pool.querySelectorAll(".tile").forEach(x=>x.removeAttribute("data-next"));
        const nxt=[...pool.children].find(x=>x._tile && x._tile.correct && x._tile.idx===st.pos);
        if(nxt) nxt.dataset.next="1";
        if(st.pos>=item.tiles.length){
          st.done=true;
          $("#bldDone").classList.add("show");
          pool.innerHTML="";
          if(st.mistakes<=1) awardStar();
          setFeedback("Great job!", "good");
          setTimeout(()=>play(item.audio), 350);
          showNext(workshopNext, run.idx>=13 ? "Finish ★" : "Next ›");
        }
      }else{
        st.mistakes++;
        b.classList.add("shake");
        setTimeout(()=>b.classList.remove("shake"),500);
        setFeedback("Try again!", "bad");
      }
    });
    b._tile=t;
    pool.appendChild(b);
  });
}
function renderSpellingItem(item){
  const st={tried:false, done:false};
  run.state.round=st;
  const opts=shuffle(item.options);
  const v=vocabItem(item.word);
  $("#gameBody").innerHTML=`
    <div class="bld-phase">PHONICS 自然拼读 · <span class="pat-chip">${item.pat}</span></div>
    <div class="bld-pic"><div class="picbox">${iconForItem(v)}</div></div>
    <div class="q-row" style="justify-content:center;margin-top:12px">
      <div class="q-text">Listen and spell it!</div>
      ${spkBtn("w_"+item.word)}
    </div>
    <div class="opt-list" id="optList">
      ${opts.map(o=>`<div class="opt" data-opt="${o}" ${o===item.word?'data-correct="1"':""}><span class="o-text">${o}</span></div>`).join("")}
    </div>
    <div class="rule-box" id="ruleBox">${item.rule}</div>`;
  setTimeout(()=>play("w_"+item.word), 450);
  document.querySelectorAll(".opt").forEach(o=>{
    o.addEventListener("click", ()=>{
      if(st.done) return;
      if(o.dataset.opt===item.word){
        st.done=true;
        o.classList.add("right");
        o.innerHTML=`<span class="o-text">${item.word}</span>${spkBtn("w_"+item.word,true)}`;
        $("#ruleBox").classList.add("show");
        if(!st.tried) awardStar();
        setFeedback("Yes! That's right!", "good");
        play("w_"+item.word);
        showNext(workshopNext, run.idx>=13 ? "Finish ★" : "Next ›");
      }else{
        st.tried=true;
        o.classList.add("wrong","shake");
        setTimeout(()=>o.classList.remove("shake"),500);
        setFeedback("Try again!", "bad");
        play("fb_try");
      }
    });
  });
}
/* ================= STORY ================= */
function startStory(){
  run.idx=0; run.stars=0; run.total=6;
  renderStoryPage();
}
function renderStoryPage(){
  const pi=run.idx;
  const p=DATA.story[pi];
  const st={tried:false, done:false};
  run.state.round=st;
  setProgress(pi, 6); setFeedback(""); hideNext();
  $("#gameBody").innerHTML=`
    <div class="story-scene">${iconOf("scene_"+p.scene)}</div>
    <div class="story-title">${p.title}</div>
    ${p.lines.map((line,li)=>`
      <div class="story-line"><span class="s-text">${line}</span>${spkBtn(`st_${pi}_${li}`,true)}</div>`).join("")}
    <div style="display:flex;justify-content:center;margin-top:12px">
      <button class="btn teal small" id="storyPlayAll">▶ Play all 全部播放</button>
    </div>
    <div class="q-row" style="margin-top:16px">
      <div class="q-text" style="font-size:20px">${p.q}</div>
      ${spkBtn("stq_"+pi,true)}
    </div>
    <div class="opt-list" id="optList">
      ${shuffle(p.options.map((o,oi)=>({o,oi}))).map(({o,oi})=>`
        <div class="opt" data-opt="${o}" ${o===p.answer?'data-correct="1"':""}>
          <span class="o-text">${o}</span>${spkBtn(`sto_${pi}_${oi}`,true)}
        </div>`).join("")}
    </div>`;
  $("#storyPlayAll").addEventListener("click", ()=>playSeq(p.lines.map((_,li)=>`st_${pi}_${li}`)));
  setTimeout(()=>playSeq(p.lines.map((_,li)=>`st_${pi}_${li}`)), 500);
  document.querySelectorAll(".opt").forEach(o=>{
    o.addEventListener("click", ()=>{
      if(st.done) return;
      if(o.dataset.opt===p.answer){
        st.done=true;
        o.classList.add("right");
        if(!st.tried) awardStar();
        setFeedback("Yes! That's right!", "good");
        play("fb_yes");
        showNext(()=>{
          run.idx++;
          if(run.idx>=6){ finishRun(6, s=>{ if(s>progress.best.story) progress.best.story=s; }); }
          else renderStoryPage();
        }, pi>=5 ? "Finish ★" : "Next page ›");
      }else{
        st.tried=true;
        o.classList.add("wrong","shake");
        setTimeout(()=>o.classList.remove("shake"),500);
        setFeedback("Try again!", "bad");
        play("fb_try");
      }
    });
  });
}
/* ================= GAMES ================= */
function renderGamesMenu(){
  run.stars=gamesStars(); run.total=15;
  setProgress(0,15); $("#progText").textContent="★ "+gamesStars()+" / 15";
  $("#progFill").style.width=(gamesStars()/15*100)+"%";
  $("#runStars").textContent=gamesStars();
  setFeedback("Choose a game! 选一个游戏","good"); hideNext();
  $("#gameBody").innerHTML=`
    <div class="game-menu">
      <div class="game-card" data-game="scramble">
        <div class="g-icon" style="background:#FFE3E3">${SVG.iconScramble}</div>
        <div><h3>Word Scramble</h3><div class="g-cn">字母拼词</div></div>
        ${spkBtn("g_scramble",true)}
        <span class="g-stars">${SVG.star} ${progress.games.scramble} / 6</span>
      </div>
      <div class="game-card" data-game="memory">
        <div class="g-icon" style="background:#EFE9FF">${SVG.iconMemory}</div>
        <div><h3>Memory Match</h3><div class="g-cn">翻牌配对</div></div>
        ${spkBtn("g_memory",true)}
        <span class="g-stars">${SVG.star} ${progress.games.memory} / 3</span>
      </div>
      <div class="game-card" data-game="listen">
        <div class="g-icon" style="background:#E3F0FF">${SVG.iconListen}</div>
        <div><h3>Listen &amp; Tap</h3><div class="g-cn">听音选图</div></div>
        ${spkBtn("g_listen",true)}
        <span class="g-stars">${SVG.star} ${progress.games.listen} / 6</span>
      </div>
    </div>`;
  document.querySelectorAll(".game-card").forEach(c=>{
    c.addEventListener("click", ()=>{
      const g=c.dataset.game;
      if(g==="scramble") startScramble();
      else if(g==="memory") startMemory();
      else startListenGame();
    });
  });
}
function startScramble(){
  run.rounds=shuffle(DATA.scramble);
  run.idx=0; run.stars=0; run.total=6;
  $("#gameTitle").textContent="Word Scramble";
  renderScrambleRound();
}
function renderScrambleRound(){
  const sid=run.rounds[run.idx];
  const subj=vocabItem(sid);
  const word=subj.word.toLowerCase();
  const st={pos:0, mistakes:0, done:false};
  run.state.round=st;
  setProgress(run.idx, 6); setFeedback(""); hideNext();
  let letters=shuffle(word.split(""));
  if(letters.join("")===word) letters=shuffle(letters);
  $("#gameBody").innerHTML=`
    <div class="scr-stage">
      <div class="scr-icon">${iconForItem(subj)}</div>
      <div class="q-row" style="justify-content:center;margin-top:6px">
        <div class="q-text">Spell the word!</div>
        ${spkBtn("w_"+sid)}
      </div>
      <div class="scr-slots" id="scrSlots">
        ${word.split("").map(()=>`<div class="scr-slot"></div>`).join("")}
      </div>
      <div class="scr-pool" id="scrPool">
        ${letters.map((L,i)=>`<button class="scr-tile" data-letter="${L}" data-i="${i}">${L}</button>`).join("")}
      </div>
      <div class="bld-done" id="scrDone"><span>${subj.word}</span>${spkBtn("w_"+sid,true)}</div>
    </div>`;
  const slots=[...document.querySelectorAll(".scr-slot")];
  document.querySelectorAll(".scr-tile").forEach(t=>{
    t.addEventListener("click", ()=>{
      if(st.done) return;
      const need=word[st.pos];
      if(t.dataset.letter===need){
        t.classList.add("used");
        slots[st.pos].textContent=need;
        slots[st.pos].classList.add("filled");
        play("L_"+need.toUpperCase());
        st.pos++;
        if(st.pos>=word.length){
          st.done=true;
          $("#scrDone").classList.add("show");
          if(st.mistakes===0) awardStar();
          setFeedback(st.mistakes===0 ? "Yes! First try!" : "Yes! You spelled it!", "good");
          setTimeout(()=>play("w_"+sid), 500);
          showNext(()=>{
            run.idx++;
            if(run.idx>=6){ finishRun(6, s=>{ if(s>progress.games.scramble) progress.games.scramble=s; }, "games"); }
            else renderScrambleRound();
          }, run.idx>=5 ? "Finish ★" : "Next ›");
        }
      }else{
        st.mistakes++;
        t.classList.add("shake");
        setTimeout(()=>t.classList.remove("shake"),500);
        setFeedback("Try again!", "bad");
      }
    });
  });
}
function startMemory(){
  run.stars=0; run.total=3; run.idx=0;
  $("#gameTitle").textContent="Memory Match";
  const st={open:[], matched:0, moves:0, lock:false};
  run.state.round=st;
  setProgress(0,6); setFeedback(""); hideNext();
  let cards=[];
  DATA.memoryTasks.forEach(id=>{
    cards.push({id, kind:"icon"});
    cards.push({id, kind:"word"});
  });
  cards=shuffle(cards);
  $("#gameBody").innerHTML=`
    <div class="mem-moves" id="memMoves">Moves: 0 · Pairs: 0 / 6</div>
    <div class="mem-grid" id="memGrid">
      ${cards.map((c,i)=>{
        const subj=vocabItem(c.id);
        const face = c.kind==="icon"
          ? `${iconForItem(subj)}`
          : `<div class="mem-word" style="font-size:${subj.word.length>8?15:20}px">${subj.word}</div>`;
        return `<div class="mem-card" data-id="${c.id}" data-kind="${c.kind}" data-i="${i}">
          <div class="mem-q">?</div>
          <div class="mem-face">${face}</div>
        </div>`;
      }).join("")}
    </div>`;
  document.querySelectorAll(".mem-card").forEach(card=>{
    card.addEventListener("click", ()=>{
      if(st.lock || card.classList.contains("open") || card.classList.contains("matched")) return;
      card.classList.add("open");
      play("w_"+card.dataset.id);
      st.open.push(card);
      if(st.open.length===2){
        st.moves++;
        const [a,b]=st.open;
        if(a.dataset.id===b.dataset.id && a.dataset.kind!==b.dataset.kind){
          a.classList.add("matched"); b.classList.add("matched");
          st.matched++;
          st.open=[];
          setFeedback("Yes! A pair!", "good");
          setProgress(st.matched,6);
          $("#progText").textContent="Pairs: "+st.matched+" / 6";
          if(st.matched>=6){
            run.stars = st.moves<=14 ? 3 : (st.moves<=20 ? 2 : 1);
            $("#runStars").textContent=run.stars;
            setTimeout(()=>finishRun(3, s=>{ if(s>progress.games.memory) progress.games.memory=s; }, "games"), 700);
          }
        }else{
          st.lock=true;
          setTimeout(()=>{
            a.classList.remove("open"); b.classList.remove("open");
            st.open=[]; st.lock=false;
          }, 950);
        }
        $("#memMoves").textContent=`Moves: ${st.moves} · Pairs: ${st.matched} / 6`;
      }
    });
  });
}
function startListenGame(){
  run.rounds=DATA.listenGame.slice();
  run.idx=0; run.stars=0; run.total=6;
  $("#gameTitle").textContent="Listen & Tap";
  renderListenRound();
}
function renderListenRound(){
  const r=run.rounds[run.idx];
  const st={tried:false, done:false};
  run.state.round=st;
  setProgress(run.idx, 6); setFeedback(""); hideNext();
  const opts=shuffle(r.options);
  $("#gameBody").innerHTML=`
    <div class="listen-top">
      <button class="listen-big" id="listenBtn" aria-label="Listen">${SVG.spk}</button>
      <div class="listen-hint">Listen! Tap the right one. 听一听，点对的</div>
    </div>
    <div class="listen-grid" id="listenGrid">
      ${opts.map(id=>{
        const v=vocabItem(id);
        return `<div class="listen-card" data-vid="${id}" ${id===r.target?'data-correct="1"':""}>
          <div class="lc-icon">${iconForItem(v)}</div>
          <div class="l-word">${wordOf(id)}</div>
        </div>`;
      }).join("")}
    </div>`;
  const btn=$("#listenBtn");
  btn.addEventListener("click", ()=>play(r.audio, btn));
  setTimeout(()=>play(r.audio, btn), 450);
  document.querySelectorAll(".listen-card").forEach(card=>{
    card.addEventListener("click", ()=>{
      if(st.done) return;
      if(card.dataset.vid===r.target){
        st.done=true;
        card.classList.add("right","show-word");
        if(!st.tried) awardStar();
        setFeedback(st.tried ? "Yes! You found it!" : "Yes! First try!", "good");
        play(r.audio);
        showNext(()=>{
          run.idx++;
          if(run.idx>=6){ finishRun(6, s=>{ if(s>progress.games.listen) progress.games.listen=s; }, "games"); }
          else renderListenRound();
        }, run.idx>=5 ? "Finish ★" : "Next ›");
      }else{
        st.tried=true;
        card.classList.add("wrong","shake");
        setTimeout(()=>card.classList.remove("shake"),500);
        setFeedback("Try again!", "bad");
        play("fb_try");
      }
    });
  });
}
/* ================= QUIZ ================= */
function startQuiz(){
  run.rounds=DATA.quiz.slice();
  run.idx=0; run.stars=0; run.total=12;
  renderQuizRound();
}
function renderQuizRound(){
  const i=run.idx;
  const q=run.rounds[i];
  const st={tried:false, done:false};
  run.state.round=st;
  setProgress(i, 12); setFeedback(""); hideNext();
  const opts=shuffle(q.options.map((o,oi)=>({o,oi})));
  $("#gameBody").innerHTML=`
    ${q.pic?`<div class="quiz-pic"><div class="picbox">${iconOf(q.pic)}</div></div>`:""}
    ${q.audio?`
    <div class="listen-top">
      <button class="listen-big" id="quizListenBtn" aria-label="Listen">${SVG.spk}</button>
      <div class="listen-hint">Listen first! 先听一听</div>
    </div>`:""}
    <div class="q-row" style="margin-top:6px">
      <div class="q-text" style="font-size:21px">${q.q}</div>
      ${spkBtn("zq_"+i,true)}
    </div>
    <div class="opt-list" id="optList">
      ${opts.map(({o,oi})=>`
        <div class="opt" data-opt="${o}" ${o===q.answer?'data-correct="1"':""}>
          <span class="o-text">${o}</span>${spkBtn(`zo_${i}_${oi}`,true)}
        </div>`).join("")}
    </div>`;
  if(q.audio){
    const btn=$("#quizListenBtn");
    btn.addEventListener("click", ()=>play(q.audio, btn));
    setTimeout(()=>play(q.audio, btn), 450);
  }
  document.querySelectorAll(".opt").forEach(o=>{
    o.addEventListener("click", ()=>{
      if(st.done) return;
      if(o.dataset.opt===q.answer){
        st.done=true;
        o.classList.add("right");
        if(!st.tried) awardStar();
        setFeedback("Yes! That's right!", "good");
        play("fb_yes");
        showNext(()=>{
          run.idx++;
          if(run.idx>=12){ finishRun(12, s=>{ if(s>progress.best.quiz) progress.best.quiz=s; }); }
          else renderQuizRound();
        }, i>=11 ? "Finish ★" : "Next ›");
      }else{
        st.tried=true;
        o.classList.add("wrong","shake");
        setTimeout(()=>o.classList.remove("shake"),500);
        setFeedback("Try again!", "bad");
        play("fb_try");
      }
    });
  });
}
try{ renderHome(); }catch(e){ if(window.__diagError) window.__diagError(e&&e.message||String(e)); throw e; }
"""

html = HTML.replace("__DATA__", json.dumps(DATA, ensure_ascii=False)).replace("__JS__", JS)
out = os.path.join(APP, "index.html")
with open(out, "w") as f:
    f.write(html)
print("written", out, len(html))
