# -*- coding: utf-8 -*-
"""Build index.html for SM2 Unit 7 'Off we go!' app from content.py (single source of truth).
Cloned from SM2 Unit 6 (layout, colors, fonts, mode cards, results identical;
only content changes)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import (TRANSPORT, ACTIONS, PLACES, PHONICS, LIKE_BUILDER,
                     DOING_BUILDER, SPELLING, STORY, VOCAB_CHECK, SCRAMBLE,
                     MEMORY_TRANSPORT, LISTEN_GAME, QUIZ, LETTERS, tiles_of,
                     word_audio_id)

APP = os.path.expanduser("~/workspace/lumistone-apps/sm2/unit7-off-we-go")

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
    "transport": TRANSPORT, "actions": ACTIONS, "places": PLACES,
    "phonics": PHONICS,
    "likeBuilder": builder_data(LIKE_BUILDER, "lb"),
    "doingBuilder": builder_data(DOING_BUILDER, "db"),
    "spelling": SPELLING, "story": STORY, "vocabCheck": VOCAB_CHECK,
    "scramble": SCRAMBLE, "memoryTransport": MEMORY_TRANSPORT,
    "listenGame": LISTEN_GAME, "quiz": QUIZ, "letters": LETTERS,
}

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<title>Super Minds 2 · Unit 7 — Off we go!</title>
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
      <div class="home-sub">SUPER MINDS 2 · UNIT 7</div>
      <h1 class="home-title"><span class="hl">Off we go!</span></h1>
      <div class="home-cn">交通工具与出行</div>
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
      <div>LumiStone 光石语言学苑 · Super Minds 2 Unit 7</div>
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
/* ---- inline SVG icons (viewBox 200), SM2 Unit 6 style ---- */
function wheel(cx,cy,r){
  return `<circle cx="${cx}" cy="${cy}" r="${r}" fill="#26324D"/><circle cx="${cx}" cy="${cy}" r="${(r*0.48).toFixed(1)}" fill="#DCE5F2"/><circle cx="${cx}" cy="${cy}" r="${(r*0.2).toFixed(1)}" fill="#8A97AD"/>`;
}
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
function busInner(){
  return `<rect x="20" y="50" width="160" height="92" rx="18" fill="#FFC93C"/>
  <rect x="20" y="50" width="160" height="26" rx="13" fill="#FF9F1C"/>
  <rect x="32" y="84" width="30" height="28" rx="6" fill="#BFE9FF"/><rect x="68" y="84" width="30" height="28" rx="6" fill="#BFE9FF"/>
  <rect x="104" y="84" width="30" height="28" rx="6" fill="#BFE9FF"/><rect x="142" y="84" width="28" height="52" rx="6" fill="#FFE9A8"/>
  <path d="M156 84 v52" stroke="#E8A90C" stroke-width="4"/>
  <circle cx="32" cy="128" r="7" fill="#FFF3D6"/><circle cx="168" cy="128" r="7" fill="#FFF3D6"/>
  <rect x="72" y="56" width="56" height="15" rx="7" fill="#fff"/><text x="100" y="68" font-size="12" font-weight="bold" fill="#26324D" text-anchor="middle">BUS</text>
  ${wheel(56,148,19)}${wheel(140,148,19)}`;
}
function taxiInner(){
  let checks="";
  for(let i=0;i<9;i++){ checks+=`<rect x="${30+i*16}" y="122" width="8" height="8" fill="${i%2?"#fff":"#26324D"}"/><rect x="${38+i*16}" y="130" width="8" height="8" fill="${i%2?"#26324D":"#fff"}"/>`; }
  return `<path d="M18 138 Q16 112 44 106 L66 104 L84 76 Q90 66 104 66 L132 66 Q146 66 154 78 L168 102 Q186 108 184 126 L182 138Z" fill="#FFC93C"/>
  <path d="M88 102 L100 76 L118 76 L118 102Z" fill="#BFE9FF"/><path d="M126 102 L126 76 L134 76 Q142 76 148 86 L156 102Z" fill="#BFE9FF"/>
  <rect x="96" y="48" width="46" height="17" rx="5" fill="#26324D"/><text x="119" y="61" font-size="12" font-weight="bold" fill="#FFC93C" text-anchor="middle">TAXI</text>
  ${checks}<circle cx="178" cy="118" r="6" fill="#FFF3D6"/>
  ${wheel(56,142,18)}${wheel(146,142,18)}`;
}
function lorryInner(){
  return `<rect x="14" y="42" width="104" height="92" rx="8" fill="#4EA8FF"/>
  <path d="M14 66 h104 M14 92 h104" stroke="#2F7FD1" stroke-width="7"/>
  <path d="M118 134 V78 Q118 66 130 66 L148 66 Q158 66 164 76 L180 104 Q188 112 186 124 L184 134Z" fill="#FF6B6B"/>
  <path d="M128 102 V76 L146 76 Q152 76 157 84 L167 102Z" fill="#BFE9FF"/>
  <rect x="118" y="118" width="68" height="10" fill="#D64545"/>
  <circle cx="178" cy="116" r="6" fill="#FFF3D6"/>
  ${wheel(44,142,18)}${wheel(94,142,18)}${wheel(156,142,18)}`;
}
function heliInner(){
  return `<path d="M96 92 L34 74 L30 88 L92 108Z" fill="#2EC4B6"/>
  <path d="M28 52 v44 M14 60 l28 28 M42 60 L14 88" stroke="#26324D" stroke-width="7" stroke-linecap="round"/>
  <ellipse cx="122" cy="104" rx="52" ry="40" fill="#FF6B6B"/>
  <path d="M126 70 Q162 72 168 100 Q160 122 132 126 L124 126Z" fill="#BFE9FF"/>
  <path d="M84 128 h84 M96 140 v12 M150 140 v12 M78 154 h102" stroke="#26324D" stroke-width="7" stroke-linecap="round" fill="none"/>
  <path d="M118 64 v-16" stroke="#26324D" stroke-width="8" stroke-linecap="round"/>
  <path d="M34 44 H202" stroke="#26324D" stroke-width="9" stroke-linecap="round"/>
  <circle cx="118" cy="44" r="8" fill="#FFC93C"/>
  <circle cx="104" cy="106" r="7" fill="#FFC93C"/>`;
}
function boatInner(){
  return `<path d="M100 26 V118" stroke="#96683C" stroke-width="8" stroke-linecap="round"/>
  <path d="M108 34 L108 112 L158 112Z" fill="#fff" stroke="#B9C7DE" stroke-width="4" stroke-linejoin="round"/>
  <path d="M92 48 L92 112 L52 112Z" fill="#2EC4B6"/>
  <path d="M100 26 l26 8 -26 9z" fill="#FF6B6B"/>
  <path d="M26 122 H176 L158 156 H48Z" fill="#FF6B6B"/>
  <path d="M26 122 H176 L170 134 H34Z" fill="#D64545"/>
  <path d="M8 172 q14 -13 28 0 q14 13 28 0 q14 -13 28 0 q14 13 28 0 q14 -13 28 0 q14 13 28 0" stroke="#4EA8FF" stroke-width="8" fill="none" stroke-linecap="round"/>`;
}
function scooterInner(){
  return `<path d="M34 158 H138" stroke="#7B61C9" stroke-width="13" stroke-linecap="round"/>
  <path d="M138 158 L162 58" stroke="#26324D" stroke-width="10" stroke-linecap="round"/>
  <path d="M138 52 h48" stroke="#FF6B6B" stroke-width="11" stroke-linecap="round"/>
  <circle cx="162" cy="54" r="8" fill="#FFC93C"/>
  ${wheel(40,166,15)}${wheel(146,166,15)}
  <path d="M18 96 h34 M10 120 h40 M24 72 h28" stroke="#B9C7DE" stroke-width="8" stroke-linecap="round"/>`;
}
function skateInner(){
  return `<path d="M22 118 Q26 100 48 104 L152 104 Q176 100 180 116 Q182 130 164 132 L40 132 Q20 132 22 118Z" fill="#FF9F1C"/>
  <path d="M22 118 Q26 100 48 104 L152 104 Q176 100 180 116 L178 122 L24 124Z" fill="#26324D"/>
  <path d="M100 106 l4 8 9 1 -7 6 2 9 -8 -5 -8 5 2 -9 -7 -6 9 -1z" fill="#FFC93C"/>
  ${wheel(56,150,13)}${wheel(146,150,13)}
  <path d="M16 78 h36 M8 96 h30" stroke="#B9C7DE" stroke-width="8" stroke-linecap="round"/>`;
}
function motorbikeInner(){
  return `<circle cx="48" cy="142" r="30" fill="none" stroke="#26324D" stroke-width="13"/>
  <circle cx="156" cy="142" r="30" fill="none" stroke="#26324D" stroke-width="13"/>
  <circle cx="48" cy="142" r="8" fill="#8A97AD"/><circle cx="156" cy="142" r="8" fill="#8A97AD"/>
  <path d="M48 142 L86 104 L120 104 L156 142 M86 104 L104 142 L48 142 M120 104 L104 142" stroke="#FF6B6B" stroke-width="10" fill="none" stroke-linejoin="round"/>
  <path d="M72 96 Q96 84 118 94 L112 108 Q90 112 74 106Z" fill="#D64545"/>
  <path d="M58 92 h34" stroke="#26324D" stroke-width="11" stroke-linecap="round"/>
  <path d="M140 78 L156 142 M140 78 l-16 -10" stroke="#26324D" stroke-width="9" stroke-linecap="round" fill="none"/>
  <circle cx="146" cy="92" r="9" fill="#FFF3D6"/>
  <rect x="92" y="116" width="28" height="22" rx="6" fill="#8A97AD"/>`;
}
function planeInner(){
  return `${cloud(56,52,0.9)}${sunBall(164,40,17)}
  <path d="M16 126 Q22 100 70 96 L148 92 Q184 92 184 108 Q184 124 146 126 L42 132 Q14 133 16 126Z" fill="#4EA8FF"/>
  <path d="M34 100 L18 64 L44 64 L58 96Z" fill="#FF6B6B"/>
  <path d="M92 124 L68 162 L104 162 L122 126Z" fill="#2F7FD1"/>
  <circle cx="84" cy="110" r="6" fill="#fff"/><circle cx="106" cy="109" r="6" fill="#fff"/><circle cx="128" cy="108" r="6" fill="#fff"/><circle cx="150" cy="107" r="6" fill="#fff"/>`;
}
function bikeInner(){
  return `<circle cx="50" cy="140" r="32" fill="none" stroke="#26324D" stroke-width="9"/>
  <circle cx="154" cy="140" r="32" fill="none" stroke="#26324D" stroke-width="9"/>
  <circle cx="50" cy="140" r="7" fill="#8A97AD"/><circle cx="154" cy="140" r="7" fill="#8A97AD"/>
  <path d="M50 140 L92 96 L132 96 L154 140 L100 140 L92 96 M100 140 L50 140" stroke="#2EC4B6" stroke-width="9" fill="none" stroke-linejoin="round"/>
  <path d="M78 88 h30" stroke="#26324D" stroke-width="10" stroke-linecap="round"/>
  <path d="M140 82 L154 140 M128 78 q14 -8 24 2" stroke="#26324D" stroke-width="8" stroke-linecap="round" fill="none"/>
  <circle cx="100" cy="140" r="11" fill="none" stroke="#8A97AD" stroke-width="6"/>`;
}
function sheepInner(){
  return `<path d="M52 118 v34 M84 122 v30 M118 118 v34" stroke="#26324D" stroke-width="10" stroke-linecap="round"/>
  <g fill="#fff" stroke="#DCE5F2" stroke-width="4">
  <circle cx="56" cy="92" r="26"/><circle cx="86" cy="76" r="30"/><circle cx="118" cy="88" r="27"/><circle cx="88" cy="104" r="30"/></g>
  <ellipse cx="148" cy="92" rx="20" ry="24" fill="#5A6B80"/>
  <ellipse cx="132" cy="76" rx="12" ry="7" fill="#5A6B80" transform="rotate(-30 132 76)"/>
  <circle cx="154" cy="88" r="4.5" fill="#fff"/><circle cx="155" cy="89" r="2.4" fill="#26324D"/>
  <path d="M146 106 q8 6 15 0" stroke="#26324D" stroke-width="4" fill="none" stroke-linecap="round"/>
  <circle cx="140" cy="64" r="13" fill="#fff" stroke="#DCE5F2" stroke-width="4"/>`;
}
const SVG = {
  star: '<svg viewBox="0 0 24 24"><path fill="#FFC93C" stroke="#E8A90C" stroke-width="1.4" d="M12 2.2l2.9 6.2 6.8.8-5 4.7 1.3 6.7L12 17.3l-6 3.3 1.3-6.7-5-4.7 6.8-.8z"/></svg>',
  starGrey: '<svg viewBox="0 0 24 24"><path fill="#DCE5F2" stroke="#B9C7DE" stroke-width="1.4" d="M12 2.2l2.9 6.2 6.8.8-5 4.7 1.3 6.7L12 17.3l-6 3.3 1.3-6.7-5-4.7 6.8-.8z"/></svg>',
  spk: '<svg viewBox="0 0 24 24"><path d="M3 9v6h4l6 5V4L7 9H3z"/><path d="M16 8.5a5 5 0 010 7M18.5 6a8.5 8.5 0 010 12" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/></svg>',
  tr_helicopter: `<svg viewBox="0 0 200 200">${cloud(44,178,0.7)}${cloud(160,182,0.6)}${heliInner()}</svg>`,
  tr_boat: `<svg viewBox="0 0 200 200">${sunBall(168,36,16)}${boatInner()}</svg>`,
  tr_lorry: `<svg viewBox="0 0 200 200"><path d="M8 176 h184" stroke="#B9C7DE" stroke-width="8" stroke-linecap="round"/>${lorryInner()}</svg>`,
  tr_scooter: `<svg viewBox="0 0 200 200"><path d="M8 188 h184" stroke="#B9C7DE" stroke-width="8" stroke-linecap="round"/>${scooterInner()}</svg>`,
  tr_bus: `<svg viewBox="0 0 200 200"><path d="M8 178 h184" stroke="#B9C7DE" stroke-width="8" stroke-linecap="round"/>${busInner()}</svg>`,
  tr_skateboard: `<svg viewBox="0 0 200 200"><path d="M8 176 h184" stroke="#B9C7DE" stroke-width="8" stroke-linecap="round"/>${skateInner()}</svg>`,
  tr_taxi: `<svg viewBox="0 0 200 200"><path d="M8 174 h184" stroke="#B9C7DE" stroke-width="8" stroke-linecap="round"/>${taxiInner()}</svg>`,
  tr_motorbike: `<svg viewBox="0 0 200 200"><path d="M8 184 h184" stroke="#B9C7DE" stroke-width="8" stroke-linecap="round"/>${motorbikeInner()}</svg>`,
  tr_plane: `<svg viewBox="0 0 200 200">${planeInner()}<path d="M28 182 h144" stroke="#B9C7DE" stroke-width="7" stroke-linecap="round" stroke-dasharray="16 12"/></svg>`,
  tr_bike: `<svg viewBox="0 0 200 200"><path d="M8 184 h184" stroke="#B9C7DE" stroke-width="8" stroke-linecap="round"/>${bikeInner()}</svg>`,
  act_fly: `<svg viewBox="0 0 200 200">${cloud(42,166,0.8)}${cloud(162,172,0.7)}<path d="M30 150 Q70 96 118 118 Q158 136 176 92" stroke="#FF9F1C" stroke-width="7" fill="none" stroke-linecap="round" stroke-dasharray="2 16"/><g transform="translate(18 -34) scale(0.86)">${planeInner()}</g></svg>`,
  act_sail: `<svg viewBox="0 0 200 200"><path d="M18 44 q16 -12 32 0 M126 34 q16 -12 32 0" stroke="#8A97AD" stroke-width="7" fill="none" stroke-linecap="round"/>${boatInner()}</svg>`,
  act_drive: `<svg viewBox="0 0 200 200"><circle cx="100" cy="96" r="62" fill="none" stroke="#26324D" stroke-width="17"/><path d="M42 82 L84 98 M158 82 L116 98 M100 112 V152" stroke="#26324D" stroke-width="13" stroke-linecap="round"/><circle cx="100" cy="100" r="19" fill="#FF6B6B"/><path d="M30 184 L78 160 M170 184 L122 160 M100 184 v-14" stroke="#B9C7DE" stroke-width="8" stroke-linecap="round"/></svg>`,
  act_ride: `<svg viewBox="0 0 200 200"><path d="M8 184 h184" stroke="#B9C7DE" stroke-width="8" stroke-linecap="round"/>${bikeInner()}<circle cx="94" cy="40" r="17" fill="#FFD9B3"/><path d="M94 58 L88 92 M90 68 L132 84 M88 92 L104 128 M88 92 L66 122" stroke="#FF6B6B" stroke-width="10" stroke-linecap="round" fill="none"/><path d="M76 36 Q94 18 112 36 L112 42 L76 42Z" fill="#FFC93C"/></svg>`,
  act_wait: `<svg viewBox="0 0 200 200"><path d="M62 188 V64" stroke="#26324D" stroke-width="9" stroke-linecap="round"/><rect x="26" y="18" width="72" height="52" rx="12" fill="#4EA8FF"/><rect x="36" y="30" width="52" height="24" rx="6" fill="#FFC93C"/><rect x="42" y="35" width="12" height="12" fill="#BFE9FF"/><rect x="58" y="35" width="12" height="12" fill="#BFE9FF"/><circle cx="46" cy="60" r="6" fill="#26324D"/><circle cx="78" cy="60" r="6" fill="#26324D"/><circle cx="152" cy="52" r="30" fill="#fff" stroke="#26324D" stroke-width="7"/><path d="M152 52 V34 M152 52 l13 8" stroke="#FF6B6B" stroke-width="7" stroke-linecap="round"/>${kidFigure(138,104,"#2EC4B6",0)}</svg>`,
  act_go: `<svg viewBox="0 0 200 200"><path d="M58 188 V96" stroke="#96683C" stroke-width="12" stroke-linecap="round"/><path d="M34 34 H140 L178 66 L140 98 H34Z" fill="#2E9E4F"/><path d="M58 66 h72 M106 44 l26 22 -26 22" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M14 188 h172" stroke="#B9C7DE" stroke-width="8" stroke-linecap="round"/></svg>`,
  pl_street: `<svg viewBox="0 0 200 200"><rect x="14" y="34" width="42" height="92" fill="#FFB3C1"/><rect x="146" y="24" width="42" height="102" fill="#A8D8FF"/><path d="M24 52 h10 M40 52 h10 M24 72 h10 M40 72 h10 M24 92 h10 M40 92 h10 M156 44 h10 M172 44 h10 M156 64 h10 M172 64 h10 M156 84 h10 M172 84 h10" stroke="#fff" stroke-width="7"/><path d="M52 188 L84 126 H116 L148 188Z" fill="#5A6B80"/><path d="M100 134 v12 M100 156 v14" stroke="#FFC93C" stroke-width="7" stroke-linecap="round"/><rect x="118" y="52" width="18" height="46" rx="8" fill="#26324D"/><circle cx="127" cy="64" r="6" fill="#FF6B6B"/><circle cx="127" cy="79" r="6" fill="#FFC93C"/><circle cx="127" cy="94" r="6" fill="#5BCB77"/><path d="M127 98 v34" stroke="#26324D" stroke-width="7"/></svg>`,
  pl_park: `<svg viewBox="0 0 200 200">${sunBall(166,38,17)}<path d="M8 176 Q100 152 192 176 V196 H8Z" fill="#8FE3A0"/><path d="M52 178 L92 140 H118 L142 178Z" fill="#F2D8A7"/><path d="M56 140 V96" stroke="#96683C" stroke-width="13" stroke-linecap="round"/><circle cx="56" cy="70" r="36" fill="#2E9E4F"/><circle cx="32" cy="90" r="24" fill="#5BCB77"/><circle cx="82" cy="90" r="24" fill="#5BCB77"/><circle cx="46" cy="64" r="6" fill="#FF6B6B"/><circle cx="68" cy="82" r="6" fill="#FF6B6B"/><path d="M118 150 h58 M126 150 v18 M168 150 v18 M118 136 h58" stroke="#96683C" stroke-width="8" stroke-linecap="round"/></svg>`,
  pl_sea: `<svg viewBox="0 0 200 200">${sunBall(164,38,18)}<g transform="translate(28 6) scale(0.72)">${boatInner()}</g><path d="M6 160 q15 -14 30 0 q15 14 30 0 q15 -14 30 0 q15 14 30 0 q15 -14 30 0 q15 14 30 0" stroke="#4EA8FF" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M6 186 q15 -14 30 0 q15 14 30 0 q15 -14 30 0 q15 14 30 0 q15 -14 30 0 q15 14 30 0" stroke="#2F7FD1" stroke-width="9" fill="none" stroke-linecap="round"/></svg>`,
  pl_sky: `<svg viewBox="0 0 200 200">${sunBall(42,42,20)}${cloud(138,52,1)}${cloud(52,158,0.9)}${cloud(158,164,0.8)}<g transform="translate(34 44) scale(0.68)">${heliInner()}</g><path d="M148 112 q8 -9 16 0 q8 -9 16 0 M24 104 q7 -8 14 0 q7 -8 14 0" stroke="#5A6B80" stroke-width="5" fill="none" stroke-linecap="round"/></svg>`,
  pl_beach: `<svg viewBox="0 0 200 200">${sunBall(168,36,17)}<path d="M0 128 Q60 110 120 126 Q170 138 200 126 V200 H0Z" fill="#F2D8A7"/><path d="M0 112 q16 -14 32 0 q16 14 32 0 q16 -14 32 0 q16 14 32 0 q16 -14 32 0 q16 14 32 0" stroke="#4EA8FF" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M96 168 L118 96" stroke="#96683C" stroke-width="8" stroke-linecap="round"/><path d="M52 104 Q118 44 184 104 Q152 88 118 104 Q84 88 52 104Z" fill="#FF6B6B"/><path d="M86 82 Q118 58 150 82 Q134 74 118 84 Q102 74 86 82Z" fill="#fff"/><path d="M34 164 h34 l-5 26 H40Z" fill="#2EC4B6"/><path d="M36 164 q15 -18 30 0" stroke="#26324D" stroke-width="6" fill="none"/></svg>`,
  pl_airport: `<svg viewBox="0 0 200 200"><g transform="translate(62 -38) scale(0.68)">${planeInner()}</g><rect x="22" y="118" width="118" height="56" rx="8" fill="#DCE5F2"/><path d="M22 118 L81 92 L140 118Z" fill="#7B61C9"/><path d="M36 140 h16 M60 140 h16 M84 140 h16 M108 140 h16" stroke="#4EA8FF" stroke-width="10"/><rect x="68" y="148" width="26" height="26" fill="#5A6B80"/><rect x="156" y="84" width="16" height="90" fill="#B9C7DE"/><rect x="142" y="56" width="44" height="30" rx="8" fill="#4EA8FF"/><path d="M150 71 h28" stroke="#fff" stroke-width="8"/><path d="M8 186 h184" stroke="#5A6B80" stroke-width="8" stroke-linecap="round" stroke-dasharray="18 12"/></svg>`,
  ph_cube: `<svg viewBox="0 0 200 200"><path d="M100 28 L162 62 L100 96 L38 62Z" fill="#FFC93C"/><path d="M38 62 L100 96 V168 L38 134Z" fill="#FF6B6B"/><path d="M162 62 L100 96 V168 L162 134Z" fill="#4EA8FF"/><path d="M100 28 L162 62 V134 L100 168 L38 134 V62Z" fill="none" stroke="#26324D" stroke-width="6" stroke-linejoin="round"/></svg>`,
  ph_tube: `<svg viewBox="0 0 200 200"><path d="M62 44 h76 l-8 104 q-1 14 -16 14 H86 q-15 0 -16 -14Z" fill="#fff" stroke="#B9C7DE" stroke-width="6"/><path d="M62 44 h76 l-3 34 H65Z" fill="#2EC4B6"/><path d="M66 104 q34 -18 68 0 l-2 26 q-32 -16 -64 0Z" fill="#FF8FAB"/><rect x="80" y="18" width="40" height="28" rx="7" fill="#FF6B6B"/><path d="M88 18 v28 M100 18 v28 M112 18 v28" stroke="#D64545" stroke-width="5"/><path d="M148 168 q16 -6 24 6 q-14 12 -30 4 q-2 -8 6 -10z" fill="#BFE9FF"/></svg>`,
  ph_new: `<svg viewBox="0 0 200 200"><path d="M100 18 l14 34 37 4 -27 25 7 36 -31 -18 -31 18 7 -36 -27 -25 37 -4z" fill="#FFC93C" stroke="#E8A90C" stroke-width="6" stroke-linejoin="round"/><text x="100" y="78" font-size="25" font-weight="bold" fill="#26324D" text-anchor="middle">NEW</text><rect x="52" y="142" width="96" height="44" rx="8" fill="#FF6B6B"/><rect x="44" y="126" width="112" height="22" rx="8" fill="#D64545"/><path d="M100 126 v60" stroke="#FFC93C" stroke-width="13"/><path d="M100 126 q-34 -4 -30 -24 q3 -16 22 -8 q12 6 8 32 M100 126 q34 -4 30 -24 q-3 -16 -22 -8 q-12 6 -8 32" fill="none" stroke="#FFC93C" stroke-width="9"/></svg>`,
  ph_flew: `<svg viewBox="0 0 200 200">${cloud(46,168,0.8)}${cloud(160,176,0.7)}<ellipse cx="104" cy="104" rx="44" ry="32" fill="#4EA8FF"/><circle cx="142" cy="82" r="24" fill="#4EA8FF"/><path d="M162 82 l26 8 -26 10z" fill="#FF9F1C"/><circle cx="148" cy="78" r="5" fill="#26324D"/><path d="M96 96 Q66 52 34 62 Q58 104 92 116Z" fill="#2F7FD1"/><path d="M66 118 L34 140 L62 142 L48 158 L84 138Z" fill="#2F7FD1"/><path d="M18 84 h34 M10 108 h30" stroke="#B9C7DE" stroke-width="8" stroke-linecap="round"/></svg>`,
  ph_blue: `<svg viewBox="0 0 200 200"><path d="M100 24 Q142 76 142 116 a42 42 0 11-84 0 Q58 76 100 24Z" fill="#2F7FD1"/><path d="M82 104 q-8 22 8 34" stroke="#BFE9FF" stroke-width="10" fill="none" stroke-linecap="round"/><circle cx="42" cy="156" r="14" fill="#4EA8FF"/><circle cx="162" cy="150" r="18" fill="#7B61C9"/><circle cx="132" cy="178" r="10" fill="#2EC4B6"/></svg>`,
  ph_glue: `<svg viewBox="0 0 200 200"><path d="M100 16 L122 62 H78Z" fill="#FF9F1C"/><rect x="72" y="60" width="56" height="22" rx="7" fill="#FF6B6B"/><path d="M64 82 h72 l8 84 q1 16 -16 16 H72 q-17 0 -16 -16Z" fill="#FFF3D6" stroke="#E8D9B0" stroke-width="5"/><rect x="66" y="106" width="68" height="48" rx="9" fill="#4EA8FF"/><path d="M100 114 q14 18 14 27 a14 14 0 11-28 0 q0 -9 14 -27z" fill="#fff"/></svg>`,
  ph_moon: `<svg viewBox="0 0 200 200"><path d="M132 24 Q66 44 66 104 Q66 164 132 180 Q92 196 58 164 Q24 132 32 88 Q40 40 88 26 Q112 20 132 24Z" fill="#FFC93C"/><path d="M150 44 l4 11 11 1 -8 8 2 11 -9 -6 -9 6 2 -11 -8 -8 11 -1z M168 112 l3 8 8 1 -6 6 2 8 -7 -4 -7 4 2 -8 -6 -6 8 -1z M128 150 l2.5 7 7 1 -5 5 1.5 7 -6 -3.5 -6 3.5 1.5 -7 -5 -5 7 -1z" fill="#FF9F1C"/></svg>`,
  ph_zoo: `<svg viewBox="0 0 200 200"><ellipse cx="92" cy="108" rx="56" ry="42" fill="#A8B4C8"/><circle cx="146" cy="88" r="32" fill="#A8B4C8"/><ellipse cx="128" cy="88" rx="18" ry="26" fill="#8A97AD"/><path d="M168 102 q22 10 14 40 q-4 16 -18 14" stroke="#A8B4C8" stroke-width="17" fill="none" stroke-linecap="round"/><circle cx="152" cy="80" r="5" fill="#26324D"/><path d="M58 140 v34 M112 140 v34" stroke="#8A97AD" stroke-width="17" stroke-linecap="round"/><path d="M40 84 q-18 26 -6 52" stroke="#8A97AD" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M8 186 h184" stroke="#5BCB77" stroke-width="9" stroke-linecap="round"/></svg>`,
  ph_spoon: `<svg viewBox="0 0 200 200"><ellipse cx="72" cy="62" rx="40" ry="50" fill="#DCE5F2" transform="rotate(-32 72 62)"/><ellipse cx="72" cy="62" rx="27" ry="37" fill="#B9C7DE" transform="rotate(-32 72 62)"/><path d="M98 98 L158 172" stroke="#DCE5F2" stroke-width="19" stroke-linecap="round"/><path d="M98 98 L158 172" stroke="#B9C7DE" stroke-width="7" stroke-linecap="round"/></svg>`,
  scene_bustrip: `<svg viewBox="0 0 280 200">${sunBall(252,32,17)}<path d="M6 184 h268" stroke="#5A6B80" stroke-width="9" stroke-linecap="round"/><path d="M20 184 h34 M86 184 h34 M152 184 h34 M218 184 h34" stroke="#FFC93C" stroke-width="6"/><g transform="translate(52 6) scale(0.94)">${busInner()}</g>${kidFigure(34,92,"#FF6B6B",0)}${kidFigure(248,92,"#2EC4B6",0)}</svg>`,
  scene_sheep: `<svg viewBox="0 0 280 200"><path d="M6 186 h268" stroke="#5A6B80" stroke-width="9" stroke-linecap="round"/><g transform="translate(-16 22) scale(0.82)">${busInner()}</g>${kidFigure(146,84,"#7B61C9",0)}<g transform="translate(158 58) scale(0.58)">${sheepInner()}</g><g transform="translate(204 100) scale(0.46)">${sheepInner()}</g></svg>`,
  scene_tyre: `<svg viewBox="0 0 280 200"><path d="M6 186 h268" stroke="#5A6B80" stroke-width="9" stroke-linecap="round"/><g transform="rotate(-3 110 120) translate(-8 8) scale(0.9)">${busInner()}</g><circle cx="216" cy="146" r="34" fill="#26324D"/><circle cx="216" cy="146" r="18" fill="#DCE5F2"/><circle cx="216" cy="146" r="7" fill="#8A97AD"/>${kidFigure(168,76,"#FF6B6B",8)}${kidFigure(250,80,"#4EA8FF",-6)}</svg>`,
  scene_airport: `<svg viewBox="0 0 280 200"><g transform="translate(118 -58) scale(0.8)">${planeInner()}</g><rect x="18" y="96" width="128" height="62" rx="8" fill="#DCE5F2"/><path d="M18 96 L82 68 L146 96Z" fill="#7B61C9"/><path d="M34 120 h18 M62 120 h18 M90 120 h18 M118 120 h18" stroke="#4EA8FF" stroke-width="11"/><rect x="70" y="132" width="26" height="26" fill="#5A6B80"/><rect x="238" y="66" width="15" height="92" fill="#B9C7DE"/><rect x="224" y="40" width="44" height="28" rx="8" fill="#4EA8FF"/><g transform="translate(140 92) scale(0.62)">${busInner()}</g><path d="M6 186 h268" stroke="#5A6B80" stroke-width="8" stroke-linecap="round" stroke-dasharray="18 12"/></svg>`,
  scene_kind: `<svg viewBox="0 0 280 200"><g transform="translate(-24 30) scale(0.8)">${busInner()}</g>${kidFigure(168,62,"#26324D",0)}<path d="M150 54 Q168 36 186 54 L186 60 L150 60Z" fill="#4EA8FF"/><path d="M168 118 Q146 100 154 88 Q160 80 168 90 Q176 80 182 88 Q190 100 168 118Z" fill="#FF6B6B"/>${kidFigure(222,84,"#FF9F1C",0)}${kidFigure(120,92,"#2EC4B6",0)}<path d="M238 52 Q226 40 232 32 Q237 27 238 34 Q240 27 245 32 Q251 40 238 52Z" fill="#FF8FAB"/></svg>`,
  scene_beach: `<svg viewBox="0 0 280 200">${sunBall(250,32,17)}<path d="M0 132 Q70 114 140 130 Q210 144 280 130 V200 H0Z" fill="#F2D8A7"/><path d="M0 112 q18 -15 36 0 q18 15 36 0 q18 -15 36 0 q18 15 36 0 q18 -15 36 0 q18 15 36 0 q18 -15 36 0 q18 15 28 0" stroke="#4EA8FF" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M64 176 L86 104" stroke="#96683C" stroke-width="8" stroke-linecap="round"/><path d="M22 112 Q86 52 150 112 Q118 96 86 112 Q54 96 22 112Z" fill="#FF6B6B"/>${kidFigure(178,92,"#FF6B6B",0)}${kidFigure(228,92,"#2EC4B6",0)}<circle cx="204" cy="176" r="15" fill="#fff"/><path d="M204 161 a15 15 0 0113 22 L204 176Z" fill="#FF6B6B"/><path d="M217 183 a15 15 0 01-26 0 L204 176Z" fill="#FFC93C"/></svg>`,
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
const LS_KEY="sm2u7_progress_v1";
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
function iconOf(id){ return SVG[id] || SVG.tr_bus; }
function vocabItem(id){
  return DATA.transport.find(s=>s.id===id) || DATA.actions.find(s=>s.id===id)
      || DATA.places.find(s=>s.id===id) || DATA.phonics.find(s=>s.id===id);
}
function iconForItem(v){
  return iconOf(v.icon);
}
function wordOf(id){
  const v=vocabItem(id); return v ? v.word : id;
}
/* ================= VOCAB ================= */
function startVocab(){
  run.state={tab:"transport", seen:new Set(), phase:"explore"};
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
  const tabs=[["transport","Transport 交通"],["actions","Actions 动作"],["places","Places 地点"],["phonics","Phonics 拼读"]];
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
  const fb=shuffle(DATA.likeBuilder).slice(0,5);
  const bb=shuffle(DATA.doingBuilder).slice(0,4);
  const sp=shuffle(DATA.spelling).slice(0,5);
  const F=i=>({kind:"builder", item:fb[i], phase:"I'd like to ... 我想……"});
  const B=i=>({kind:"builder", item:bb[i], phase:"What are you doing? 正在做什么"});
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
    <div class="rule-box" id="ruleBox">${item.word} — ${item.pat}. u_e, ew, ue and oo can say OO!</div>`;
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
  DATA.memoryTransport.forEach(id=>{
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
