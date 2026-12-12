#!/usr/bin/env python3
"""Build REF Unit 9B program v2 (fresh rebuild). Options shuffled at render."""
import json, html

# ---------- passage (display text, fingerprint-verified vs source_notes) ----------
PARAS = [
 ("A", [
  ("s_a1","In 1419, a clockmaker named Filippo Brunelleschi started work on a very difficult project."),
  ("s_a2","He was building the dome of Florence's main cathedral, the Basilica di Santa Maria del Fiore."),
  ("s_a3","For 1,500 years, the world's largest dome belonged to the Pantheon in Rome."),
  ("s_a4","Brunelleschi's job was to build one even larger."),
 ]),
 ("B", [
  ("s_b1","The building of the cathedral began in 1296."),
  ("s_b2","By 1359, much of it was complete, but no one knew how to build its dome."),
  ("s_b3","Many builders could build concrete domes."),
  ("s_b4","However, the dome in Florence needed to be wider than any dome ever built."),
  ("s_b5","A concrete dome would be too heavy and would easily fall."),
  ("s_b6","The cathedral, therefore, remained unfinished for many years."),
 ]),
 ("C", [
  ("s_c1","Filippo Brunelleschi promised to find a solution."),
  ("s_c2","He said he would build two domes, an inner dome made of stone and an outer one made of light bricks."),
  ("s_c3","He would use lighter materials as he worked upwards."),
  ("s_c4","Strong rings made of stone, wood, and iron would hold everything together."),
 ]),
 ("D", [
  ("s_d1","Brunelleschi also had to find a way to lift the materials high into the air."),
  ("s_d2","What did he do?"),
  ("s_d3","He invented a new machine to do the job."),
 ]),
 ("E", [
  ("s_e1","Building the dome took 16 years."),
  ("s_e2","Brunelleschi had done something no one else could."),
  ("s_e3","However, he left no pictures of his design."),
  ("s_e4","So—even today—experts don't fully understand how this incredible structure was built."),
 ]),
]

# tappable words: surface -> (lemma, gloss, family)
WORDS = {
 "clockmaker":("clockmaker","n. 钟表匠","clock + maker"),
 "difficult":("difficult","adj. 困难的","difficulty n. 困难"),
 "project":("project","n. 工程；项目",""),
 "main":("main","adj. 主要的","mainly adv. 主要地"),
 "cathedral":("cathedral","n. 大教堂",""),
 "belonged":("belong","v. 属于","belong to 属于"),
 "largest":("large","adj. 大的","larger / largest"),
 "complete":("complete","adj. 完整的；完成的","completely adv. 完全地"),
 "builders":("builder","n. 建造者","build v. 建造"),
 "concrete":("concrete","n. 混凝土",""),
 "domes":("dome","n. 圆顶",""),
 "dome":("dome","n. 圆顶",""),
 "wider":("wide","adj. 宽的","width n. 宽度"),
 "heavy":("heavy","adj. 重的","反义词 light 轻的"),
 "easily":("easily","adv. 容易地","easy adj. 容易的"),
 "therefore":("therefore","adv. 因此",""),
 "remained":("remain","v. 保持；仍然是","remain + adj."),
 "unfinished":("unfinished","adj. 未完成的","un- + finished"),
 "promised":("promise","v. 承诺","promise to do sth."),
 "solution":("solution","n. 解决办法","solve v. 解决"),
 "inner":("inner","adj. 内部的","反义词 outer 外部的"),
 "stone":("stone","n. 石头",""),
 "outer":("outer","adj. 外部的","反义词 inner 内部的"),
 "light":("light","adj. 轻的","反义词 heavy 重的"),
 "bricks":("brick","n. 砖",""),
 "lighter":("light","adj. 更轻的","light → lighter"),
 "materials":("material","n. 材料",""),
 "upwards":("upwards","adv. 向上","up + -wards"),
 "rings":("ring","n. 环；圈",""),
 "wood":("wood","n. 木头","wooden adj. 木制的"),
 "iron":("iron","n. 铁",""),
 "together":("together","adv. 在一起","hold together 固定在一起"),
 "lift":("lift","v. 举起；吊起",""),
 "air":("air","n. 空气；空中","in the air 在空中"),
 "invented":("invent","v. 发明","invention n. 发明"),
 "machine":("machine","n. 机器",""),
 "job":("job","n. 工作；任务",""),
 "design":("design","n. 设计；v. 设计","designer n. 设计师"),
 "experts":("expert","n. 专家",""),
 "fully":("fully","adv. 完全地","full adj. 满的"),
 "incredible":("incredible","adj. 难以置信的","in- + credible 可信的"),
 "structure":("structure","n. 结构；建筑物",""),
 "pictures":("picture","n. 图画；图片",""),
 "even":("even","adv. 甚至；更加","even larger 更大"),
 "way":("way","n. 方法","find a way to do 找到办法做"),
 "also":("also","adv. 也",""),
}
EXAMPLES = {
 "design":"He left no pictures of his design.","incredible":"It is an incredible building.",
 "invent":"He invented a new machine.","lift":"The machine can lift heavy stones.",
 "light":"These bricks are light.","remain":"The building remained unfinished.",
 "solution":"We must find a solution.","wide":"The river is very wide.",
 "cathedral":"The cathedral is big and beautiful.","concrete":"Concrete is hard, like stone.",
 "brick":"The wall is made of bricks.","dome":"The dome is very large.",
 "complete":"The work is now complete.","inner":"The inner dome is made of stone.",
 "outer":"The outer dome is made of light bricks.","material":"Stone is a strong material.",
 "ring":"Strong rings hold it together.","machine":"The machine lifts materials into the air.",
}

def q(stem, correct, wrongs, note=""):
    return {"q":stem,"opts":[{"t":correct,"ok":1}]+[{"t":w} for w in wrongs],"note":note}

MAIN_IDEA = [
 q("Paragraph A is mainly about ___ .","Brunelleschi begins building a dome larger than the Pantheon's",
   ["the history of the city of Rome","how clockmakers make clocks","why Florence is a beautiful city"]),
 q("What was the problem in paragraph B?","No one knew how to build such a wide dome",
   ["The cathedral was too small","There were no workers in Florence","Stone was too expensive to buy"]),
 q("What was Brunelleschi's plan in paragraph C?","To build two domes held together by strong rings",
   ["To build one dome of concrete","To build the dome out of wood only","To ask builders in Rome for help"]),
 q("Paragraph D tells us that Brunelleschi ___ .","invented a machine to lift materials into the air",
   ["climbed to the top of the dome","used horses to carry stones","stopped work for many years"]),
 q("What is paragraph E mainly about?","Experts still do not fully understand how the dome was built",
   ["Brunelleschi became very rich","The dome fell down after 16 years","Florence built a second cathedral"]),
]

CARDS = [  # 18 word cards: word, pos/gloss, family
 ("design","n./v. 设计","designer 设计师"),("incredible","adj. 难以置信的","in- + credible"),
 ("invent","v. 发明","invention 发明"),("lift","v. 举起；吊起","lift up 抬起"),
 ("light","adj. 轻的","反义词 heavy"),("remain","v. 保持；仍然是","remain + adj."),
 ("solution","n. 解决办法","solve 解决"),("wide","adj. 宽的","width 宽度"),
 ("cathedral","n. 大教堂",""),("concrete","n. 混凝土",""),
 ("brick","n. 砖","bricks 砖（复数）"),("dome","n. 圆顶",""),
 ("complete","adj. 完整的；完成的","completely 完全地"),("inner","adj. 内部的","反义词 outer"),
 ("outer","adj. 外部的","反义词 inner"),("material","n. 材料",""),
 ("ring","n. 环；圈",""),("machine","n. 机器",""),
]

VOCAB1 = [
 q("The river is very ___ . Boats can sail on it easily.","wide",["light","complete","inner"]),
 q("We have a problem. We must find a ___ .","solution",["design","machine","ring"]),
 q("This box is heavy. Can you help me ___ it?","lift",["invent","remain","design"]),
 q("These bricks are ___ , so they are easy to carry.","light",["wide","complete","outer"]),
 q("He wants to ___ a machine that can fly.","invent",["lift","remain","complete"]),
 q("What an ___ building! I can't believe my eyes.","incredible",["inner","light","wide"]),
 q("Please ___ in your seats until the lesson ends.","remain",["invent","lift","design"]),
 q("Who made the ___ for this beautiful building?","design",["solution","machine","material"]),
]
VOCAB2 = [
 q("The ___ is the main church of the city.","cathedral",["machine","material","ring"]),
 q("This ___ is made of clay and dried in the sun.","brick",["dome","solution","design"]),
 q("___ is hard, like stone. Builders use it a lot.","concrete",["material","machine","cathedral"]),
 q("Stone is a strong building ___ .","material",["ring","dome","brick"]),
 q("A strong ___ of iron holds the two parts together.","ring",["machine","cathedral","concrete"]),
 q("The new ___ can lift heavy stones into the air.","machine",["material","brick","dome"]),
]
MATCH = [
 ("design","a plan or drawing for making something"),
 ("invent","to make something new for the first time"),
 ("lift","to move something up into the air"),
 ("remain","to stay in the same state"),
 ("solution","an answer to a problem"),
 ("wide","measuring a lot from side to side"),
]

REBUILD = [
 (["Brunelleschi's job","was to build","one","even larger."],"even + 比较级：甚至更大"),
 (["However, the dome in Florence","needed to be","wider than","any dome ever built."],"比较级 + than：比……更宽"),
 (["A concrete dome","would be","too heavy","and would easily fall."],"too + adj.：太……"),
 (["Strong rings","made of stone, wood, and iron","would hold","everything together."],"made of：由……制成"),
 (["Brunelleschi also had to find a way","to lift the materials","high into the air."],"find a way to do：找到办法做……"),
 (["Building the dome","took","16 years."],"take + 时间：花费（时间）"),
 (["So—even today—experts","don't fully understand","how this incredible structure","was built."],"how 引导的宾语从句"),
]

READING = [
 q("When did Brunelleschi start work on the dome?","In 1419",["In 1296","In 1359","In 1471"]),
 q("What was Brunelleschi's job before this project?","A clockmaker",["A teacher","A farmer","A painter"]),
 q("For 1,500 years, the world's largest dome belonged to ___ .","the Pantheon in Rome",
   ["the cathedral in Florence","St. Peter's Basilica","the Taj Mahal"]),
 q("When did the building of the cathedral begin?","In 1296",["In 1359","In 1419","In 1500"]),
 q("Why couldn't builders make the dome out of concrete?","It would be too heavy and would fall",
   ["Concrete was too light","There was no concrete in Florence","Concrete was too expensive"]),
 q("The inner dome was made of ___ .","stone",["light bricks","wood","iron"]),
 q("The outer dome was made of ___ .","light bricks",["stone","concrete","iron"]),
 q("The strong rings were made of ___ .","stone, wood, and iron",
   ["stone and glass","wood and paper","iron and clay"]),
 q("How long did building the dome take?","16 years",["6 years","60 years","140 years"]),
 q("Why don't experts fully understand the dome today?","Brunelleschi left no pictures of his design",
   ["The dome is too high to study","No one can enter the cathedral","The design was written in Latin"]),
]
NUMBERS = [
 q("1419 — What happened in this year?","Brunelleschi started work on the dome",
   ["The cathedral was finished","The Pantheon was built","The dome was completed"]),
 q("1296 — What began in this year?","The building of the cathedral",
   ["Work on the dome","The Pantheon in Rome","Brunelleschi's machine"]),
 q("1,500 — What does this number tell us?","The Pantheon was the largest dome for 1,500 years",
   ["The dome is 1,500 metres wide","1,500 workers built the dome","The cathedral took 1,500 years to build"]),
 q("16 — What took 16 years?","Building the dome",["Building the whole cathedral","Making the machine","Drawing the design"]),
 q("1359 — What was true by this year?","Much of the cathedral was complete",
   ["The dome was finished","Brunelleschi was born","The rings were made"]),
]
ORDER_EVENTS = [
 "The building of the cathedral began (1296)",
 "Much of the cathedral was complete (1359)",
 "Brunelleschi started work on the dome (1419)",
 "The dome was finished, 16 years later",
]

SKILL = [
 q("Look at the timeline. Which dome is the oldest?","The Pantheon (c. 130)",
   ["Hagia Sophia (537)","Santa Maria del Fiore (1471)","St. Paul's Cathedral (1710)"]),
 q("On the timeline, what year is shown for Florence's dome?","1471",["1419","1296","1626"]),
 q("Which of these domes was built AFTER Florence's dome?","St. Peter's Basilica (1626)",
   ["The Pantheon (c. 130)","Hagia Sophia (537)","Santa Maria del Fiore (1471)"]),
 q("Look at the cross-section picture. What is the outer dome made of?","Light bricks",
   ["Stone","Concrete","Iron"]),
 q("In the picture, what do the strong rings do?","They hold everything together",
   ["They lift materials into the air","They let light into the cathedral","They make the dome wider"]),
]
SPEED = [
 q("How wide is Florence's dome?","55 metres",["115 metres","16 metres","140 metres"]),
 q("How tall is the building?","115 metres",["55 metres","71 metres","150 metres"]),
 q("What year does the chart give for the completed dome?","1471",["1419","1436","1296"]),
]

TIERS = [
 ("必须掌握（目标词）","design · incredible · invent · lift · light · remain · solution · wide"),
 ("中考高频","complete · material · machine · structure · expert · promise · difficult · project"),
 ("先认识，不强求","cathedral · concrete · dome · brick · inner · outer · ring · clockmaker"),
]
PATTERNS = [
 ("even larger","even + 比较级，强调“甚至更大”：one even larger"),
 ("wider than any dome ever built","比较级 + than any other…：比以往任何圆顶都宽"),
 ("too heavy … would easily fall","too + 形容词：太重了（以至于会倒塌）"),
 ("made of stone / light bricks","be made of：由……制成（看得出原材料）"),
 ("had to find a way to lift…","have to 不得不；find a way to do 找到办法做"),
 ("took 16 years","take + 时间：花费了多长时间"),
 ("no one else could","else 放在疑问词/不定代词后：其他任何人"),
 ("therefore","因此，插入句中时前后加逗号"),
]
FINAL = [
 q("Brunelleschi was a ___ before he built the dome.","clockmaker",["teacher","painter","farmer"]),
 q("The dome in Florence had to be ___ than the Pantheon's.","larger",["smaller","lighter","older"]),
 q("A concrete dome would be too ___ .","heavy",["light","wide","complete"]),
 q("The cathedral remained ___ for many years.","unfinished",["incredible","outer","complete"]),
 q("Brunelleschi promised to find a ___ .","solution",["machine","ring","picture"]),
 q("The inner dome is made of ___ .","stone",["light bricks","wood","iron"]),
 q("He used lighter ___ as he worked upwards.","materials",["rings","pictures","experts"]),
 q("He invented a ___ to lift materials.","machine",["solution","design","cathedral"]),
 q("Building the dome took ___ years.","16",["6","60","140"]),
 q("He left no ___ of his design.","pictures",["rings","materials","machines"]),
 q("Experts don't ___ understand the structure.","fully",["easily","even","also"]),
 q("On an infographic, labels and pictures help you ___ .","find information quickly",
   ["memorize every word","skip the title","avoid the numbers"]),
]

DATA = {"mainIdea":MAIN_IDEA,"cards":CARDS,"vocab1":VOCAB1,"vocab2":VOCAB2,
        "match":MATCH,"rebuild":REBUILD,"reading":READING,"numbers":NUMBERS,
        "order":ORDER_EVENTS,"skill":SKILL,"speed":SPEED,"final":FINAL,
        "examples":EXAMPLES}

# ---------- passage HTML (static, scripts-off readable) ----------
import re
def sent_html(sid, text):
    out=[]
    for tok in re.split(r'(\s+)', text):
        m=re.match(r"^([A-Za-z'’\-]+)([.,!?—]*)$", tok)
        if m and m.group(1).lower() in WORDS:
            lemma,gloss,fam = WORDS[m.group(1).lower()]
            out.append(f'<button class="w" data-lemma="{lemma}" data-gloss="{html.escape(gloss)}" '
                       f'data-fam="{html.escape(fam)}">{html.escape(tok)}</button>')
        else:
            out.append(html.escape(tok))
    return f'<span class="sent" data-audio="{sid}">'+"".join(out)+'</span>'

paras_html=""
for tag,sents in PARAS:
    body=" ".join(sent_html(sid,t) for sid,t in sents)
    paras_html+=f'''<div class="para"><div class="para-head"><span class="para-tag">Paragraph {tag}</span>
<button class="play-para" data-audio="p_{tag.lower()}">▶ 整段跟读</button></div>
<p class="ptext">{body}</p><div class="check" data-check="{tag}"></div></div>'''

cards_html="".join(
 f'<div class="wcard"><b>{w}</b><div class="gloss">{g}</div>'
 + (f'<div class="fam">{f}</div>' if f else '')
 + f'<div class="ex">{EXAMPLES[w]}</div>'
 + f'<button class="speak" data-audio="w_{w}">🔊 单词</button> '
 + f'<button class="speak" data-audio="x_{w}">🔊 例句</button></div>'
 for w,g,f in CARDS)

tiers_html="".join(f'<div class="tier"><b>{t}</b><p>{w}</p></div>' for t,w in TIERS)
patterns_html="".join(f'<div class="tier"><b>{p}</b><p>{d}</p></div>' for p,d in PATTERNS)

LOGO = '''<svg class="logo" viewBox="0 0 100 100" aria-label="小光石"><polygon points="50,6 88,38 50,94 12,38" fill="#f5a623"/><polygon points="50,6 88,38 50,38" fill="#ffd98a"/><polygon points="50,6 50,38 12,38" fill="#f7c65c"/><circle cx="41" cy="52" r="3.4" fill="#5b3a00"/><circle cx="59" cy="52" r="3.4" fill="#5b3a00"/><path d="M42 63 Q50 70 58 63" stroke="#5b3a00" stroke-width="3" fill="none" stroke-linecap="round"/><circle cx="34" cy="60" r="4" fill="#ffb3a0" opacity=".8"/><circle cx="66" cy="60" r="4" fill="#ffb3a0" opacity=".8"/></svg>'''

# SVG infographics
domes=[("Pantheon (Rome)","c. 130",130),("Hagia Sophia","537",537),
 ("Florence Cathedral","1471",1471),("St. Peter's Basilica","1626",1626),
 ("Taj Mahal","c. 1653",1653),("Gol Gumbad","c. 1656",1656),
 ("St. Paul's Cathedral","1710",1710),("U.S. Capitol","1868",1868)]
rows=""
for i,(name,yr,val) in enumerate(domes):
    y=40+i*38; x=225+(val-100)/1900*400
    hl = "Florence" in name
    rows+=f'<text x="4" y="{y+4}" font-size="16" fill="{"#c0392b" if hl else "#555"}" font-weight="{"700" if hl else "400"}">{name}</text>'
    rows+=f'<line x1="225" y1="{y}" x2="{x:.0f}" y2="{y}" stroke="{"#e8875a" if hl else "#d9c7a7"}" stroke-width="7" stroke-linecap="round"/>'
    rows+=f'<text x="{x+8:.0f}" y="{y+4}" font-size="16" font-weight="700" fill="#333">{yr}</text>'
TIMELINE=f'''<svg viewBox="0 0 700 345" class="info" role="img" aria-label="World domes timeline">
<text x="4" y="18" font-size="16" font-weight="700" fill="#4a2c14">Famous Domes of the World — When Were They Built?</text>{rows}</svg>'''

SECTION='''<svg viewBox="0 0 700 360" class="info" role="img" aria-label="Dome cross-section">
<text x="4" y="20" font-size="16" font-weight="700" fill="#4a2c14">Inside Brunelleschi's Dome</text>
<path d="M120 320 L120 250 Q130 130 350 60 Q570 130 580 250 L580 320" fill="none" stroke="#b5651d" stroke-width="16"/>
<path d="M165 320 L165 255 Q175 160 350 105 Q525 160 535 255 L535 320" fill="none" stroke="#8d8d8d" stroke-width="14"/>
<ellipse cx="350" cy="252" rx="205" ry="16" fill="none" stroke="#c0392b" stroke-width="6"/>
<ellipse cx="350" cy="185" rx="150" ry="12" fill="none" stroke="#c0392b" stroke-width="6"/>
<rect x="330" y="28" width="40" height="34" rx="6" fill="#e8875a"/>
<line x1="470" y1="120" x2="640" y2="80" stroke="#999"/><text x="470" y="72" font-size="14" fill="#333">outer dome — light bricks</text>
<line x1="455" y1="175" x2="640" y2="150" stroke="#999"/><text x="470" y="144" font-size="14" fill="#333">inner dome — stone</text>
<line x1="520" y1="250" x2="640" y2="235" stroke="#999"/><text x="470" y="228" font-size="14" fill="#333">strong rings (stone, wood, iron)</text>
<line x1="200" y1="200" x2="60" y2="150" stroke="#999"/><text x="4" y="140" font-size="14" fill="#333">lighter materials</text>
<text x="4" y="158" font-size="14" fill="#333">higher up</text>
<text x="250" y="348" font-size="14" fill="#666">a new machine lifted materials into the air</text></svg>'''

HTML = f'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Reading Explorer Foundations · Unit 9B — The Great Dome of Florence</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;font-family:-apple-system,'Segoe UI','PingFang SC','Microsoft YaHei',sans-serif;background:#fdf6ec;color:#33302b}}
header{{background:linear-gradient(135deg,#f2c48d,#e8875a);color:#4a2c14;padding:18px 16px 12px;text-align:center;position:relative}}
header h1{{margin:0;font-size:20px;padding:0 44px}}header p{{margin:4px 0 0;font-size:14px}}
.logo{{position:absolute;top:10px;right:12px;width:46px;height:46px}}
.stars{{font-size:15px;font-weight:700;margin-top:6px}}
nav{{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;padding:10px;background:#fff;position:sticky;top:0;z-index:5;box-shadow:0 1px 6px rgba(0,0,0,.08)}}
nav button{{border:2px solid #c96f2e;background:#fdf0e2;border-radius:999px;padding:7px 12px;font-size:14px;cursor:pointer}}
nav button.on{{background:#c96f2e;color:#fff;font-weight:700}}
main{{max-width:760px;margin:0 auto;padding:14px}}
section.mode{{display:none}}section.mode.on{{display:block}}
.card,.para{{background:#fff;border-radius:16px;padding:16px;margin:12px 0;box-shadow:0 2px 10px rgba(0,0,0,.06)}}
.para-head{{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px}}
.para-tag{{background:#c96f2e;color:#fff;border-radius:8px;padding:3px 10px;font-weight:700;font-size:13px}}
.play-para,.speak,.act{{background:#c96f2e;color:#fff;border:0;border-radius:999px;padding:8px 14px;font-size:14px;cursor:pointer}}
.speak{{padding:6px 12px;font-size:13px;margin-top:6px}}
.ptext{{font-size:18px;line-height:1.75}}
.sent{{cursor:pointer;border-radius:6px;padding:1px 2px}}.sent:hover{{background:#fff3cd}}.sent.playing{{background:#d3f9d8}}
button.w{{background:#ffe9a8;border:0;border-bottom:2px solid #ffb703;border-radius:4px;font:inherit;cursor:pointer;padding:0 3px;color:#7a4a00}}
.check{{margin-top:12px;border-top:1px dashed #ddd;padding-top:10px}}
.q{{font-weight:700;margin:14px 0 8px;font-size:16px}}
.opt{{display:block;width:100%;text-align:left;background:#fdf6ec;border:2px solid #e8b06a;border-radius:12px;padding:11px 13px;margin:6px 0;font-size:16px;cursor:pointer}}
.opt.right{{background:#d3f9d8;border-color:#2b8a3e}}.opt.wrong{{background:#ffe3e3;border-color:#e63946}}
.fb{{font-weight:700;margin-top:6px;min-height:20px}}
.wordgrid{{display:grid;grid-template-columns:1fr 1fr;gap:10px}}
.wcard{{background:#fff;border:2px solid #f0d3ae;border-radius:14px;padding:12px}}
.wcard b{{font-size:18px}}.gloss{{font-size:14px;margin:4px 0}}.fam{{font-size:12px;color:#666}}.ex{{font-size:13px;color:#555;margin-top:4px}}
.chip{{display:inline-block;background:#e7f5ff;border:2px solid #4dabf7;border-radius:999px;padding:8px 13px;margin:4px;font-size:15px;cursor:pointer}}
.chip.used{{opacity:.35;pointer-events:none}}.chip.sel{{background:#4dabf7;color:#fff}}
.slot{{min-height:44px;border:2px dashed #e8b06a;border-radius:12px;padding:8px;margin:8px 0;font-size:16px;background:#fffdf7}}
.tier{{background:#fff;border-left:5px solid #e8875a;border-radius:10px;padding:10px 14px;margin:10px 0}}
.tier p{{margin:4px 0;font-size:15px}}
.info{{width:100%;height:auto;background:#fffdf7;border-radius:12px}}
#popup{{position:fixed;left:50%;bottom:18px;transform:translateX(-50%);background:#fff;border:2px solid #e8875a;border-radius:16px;padding:14px 18px;box-shadow:0 8px 30px rgba(0,0,0,.2);display:none;z-index:50;max-width:92vw}}
#popup b{{font-size:20px}}#popup .close{{float:right;border:0;background:none;font-size:18px;cursor:pointer}}
footer{{text-align:center;padding:22px 10px 30px;color:#8a6d4b;font-size:14px}}
.timer{{font-weight:800;color:#c0392b;font-size:18px}}
h2{{font-size:20px}}h3{{font-size:17px;margin-top:22px}}
</style></head><body>
<header>{LOGO}<h1>🏛️ The Great Dome of Florence</h1>
<p>Reading Explorer Foundations · Unit 9B</p>
<div class="stars">⭐ <span id="starCount">0</span> / 70</div>
<button class="speak" data-audio="title">🔊 听标题</button></header>
<nav id="nav"></nav>
<main>
<section class="mode on" id="m-read"><h2>课文精读</h2>
<p>点句子听朗读，点黄色生词看意思，每段听完做一道主旨题。</p>
<div class="card"><b>边栏小知识</b><p>Florence's dome is second in size only to St. Peter's Basilica in Vatican City.（佛罗伦萨圆顶的大小仅次于梵蒂冈圣彼得大教堂。）</p></div>
{paras_html}</section>

<section class="mode" id="m-vocab"><h2>词汇工坊</h2><h3>生词卡片</h3>
<div class="wordgrid">{cards_html}</div>
<h3>练习 1：选词填空</h3><div id="vocab1"></div>
<h3>练习 2：词库填空</h3><div id="vocab2"></div>
<h3>练习 3：配对（词 ↔ 英文解释）</h3><p>先点左边的词，再点右边的解释。</p><div id="match"></div>
</section>

<section class="mode" id="m-rebuild"><h2>拆句训练</h2>
<p>点语块，按正确顺序拼成课文原句。</p><div id="rebuild"></div></section>

<section class="mode" id="m-comp"><h2>阅读理解</h2><div id="reading"></div>
<h3>🔢 数字侦探：课文里的数字</h3><div id="numbers"></div>
<h3>⏳ 时间排序挑战</h3><p>按时间先后顺序，依次点击四件事。</p><div id="order"></div></section>

<section class="mode" id="m-skill"><h2>技能攻略：Understanding Infographics（理解信息图）</h2>
<div class="card"><p>信息图 = 文字 + 图片（照片、插图、地图、标签、图表）。读图时先看<b>标题</b>，再找<b>标签、数字和颜色线索</b>，很多答案直接藏在图里，不用通读全文。</p></div>
<div class="card">{TIMELINE}</div>
<div class="card">{SECTION}</div>
<h3>读图练习</h3><div id="skill"></div>
<h3>⚡ 10 秒速读挑战</h3>
<div class="card"><b>Chart: Florence's Dome</b><p>Width: 55 metres · Building height: 115 metres · Completed: 1471 · Materials: wood, stone, bricks, iron</p></div>
<div id="speed"></div></section>

<section class="mode" id="m-check"><h2>分层自查</h2><h3>知识点分层</h3>{tiers_html}
<h3>句型宝库</h3>{patterns_html}
<h3>终极自查（12 题）</h3><div id="final"></div></section>
</main>
<div id="popup"><button class="close" onclick="document.getElementById('popup').style.display='none'">✕</button>
<b id="popWord"></b><div id="popGloss"></div><div id="popFam" class="fam"></div><div id="popEx" class="ex"></div>
<button class="speak" id="popAudio">🔊 发音</button></div>
<footer>语言之中，遇见文化根脉<br>Where Language Meets Heritage</footer>
<script>
const DATA={json.dumps(DATA,ensure_ascii=False)};
window.__posLog=[];  /* QC: correct-option position per render */
function shuffle(a){{a=a.slice();for(let i=a.length-1;i>0;i--){{const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}}return a;}}
const KEY='ref9b_v2_stars';
let stars=new Set(JSON.parse(localStorage.getItem(KEY)||'[]'));
function award(id){{if(!stars.has(id)){{stars.add(id);localStorage.setItem(KEY,JSON.stringify([...stars]));document.getElementById('starCount').textContent=stars.size;}}}}
document.getElementById('starCount').textContent=stars.size;
let curAudio=null;
function play(name){{if(curAudio)curAudio.pause();curAudio=new Audio('assets/audio/'+name+'.mp3');curAudio.play().catch(()=>{{}});}}
document.addEventListener('click',e=>{{
  const s=e.target.closest('[data-audio]');
  if(s&&!e.target.closest('button.w')){{play(s.dataset.audio);
    if(s.classList.contains('sent')){{document.querySelectorAll('.sent.playing').forEach(x=>x.classList.remove('playing'));s.classList.add('playing');}}}}
  const w=e.target.closest('button.w');
  if(w){{const p=document.getElementById('popup');p.style.display='block';
    document.getElementById('popWord').textContent=w.dataset.lemma;
    document.getElementById('popGloss').textContent=w.dataset.gloss;
    document.getElementById('popFam').textContent=w.dataset.fam||'';
    const ex=DATA.examples[w.dataset.lemma];
    document.getElementById('popEx').textContent=ex||'';
    document.getElementById('popAudio').onclick=()=>play('w_'+w.dataset.lemma);
    play('w_'+w.dataset.lemma);}}
}});
const MODES=[['m-read','课文精读'],['m-vocab','词汇工坊'],['m-rebuild','拆句训练'],['m-comp','阅读理解'],['m-skill','技能攻略'],['m-check','分层自查']];
const nav=document.getElementById('nav');
MODES.forEach(([id,label],i)=>{{const b=document.createElement('button');b.textContent=label;
  b.onclick=()=>{{document.querySelectorAll('section.mode').forEach(s=>s.classList.remove('on'));
    document.querySelectorAll('nav button').forEach(x=>x.classList.remove('on'));
    document.getElementById(id).classList.add('on');b.classList.add('on');window.scrollTo(0,0);}};
  if(i===0)b.classList.add('on');nav.appendChild(b);}});
document.getElementById('m-read').classList.add('on');

/* ---- generic choice renderer: options shuffled EVERY render ---- */
function renderChoice(box,q,starId,onDone){{
  const opts=shuffle(q.opts);
  window.__posLog.push(opts.findIndex(o=>o.ok));
  const wrap=document.createElement('div');
  const qt=document.createElement('div');qt.className='q';qt.textContent=q.q;wrap.appendChild(qt);
  const fb=document.createElement('div');fb.className='fb';
  let done=false;
  opts.forEach(o=>{{const b=document.createElement('button');b.className='opt';b.textContent=o.t;
    b.onclick=()=>{{if(done)return;
      if(o.ok){{done=true;b.classList.add('right');fb.textContent='✅ 答对了！'+(q.note||'');play('fb_yes');award(starId);if(onDone)onDone(true);}}
      else{{b.classList.add('wrong');fb.textContent='❌ 再想想';play('fb_try');}}}};
    wrap.appendChild(b);}});
  wrap.appendChild(fb);box.appendChild(wrap);return wrap;
}}
function renderQuiz(boxId,qs,prefix,shuffleQs=true){{
  const box=document.getElementById(boxId);
  const order=shuffleQs?shuffle(qs.map((q,i)=>[q,i])):qs.map((q,i)=>[q,i]);
  order.forEach(([q,i])=>renderChoice(box,q,prefix+i));
}}
document.querySelectorAll('[data-check]').forEach((el,i)=>renderChoice(el,DATA.mainIdea[i],'mi'+i));
renderQuiz('vocab1',DATA.vocab1,'v1_');
renderQuiz('vocab2',DATA.vocab2,'v2_');
renderQuiz('reading',DATA.reading,'r_');
renderQuiz('numbers',DATA.numbers,'n_');
renderQuiz('skill',DATA.skill,'sk_',false);
renderQuiz('final',DATA.final,'f_');

/* matching: definitions shuffled */
(function(){{
  const box=document.getElementById('match');
  const defs=shuffle(DATA.match.map((m,i)=>({{d:m[1],i}})));
  window.__posLog.push(-1);
  let sel=null;const solved=new Set();
  const wrow=document.createElement('div'),drow=document.createElement('div');
  DATA.match.forEach((m,i)=>{{const c=document.createElement('button');c.className='chip';c.textContent=m[0];
    c.onclick=()=>{{if(solved.has(i))return;sel=i;wrow.querySelectorAll('.chip').forEach(x=>x.classList.remove('sel'));c.classList.add('sel');}};
    wrow.appendChild(c);}});
  defs.forEach(o=>{{const b=document.createElement('button');b.className='opt';b.textContent=o.d;
    b.onclick=()=>{{if(sel===null||solved.has(o.i))return;
      if(sel===o.i){{solved.add(o.i);b.classList.add('right');award('m_'+o.i);play('fb_yes');
        wrow.children[o.i].classList.add('used');sel=null;}}
      else{{b.classList.add('wrong');play('fb_try');setTimeout(()=>b.classList.remove('wrong'),700);}}}};
    drow.appendChild(b);}});
  box.appendChild(wrow);box.appendChild(drow);
}})();

/* sentence rebuild: chips shuffled */
(function(){{
  const box=document.getElementById('rebuild');
  DATA.rebuild.forEach((item,idx)=>{{
    const [chunks,note]=item;
    const wrap=document.createElement('div');wrap.className='card';
    wrap.innerHTML='<div class="q">第 '+(idx+1)+' 句</div>';
    const slot=document.createElement('div');slot.className='slot';
    const pool=document.createElement('div');const fb=document.createElement('div');fb.className='fb';
    let picked=[];
    shuffle(chunks).forEach(c=>{{const b=document.createElement('button');b.className='chip';b.textContent=c;
      b.onclick=()=>{{picked.push(c);b.classList.add('used');slot.textContent=picked.join(' ');
        if(picked.length===chunks.length){{
          if(picked.join('|')===chunks.join('|')){{fb.textContent='✅ 拼对了！'+note;play('fb_yes');award('rb'+idx);}}
          else{{fb.textContent='❌ 顺序不对，已重置，再试一次';play('fb_try');
            picked=[];slot.textContent='';pool.querySelectorAll('.chip').forEach(x=>x.classList.remove('used'));}}}}}};
      pool.appendChild(b);}});
    const reset=document.createElement('button');reset.className='act';reset.textContent='重来';
    reset.onclick=()=>{{picked=[];slot.textContent='';pool.querySelectorAll('.chip').forEach(x=>x.classList.remove('used'));}};
    wrap.appendChild(slot);wrap.appendChild(pool);wrap.appendChild(reset);wrap.appendChild(fb);
    box.appendChild(wrap);
  }});
}})();

/* ordering challenge: events shuffled */
(function(){{
  const box=document.getElementById('order');
  const fb=document.createElement('div');fb.className='fb';
  let next=0;
  shuffle(DATA.order.map((t,i)=>({{t,i}}))).forEach(o=>{{
    const b=document.createElement('button');b.className='opt';b.textContent=o.t;
    b.onclick=()=>{{if(o.i===next){{b.classList.add('right');next++;
        if(next===DATA.order.length){{fb.textContent='✅ 顺序全对！';play('fb_done');
          award('ord1');award('ord2');award('ord3');}}}}
      else{{b.classList.add('wrong');fb.textContent='❌ 顺序不对，从头再来';play('fb_try');
        next=0;box.querySelectorAll('.opt').forEach(x=>x.classList.remove('right','wrong'));}}}};
    box.appendChild(b);}});
  box.appendChild(fb);
}})();

/* speed challenge: 10s timer, options shuffled */
(function(){{
  const box=document.getElementById('speed');
  DATA.speed.forEach((q,i)=>{{
    const start=document.createElement('button');start.className='act';
    start.textContent='开始第 '+(i+1)+' 题（10 秒）';
    const holder=document.createElement('div');
    start.onclick=()=>{{start.remove();
      const t=document.createElement('div');t.className='timer';let left=10;t.textContent='⏱ '+left;
      holder.appendChild(t);
      const iv=setInterval(()=>{{left--;t.textContent='⏱ '+left;
        if(left<=0){{clearInterval(iv);t.textContent='⏱ 时间到！再点一次重来';
          holder.querySelectorAll('.opt').forEach(b=>b.disabled=true);}}}},1000);
      renderChoice(holder,q,'sp'+i,()=>clearInterval(iv));}};
    box.appendChild(start);box.appendChild(holder);
  }});
}})();
</script></body></html>'''

with open('/home/hatch/workspace/lumistone-apps/ref/unit9b/index.html','w') as f:
    f.write(HTML)
print('written', len(HTML))
