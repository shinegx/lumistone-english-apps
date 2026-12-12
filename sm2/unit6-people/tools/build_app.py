# -*- coding: utf-8 -*-
"""Build index.html for SM2 Unit 6 'People' app from content.py (single source of truth).
Design system cloned from SM3 Unit 1 (layout, colors, fonts, mode cards, results)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import (FACE, FEELINGS, MONTHS, PHONICS, FEEL_BUILDER, BDAY_BUILDER,
                     SPELLING, STORY, VOCAB_CHECK, SCRAMBLE, MEMORY_FEELINGS,
                     LISTEN_GAME, QUIZ, LETTERS, tiles_of, word_audio_id)

APP = os.path.expanduser("~/workspace/lumistone-apps/sm2/unit6-people")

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
    "face": FACE, "feelings": FEELINGS, "months": MONTHS, "phonics": PHONICS,
    "feelBuilder": builder_data(FEEL_BUILDER, "fb"),
    "bdayBuilder": builder_data(BDAY_BUILDER, "bb"),
    "spelling": SPELLING, "story": STORY, "vocabCheck": VOCAB_CHECK,
    "scramble": SCRAMBLE, "memoryFeelings": MEMORY_FEELINGS,
    "listenGame": LISTEN_GAME, "quiz": QUIZ, "letters": LETTERS,
}

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<title>Super Minds 2 · Unit 6 — People</title>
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
      <div class="home-sub">SUPER MINDS 2 · UNIT 6</div>
      <h1 class="home-title"><span class="hl">People</span></h1>
      <div class="home-cn">脸、心情与生日月份</div>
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
      <div>LumiStone 光石语言学苑 · Super Minds 2 Unit 6</div>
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
function faceIcon(part){
  const HL="#FF6B6B", SKIN="#FFD9B3", INK="#26324D", HAIR="#7A4A21";
  const earFill = part==="ears" ? HL : SKIN;
  const earRx = part==="ears" ? 20 : 15, earRy = part==="ears" ? 26 : 21;
  let g = "";
  const earCx = part==="ears" ? 32 : 40;
  g += `<ellipse cx="${earCx}" cy="106" rx="${earRx}" ry="${earRy}" fill="${earFill}"/>`;
  g += `<ellipse cx="${200-earCx}" cy="106" rx="${earRx}" ry="${earRy}" fill="${earFill}"/>`;
  if(part==="ears"){
    g += `<path d="M30 92 Q42 106 30 120 M170 92 Q158 106 170 120" stroke="#D64545" stroke-width="6" fill="none" stroke-linecap="round"/>`;
  }
  g += `<circle cx="100" cy="102" r="62" fill="${SKIN}"/>`;
  g += `<path d="M38 98 Q34 32 100 30 Q166 32 162 98 Q150 56 100 54 Q50 56 38 98Z" fill="${part==="hair"?HL:HAIR}"/>`;
  // brows
  g += `<path d="M64 84 Q78 76 92 84 M108 84 Q122 76 136 84" stroke="${INK}" stroke-width="5" fill="none" stroke-linecap="round"/>`;
  // eyes
  if(part==="eyes"){
    g += `<circle cx="78" cy="100" r="13" fill="#fff"/><circle cx="122" cy="100" r="13" fill="#fff"/>`;
    g += `<circle cx="78" cy="100" r="8" fill="${HL}"/><circle cx="122" cy="100" r="8" fill="${HL}"/>`;
    g += `<circle cx="78" cy="100" r="3.5" fill="${INK}"/><circle cx="122" cy="100" r="3.5" fill="${INK}"/>`;
  }else{
    g += `<circle cx="78" cy="100" r="6" fill="${INK}"/><circle cx="122" cy="100" r="6" fill="${INK}"/>`;
    g += `<circle cx="80" cy="98" r="2" fill="#fff"/><circle cx="124" cy="98" r="2" fill="#fff"/>`;
  }
  if(part==="glasses"){
    g += `<circle cx="78" cy="100" r="21" fill="none" stroke="${HL}" stroke-width="8"/>`;
    g += `<circle cx="122" cy="100" r="21" fill="none" stroke="${HL}" stroke-width="8"/>`;
    g += `<path d="M99 96 Q100 90 101 96 M57 94 L40 86 M143 94 L160 86" stroke="${HL}" stroke-width="7" fill="none" stroke-linecap="round"/>`;
  }
  // nose
  if(part==="nose"){
    g += `<path d="M100 100 L112 126 Q100 134 88 126Z" fill="${HL}"/>`;
  }else{
    g += `<path d="M101 104 Q108 118 99 124" stroke="#D89A6A" stroke-width="5" fill="none" stroke-linecap="round"/>`;
  }
  // cheeks
  const chR = part==="cheeks" ? 17 : 11;
  const chF = part==="cheeks" ? HL : "#FFB3C1";
  const chO = part==="cheeks" ? ".95" : ".8";
  g += `<circle cx="60" cy="128" r="${chR}" fill="${chF}" opacity="${chO}"/>`;
  g += `<circle cx="140" cy="128" r="${chR}" fill="${chF}" opacity="${chO}"/>`;
  // mouth
  if(part==="mouth"){
    g += `<ellipse cx="100" cy="141" rx="19" ry="11" fill="${HL}"/>`;
    g += `<path d="M83 141 Q100 149 117 141" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/>`;
  }else{
    g += `<path d="M83 139 Q100 153 117 139" stroke="${INK}" stroke-width="5" fill="none" stroke-linecap="round"/>`;
  }
  // chin
  if(part==="chin"){
    g += `<path d="M76 150 Q100 170 124 150" stroke="${HL}" stroke-width="9" fill="none" stroke-linecap="round"/>`;
  }
  if(part==="face"){
    g += `<circle cx="100" cy="102" r="74" fill="none" stroke="${HL}" stroke-width="7" stroke-dasharray="14 10" stroke-linecap="round"/>`;
  }
  return `<svg viewBox="0 0 200 200">${g}</svg>`;
}
function feelIcon(kind){
  const INK="#26324D";
  const faceFill = kind==="angry" ? "#FFB37A" : (kind==="scared" ? "#FFE9A8" : "#FFD93C");
  let g = `<circle cx="100" cy="100" r="68" fill="${faceFill}"/>`;
  const cheeks = `<circle cx="58" cy="124" r="12" fill="#FFB3C1" opacity=".85"/><circle cx="142" cy="124" r="12" fill="#FFB3C1" opacity=".85"/>`;
  if(kind==="happy"){
    g += `<path d="M58 92 Q72 78 86 92 M114 92 Q128 78 142 92" stroke="${INK}" stroke-width="7" fill="none" stroke-linecap="round"/>`;
    g += `<path d="M66 118 Q100 152 134 118" stroke="${INK}" stroke-width="7" fill="none" stroke-linecap="round"/>` + cheeks;
  }else if(kind==="sad"){
    g += `<path d="M58 92 L88 80 M142 92 L112 80" stroke="${INK}" stroke-width="6" stroke-linecap="round"/>`;
    g += `<circle cx="73" cy="104" r="6" fill="${INK}"/><circle cx="127" cy="104" r="6" fill="${INK}"/>`;
    g += `<path d="M74 146 Q100 126 126 146" stroke="${INK}" stroke-width="7" fill="none" stroke-linecap="round"/>`;
    g += `<path d="M52 112 Q40 132 52 142 Q64 132 52 112Z" fill="#4EA8FF"/>`;
  }else if(kind==="angry"){
    g += `<path d="M54 78 L90 96 M146 78 L110 96" stroke="${INK}" stroke-width="9" stroke-linecap="round"/>`;
    g += `<circle cx="73" cy="108" r="6" fill="${INK}"/><circle cx="127" cy="108" r="6" fill="${INK}"/>`;
    g += `<path d="M72 148 Q100 128 128 148" stroke="${INK}" stroke-width="7" fill="none" stroke-linecap="round"/>`;
    g += `<path d="M36 52 q-10 -14 2 -24 M164 52 q10 -14 -2 -24" stroke="#FF6B6B" stroke-width="7" fill="none" stroke-linecap="round"/>`;
  }else if(kind==="scared"){
    g += `<path d="M56 72 Q73 60 90 72 M110 72 Q127 60 144 72" stroke="${INK}" stroke-width="6" fill="none" stroke-linecap="round"/>`;
    g += `<circle cx="73" cy="98" r="14" fill="#fff"/><circle cx="127" cy="98" r="14" fill="#fff"/>`;
    g += `<circle cx="73" cy="100" r="5" fill="${INK}"/><circle cx="127" cy="100" r="5" fill="${INK}"/>`;
    g += `<ellipse cx="100" cy="140" rx="13" ry="17" fill="${INK}"/>`;
    g += `<path d="M160 66 Q148 86 160 96 Q172 86 160 66Z" fill="#4EA8FF"/>`;
  }else if(kind==="tired"){
    g += `<path d="M56 96 Q73 106 90 96 M110 96 Q127 106 144 96" stroke="${INK}" stroke-width="7" fill="none" stroke-linecap="round"/>`;
    g += `<ellipse cx="100" cy="140" rx="12" ry="15" fill="#B5654D"/>`;
    g += `<text x="146" y="52" font-size="34" font-weight="bold" fill="#7B61C9">Z</text>`;
    g += `<text x="166" y="32" font-size="24" font-weight="bold" fill="#7B61C9">z</text>`;
  }else if(kind==="excited"){
    const star=(cx,cy)=>`<path d="M${cx} ${cy-16} l5 11 12 1 -9 8 3 12 -11 -6 -11 6 3 -12 -9 -8 12 -1z" fill="#FF9F1C" stroke="#E8A90C" stroke-width="2"/>`;
    g += star(72,94) + star(128,94);
    g += `<path d="M64 120 Q100 168 136 120 Q100 136 64 120Z" fill="#8A3324"/>`;
    g += `<path d="M84 140 Q100 152 116 140 Q100 146 84 140Z" fill="#FF8FAB"/>` + cheeks;
    g += `<path d="M30 60 l4 10 10 4 -10 4 -4 10 -4 -10 -10 -4 10 -4z M170 44 l3 8 8 3 -8 3 -3 8 -3 -8 -8 -3 8 -3z" fill="#FFC93C"/>`;
  }
  return `<svg viewBox="0 0 200 200">${g}</svg>`;
}
const MONTH_MOTIFS = {
  1:`<path d="M100 132 v34 M85 141 l30 17 M115 141 l-30 17" stroke="#4EA8FF" stroke-width="5" stroke-linecap="round"/>`,
  2:`<path d="M100 162 Q78 146 84 134 Q90 124 100 134 Q110 124 116 134 Q122 146 100 162Z" fill="#FF6B6B"/>`,
  3:`<path d="M100 164 v-24 M100 146 Q84 146 82 130 Q98 130 100 146 M100 140 Q116 140 118 124 Q102 124 100 140" stroke="#5BCB77" stroke-width="6" fill="none" stroke-linecap="round"/>`,
  4:`<path d="M82 130 q-8 14 0 20 q8 -6 0 -20 M100 126 q-8 14 0 20 q8 -6 0 -20 M118 130 q-8 14 0 20 q8 -6 0 -20" fill="#4EA8FF"/>`,
  5:`<circle cx="100" cy="136" r="8" fill="#FFC93C"/><circle cx="100" cy="122" r="8" fill="#FF8FAB"/><circle cx="114" cy="132" r="8" fill="#FF8FAB"/><circle cx="108" cy="148" r="8" fill="#FF8FAB"/><circle cx="92" cy="148" r="8" fill="#FF8FAB"/><circle cx="86" cy="132" r="8" fill="#FF8FAB"/>`,
  6:`<circle cx="100" cy="144" r="14" fill="#FFC93C"/><path d="M100 118 v-8 M100 178 v-8 M74 144 h-8 M134 144 h-8 M82 126 l-6 -6 M124 168 l-6 -6 M118 126 l6 -6 M76 168 l6 -6" stroke="#FF9F1C" stroke-width="5" stroke-linecap="round"/>`,
  7:`<path d="M86 140 h28 l-14 28z" fill="#E8B06A"/><circle cx="100" cy="134" r="15" fill="#FF8FAB"/><circle cx="100" cy="127" r="4.5" fill="#FF6B6B"/>`,
  8:`<circle cx="100" cy="148" r="18" fill="#fff"/><path d="M100 130 a18 18 0 0116 26 L100 148Z" fill="#FF6B6B"/><path d="M116 156 a18 18 0 01-32 0 L100 148Z" fill="#FFC93C"/><path d="M84 156 a18 18 0 0116 -26 L100 148Z" fill="#4EA8FF"/><circle cx="100" cy="148" r="18" fill="none" stroke="#B9C7DE" stroke-width="3"/>`,
  9:`<circle cx="100" cy="146" r="19" fill="#FF6B6B"/><path d="M100 128 q2 -10 12 -12 M100 128 q-12 -8 -20 0 q8 8 20 0" stroke="#5BCB77" stroke-width="6" fill="none" stroke-linecap="round"/>`,
  10:`<ellipse cx="100" cy="146" rx="24" ry="19" fill="#FF9F1C"/><path d="M100 128 q0 -10 8 -12" stroke="#5BCB77" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M86 146 l7 -7 7 7 M104 146 l7 -7 7 7" stroke="#26324D" stroke-width="4" fill="none" stroke-linecap="round"/>`,
  11:`<path d="M100 120 L108 134 L122 128 L116 142 L128 144 L114 154 L118 166 L104 160 L100 172 L96 160 L82 166 L86 154 L72 144 L84 142 L78 128 L92 134Z" fill="#D9822B"/><path d="M100 128 V166 M100 140 L88 134 M100 140 L112 134 M100 152 L90 148 M100 152 L110 148" stroke="#96683C" stroke-width="3.5" fill="none" stroke-linecap="round"/>`,
  12:`<path d="M100 118 L122 146 H110 L128 168 H72 L90 146 H78Z" fill="#2E9E4F"/><rect x="94" y="168" width="12" height="10" fill="#96683C"/><circle cx="100" cy="140" r="5" fill="#FFC93C"/><circle cx="88" cy="156" r="5" fill="#FF6B6B"/><circle cx="112" cy="156" r="5" fill="#4EA8FF"/>`
};
function monthIcon(n){
  return `<svg viewBox="0 0 200 200">
    <rect x="34" y="42" width="132" height="128" rx="16" fill="#fff" stroke="#B9C7DE" stroke-width="6"/>
    <path d="M34 58 Q34 42 50 42 H150 Q166 42 166 58 V78 H34Z" fill="#FF6B6B"/>
    <circle cx="66" cy="42" r="8" fill="#26324D"/><circle cx="134" cy="42" r="8" fill="#26324D"/>
    <text x="100" y="114" font-size="42" font-weight="bold" fill="#26324D" text-anchor="middle">${n}</text>
    ${MONTH_MOTIFS[n]}
  </svg>`;
}
function kidFigure(x,y,color,lean){
  const dx = lean||0;
  return `<g stroke="${color}" stroke-width="9" stroke-linecap="round" fill="none">
    <path d="M${x} ${y+22} L${x+dx} ${y+62}"/>
    <path d="M${x+dx} ${y+62} L${x-16} ${y+98} M${x+dx} ${y+62} L${x+18} ${y+98}"/>
    <path d="M${x+dx/2} ${y+36} L${x+34} ${y+44} M${x+dx/2} ${y+36} L${x-30} ${y+50}"/>
  </g><circle cx="${x}" cy="${y}" r="17" fill="#FFD9B3"/>`;
}
const SVG = {
  star: '<svg viewBox="0 0 24 24"><path fill="#FFC93C" stroke="#E8A90C" stroke-width="1.4" d="M12 2.2l2.9 6.2 6.8.8-5 4.7 1.3 6.7L12 17.3l-6 3.3 1.3-6.7-5-4.7 6.8-.8z"/></svg>',
  starGrey: '<svg viewBox="0 0 24 24"><path fill="#DCE5F2" stroke="#B9C7DE" stroke-width="1.4" d="M12 2.2l2.9 6.2 6.8.8-5 4.7 1.3 6.7L12 17.3l-6 3.3 1.3-6.7-5-4.7 6.8-.8z"/></svg>',
  spk: '<svg viewBox="0 0 24 24"><path d="M3 9v6h4l6 5V4L7 9H3z"/><path d="M16 8.5a5 5 0 010 7M18.5 6a8.5 8.5 0 010 12" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/></svg>',
  ph_cake: `<svg viewBox="0 0 200 200"><ellipse cx="100" cy="168" rx="72" ry="12" fill="#B9C7DE"/><rect x="44" y="118" width="112" height="44" rx="10" fill="#FF8FAB"/><rect x="58" y="84" width="84" height="38" rx="10" fill="#FFF3D6"/><path d="M58 92 q10 12 21 0 q10 12 21 0 q10 12 21 0 q10 12 21 0" fill="#FF8FAB"/><path d="M74 84 V62 M100 84 V56 M126 84 V62" stroke="#4EA8FF" stroke-width="7" stroke-linecap="round"/><path d="M74 50 q6 8 0 13 q-6 -5 0 -13 M100 44 q6 8 0 13 q-6 -5 0 -13 M126 50 q6 8 0 13 q-6 -5 0 -13" fill="#FFC93C"/><circle cx="70" cy="140" r="7" fill="#FF6B6B"/><circle cx="100" cy="146" r="7" fill="#FF6B6B"/><circle cx="130" cy="140" r="7" fill="#FF6B6B"/></svg>`,
  ph_plane: `<svg viewBox="0 0 200 200"><circle cx="158" cy="44" r="20" fill="#FFC93C"/><path d="M52 60 q14 -14 32 -6 q6 -12 22 -10 q14 2 16 14 q14 0 14 12 q0 12 -16 12 H56 q-14 0 -14 -11 q0 -9 10 -11z" fill="#DFF3FF"/><path d="M18 124 Q24 100 70 96 L150 92 Q184 92 184 108 Q184 124 148 126 L44 132 Q16 133 18 124Z" fill="#4EA8FF"/><path d="M34 100 L18 66 L44 66 L58 96Z" fill="#FF6B6B"/><path d="M92 124 L70 160 L104 160 L122 126Z" fill="#2F7FD1"/><circle cx="84" cy="110" r="6" fill="#fff"/><circle cx="106" cy="109" r="6" fill="#fff"/><circle cx="128" cy="108" r="6" fill="#fff"/><circle cx="150" cy="107" r="6" fill="#fff"/><path d="M30 168 h140" stroke="#B9C7DE" stroke-width="7" stroke-linecap="round" stroke-dasharray="16 12"/></svg>`,
  ph_train: `<svg viewBox="0 0 200 200"><circle cx="52" cy="34" r="13" fill="#DCE5F2"/><circle cx="76" cy="24" r="10" fill="#DCE5F2"/><rect x="44" y="46" width="20" height="34" rx="5" fill="#26324D"/><rect x="128" y="50" width="48" height="72" rx="10" fill="#7B61C9"/><rect x="138" y="62" width="28" height="28" rx="6" fill="#BFE9FF"/><rect x="30" y="80" width="104" height="42" rx="20" fill="#FF6B6B"/><circle cx="36" cy="101" r="9" fill="#FFC93C"/><path d="M92 80 q4 -16 18 -16 q14 0 16 16z" fill="#FFC93C"/><rect x="24" y="122" width="158" height="12" rx="6" fill="#26324D"/><circle cx="62" cy="152" r="19" fill="#26324D"/><circle cx="62" cy="152" r="7" fill="#B9C7DE"/><circle cx="112" cy="152" r="19" fill="#26324D"/><circle cx="112" cy="152" r="7" fill="#B9C7DE"/><circle cx="156" cy="156" r="15" fill="#26324D"/><circle cx="156" cy="156" r="6" fill="#B9C7DE"/><path d="M14 180 h172" stroke="#96683C" stroke-width="7" stroke-linecap="round"/></svg>`,
  ph_snail: `<svg viewBox="0 0 200 200"><path d="M28 164 Q24 138 58 134 L128 128 Q150 104 168 108 Q184 112 180 130 Q176 148 156 150 L150 164Z" fill="#5BCB77"/><circle cx="82" cy="96" r="50" fill="#FF9F1C"/><circle cx="82" cy="96" r="34" fill="#FFB84D"/><circle cx="82" cy="96" r="19" fill="#FFD9A0"/><circle cx="82" cy="96" r="7" fill="#B07D4F"/><path d="M158 110 L148 78 M172 112 L176 80" stroke="#5BCB77" stroke-width="8" stroke-linecap="round"/><circle cx="147" cy="74" r="9" fill="#5BCB77"/><circle cx="177" cy="76" r="9" fill="#5BCB77"/><circle cx="147" cy="74" r="4" fill="#26324D"/><circle cx="177" cy="76" r="4" fill="#26324D"/><path d="M14 178 h172" stroke="#B9C7DE" stroke-width="7" stroke-linecap="round"/></svg>`,
  ph_mail: `<svg viewBox="0 0 200 200"><rect x="26" y="54" width="148" height="98" rx="14" fill="#fff" stroke="#4EA8FF" stroke-width="7"/><path d="M30 62 L100 116 L170 62" fill="none" stroke="#4EA8FF" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><rect x="138" y="66" width="24" height="28" rx="4" fill="#FF8FAB"/><path d="M100 146 Q84 134 88 124 Q92 116 100 124 Q108 116 112 124 Q116 134 100 146Z" fill="#FF6B6B"/></svg>`,
  ph_day: `<svg viewBox="0 0 200 200"><circle cx="100" cy="86" r="40" fill="#FFC93C"/><path d="M100 24 v-12 M100 160 v-12 M38 86 H26 M174 86 h-12 M56 42 l-9 -9 M153 139 l-9 -9 M144 42 l9 -9 M47 139 l9 -9" stroke="#FF9F1C" stroke-width="8" stroke-linecap="round"/><circle cx="86" cy="80" r="5" fill="#26324D"/><circle cx="114" cy="80" r="5" fill="#26324D"/><path d="M84 96 Q100 110 116 96" stroke="#26324D" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M44 168 q12 -20 34 -14 q8 -16 28 -14 q18 2 24 16 q20 -4 28 12 q4 14 -14 14 H58 q-18 0 -14 -14z" fill="#DFF3FF"/></svg>`,
  ph_play: `<svg viewBox="0 0 200 200"><circle cx="100" cy="104" r="66" fill="#fff" stroke="#26324D" stroke-width="6"/><path d="M100 82 L121 97 L113 122 L87 122 L79 97Z" fill="#26324D"/><path d="M100 82 V58 M121 97 L144 88 M113 122 L128 142 M87 122 L72 142 M79 97 L56 88" stroke="#26324D" stroke-width="5"/><path d="M58 58 Q72 66 72 82 M142 58 Q128 66 128 82 M52 128 Q66 124 74 136 M148 128 Q134 124 126 136" stroke="#26324D" stroke-width="5" fill="none"/><path d="M34 44 l3 9 9 3 -9 3 -3 9 -3 -9 -9 -3 9 -3z M168 30 l2.5 7 7 2.5 -7 2.5 -2.5 7 -2.5 -7 -7 -2.5 7 -2.5z" fill="#FFC93C"/></svg>`,
  scene_party: `<svg viewBox="0 0 280 200"><path d="M10 14 Q140 52 270 14" stroke="#B9C7DE" stroke-width="5" fill="none"/><path d="M40 26 l14 24 14 -20z" fill="#FF6B6B"/><path d="M96 36 l14 24 14 -20z" fill="#FFC93C"/><path d="M152 36 l14 24 14 -20z" fill="#2EC4B6"/><path d="M208 26 l14 24 14 -20z" fill="#FF8FAB"/><ellipse cx="42" cy="104" rx="24" ry="30" fill="#FF6B6B"/><path d="M42 134 q-6 18 4 34" stroke="#8A97AD" stroke-width="4" fill="none"/><ellipse cx="238" cy="104" rx="24" ry="30" fill="#4EA8FF"/><path d="M238 134 q6 18 -4 34" stroke="#8A97AD" stroke-width="4" fill="none"/><ellipse cx="140" cy="182" rx="66" ry="10" fill="#B9C7DE"/><rect x="88" y="138" width="104" height="40" rx="9" fill="#FF8FAB"/><rect x="102" y="106" width="76" height="36" rx="9" fill="#FFF3D6"/><path d="M118 106 V88 M140 106 V82 M162 106 V88" stroke="#4EA8FF" stroke-width="6" stroke-linecap="round"/><path d="M118 78 q5 7 0 11 q-5 -4 0 -11 M140 72 q5 7 0 11 q-5 -4 0 -11 M162 78 q5 7 0 11 q-5 -4 0 -11" fill="#FFC93C"/>${kidFigure(66,116,"#FF6B6B",0)}<path d="M52 104 L66 76 L80 104Z" fill="#7B61C9"/><circle cx="66" cy="74" r="6" fill="#FFC93C"/><path d="M56 118 l2 5 5 1 -4 3 1 5 -4 -3 -4 3 1 -5 -4 -3 5 -1z M76 118 l2 5 5 1 -4 3 1 5 -4 -3 -4 3 1 -5 -4 -3 5 -1z" fill="#FF9F1C"/><path d="M56 132 Q66 144 76 132 Q66 138 56 132Z" fill="#8A3324"/>${kidFigure(216,116,"#2EC4B6",0)}<path d="M202 104 L216 76 L230 104Z" fill="#FF9F1C"/><circle cx="216" cy="74" r="6" fill="#FF6B6B"/><path d="M204 120 Q210 114 216 120 M216 120 Q222 114 228 120" stroke="#26324D" stroke-width="3.5" fill="none" stroke-linecap="round"/><path d="M206 132 Q216 142 226 132" stroke="#26324D" stroke-width="4" fill="none" stroke-linecap="round"/></svg>`,
  scene_tug: `<svg viewBox="0 0 280 200"><path d="M14 182 h252" stroke="#B9C7DE" stroke-width="7" stroke-linecap="round"/>${kidFigure(64,58,"#FF6B6B",-14)}${kidFigure(112,58,"#FF9F1C",-14)}${kidFigure(196,58,"#2EC4B6",14)}${kidFigure(240,58,"#4EA8FF",14)}<path d="M24 100 H256" stroke="#B07D4F" stroke-width="8" stroke-linecap="round"/><path d="M140 100 v30 M140 100 l26 9 -26 9z" fill="#FF6B6B" stroke="#FF6B6B" stroke-width="4"/></svg>`,
  scene_race: `<svg viewBox="0 0 280 200"><path d="M10 184 h260" stroke="#B9C7DE" stroke-width="7" stroke-linecap="round"/><path d="M252 184 V48" stroke="#26324D" stroke-width="7" stroke-linecap="round"/><path d="M252 48 l26 11 -26 11z" fill="#FF6B6B"/><g transform="rotate(-78 104 168)">${kidFigure(78,66,"#FF6B6B",8)}${kidFigure(128,66,"#FF9F1C",8)}</g><rect x="66" y="160" width="40" height="14" rx="7" fill="#7B61C9"/><path d="M44 140 q6 -8 14 -6 M128 128 q8 -6 14 0" stroke="#8A97AD" stroke-width="5" fill="none" stroke-linecap="round"/>${kidFigure(186,66,"#2EC4B6",8)}${kidFigure(228,66,"#4EA8FF",8)}<rect x="204" y="150" width="34" height="13" rx="6" fill="#7B61C9"/></svg>`,
  scene_donkey: `<svg viewBox="0 0 280 200"><path d="M10 186 h260" stroke="#B9C7DE" stroke-width="7" stroke-linecap="round"/><ellipse cx="168" cy="118" rx="66" ry="40" fill="#A8B4C8"/><rect x="122" y="140" width="15" height="44" rx="7" fill="#8A97AD"/><rect x="196" y="140" width="15" height="44" rx="7" fill="#8A97AD"/><path d="M226 96 Q252 84 258 108 Q262 130 240 136 L222 132 Q212 112 226 96Z" fill="#A8B4C8"/><ellipse cx="248" cy="124" rx="16" ry="12" fill="#DCE5F2"/><circle cx="244" cy="122" r="3.5" fill="#26324D"/><circle cx="234" cy="104" r="5" fill="#26324D"/><path d="M222 92 L206 44 Q220 38 228 52 L234 88Z" fill="#A8B4C8"/><path d="M238 90 L236 42 Q250 42 252 58 L248 90Z" fill="#8A97AD"/><path d="M104 104 Q96 140 108 158" stroke="#8A97AD" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M258 108 q16 -6 14 8 q-2 12 -16 8z" fill="#26324D"/><circle cx="256" cy="112" r="6" fill="#FF6B6B"/>${kidFigure(56,66,"#FF6B6B",6)}<rect x="36" y="56" width="42" height="15" rx="7" fill="#26324D"/></svg>`,
  scene_angry: `<svg viewBox="0 0 280 200"><path d="M66 52 q10 -24 40 -20 q10 -18 36 -14 q24 4 28 22 q22 2 22 20 q0 18 -24 18 H84 q-24 0 -18 -26z" fill="#8A97AD"/><path d="M104 92 l-12 24 h16 l-14 26" stroke="#FFC93C" stroke-width="8" fill="none" stroke-linejoin="round"/><circle cx="196" cy="128" r="52" fill="#FFB37A"/><path d="M160 108 L188 122 M232 108 L204 122" stroke="#26324D" stroke-width="8" stroke-linecap="round"/><circle cx="176" cy="132" r="5" fill="#26324D"/><circle cx="216" cy="132" r="5" fill="#26324D"/><path d="M174 162 Q196 146 218 162" stroke="#26324D" stroke-width="7" fill="none" stroke-linecap="round"/></svg>`,
  scene_smile: `<svg viewBox="0 0 280 200"><circle cx="66" cy="88" r="44" fill="#FFD93C"/><path d="M42 80 Q52 70 62 80 M72 80 Q82 70 92 80" stroke="#26324D" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M44 102 Q66 126 88 102" stroke="#26324D" stroke-width="6" fill="none" stroke-linecap="round"/><circle cx="150" cy="76" r="50" fill="#FFD93C"/><path d="M120 68 Q132 56 144 68 M158 68 Q170 56 182 68" stroke="#26324D" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M122 92 Q150 122 178 92" stroke="#26324D" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="228" cy="92" r="40" fill="#FFD93C"/><path d="M206 84 Q215 75 224 84 M234 84 Q243 75 252 84" stroke="#26324D" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M208 104 Q228 126 248 104" stroke="#26324D" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M140 178 Q118 160 126 148 Q132 140 140 150 Q148 140 154 148 Q162 160 140 178Z" fill="#FF6B6B"/><path d="M52 168 Q36 154 42 145 Q47 138 52 146 Q57 138 62 145 Q68 154 52 168Z" fill="#FF8FAB"/><path d="M228 170 Q212 156 218 147 Q223 140 228 148 Q233 140 238 147 Q244 156 228 170Z" fill="#FF8FAB"/></svg>`,
  iconVocab: '<svg viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="16" rx="3" fill="#4EA8FF"/><text x="12" y="16.5" font-size="10" font-weight="bold" fill="#fff" text-anchor="middle">A</text></svg>',
  iconWorkshop: '<svg viewBox="0 0 24 24"><rect x="3" y="13" width="8" height="8" rx="2" fill="#FF6B6B"/><rect x="13" y="13" width="8" height="8" rx="2" fill="#2EC4B6"/><rect x="8" y="4" width="8" height="8" rx="2" fill="#FFC93C"/><text x="7" y="19.5" font-size="6" font-weight="bold" fill="#fff" text-anchor="middle">A</text><text x="17" y="19.5" font-size="6" font-weight="bold" fill="#fff" text-anchor="middle">B</text><text x="12" y="10.5" font-size="6" font-weight="bold" fill="#fff" text-anchor="middle">C</text></svg>',
  iconStory: '<svg viewBox="0 0 24 24"><path d="M12 5 Q8 3 4 4 V19 Q8 18 12 20 Q16 18 20 19 V4 Q16 3 12 5Z" fill="#7B61C9"/><path d="M12 5 V20" stroke="#5E48A8" stroke-width="1.6"/><path d="M12 8 l1.2 2.6 2.8.3 -2.1 1.9.6 2.8 -2.5 -1.4 -2.5 1.4.6 -2.8 -2.1 -1.9 2.8 -.3z" fill="#FFC93C"/></svg>',
  iconGames: '<svg viewBox="0 0 24 24"><path d="M7 8h10a5 5 0 014.9 6.2c-.4 2-2.4 3-4.2 2.3L15 15H9l-2.7 1.5C4.5 17.2 2.5 16.2 2.1 14.2A5 5 0 017 8z" fill="#FF6B6B"/><path d="M8 10.5v3M6.5 12h3" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/><circle cx="16" cy="11" r="1.3" fill="#FFC93C"/><circle cx="18.2" cy="13.2" r="1.3" fill="#2EC4B6"/></svg>',
  iconQuiz: '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9" fill="#FFC93C"/><path d="M9.5 9.2A2.8 2.8 0 1112 12.6v1.2" stroke="#26324D" stroke-width="2.2" fill="none" stroke-linecap="round"/><circle cx="12" cy="17.2" r="1.5" fill="#26324D"/></svg>',
  iconScramble: '<svg viewBox="0 0 24 24"><rect x="3" y="4" width="8" height="8" rx="2" fill="#FF6B6B"/><rect x="13" y="4" width="8" height="8" rx="2" fill="#2EC4B6"/><rect x="8" y="13" width="8" height="8" rx="2" fill="#FFC93C"/><text x="7" y="10.5" font-size="6.5" font-weight="bold" fill="#fff" text-anchor="middle">C</text><text x="17" y="10.5" font-size="6.5" font-weight="bold" fill="#fff" text-anchor="middle">A</text><text x="12" y="19.5" font-size="6.5" font-weight="bold" fill="#fff" text-anchor="middle">T</text></svg>',
  iconMemory: '<svg viewBox="0 0 24 24"><rect x="3" y="5" width="8" height="13" rx="2" fill="#7B61C9"/><rect x="13" y="5" width="8" height="13" rx="2" fill="#4EA8FF"/><path d="M7 9.2 l1 2.1 2.3.3 -1.7 1.6.5 2.3 -2.1 -1.1 -2.1 1.1.5 -2.3 -1.7 -1.6 2.3 -.3z" fill="#FFC93C"/><path d="M17 9.2 l1 2.1 2.3.3 -1.7 1.6.5 2.3 -2.1 -1.1 -2.1 1.1.5 -2.3 -1.7 -1.6 2.3 -.3z" fill="#FFC93C"/></svg>',
  iconListen: '<svg viewBox="0 0 24 24"><path d="M4 13a8 8 0 0116 0" stroke="#26324D" stroke-width="2.4" fill="none" stroke-linecap="round"/><rect x="2.5" y="12" width="5" height="8" rx="2.4" fill="#7B61C9"/><rect x="16.5" y="12" width="5" height="8" rx="2.4" fill="#7B61C9"/><path d="M9.5 17.5a3 3 0 005 0" stroke="#FF6B6B" stroke-width="2" fill="none" stroke-linecap="round"/></svg>'
};
["eyes","hair","ears","glasses","nose","mouth","cheeks","chin","face"].forEach(p=>{ SVG["face_"+p]=faceIcon(p); });
["happy","sad","angry","scared","tired","excited"].forEach(k=>{ SVG["feel_"+k]=feelIcon(k); });
for(let n=1;n<=12;n++){ SVG["month_"+n]=monthIcon(n); }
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
const LS_KEY="sm2u6_progress_v1";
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
function iconOf(id){ return SVG[id] || SVG.face_face; }
function vocabItem(id){
  return DATA.face.find(s=>s.id===id) || DATA.feelings.find(s=>s.id===id)
      || DATA.months.find(s=>s.id===id) || DATA.phonics.find(s=>s.id===id);
}
function iconForItem(v){
  if(v.num) return iconOf("month_"+v.num);
  return iconOf(v.icon);
}
function wordOf(id){
  const v=vocabItem(id); return v ? v.word : id;
}
/* ================= VOCAB ================= */
function startVocab(){
  run.state={tab:"face", seen:new Set(), phase:"explore"};
  run.stars=0; run.total=6;
  setProgress(0,6); setFeedback("Tap a card, listen and learn! 点卡片听一听","good"); hideNext();
  renderVocabExplore();
}
function vocabSet(tab){
  const src = tab==="face" ? DATA.face : tab==="feelings" ? DATA.feelings
            : tab==="months" ? DATA.months : DATA.phonics;
  return src.map(s=>({id:s.id, word:s.word, cn:s.cn, pat:s.pat||null,
    icon: s.num ? "month_"+s.num : s.icon,
    wAudio:"w_"+s.id, ex:s.ex, xAudio:"x_"+s.id}));
}
function renderVocabExplore(){
  const st=run.state;
  const tabs=[["face","Face 脸"],["feelings","Feelings 心情"],["months","Months 月份"],["phonics","Phonics 拼读"]];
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
  const fb=shuffle(DATA.feelBuilder).slice(0,5);
  const bb=shuffle(DATA.bdayBuilder).slice(0,4);
  const sp=shuffle(DATA.spelling).slice(0,5);
  const F=i=>({kind:"builder", item:fb[i], phase:"How do you feel? 心情造句"});
  const B=i=>({kind:"builder", item:bb[i], phase:"Birthdays 生日造句"});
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
  const picHtml = item.clue
    ? `<div class="picbox">${iconOf("ph_cake")}</div><div><div class="bld-clue">${item.clue}</div></div>${spkBtn(item.clueAudio,true)}`
    : `<div class="picbox">${iconOf(item.pic)}</div>`;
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
    <div class="rule-box" id="ruleBox">${item.word} — ${item.pat}. a_e, ai and ay all say A!</div>`;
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
  DATA.memoryFeelings.forEach(id=>{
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
