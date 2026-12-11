# -*- coding: utf-8 -*-
"""Build index.html for SM3 Unit 1 app from content.py (single source of truth)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import (SUBJECTS, SCHOOL_LIFE, ACTIVITIES, LIKE_BUILDER, HAVETO_BUILDER,
                     SPELLING, BEFORE_AFTER, STORY, VOCAB_CHECK, SCRAMBLE,
                     MEMORY_SUBJECTS, LISTEN_GAME, QUIZ, LETTERS, tiles_of, word_audio_id)

APP = os.path.expanduser("~/workspace/lumistone-apps/sm3/unit1")

def builder_data(items, prefix):
    out = []
    for i, b in enumerate(items):
        tiles = tiles_of(b["sent"])
        wa = [word_audio_id(t) if t not in ".,!?" else None for t in tiles]
        # distractor: a plausible wrong verb form
        sent = b["sent"]
        if "doesn't" in sent: dist = {"tile": "don't", "audio": "t_dont"}
        elif " loves " in sent: dist = {"tile": "love", "audio": "t_love"}
        elif " like " in sent: dist = {"tile": "likes", "audio": "t_likes"}
        elif "have to" in sent: dist = {"tile": "has", "audio": "t_has"}
        else: dist = None
        out.append({"pic": b["pic"], "sent": sent, "tiles": tiles, "wordAudio": wa,
                    "audio": f"{prefix}_{i}", "distractor": dist})
    return out

DATA = {
    "subjects": SUBJECTS, "schoolLife": SCHOOL_LIFE, "activities": ACTIVITIES,
    "likeBuilder": builder_data(LIKE_BUILDER, "lb"),
    "haveToBuilder": builder_data(HAVETO_BUILDER, "hb"),
    "spelling": SPELLING, "beforeAfter": BEFORE_AFTER,
    "story": STORY, "vocabCheck": VOCAB_CHECK,
    "scramble": SCRAMBLE, "memorySubjects": MEMORY_SUBJECTS,
    "listenGame": LISTEN_GAME, "quiz": QUIZ, "letters": LETTERS,
}

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<title>Super Minds 3 · Unit 1 — Our School</title>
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
  background:linear-gradient(180deg,#DFF3FF 0%,#EAF7FF 40%,#FFF6E3 100%);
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
.logo-corner{position:absolute;top:10px;right:12px;width:44px;height:44px;opacity:.95;}
.logo-corner svg{width:100%;height:100%;}
.home-top{text-align:center;padding-top:8px;}
.owl-wrap{width:150px;height:150px;margin:2px auto 0;cursor:pointer;animation:bounceSoft 3.2s ease-in-out infinite;}
.owl-wrap svg{width:100%;height:100%;}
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
  flex:1;border:none;cursor:pointer;font-family:inherit;font-weight:900;font-size:15px;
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
</style>
</head>
<body>
<div id="app">
  <section id="screen-home" class="screen active">
    <div class="logo-corner" id="logoCorner" title="LumiStone"></div>
    <div class="home-top">
      <div class="owl-wrap" id="owlBtn" title="Tap me!"></div>
      <div class="home-sub">SUPER MINDS 3 · UNIT 1</div>
      <h1 class="home-title">Our <span class="hl">School</span></h1>
      <div class="home-cn">我们的学校 · 科目、喜好与校规</div>
      <div class="stars-row">
        <span class="chip"><span id="homeStarIcon"></span><span id="homeStars">0</span>&nbsp;/ 53 stars</span>
      </div>
    </div>
    <div class="mode-grid" id="modeGrid"></div>
    <div class="home-foot">
      <div class="slogan">语言之中，遇见文化根脉</div>
      <div>Where Language Meets Heritage</div>
      <div>LumiStone 光石语言学苑 · Super Minds 3 Unit 1</div>
    </div>
  </section>

  <section id="screen-game" class="screen">
    <div class="game-head">
      <button class="back-btn" id="backBtn">‹ Home</button>
      <div class="game-title" id="gameTitle">Game</div>
      <span class="chip"><span class="runStarIcon"></span><span id="runStars">0</span></span>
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
    </div>
  </section>
</div>
<div class="confetti" id="confetti"></div>
<script>
"use strict";
const DATA = __DATA__;
__JS__
</script>
</body>
</html>
"""

# ---------------- JS (icons + engine) ----------------
JS = r"""
const SVG = {
  star: '<svg viewBox="0 0 24 24"><path fill="#FFC93C" stroke="#E8A90C" stroke-width="1.4" d="M12 2.2l2.9 6.2 6.8.8-5 4.7 1.3 6.7L12 17.3l-6 3.3 1.3-6.7-5-4.7 6.8-.8z"/></svg>',
  starGrey: '<svg viewBox="0 0 24 24"><path fill="#DCE5F2" stroke="#B9C7DE" stroke-width="1.4" d="M12 2.2l2.9 6.2 6.8.8-5 4.7 1.3 6.7L12 17.3l-6 3.3 1.3-6.7-5-4.7 6.8-.8z"/></svg>',
  spk: '<svg viewBox="0 0 24 24"><path d="M3 9v6h4l6 5V4L7 9H3z"/><path d="M16 8.5a5 5 0 010 7M18.5 6a8.5 8.5 0 010 12" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/></svg>',
  logo: `<svg viewBox="0 0 120 120"><polygon points="60,8 98,44 60,112 22,44" fill="#FF9F1C"/><polygon points="60,8 98,44 60,44" fill="#FFD9A0"/><polygon points="60,8 22,44 60,44" fill="#FFB84D"/><polygon points="22,44 98,44 60,112" fill="#F28C13"/><circle cx="50" cy="58" r="4" fill="#26324D"/><circle cx="70" cy="58" r="4" fill="#26324D"/><path d="M50 70 Q60 78 70 70" stroke="#26324D" stroke-width="4" fill="none" stroke-linecap="round"/></svg>`,
  owl: `<svg viewBox="0 0 240 240">
    <ellipse cx="120" cy="132" rx="82" ry="88" fill="#2EC4B6"/>
    <ellipse cx="120" cy="158" rx="52" ry="56" fill="#FFF3D6"/>
    <path d="M44 118 Q20 150 40 178 Q56 158 58 132Z" fill="#25A99B"/>
    <path d="M196 118 Q220 150 200 178 Q184 158 182 132Z" fill="#25A99B"/>
    <circle cx="88" cy="102" r="26" fill="#fff"/><circle cx="152" cy="102" r="26" fill="#fff"/>
    <circle cx="90" cy="104" r="12" fill="#26324D"/><circle cx="150" cy="104" r="12" fill="#26324D"/>
    <circle cx="94" cy="99" r="4" fill="#fff"/><circle cx="154" cy="99" r="4" fill="#fff"/>
    <path d="M108 122 L132 122 L120 138Z" fill="#FF9F1C"/>
    <circle cx="64" cy="130" r="10" fill="#FFB3C1" opacity=".8"/><circle cx="176" cy="130" r="10" fill="#FFB3C1" opacity=".8"/>
    <path d="M120 30 L196 58 L120 86 L44 58Z" fill="#26324D"/>
    <rect x="98" y="72" width="44" height="16" rx="6" fill="#26324D"/>
    <path d="M196 58 L196 92" stroke="#FFC93C" stroke-width="6" stroke-linecap="round"/>
    <circle cx="196" cy="98" r="8" fill="#FFC93C"/>
    <path d="M120 168 l6 12 13 2 -9.5 9 2.5 13 -12 -6.5 -12 6.5 2.5 -13 -9.5 -9 13 -2z" fill="#FFC93C" stroke="#E8A90C" stroke-width="2"/>
    <path d="M96 218 h16 M128 218 h16" stroke="#FF9F1C" stroke-width="7" stroke-linecap="round"/>
  </svg>`,
  english: `<svg viewBox="0 0 200 200"><path d="M100 40 Q70 26 36 34 L36 162 Q70 154 100 168 Q130 154 164 162 L164 34 Q130 26 100 40Z" fill="#4EA8FF"/><path d="M100 40 L100 168" stroke="#2F7FD1" stroke-width="6"/><text x="66" y="112" font-size="52" font-weight="bold" fill="#fff" text-anchor="middle">A</text><text x="134" y="112" font-size="52" font-weight="bold" fill="#fff" text-anchor="middle">B</text></svg>`,
  maths: `<svg viewBox="0 0 200 200"><rect x="44" y="24" width="112" height="152" rx="14" fill="#26324D"/><rect x="58" y="40" width="84" height="36" rx="8" fill="#BFE9FF"/><text x="100" y="68" font-size="26" font-weight="bold" fill="#26324D" text-anchor="middle">2+3</text><circle cx="72" cy="100" r="11" fill="#FFC93C"/><circle cx="100" cy="100" r="11" fill="#FF6B6B"/><circle cx="128" cy="100" r="11" fill="#2EC4B6"/><circle cx="72" cy="128" r="11" fill="#2EC4B6"/><circle cx="100" cy="128" r="11" fill="#FFC93C"/><circle cx="128" cy="128" r="11" fill="#FF6B6B"/><rect x="62" y="148" width="76" height="16" rx="8" fill="#5BCB77"/></svg>`,
  geography: `<svg viewBox="0 0 200 200"><circle cx="100" cy="96" r="66" fill="#4EA8FF"/><path d="M52 74 Q76 52 96 66 Q104 84 84 96 Q58 104 52 74Z" fill="#5BCB77"/><path d="M112 118 Q140 104 152 124 Q146 150 118 146 Q104 132 112 118Z" fill="#5BCB77"/><path d="M122 52 Q142 60 140 76 Q126 84 118 70 Q114 58 122 52Z" fill="#5BCB77"/><path d="M34 96 h132 M100 30 Q128 96 100 162 M100 30 Q72 96 100 162" stroke="#2F7FD1" stroke-width="4" fill="none"/><path d="M70 186 h60 M100 162 v14" stroke="#8A97AD" stroke-width="8" stroke-linecap="round"/></svg>`,
  science: `<svg viewBox="0 0 200 200"><path d="M84 26 h32 M92 26 v44 L58 150 Q54 170 76 170 L124 170 Q146 170 142 150 L108 70 V26" fill="#D8F2FF" stroke="#7FC8E8" stroke-width="7"/><path d="M72 122 L128 122 L140 150 Q144 162 128 162 L72 162 Q56 162 60 150Z" fill="#5BCB77"/><circle cx="88" cy="140" r="8" fill="#BFF0C9"/><circle cx="110" cy="150" r="6" fill="#BFF0C9"/><circle cx="100" cy="96" r="7" fill="#A8E0FF"/><circle cx="112" cy="76" r="5" fill="#A8E0FF"/></svg>`,
  it: `<svg viewBox="0 0 200 200"><rect x="30" y="40" width="140" height="96" rx="12" fill="#26324D"/><rect x="42" y="52" width="116" height="72" rx="8" fill="#BFE9FF"/><path d="M70 76 l-14 12 14 12 M130 76 l14 12 -14 12 M108 70 l-16 36" stroke="#26324D" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M88 136 h24 M64 164 h72" stroke="#8A97AD" stroke-width="9" stroke-linecap="round"/></svg>`,
  music: `<svg viewBox="0 0 200 200"><path d="M78 150 V52 L148 36 V132" stroke="#7B61C9" stroke-width="12" fill="none" stroke-linejoin="round"/><path d="M78 52 L148 36 L148 62 L78 78Z" fill="#FF8FAB"/><ellipse cx="62" cy="152" rx="22" ry="16" fill="#7B61C9" transform="rotate(-18 62 152)"/><ellipse cx="132" cy="134" rx="22" ry="16" fill="#7B61C9" transform="rotate(-18 132 134)"/></svg>`,
  art: `<svg viewBox="0 0 200 200"><path d="M100 24 Q168 30 172 88 Q174 122 140 124 L118 124 Q104 124 108 140 Q112 156 94 160 Q42 166 30 112 Q20 36 100 24Z" fill="#FFE3C2"/><circle cx="66" cy="66" r="15" fill="#FF6B6B"/><circle cx="104" cy="50" r="15" fill="#FFC93C"/><circle cx="138" cy="74" r="15" fill="#2EC4B6"/><circle cx="60" cy="106" r="15" fill="#4EA8FF"/><path d="M128 158 L172 104" stroke="#B07D4F" stroke-width="10" stroke-linecap="round"/><path d="M172 104 l14 -18 -20 6z" fill="#7B61C9"/></svg>`,
  pe: `<svg viewBox="0 0 200 200"><circle cx="100" cy="100" r="72" fill="#fff" stroke="#26324D" stroke-width="6"/><path d="M100 62 L126 82 L116 114 L84 114 L74 82Z" fill="#26324D"/><path d="M100 62 V30 M126 82 L158 70 M116 114 L138 140 M84 114 L62 140 M74 82 L42 70" stroke="#26324D" stroke-width="6"/></svg>`,
  history: `<svg viewBox="0 0 200 200"><path d="M40 176 V70 h18 V52 h20 v18 h44 V52 h20 v18 h18 v106z" fill="#B9C7DE"/><path d="M40 176 h120" stroke="#8A97AD" stroke-width="8"/><path d="M86 176 v-44 q14 -16 28 0 v44z" fill="#26324D"/><rect x="58" y="92" width="16" height="24" rx="7" fill="#FFC93C"/><rect x="126" y="92" width="16" height="24" rx="7" fill="#FFC93C"/><path d="M100 52 V26" stroke="#26324D" stroke-width="6"/><path d="M100 26 l30 8 -30 8z" fill="#FF6B6B"/></svg>`,
  uniform: `<svg viewBox="0 0 200 200"><path d="M72 34 L38 58 L56 92 L70 84 V168 h60 V84 L144 92 L162 58 L128 34 Q114 52 100 52 Q86 52 72 34Z" fill="#4EA8FF"/><path d="M86 44 L100 66 L114 44 L106 40 L100 50 L94 40Z" fill="#fff"/><path d="M100 66 v44" stroke="#2F7FD1" stroke-width="5"/><circle cx="100" cy="124" r="5" fill="#FFC93C"/><circle cx="100" cy="140" r="5" fill="#FFC93C"/></svg>`,
  homeworkbook: `<svg viewBox="0 0 200 200"><rect x="44" y="28" width="112" height="146" rx="12" fill="#FF6B6B"/><rect x="58" y="28" width="10" height="146" fill="#E05252"/><path d="M82 66 h56 M82 90 h56 M82 114 h38" stroke="#fff" stroke-width="8" stroke-linecap="round"/><path d="M128 140 l8 8 16 -18" stroke="#FFC93C" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>`,
  teachersdesk: `<svg viewBox="0 0 200 200"><rect x="24" y="84" width="152" height="16" rx="6" fill="#B07D4F"/><rect x="36" y="100" width="56" height="64" rx="6" fill="#C08A57"/><rect x="108" y="100" width="56" height="64" rx="6" fill="#C08A57"/><circle cx="82" cy="124" r="6" fill="#5D4023"/><circle cx="118" cy="124" r="6" fill="#5D4023"/><rect x="52" y="58" width="40" height="26" rx="4" fill="#4EA8FF"/><path d="M132 84 v-22 M132 62 l18 8 -18 8" stroke="#FF6B6B" stroke-width="6" fill="#FF6B6B"/></svg>`,
  favourite: `<svg viewBox="0 0 200 200"><path d="M100 36 Q72 24 40 32 L40 158 Q72 150 100 162 Q128 150 160 158 L160 32 Q128 24 100 36Z" fill="#7B61C9"/><path d="M100 36 V162" stroke="#5E48A8" stroke-width="6"/><path d="M100 62 l9 19 21 3 -15 14 4 21 -19 -10 -19 10 4 -21 -15 -14 21 -3z" fill="#FFC93C" stroke="#E8A90C" stroke-width="3"/></svg>`,
  timetable: `<svg viewBox="0 0 200 200"><rect x="36" y="28" width="128" height="146" rx="14" fill="#fff" stroke="#B9C7DE" stroke-width="6"/><rect x="36" y="28" width="128" height="34" rx="14" fill="#FF6B6B"/><circle cx="66" cy="45" r="7" fill="#fff"/><circle cx="134" cy="45" r="7" fill="#fff"/><path d="M54 86 h92 M54 112 h92 M54 138 h60" stroke="#B9C7DE" stroke-width="8" stroke-linecap="round"/><circle cx="100" cy="138" r="0" fill="none"/><path d="M126 128 a16 16 0 1010 28 M126 136 v8 l7 5" stroke="#2EC4B6" stroke-width="6" fill="none" stroke-linecap="round"/></svg>`,
  library: `<svg viewBox="0 0 200 200"><rect x="28" y="30" width="144" height="140" rx="10" fill="#B07D4F"/><rect x="40" y="44" width="20" height="52" rx="4" fill="#FF6B6B"/><rect x="64" y="44" width="20" height="52" rx="4" fill="#FFC93C"/><rect x="88" y="44" width="20" height="52" rx="4" fill="#2EC4B6"/><rect x="112" y="44" width="20" height="52" rx="4" fill="#4EA8FF"/><rect x="136" y="44" width="20" height="52" rx="4" fill="#7B61C9"/><rect x="34" y="102" width="132" height="10" fill="#96683C"/><rect x="44" y="120" width="20" height="40" rx="4" fill="#2EC4B6"/><rect x="68" y="120" width="20" height="40" rx="4" fill="#FF8FAB"/><rect x="92" y="120" width="20" height="40" rx="4" fill="#FFC93C"/><rect x="116" y="120" width="34" height="12" rx="4" fill="#4EA8FF"/><rect x="116" y="136" width="34" height="12" rx="4" fill="#FF6B6B"/></svg>`,
  breaktime: `<svg viewBox="0 0 200 200"><path d="M100 26 a10 10 0 0110 10 c22 6 34 24 34 48 v26 l12 18 H44 l12 -18 V84 c0 -24 12 -42 34 -48 a10 10 0 0110 -10z" fill="#FFC93C"/><circle cx="100" cy="146" r="14" fill="#E8A90C"/><path d="M40 66 q-14 20 -6 44 M160 66 q14 20 6 44" stroke="#FF9F1C" stroke-width="7" fill="none" stroke-linecap="round"/></svg>`,
  classroom: `<svg viewBox="0 0 200 200"><rect x="24" y="36" width="152" height="96" rx="10" fill="#2E7D5B"/><rect x="24" y="36" width="152" height="96" rx="10" fill="none" stroke="#B07D4F" stroke-width="8"/><path d="M48 66 h60 M48 90 h84 M48 114 h44" stroke="#fff" stroke-width="7" stroke-linecap="round"/><path d="M138 104 l22 -22" stroke="#FFC93C" stroke-width="8" stroke-linecap="round"/><path d="M56 156 h88" stroke="#8A97AD" stroke-width="8" stroke-linecap="round"/></svg>`,
  animals: `<svg viewBox="0 0 200 200"><ellipse cx="100" cy="126" rx="44" ry="36" fill="#FF9F1C"/><circle cx="58" cy="76" r="17" fill="#FF9F1C"/><circle cx="88" cy="58" r="17" fill="#FF9F1C"/><circle cx="118" cy="58" r="17" fill="#FF9F1C"/><circle cx="144" cy="78" r="17" fill="#FF9F1C"/><ellipse cx="100" cy="132" rx="24" ry="18" fill="#FFE3C2"/></svg>`,
  tree: `<svg viewBox="0 0 200 200"><path d="M92 176 v-56 h16 v56z" fill="#96683C"/><circle cx="100" cy="74" r="48" fill="#5BCB77"/><circle cx="62" cy="100" r="30" fill="#5BCB77"/><circle cx="138" cy="100" r="30" fill="#5BCB77"/><circle cx="82" cy="70" r="8" fill="#FF6B6B"/><circle cx="118" cy="88" r="8" fill="#FF6B6B"/><circle cx="100" cy="52" r="8" fill="#FF6B6B"/></svg>`,
  projects: `<svg viewBox="0 0 200 200"><path d="M100 20 Q138 56 132 112 L68 112 Q62 56 100 20Z" fill="#FF6B6B"/><circle cx="100" cy="72" r="17" fill="#BFE9FF"/><path d="M68 112 L44 142 L72 136 M132 112 L156 142 L128 136" fill="#7B61C9"/><path d="M88 112 q12 30 24 0 q-4 34 -12 48 q-8 -14 -12 -48z" fill="#FFC93C"/></svg>`,
  hands: `<svg viewBox="0 0 200 200"><path d="M66 168 V86 q0 -14 12 -14 q10 0 10 12 V64 q0 -14 12 -14 q12 0 12 14 v20 q0 -12 11 -12 q11 0 11 12 v44 q0 40 -34 40 q-34 0 -34 -40z" fill="#FFD9B3"/><circle cx="56" cy="52" r="11" fill="#BFE9FF"/><circle cx="148" cy="44" r="9" fill="#BFE9FF"/><circle cx="162" cy="84" r="7" fill="#BFE9FF"/><circle cx="40" cy="96" r="7" fill="#BFE9FF"/></svg>`,
  ben: `<svg viewBox="0 0 200 200"><path d="M40 200 Q40 140 100 140 Q160 140 160 200Z" fill="#4EA8FF"/><circle cx="100" cy="88" r="56" fill="#FFD9B3"/><path d="M44 84 Q42 30 100 30 Q158 30 156 84 Q140 52 118 56 Q128 40 100 44 Q64 48 44 84Z" fill="#7A4A21"/><circle cx="80" cy="92" r="6" fill="#26324D"/><circle cx="120" cy="92" r="6" fill="#26324D"/><path d="M86 112 Q100 124 114 112" stroke="#26324D" stroke-width="5" fill="none" stroke-linecap="round"/></svg>`,
  lucy: `<svg viewBox="0 0 200 200"><path d="M40 200 Q40 140 100 140 Q160 140 160 200Z" fill="#FF8FAB"/><circle cx="152" cy="48" r="11" fill="#FFC93C"/><path d="M150 46 Q186 60 180 116 Q176 148 160 138 Q172 96 150 66Z" fill="#2B2B3A"/><circle cx="100" cy="88" r="56" fill="#FFE3C2"/><path d="M44 88 Q40 28 100 28 Q160 28 156 88 Q150 54 100 52 Q50 54 44 88Z" fill="#2B2B3A"/><circle cx="80" cy="94" r="6" fill="#26324D"/><circle cx="120" cy="94" r="6" fill="#26324D"/><path d="M86 114 Q100 126 114 114" stroke="#26324D" stroke-width="5" fill="none" stroke-linecap="round"/></svg>`,
  mrwilliams: `<svg viewBox="0 0 200 200"><path d="M40 200 Q40 140 100 140 Q160 140 160 200Z" fill="#7B61C9"/><circle cx="100" cy="88" r="56" fill="#F5C08A"/><path d="M44 80 Q48 30 100 30 Q152 30 156 80 Q150 48 100 48 Q50 48 44 80Z" fill="#C9D8F2"/><circle cx="80" cy="94" r="15" fill="none" stroke="#26324D" stroke-width="5"/><circle cx="120" cy="94" r="15" fill="none" stroke="#26324D" stroke-width="5"/><path d="M95 94 h10" stroke="#26324D" stroke-width="5"/><circle cx="80" cy="94" r="4" fill="#26324D"/><circle cx="120" cy="94" r="4" fill="#26324D"/><path d="M88 120 Q100 128 112 120" stroke="#26324D" stroke-width="5" fill="none" stroke-linecap="round"/></svg>`,
  horax: `<svg viewBox="0 0 200 200"><path d="M40 200 Q40 140 100 140 Q160 140 160 200Z" fill="#26324D"/><circle cx="100" cy="88" r="56" fill="#D9C7A7"/><path d="M44 84 Q44 26 100 26 Q156 26 156 84 L144 84 Q144 52 100 52 Q56 52 56 84Z" fill="#26324D"/><path d="M64 86 l24 8 M136 86 l-24 8" stroke="#26324D" stroke-width="6" stroke-linecap="round"/><circle cx="80" cy="100" r="5" fill="#26324D"/><circle cx="120" cy="100" r="5" fill="#26324D"/><path d="M86 124 Q100 116 114 124" stroke="#26324D" stroke-width="5" fill="none" stroke-linecap="round"/></svg>`,
  zelda: `<svg viewBox="0 0 200 200"><path d="M40 200 Q40 140 100 140 Q160 140 160 200Z" fill="#5E48A8"/><circle cx="100" cy="88" r="56" fill="#FFE3C2"/><path d="M42 96 Q36 24 100 24 Q164 24 158 96 Q160 140 146 150 Q152 92 138 62 Q100 46 62 62 Q48 92 54 150 Q40 140 42 96Z" fill="#B03A5B"/><path d="M64 86 l24 8 M136 86 l-24 8" stroke="#26324D" stroke-width="6" stroke-linecap="round"/><circle cx="80" cy="100" r="5" fill="#26324D"/><circle cx="120" cy="100" r="5" fill="#26324D"/><path d="M86 124 Q100 116 114 124" stroke="#26324D" stroke-width="5" fill="none" stroke-linecap="round"/></svg>`,
  scene_book: `<svg viewBox="0 0 280 200"><path d="M140 46 Q104 30 62 40 L62 164 Q104 154 140 170 Q176 154 218 164 L218 40 Q176 30 140 46Z" fill="#8A5A2B"/><path d="M140 46 V170" stroke="#6E4520" stroke-width="6"/><text x="100" y="96" font-size="30" fill="#FFD9A0" text-anchor="middle">★ ☾</text><text x="180" y="96" font-size="30" fill="#FFD9A0" text-anchor="middle">☀ ♪</text><text x="100" y="132" font-size="24" fill="#FFD9A0" text-anchor="middle">? ? ?</text><text x="180" y="132" font-size="24" fill="#FFD9A0" text-anchor="middle">? ? ?</text></svg>`,
  scene_library: `<svg viewBox="0 0 280 200"><rect x="30" y="24" width="220" height="152" rx="10" fill="#B07D4F"/><rect x="44" y="40" width="22" height="56" rx="4" fill="#FF6B6B"/><rect x="70" y="40" width="22" height="56" rx="4" fill="#FFC93C"/><rect x="96" y="40" width="22" height="56" rx="4" fill="#2EC4B6"/><rect x="122" y="40" width="22" height="56" rx="4" fill="#4EA8FF"/><rect x="148" y="40" width="22" height="56" rx="4" fill="#7B61C9"/><rect x="174" y="40" width="22" height="56" rx="4" fill="#FF8FAB"/><rect x="200" y="40" width="22" height="56" rx="4" fill="#5BCB77"/><rect x="36" y="104" width="208" height="10" fill="#96683C"/><rect x="48" y="124" width="22" height="40" rx="4" fill="#4EA8FF"/><rect x="74" y="124" width="22" height="40" rx="4" fill="#FFC93C"/><rect x="100" y="124" width="22" height="40" rx="4" fill="#FF6B6B"/><rect x="126" y="124" width="22" height="40" rx="4" fill="#2EC4B6"/><rect x="152" y="124" width="22" height="40" rx="4" fill="#FF8FAB"/></svg>`,
  scene_desk: `<svg viewBox="0 0 280 200"><rect x="20" y="118" width="240" height="16" rx="6" fill="#B07D4F"/><rect x="36" y="134" width="70" height="48" rx="6" fill="#C08A57"/><rect x="174" y="134" width="70" height="48" rx="6" fill="#C08A57"/><path d="M140 66 Q118 56 92 62 L92 118 Q118 112 140 122 Q162 112 188 118 L188 62 Q162 56 140 66Z" fill="#8A5A2B"/><path d="M140 66 V122" stroke="#6E4520" stroke-width="5"/><circle cx="140" cy="40" r="16" fill="#FFC93C"/><path d="M140 16 v-8 M116 26 l-6 -6 M164 26 l6 -6" stroke="#FF9F1C" stroke-width="5" stroke-linecap="round"/></svg>`,
  scene_dark: `<svg viewBox="0 0 280 200"><rect x="10" y="10" width="260" height="180" rx="16" fill="#26324D"/><path d="M216 34 a26 26 0 1018 44 a20 20 0 01-18 -44z" fill="#FFD60A"/><circle cx="70" cy="46" r="4" fill="#fff"/><circle cx="120" cy="30" r="3" fill="#fff"/><circle cx="170" cy="58" r="3" fill="#fff"/><path d="M40 190 V120 h34 v70 M206 190 V120 h34 v70" fill="#1B2438"/><circle cx="57" cy="108" r="12" fill="#D9C7A7"/><circle cx="223" cy="108" r="12" fill="#FFE3C2"/><path d="M110 190 q30 -44 60 0" stroke="#FFC93C" stroke-width="6" fill="none"/></svg>`,
  scene_paper: `<svg viewBox="0 0 280 200"><path d="M140 20 Q104 8 66 18 L66 150 Q104 140 140 154 Q176 140 214 150 L214 18 Q176 8 140 20Z" fill="#8A5A2B"/><rect x="112" y="96" width="56" height="70" rx="6" fill="#FFF6E3" transform="rotate(8 140 130)"/><text x="140" y="128" font-size="26" fill="#B07D10" text-anchor="middle" transform="rotate(8 140 130)">★=A</text><text x="140" y="154" font-size="22" fill="#B07D10" text-anchor="middle" transform="rotate(8 140 130)">☾=B</text><path d="M60 176 q80 -22 160 0" stroke="#2EC4B6" stroke-width="6" fill="none" stroke-linecap="round"/></svg>`,
  scene_clues: `<svg viewBox="0 0 280 200"><circle cx="118" cy="88" r="56" fill="#BFE9FF" opacity=".55"/><circle cx="118" cy="88" r="56" fill="none" stroke="#26324D" stroke-width="10"/><path d="M160 130 L216 186" stroke="#FF6B6B" stroke-width="16" stroke-linecap="round"/><text x="118" y="100" font-size="34" font-weight="bold" fill="#26324D" text-anchor="middle">A B C</text><path d="M40 176 q30 -16 60 0 M180 40 q30 -14 52 2" stroke="#FFC93C" stroke-width="6" fill="none" stroke-linecap="round"/></svg>`,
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
  {id:"workshop", name:"Sentence Workshop", cn:"句型工坊", icon:"iconWorkshop", color:"#E3F6F3", audio:"mode_workshop", max:16},
  {id:"story", name:"Story Time", cn:"故事时间", icon:"iconStory", color:"#EFE9FF", audio:"mode_story", max:6},
  {id:"games", name:"Game Zone", cn:"游戏区", icon:"iconGames", color:"#FFE3E3", audio:"mode_games", max:17},
  {id:"quiz", name:"Challenge Quiz", cn:"自查挑战", icon:"iconQuiz", color:"#FFF3D6", audio:"mode_quiz", max:12, wide:true}
];
const $ = s => document.querySelector(s);
function shuffle(a){ a=a.slice(); for(let i=a.length-1;i>0;i--){ const j=Math.floor(Math.random()*(i+1)); [a[i],a[j]]=[a[j],a[i]]; } return a; }
function spkBtn(audioId, small){ return `<button class="spk${small?" small":""}" data-audio="${audioId}" aria-label="Listen">${SVG.spk}</button>`; }
let curAudio=null, curBtn=null;
function stopAudio(){ if(curAudio){ try{curAudio.pause();}catch(e){} curAudio=null; } if(curBtn){curBtn.classList.remove("playing"); curBtn=null;} }
function play(id, btn, done){
  stopAudio();
  const a=new Audio("assets/audio/"+id+".mp3"); curAudio=a;
  if(btn){ curBtn=btn; btn.classList.add("playing"); }
  let finished=false;
  const fin=()=>{ if(finished) return; finished=true; if(curBtn){curBtn.classList.remove("playing"); curBtn=null;} if(done) done(); };
  a.onended=fin; a.onerror=fin;
  a.play().catch(fin);
  setTimeout(fin, 10000);
  return a;
}
function playSeq(ids, done){
  if(!ids.length){ if(done) done(); return; }
  play(ids[0], null, ()=>playSeq(ids.slice(1), done));
}
document.addEventListener("click", e=>{
  const b=e.target.closest("[data-audio]");
  if(b){ e.stopPropagation(); play(b.dataset.audio, b); }
});
const LS_KEY="sm3u1_progress_v1";
let progress={best:{vocab:0,workshop:0,story:0,quiz:0}, games:{scramble:0,memory:0,listen:0}};
try{ const saved=JSON.parse(localStorage.getItem(LS_KEY)); if(saved&&saved.best) progress=saved; }catch(e){}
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
  $("#logoCorner").innerHTML=SVG.logo;
  $("#homeStarIcon").innerHTML=SVG.star;
  document.querySelectorAll(".runStarIcon").forEach(el=>el.innerHTML=SVG.star);
  $("#homeStars").textContent=totalStars();
  $("#owlBtn").innerHTML=SVG.owl;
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
    card.addEventListener("click", ()=>startMode(m.id));
    grid.appendChild(card);
  });
}
$("#owlBtn").addEventListener("click", ()=>play("title", null));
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
function iconOf(id){ return SVG[id] || SVG.english; }
function subjById(id){ return DATA.subjects.find(s=>s.id===id) || DATA.schoolLife.find(s=>s.id===id); }
function vocabItem(id){
  return DATA.subjects.find(s=>s.id===id) || DATA.schoolLife.find(s=>s.id===id) || DATA.activities.find(s=>s.id===id);
}
function wordOf(id){
  const v=vocabItem(id); return v ? (v.word||v.phrase) : id;
}
/* ================= VOCAB ================= */
const LETTER_EXAMPLES = {A:"Art",B:"Book",C:"Code",D:"Desk",E:"English",G:"Geography",H:"History",I:"I.T.",L:"Library",M:"Music",P:"P.E.",S:"Science",T:"Timetable"};
function startVocab(){
  run.state={tab:"subjects", seen:new Set(), phase:"explore"};
  run.stars=0; run.total=6;
  setProgress(0,6); setFeedback("Tap a card, listen and learn! 点卡片听一听","good"); hideNext();
  renderVocabExplore();
}
function vocabSet(tab){
  if(tab==="subjects") return DATA.subjects.map(s=>({id:s.id, word:s.word, cn:s.cn, icon:s.icon, wAudio:"w_"+s.id, ex:s.ex, xAudio:"x_"+s.id}));
  if(tab==="school") return DATA.schoolLife.map(s=>({id:s.id, word:s.word, cn:s.cn, icon:s.icon, wAudio:"w_"+s.id, ex:s.ex, xAudio:"x_"+s.id}));
  return DATA.activities.map(s=>({id:s.id, word:s.phrase, cn:s.cn, icon:s.icon, wAudio:"a_"+s.id, ex:s.ex, xAudio:"x_"+s.id}));
}
function renderVocabExplore(){
  const st=run.state;
  const tabs=[["subjects","Subjects 科目"],["school","School Life 校园"],["activities","Activities 活动"],["letters","ABC Letters 字母"]];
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
  if(st.tab==="letters"){ renderLetters(); return; }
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
          <div class="d-cn">${v.cn}</div>
          <div class="d-ex"><span>${v.ex}</span>${spkBtn(v.xAudio,true)}</div>
        </div>`;
      play(v.wAudio);
    });
  });
}
function renderLetters(){
  const main=$("#vocabMain");
  main.innerHTML=`
    <div class="letter-grid" id="letterGrid">
      ${DATA.letters.map(L=>`<button class="letter-tile" data-letter="${L}">${L}</button>`).join("")}
    </div>
    <div class="letter-note" id="letterNote">Tap a letter! 点一点字母</div>`;
  document.querySelectorAll(".letter-tile").forEach(t=>{
    t.addEventListener("click", ()=>{
      document.querySelectorAll(".letter-tile").forEach(x=>x.classList.remove("on"));
      t.classList.add("on");
      const L=t.dataset.letter;
      const ex=LETTER_EXAMPLES[L];
      $("#letterNote").textContent = ex ? `${L} is for ${ex}.` : `The letter ${L}.`;
      play("L_"+L);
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
          <div class="lc-icon">${iconOf(v.icon)}</div>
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
  const lb=shuffle(DATA.likeBuilder).slice(0,4);
  const sp=shuffle(DATA.spelling).slice(0,6);
  const hb=shuffle(DATA.haveToBuilder).slice(0,3);
  const ba=shuffle(DATA.beforeAfter).slice(0,3);
  run.rounds=[
    {kind:"builder", item:lb[0], phase:"I like... 造句"},
    {kind:"spelling", item:sp[0]},
    {kind:"builder", item:hb[0], phase:"School rules 校规"},
    {kind:"builder", item:lb[1], phase:"I like... 造句"},
    {kind:"spelling", item:sp[1]},
    {kind:"beforeafter", item:ba[0]},
    {kind:"builder", item:lb[2], phase:"I like... 造句"},
    {kind:"spelling", item:sp[2]},
    {kind:"builder", item:hb[1], phase:"School rules 校规"},
    {kind:"spelling", item:sp[3]},
    {kind:"builder", item:lb[3], phase:"I like... 造句"},
    {kind:"beforeafter", item:ba[1]},
    {kind:"spelling", item:sp[4]},
    {kind:"builder", item:hb[2], phase:"School rules 校规"},
    {kind:"spelling", item:sp[5]},
    {kind:"beforeafter", item:ba[2]}
  ];
  run.idx=0; run.stars=0; run.total=16;
  renderWorkshopRound();
}
function renderWorkshopRound(){
  const r=run.rounds[run.idx];
  setProgress(run.idx, 16); setFeedback(""); hideNext();
  if(r.kind==="builder") renderBuilderItem(r.item, r.phase);
  else if(r.kind==="spelling") renderSpellingItem(r.item);
  else renderBeforeAfterItem(r.item);
}
function workshopNext(){
  run.idx++;
  if(run.idx>=16){ finishRun(16, s=>{ if(s>progress.best.workshop) progress.best.workshop=s; }); }
  else renderWorkshopRound();
}
function renderBuilderItem(item, phase){
  const st={pos:0, mistakes:0, done:false};
  run.state.round=st;
  $("#gameBody").innerHTML=`
    <div class="bld-pic"><div class="picbox">${iconOf(item.pic)}</div></div>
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
          showNext(workshopNext, run.idx>=15 ? "Finish ★" : "Next ›");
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
  const idx=DATA.spelling.indexOf(item);
  const st={tried:false, done:false};
  run.state.round=st;
  const opts=shuffle(item.options);
  $("#gameBody").innerHTML=`
    <div class="bld-phase">SPELLING -ing 拼写挑战</div>
    <div class="q-row" style="justify-content:center">
      <div class="q-text">${item.verb} + -ing = ?</div>
      ${spkBtn("sp_v"+idx)}
    </div>
    <div class="opt-list" id="optList">
      ${opts.map(o=>`<div class="opt" data-opt="${o}" ${o===item.ing?'data-correct="1"':""}><span class="o-text">${o}</span></div>`).join("")}
    </div>
    <div class="rule-box" id="ruleBox">${item.rule}</div>`;
  document.querySelectorAll(".opt").forEach(o=>{
    o.addEventListener("click", ()=>{
      if(st.done) return;
      if(o.dataset.opt===item.ing){
        st.done=true;
        o.classList.add("right");
        o.innerHTML=`<span class="o-text">${item.ing}</span>${spkBtn("sp_i"+idx,true)}`;
        $("#ruleBox").classList.add("show");
        if(!st.tried) awardStar();
        setFeedback("Yes! That's right!", "good");
        play("sp_i"+idx);
        showNext(workshopNext, run.idx>=15 ? "Finish ★" : "Next ›");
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
function renderBeforeAfterItem(item){
  const idx=DATA.beforeAfter.indexOf(item);
  const st={tried:false, done:false};
  run.state.round=st;
  const opts=shuffle(["before","after"]);
  $("#gameBody").innerHTML=`
    <div class="bld-phase">BEFORE / AFTER 之前还是之后？</div>
    <div class="q-row" style="justify-content:center">
      <div class="q-text" style="text-align:center">${item.blank}</div>
    </div>
    <div class="opt-list" id="optList">
      ${opts.map(o=>`<div class="opt" data-opt="${o}" ${o===item.answer?'data-correct="1"':""}><span class="o-text">${o}</span>${spkBtn("t_"+o,true)}</div>`).join("")}
    </div>
    <div class="bld-done" id="baDone"><span>${item.sent}</span>${spkBtn("ba_"+idx,true)}</div>`;
  document.querySelectorAll(".opt").forEach(o=>{
    o.addEventListener("click", ()=>{
      if(st.done) return;
      if(o.dataset.opt===item.answer){
        st.done=true;
        o.classList.add("right");
        $("#baDone").classList.add("show");
        if(!st.tried) awardStar();
        setFeedback("Yes! That's right!", "good");
        play("ba_"+idx);
        showNext(workshopNext, run.idx>=15 ? "Finish ★" : "Next ›");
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
  run.stars=gamesStars(); run.total=17;
  setProgress(0,17); $("#progText").textContent="★ "+gamesStars()+" / 17";
  $("#progFill").style.width=(gamesStars()/17*100)+"%";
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
        <span class="g-stars">${SVG.star} ${progress.games.listen} / 8</span>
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
  const subj=subjById(sid);
  const word=subj.word.replace(/\./g,"");
  const st={pos:0, mistakes:0, done:false};
  run.state.round=st;
  setProgress(run.idx, 6); setFeedback(""); hideNext();
  let letters=shuffle(word.split(""));
  if(letters.join("")===word) letters=shuffle(letters);
  $("#gameBody").innerHTML=`
    <div class="scr-stage">
      <div class="scr-icon">${iconOf(subj.icon)}</div>
      <div class="q-row" style="justify-content:center;margin-top:6px">
        <div class="q-text">Spell the subject!</div>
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
  DATA.memorySubjects.forEach(id=>{
    cards.push({id, kind:"icon"});
    cards.push({id, kind:"word"});
  });
  cards=shuffle(cards);
  $("#gameBody").innerHTML=`
    <div class="mem-moves" id="memMoves">Moves: 0 · Pairs: 0 / 6</div>
    <div class="mem-grid" id="memGrid">
      ${cards.map((c,i)=>{
        const subj=subjById(c.id);
        const face = c.kind==="icon"
          ? `${iconOf(subj.icon)}`
          : `<div class="mem-word" style="font-size:20px">${subj.word}</div>`;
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
  run.idx=0; run.stars=0; run.total=8;
  $("#gameTitle").textContent="Listen & Tap";
  renderListenRound();
}
function renderListenRound(){
  const r=run.rounds[run.idx];
  const st={tried:false, done:false};
  run.state.round=st;
  setProgress(run.idx, 8); setFeedback(""); hideNext();
  const opts=shuffle(r.options);
  $("#gameBody").innerHTML=`
    <div class="listen-top">
      <button class="listen-big" id="listenBtn" aria-label="Listen">${SVG.spk}</button>
      <div class="listen-hint">Listen! Tap the right one. 听一听，点对的</div>
    </div>
    <div class="listen-grid" id="listenGrid">
      ${opts.map(id=>{
        if(r.kind==="letter"){
          return `<div class="listen-card" data-vid="${id}" ${id===r.target?'data-correct="1"':""}>
            <div class="lc-letter">${id}</div>
            <div class="l-word">${id}</div>
          </div>`;
        }
        const v=vocabItem(id);
        return `<div class="listen-card" data-vid="${id}" ${id===r.target?'data-correct="1"':""}>
          <div class="lc-icon">${iconOf(v.icon)}</div>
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
          if(run.idx>=8){ finishRun(8, s=>{ if(s>progress.games.listen) progress.games.listen=s; }, "games"); }
          else renderListenRound();
        }, run.idx>=7 ? "Finish ★" : "Next ›");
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
renderHome();
"""

html = HTML.replace("__DATA__", json.dumps(DATA, ensure_ascii=False)).replace("__JS__", JS)
out = os.path.join(APP, "index.html")
with open(out, "w") as f:
    f.write(html)
print("written", out, len(html))
