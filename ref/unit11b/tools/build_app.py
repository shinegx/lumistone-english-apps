#!/usr/bin/env python3
"""Build REF Unit 11B Monsters of the Deep. Options shuffled at render.
Passage is a multi-source reconstruction (labelled as such in the app),
not a verbatim textbook reproduction."""
import json, html

# ---------- passage (multi-source reconstruction, A-D) ----------
PARAS = [
 ("A", [
  ("s_a1","Long before humans lived on Earth, giant reptiles ruled the seas."),
  ("s_a2","They were not dinosaurs, but they were definitely monsters of the deep."),
  ("s_a3","Scientists have found many fossils, so we have a good chance to figure out how they lived."),
  ("s_a4","Three groups rose to become the top predators of the ocean."),
  ("s_a5","Each group had its own special characteristics."),
 ]),
 ("B", [
  ("s_b1","The first group was the ichthyosaurs, which means “fish lizards.”"),
  ("s_b2","They appeared about 240 million years ago."),
  ("s_b3","They evolved from land reptiles that went back toward the sea."),
  ("s_b4","Their smooth, streamlined bodies helped them swim very fast."),
  ("s_b5","The largest, Shonisaurus, was as long as two school buses."),
  ("s_b6","Their fins and tail had one main function: to move them through the water quickly."),
 ]),
 ("C", [
  ("s_c1","About 200 million years ago, plesiosaurs rose in the seas."),
  ("s_c2","They had small heads, very long necks, and four large flippers."),
  ("s_c3","They moved their flippers like sea turtles to swim."),
  ("s_c4","A long neck helped them catch fish before the fish saw them coming."),
  ("s_c5","For millions of years, plesiosaurs were successful predators."),
 ]),
 ("D", [
  ("s_d1","About 90 million years ago, mosasaurs took over as the top predators."),
  ("s_d2","Mosasaurus, one of the largest, was about 50 feet long."),
  ("s_d3","With strong jaws and sharp teeth, it could eat almost anything in the sea."),
  ("s_d4","These sea reptiles did not lay eggs on land; mothers gave birth to live offspring."),
  ("s_d5","About 65 million years ago, they disappeared with the dinosaurs."),
  ("s_d6","Their fossils are rich, but scientists still cannot figure out everything about them."),
 ]),
]

WORDS = {
 "giant":("giant","adj. 巨大的","giant reptiles 巨大的爬行动物"),
 "reptiles":("reptile","n. 爬行动物","land reptiles 陆地爬行动物"),
 "ruled":("rule","v. 统治","ruled the seas 统治海洋"),
 "definitely":("definitely","adv. 肯定；无疑","definitely monsters 肯定是怪兽"),
 "monsters":("monster","n. 怪兽；怪物","monsters of the deep 深海怪兽"),
 "deep":("deep","n. 深海；adj. 深的","the deep 深海"),
 "fossils":("fossil","n. 化石","many fossils 许多化石"),
 "chance":("chance","n. 机会","a good chance to … 很好的机会去……"),
 "figure":("figure out","弄清楚；搞明白","figure out how they lived 弄清它们如何生活"),
 "rose":("rise","v. 崛起；上升","rise–rose–risen；rose to become 崛起成为"),
 "predators":("predator","n. 掠食者；捕食者","top predators 顶级掠食者"),
 "characteristics":("characteristic","n. 特征；特点","special characteristics 特殊的特征"),
 "ichthyosaurs":("ichthyosaur","n. 鱼龙","means “fish lizards” 意为“鱼蜥蜴”"),
 "means":("means","v. 意思是","which means … 意为……"),
 "lizards":("lizard","n. 蜥蜴","fish lizards 鱼蜥蜴"),
 "appeared":("appear","v. 出现","appeared about 240 million years ago 约2.4亿年前出现"),
 "evolved":("evolve","v. 演化；进化","evolved from land reptiles 由陆地爬行动物演化而来"),
 "toward":("toward","prep. 向；朝","toward the sea 朝向大海（-ward = 向……方向）"),
 "smooth":("smooth","adj. 光滑的；流畅的","smooth bodies 光滑的身体"),
 "streamlined":("streamlined","adj. 流线型的","streamlined bodies 流线型的身体"),
 "largest":("large","adj. 大的","the largest 最大的"),
 "shonisaurus":("Shonisaurus","n. 肖尼龙（最大鱼龙）","as long as two school buses 如两辆校车长"),
 "fins":("fin","n. 鳍","fins and tail 鳍和尾巴"),
 "function":("function","n. 功能；作用","one main function 一个主要功能"),
 "plesiosaurs":("plesiosaur","n. 蛇颈龙","very long necks 很长的脖子"),
 "necks":("neck","n. 脖子","a long neck 长脖子"),
 "flippers":("flipper","n. 鳍状肢","four large flippers 四个大鳍状肢"),
 "turtles":("turtle","n. 海龟","like sea turtles 像海龟一样"),
 "successful":("successful","adj. 成功的","successful predators 成功的掠食者"),
 "mosasaurs":("mosasaur","n. 沧龙","took over as the top predators 接替成为顶级掠食者"),
 "mosasaurus":("Mosasaurus","n. 沧龙属（大型沧龙）","about 50 feet long 约50英尺长"),
 "jaws":("jaw","n. 颌；下巴","strong jaws 强壮的颌"),
 "sharp":("sharp","adj. 锋利的","sharp teeth 锋利的牙齿"),
 "lay":("lay","v. 下（蛋）","lay eggs 下蛋"),
 "eggs":("egg","n. 蛋","lay eggs on land 在陆地上产卵"),
 "birth":("give birth to","生；产下","gave birth to live offspring 产下活的后代"),
 "offspring":("offspring","n. 后代；幼崽","live offspring 活的幼崽（胎生）"),
 "disappeared":("disappear","v. 消失","disappeared with the dinosaurs 与恐龙一起消失"),
 "rich":("rich","adj. 丰富的","fossils are rich 化石很丰富"),
}
EXAMPLES = {
 "chance":"We have a good chance to figure out how they lived.",
 "characteristic":"Each group had its own special characteristics.",
 "definitely":"They were definitely monsters of the deep.",
 "figure out":"Scientists still cannot figure out everything about them.",
 "function":"Their fins and tail had one main function.",
 "means":"Ichthyosaur means fish lizard.",
 "predator":"Mosasaurs took over as the top predators.",
 "rise":"Three groups rose to become the top predators.",
 "ichthyosaur":"Ichthyosaurs appeared about 240 million years ago.",
 "plesiosaur":"Plesiosaurs had small heads and very long necks.",
 "mosasaur":"Mosasaurs took over as the top predators.",
 "fossil":"Scientists have found many fossils.",
 "reptile":"Giant reptiles ruled the seas.",
 "streamlined":"Their streamlined bodies helped them swim very fast.",
 "flipper":"They moved their flippers like sea turtles.",
 "offspring":"Mothers gave birth to live offspring.",
 "extinct":"These sea reptiles became extinct with the dinosaurs.",
 "toward":"They went back toward the sea.",
}

def q(stem, correct, wrongs, note=""):
    return {"q":stem,"opts":[{"t":correct,"ok":1}]+[{"t":w} for w in wrongs],"note":note}

MAIN_IDEA = [
 q("Paragraph A is mainly about ___ .","three groups of giant sea reptiles ruled the ocean long ago",
   ["mosasaurs were about 50 feet long","plesiosaurs had very long necks","scientists found one fossil in the sea"]),
 q("What does paragraph B mainly tell us?","Ichthyosaurs were fast swimmers that came from land reptiles",
   ["Plesiosaurs swam like sea turtles","Mosasaurs ate almost anything","Sea reptiles gave birth to live young"]),
 q("Paragraph C is mainly about ___ .","plesiosaurs and how their long necks and flippers helped them",
   ["the largest ichthyosaur, Shonisaurus","why the sea reptiles disappeared","how fossils are found today"]),
 q("Paragraph D is mainly about ___ .","mosasaurs took over, and later all these reptiles disappeared",
   ["ichthyosaurs appeared 240 million years ago","fish lizards had streamlined bodies","sea turtles swim with flippers"]),
]

CARDS = [
 ("chance","n. 机会","a good chance to … 很好的机会去……"),
 ("characteristic","n. 特征；特点","special characteristics 特殊的特征"),
 ("definitely","adv. 肯定；无疑","definitely monsters 肯定是怪兽"),
 ("figure out","弄清楚；搞明白","figure out how they lived 弄清它们如何生活"),
 ("function","n. 功能；作用","one main function 一个主要功能"),
 ("means","v. 意思是","which means … 意为……"),
 ("predator","n. 掠食者；捕食者","top predators 顶级掠食者"),
 ("rise","v. 崛起；上升","rise–rose–risen"),
 ("ichthyosaur","n. 鱼龙","means “fish lizards” 意为“鱼蜥蜴”"),
 ("plesiosaur","n. 蛇颈龙","very long necks 很长的脖子"),
 ("mosasaur","n. 沧龙","took over as the top predators 接替成为顶级掠食者"),
 ("fossil","n. 化石","many fossils 许多化石"),
 ("reptile","n. 爬行动物","giant reptiles 巨大的爬行动物"),
 ("streamlined","adj. 流线型的","streamlined bodies 流线型的身体"),
 ("flipper","n. 鳍状肢","four large flippers 四个大鳍状肢"),
 ("offspring","n. 后代；幼崽","live offspring 活的幼崽（胎生）"),
 ("extinct","adj. 灭绝的","became extinct 灭绝了"),
 ("toward","prep. 向；朝","-ward 后缀：向……方向"),
]

VOCAB1 = [
 q("We have a good ___ to figure out how they lived.","chance",["function","predator","flipper"]),
 q("Each group had its own special ___ .","characteristics",["offspring","fossils","jaws"]),
 q("They were ___ monsters of the deep.","definitely",["streamlined","successful","smooth"]),
 q("Scientists still cannot ___ everything about them.","figure out",["give birth to","take over","lay eggs"]),
 q("Their fins and tail had one main ___ : to move them through the water.","function",["chance","neck","lizard"]),
 q("Ichthyosaurs — the name ___ “fish lizards.”","means",["rules","rises","evolves"]),
 q("Mosasaurs took over as the top ___ of the sea.","predators",["reptiles","turtles","offspring"]),
 q("Three groups ___ to become the top predators of the ocean.","rose",["laid","ruled","caught"]),
]
VOCAB2 = [
 q("Scientists have found many ___ of these sea reptiles.","fossils",["flippers","necks","eggs"]),
 q("They moved their ___ like sea turtles to swim.","flippers",["jaws","fossils","lizards"]),
 q("Mothers gave birth to live ___ .","offspring",["predators","reptiles","monsters"]),
 q("Land reptiles went back ___ the sea. (-ward = in the direction of)","toward",["backward","upward","downward"]),
 q("The fish swam ___ , away from the mosasaur's jaws. (-ward)","backward",["toward","upward","forward"]),
 q("The plesiosaur lifted its long neck ___ , out of the water. (-ward)","upward",["downward","backward","toward"]),
]
MATCH = [
 ("chance","an opportunity to do something"),
 ("characteristic","a special quality of a person or thing"),
 ("definitely","certainly; without any doubt"),
 ("figure out","to understand or solve something"),
 ("function","the job or purpose of something"),
 ("predator","an animal that hunts and eats other animals"),
]

REBUILD = [
 (["They were not dinosaurs,","but they were definitely","monsters of the deep."],"but 转折：不是恐龙，但肯定是深海怪兽"),
 (["They evolved from land reptiles","that went back","toward the sea."],"evolve from：由……演化而来；toward 向……"),
 (["Their smooth, streamlined bodies","helped them","swim very fast."],"help sb. do sth.：帮助某人做某事"),
 (["The largest, Shonisaurus,","was as long as","two school buses."],"as long as：和……一样长"),
 (["They moved their flippers","like sea turtles","to swim."],"like：像……一样"),
 (["About 90 million years ago,","mosasaurs took over","as the top predators."],"take over as：接替成为……"),
 (["These sea reptiles did not lay eggs on land;","mothers gave birth","to live offspring."],"give birth to：产下（胎生）"),
]

READING = [
 q("What ruled the seas long before humans lived on Earth?","Giant reptiles",
   ["Dinosaurs","Sea turtles","Humans"]),
 q("Were these sea monsters dinosaurs?","No, they were reptiles, but not dinosaurs",
   ["Yes, they were sea dinosaurs","Yes, but only the mosasaurs","The passage does not say"]),
 q("What does “ichthyosaur” mean?","Fish lizard",["Long neck","Top predator","Sea turtle"]),
 q("Where did ichthyosaurs come from?","Land reptiles that went back toward the sea",
   ["Fish that grew legs","Dinosaurs that learned to swim","Sea turtles with long necks"]),
 q("What helped ichthyosaurs swim very fast?","Their smooth, streamlined bodies",
   ["Their very long necks","Their strong jaws","Their four large flippers"]),
 q("How long was Shonisaurus?","As long as two school buses",
   ["About 50 feet","As long as one school bus","As long as a sea turtle"]),
 q("How did plesiosaurs swim?","They moved their flippers like sea turtles",
   ["They used a streamlined tail","They walked on the sea floor","They jumped out of the water"]),
 q("When did mosasaurs take over as the top predators?","About 90 million years ago",
   ["About 240 million years ago","About 200 million years ago","About 65 million years ago"]),
 q("How did these sea reptiles have babies?","Mothers gave birth to live offspring",
   ["They laid eggs on land","They laid eggs in the sea","Their babies grew inside fossils"]),
 q("What happened about 65 million years ago?","They disappeared with the dinosaurs",
   ["Ichthyosaurs first appeared","Mosasaurs took over the sea","Scientists found the first fossil"]),
]
NUMBERS = [
 q("240 million — What happened about this many years ago?","Ichthyosaurs appeared",
   ["Plesiosaurs rose in the seas","Mosasaurs took over","The sea reptiles disappeared"]),
 q("200 million — What is true about this time?","Plesiosaurs rose in the seas",
   ["Ichthyosaurs evolved from land reptiles","Mosasaurus lived in the sea","Dinosaurs disappeared"]),
 q("90 million — What happened about this many years ago?","Mosasaurs took over as the top predators",
   ["Shonisaurus was alive","Plesiosaurs first appeared","Humans lived on Earth"]),
 q("65 million — What does this number tell us?","The sea reptiles disappeared with the dinosaurs",
   ["Mosasaurs became top predators","Ichthyosaurs appeared","Fossils were first found"]),
 q("50 feet — What was about this long?","Mosasaurus, one of the largest mosasaurs",
   ["A plesiosaur's neck","Shonisaurus","A school bus"]),
]
ORDER_EVENTS = [
 "Ichthyosaurs appear (about 240 million years ago)",
 "Plesiosaurs rise in the seas (about 200 million years ago)",
 "Mosasaurs take over as top predators (about 90 million years ago)",
 "Sea reptiles disappear with the dinosaurs (about 65 million years ago)",
 "Scientists study their fossils today",
]

SKILL = [
 q("In a chart, the rows and columns help you ___ .","organize information so you can compare quickly",
   ["read every word of the passage again","find the longest sentence","learn new words only"]),
 q("You want to compare when each group appeared. In the chart, look at ___ .","the “When” column",
   ["the “Body” column","the title only","the last row only"]),
 q("In the chart, which cell tells you how plesiosaurs swam?","The cell where the plesiosaur row meets the “How it swam” column",
   ["The cell where the mosasaur row meets the “When” column","The title cell","The ichthyosaur “Body” cell"]),
 q("From the chart, which group appeared first?","Ichthyosaurs — about 240 million years ago",
   ["Plesiosaurs — about 200 million years ago","Mosasaurs — about 90 million years ago","Dinosaurs — 65 million years ago"]),
 q("From the chart, which group had a very long neck?","Plesiosaurs",["Ichthyosaurs","Mosasaurs","Sea turtles"]),
 q("You read that mosasaurs had strong jaws and sharp teeth. In the chart, this goes in ___ .","the mosasaur row, “Special characteristic” column",
   ["the ichthyosaur row, “When” column","the plesiosaur row, “How it swam” column","the title row"]),
]
SPEED = [
 q("When did ichthyosaurs appear?","About 240 million years ago",
   ["About 200 million years ago","About 90 million years ago","About 65 million years ago"]),
 q("Shonisaurus was as long as ___ .","two school buses",["50 feet","one school bus","a long neck"]),
 q("How long was Mosasaurus?","About 50 feet",["Two school buses","240 feet","65 feet"]),
]

# Listening: audio sentence -> question (stem/options do not leak the answer;
# options stay locked until the audio finishes, Next appears after answering)
LISTEN = [
 {"audio":"s_b5","q":"How big was the largest animal in this group?",
  "opts":[{"t":"As long as two school buses.","ok":1},{"t":"About 50 feet long."},{"t":"As long as one school bus."},{"t":"As long as a sea turtle."}]},
 {"audio":"s_c3","q":"How did this animal swim?",
  "opts":[{"t":"It moved its flippers like a sea turtle.","ok":1},{"t":"It used a long tail like a fish."},{"t":"It walked on the sea floor."},{"t":"It jumped out of the water."}]},
 {"audio":"s_d2","q":"How long was this animal?",
  "opts":[{"t":"About 50 feet.","ok":1},{"t":"About 15 feet."},{"t":"About 90 feet."},{"t":"About 240 feet."}]},
 {"audio":"s_d4","q":"How did mothers have their babies?",
  "opts":[{"t":"They gave birth to live young.","ok":1},{"t":"They laid eggs on land."},{"t":"They laid eggs in the sea."},{"t":"They hid eggs in fossils."}]},
 {"audio":"s_a4","q":"How many groups became the top predators?",
  "opts":[{"t":"Three groups.","ok":1},{"t":"Two groups."},{"t":"Four groups."},{"t":"One group."}]},
]

TIERS = [
 ("必须掌握（目标词）","chance · characteristic · definitely · figure out · function · means · predator · rise"),
 ("中考高频","appear · disappear · evolve · fossil · giant · reptile · sharp · successful · toward"),
 ("先认识，不强求","ichthyosaur · plesiosaur · mosasaur · Shonisaurus · Mosasaurus · streamlined · flipper · offspring"),
]
PATTERNS = [
 ("toward / forward / backward / upward / downward","后缀 -ward：向……方向（toward 向着，backward 向后，upward 向上）"),
 ("which means “fish lizards”","mean：意思是；which 引导补充说明"),
 ("figure out how they lived","figure out + 疑问词从句：弄清楚……"),
 ("a good chance to figure out …","a chance to do sth.：做某事的机会"),
 ("rose to become the top predators","rise to become：崛起成为……"),
 ("evolved from land reptiles","evolve from：由……演化而来"),
 ("as long as two school buses","as + 形容词 + as：和……一样……"),
 ("took over as the top predators","take over as：接替成为……"),
 ("gave birth to live offspring","give birth to：产下；live offspring 活的后代（胎生）"),
 ("helped them swim very fast","help sb. do sth.：帮助某人做某事"),
]
FINAL = [
 q("Long before humans, giant ___ ruled the seas.","reptiles",["dinosaurs","turtles","humans"]),
 q("They were ___ monsters of the deep.","definitely",["streamlined","successful","smooth"]),
 q("We have a good ___ to figure out how they lived.","chance",["function","flipper","neck"]),
 q("Ichthyosaur ___ “fish lizard.”","means",["rules","rises","evolves"]),
 q("Ichthyosaurs appeared about ___ years ago.","240 million",["200 million","90 million","65 million"]),
 q("Their streamlined bodies helped them swim ___ .","very fast",["very slowly","backward only","on land"]),
 q("Plesiosaurs had small heads and very long ___ .","necks",["jaws","tails","eggs"]),
 q("They moved their flippers like ___ to swim.","sea turtles",["school buses","dinosaurs","lizards"]),
 q("Mosasaurs took over as the top ___ .","predators",["reptiles","offspring","fossils"]),
 q("Mothers gave birth to live ___ .","offspring",["eggs","fossils","flippers"]),
 q("Land reptiles went back ___ the sea.","toward",["upward","downward","forward"]),
 q("The suffix -ward in “backward” means ___ .","in the direction of",["very large","long ago","in the sea"]),
]

DATA = {"mainIdea":MAIN_IDEA,"cards":CARDS,"vocab1":VOCAB1,"vocab2":VOCAB2,
        "match":MATCH,"rebuild":REBUILD,"reading":READING,"numbers":NUMBERS,
        "order":ORDER_EVENTS,"skill":SKILL,"speed":SPEED,"final":FINAL,
        "listen":LISTEN,"examples":EXAMPLES}
TOTAL_STARS = (len(MAIN_IDEA)+len(VOCAB1)+len(VOCAB2)+len(MATCH)+len(REBUILD)
               +len(READING)+len(NUMBERS)+3+len(SKILL)+len(SPEED)+len(FINAL)+len(LISTEN))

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
HEADINGS={}
for tag,sents in PARAS:
    if tag in HEADINGS:
        paras_html+=f'<h3 class="para-heading">{HEADINGS[tag]}</h3>'
    body=" ".join(sent_html(sid,t) for sid,t in sents)
    paras_html+=f'''<div class="para"><div class="para-head"><span class="para-tag">Paragraph {tag}</span>
<button class="play-para" data-audio="p_{tag.lower()}">▶ 整段跟读</button></div>
<p class="ptext">{body}</p><div class="check" data-check="{tag}"></div></div>'''

cards_html="".join(
 f'<div class="wcard"><b>{w}</b><div class="gloss">{g}</div>'
 + (f'<div class="fam">{f}</div>' if f else '')
 + f'<div class="ex">{EXAMPLES[w]}</div>'
 + f'<button class="speak" data-audio="w_{w.replace(chr(32),chr(95))}">🔊 单词</button> '
 + f'<button class="speak" data-audio="x_{w.replace(chr(32),chr(95))}">🔊 例句</button></div>'
 for w,g,f in CARDS)

tiers_html="".join(f'<div class="tier"><b>{t}</b><p>{w}</p></div>' for t,w in TIERS)
patterns_html="".join(f'<div class="tier"><b>{p}</b><p>{d}</p></div>' for p,d in PATTERNS)

LOGO = '''<svg class="logo" viewBox="0 0 100 100" aria-label="小光石"><polygon points="50,6 88,38 50,94 12,38" fill="#f5a623"/><polygon points="50,6 88,38 50,38" fill="#ffd98a"/><polygon points="50,6 50,38 12,38" fill="#f7c65c"/><circle cx="41" cy="52" r="3.4" fill="#5b3a00"/><circle cx="59" cy="52" r="3.4" fill="#5b3a00"/><path d="M42 63 Q50 70 58 63" stroke="#5b3a00" stroke-width="3" fill="none" stroke-linecap="round"/><circle cx="34" cy="60" r="4" fill="#ffb3a0" opacity=".8"/><circle cx="66" cy="60" r="4" fill="#ffb3a0" opacity=".8"/></svg>'''



# --- 11B charts: Organizing Information — A Chart ---
chart_cols=[("Group",8),("When",150),("Body",300),("How it swam",470),("Special characteristic",590)]
chart_rows=[
 ("Ichthyosaurs","240M years ago","streamlined","fast, fins + tail","largest = 2 school buses","#1971c2"),
 ("Plesiosaurs","200M years ago","small head, long neck","flippers, like turtles","caught fish unseen","#2b8a3e"),
 ("Mosasaurs","90M years ago","strong jaws","powerful tail","ate almost anything","#e8590c"),
]
rows=""
for i,(g,when,body,swim,special,color) in enumerate(chart_rows):
    y=86+i*76
    rows+=f'<rect x="4" y="{y-30}" width="692" height="68" rx="12" fill="{color}" opacity="0.12"/>'
    rows+=f'<text x="12" y="{y}" font-size="16" font-weight="700" fill="{color}">{g}</text>'
    rows+=f'<text x="150" y="{y}" font-size="14" fill="#333">{when}</text>'
    rows+=f'<text x="300" y="{y-8}" font-size="14" fill="#333">{body}</text>'
    rows+=f'<text x="470" y="{y-8}" font-size="14" fill="#333">{swim}</text>'
    rows+=f'<text x="12" y="{y+24}" font-size="14" fill="#555">★ {special}</text>'
head="".join(f'<text x="{x}" y="48" font-size="14" font-weight="700" fill="#4a2c14">{t}</text>' for t,x in chart_cols if t!="Special characteristic")
TIMELINE=f'''<svg viewBox="0 0 700 320" class="info" role="img" aria-label="Organizing information chart">
<text x="4" y="20" font-size="16" font-weight="700" fill="#4a2c14">A Chart — Monsters of the Deep at a Glance</text>{head}{rows}</svg>'''
SECTION='''<svg viewBox="0 0 700 300" class="info" role="img" aria-label="Timeline of sea reptiles">
<text x="4" y="20" font-size="16" font-weight="700" fill="#4a2c14">Timeline — Who Ruled the Seas, and When?</text>
<line x1="30" y1="150" x2="670" y2="150" stroke="#e8875a" stroke-width="5" stroke-linecap="round"/>
<circle cx="90" cy="150" r="14" fill="#1971c2"/><text x="40" y="105" font-size="15" font-weight="700" fill="#1971c2">240M years ago</text><text x="30" y="195" font-size="14" fill="#333">Ichthyosaurs appear</text>
<circle cx="280" cy="150" r="14" fill="#2b8a3e"/><text x="225" y="105" font-size="15" font-weight="700" fill="#2b8a3e">200M years ago</text><text x="225" y="195" font-size="14" fill="#333">Plesiosaurs rise</text>
<circle cx="470" cy="150" r="14" fill="#e8590c"/><text x="425" y="105" font-size="15" font-weight="700" fill="#e8590c">90M years ago</text><text x="400" y="195" font-size="14" fill="#333">Mosasaurs take over</text>
<circle cx="630" cy="150" r="14" fill="#862e9c"/><text x="565" y="105" font-size="15" font-weight="700" fill="#862e9c">65M years ago</text><text x="540" y="195" font-size="14" fill="#333">All disappear</text>
<text x="30" y="260" font-size="15" fill="#666">M = million（百万）· All three groups gave birth to live offspring.</text></svg>'''

HTML = f'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Reading Explorer Foundations · Unit 11B — Monsters of the Deep</title>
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

/* ===== Bright redesign (style only) ===== */
body{{ background:
    radial-gradient(420px 300px at 110% -60px, rgba(255,201,60,.55), rgba(255,201,60,0) 70%),
    radial-gradient(380px 280px at -80px 320px, rgba(78,168,255,.35), rgba(78,168,255,0) 70%),
    radial-gradient(360px 260px at 115% 720px, rgba(255,107,107,.28), rgba(255,107,107,0) 70%),
    linear-gradient(180deg,#FFF3D6 0%,#FFF9EE 45%,#FFF6E3 100%); color:#12315E; }}
header h1{{color:#0B2A5B; font-weight:900;}}
nav{{background:rgba(255,249,238,.96); box-shadow:0 4px 0 rgba(255,201,60,.45), 0 10px 22px rgba(18,49,94,.12);}}
nav button{{border-color:#FFC93C; background:#FFFDF7; color:#12315E; font-weight:700;}}
nav button.on{{background:linear-gradient(180deg,#FFC93C,#FFB703); color:#0B2A5B;}}
.card,.para,.food{{border:3px solid #FFE1A8; box-shadow:0 6px 0 rgba(255,201,60,.45), 0 14px 28px rgba(18,49,94,.12);}}
.para:nth-of-type(even){{border-color:#BDEBFF; box-shadow:0 6px 0 rgba(78,168,255,.4), 0 14px 28px rgba(18,49,94,.12);}}
.wcard{{border:3px solid #FFD9E8; box-shadow:0 5px 0 rgba(255,107,107,.35);}}
.wcard .pos,.wcard .fam,.wcard .ex,.hint{{color:#4A6390;}}
.opt{{border-color:#FFC93C; background:#FFFDF7; color:#12315E;}}
.chip{{background:#D6EBFF; border-color:#4EA8FF; color:#0B2A5B; font-weight:700;}}
.built{{border-color:#FFC93C; background:#FFF9EE;}}
.speak,.play-para{{box-shadow:0 4px 0 rgba(18,49,94,.35);}}
footer,.built-by,.final{{color:#4A6390;}}
</style><noscript><style>#diag{{display:none}}section.mode{{display:block}}</style></noscript></head><body>
<header>{LOGO}<h1>🌊 Monsters of the Deep</h1>
<p>Reading Explorer Foundations · Unit 11B · Giants of the Past</p><p>LumiStone 光石语言学苑</p>
<div class="stars">⭐ <span id="starCount">0</span> / {TOTAL_STARS}</div>
<button class="speak" data-audio="title">🔊 听标题</button></header>
<div id="diag" style="background:#fff3cd;color:#7a4a00;text-align:center;padding:8px;font-size:14px">正在加载训练程序…如果长时间停在这里，请截图发给老师。</div>
<nav id="nav">
<button class="on" onclick="showMode('m-read',this)">课文精读</button>
<button onclick="showMode('m-vocab',this)">词汇工坊</button>
<button onclick="showMode('m-rebuild',this)">拆句训练</button>
<button onclick="showMode('m-comp',this)">阅读理解</button>
<button onclick="showMode('m-skill',this)">技能攻略</button>
<button onclick="showMode('m-check',this)">分层自查</button>
</nav>
<main>
<section class="mode on" id="m-read"><h2>课文精读</h2>
<p>点句子听朗读，点黄色生词看意思，每段听完做一道主旨题。</p>
<div class="card"><b>读前想一想</b><p>恐龙统治陆地的时候，谁统治海洋？本课讲三类史前海洋爬行动物：鱼龙、蛇颈龙和沧龙。</p><p class="fam">注：课文为多源重构版（按课本事实重写），非逐字原文；生词、句型与事实与课本一致。</p></div>
{paras_html}</section>

<section class="mode" id="m-vocab"><h2>词汇工坊</h2><h3>生词卡片</h3>
<div class="wordgrid">{cards_html}</div>
<div class="card"><b>词汇策略：后缀 -ward（向……方向）</b><p>toward 向着 · forward 向前 · backward 向后 · upward 向上 · downward 向下 · outward 向外</p><p class="fam">看到 -ward，先想方向：back（后）+ ward = 向后；up（上）+ ward = 向上。</p></div>
<h3>练习 1：选词填空</h3><div id="vocab1"></div>
<h3>练习 2：词库填空</h3><div id="vocab2"></div>
<h3>练习 3：配对（词 ↔ 英文解释）</h3><p>先点左边的词，再点右边的解释。</p><div id="match"></div>
</section>

<section class="mode" id="m-rebuild"><h2>拆句训练</h2>
<p>点语块，按正确顺序拼成课文原句。</p><div id="rebuild"></div></section>

<section class="mode" id="m-comp"><h2>阅读理解</h2><div id="reading"></div>
<h3>🎧 听力挑战：先听音频，再答题</h3><p>点播放听一句课文，音频播完选项才会解锁；答对后点「下一题」。</p><div id="listen"></div>
<h3>🔢 数字侦探：课文里的数字</h3><div id="numbers"></div>
<h3>⏳ 时间排序挑战</h3><p>按时间先后顺序，依次点击五件事。</p><div id="order"></div></section>

<section class="mode" id="m-skill"><h2>技能攻略：Organizing Information — A Chart（用图表整理信息）</h2>
<div class="card"><p>信息很多时，把它放进<b>图表（chart）</b>：每一<b>行（row）</b>是一个对象，每一<b>列（column）</b>是一类信息。比较时横着看一行，找同类信息时竖着看一列——不用重读全文，答案就在行与列交叉的格子里。</p></div>
<div class="card">{TIMELINE}</div>
<div class="card">{SECTION}</div>
<h3>图表侦探练习</h3><div id="skill"></div>
<h3>⚡ 10 秒速读挑战</h3>
<div class="card"><b>速读卡：Monsters Numbers</b><p>Ichthyosaurs: 240M years ago · Shonisaurus: two school buses · Mosasaurus: 50 feet</p></div>
<div id="speed"></div></section>

<section class="mode" id="m-check"><h2>分层自查</h2><h3>知识点分层</h3>{tiers_html}
<h3>句型宝库</h3>{patterns_html}
<h3>终极自查（12 题）</h3><div id="final"></div></section>
</main>
<div id="popup"><button class="close" onclick="document.getElementById('popup').style.display='none'">✕</button>
<b id="popWord"></b><div id="popGloss"></div><div id="popFam" class="fam"></div><div id="popEx" class="ex"></div>
<button class="speak" id="popAudio">🔊 发音</button></div>
<footer>LumiStone语言学苑出品<br>语言之中，遇见文化根脉 · Where Language Meets Heritage</footer>
<script>
const DATA={json.dumps(DATA,ensure_ascii=False)};
window.__posLog=[];  /* QC: correct-option position per render */
function shuffle(a){{a=a.slice();for(let i=a.length-1;i>0;i--){{const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}}return a;}}
const KEY='ref11b_stars';
let _saved=JSON.parse(localStorage.getItem(KEY)||'[]');
let stars=new Set(Array.isArray(_saved)?_saved:(_saved.ids||[]));
function award(id){{if(!stars.has(id)){{stars.add(id);localStorage.setItem(KEY,JSON.stringify({{count:stars.size,ids:[...stars]}}));document.getElementById('starCount').textContent=stars.size;}}}}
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
    document.getElementById('popAudio').onclick=()=>play('w_'+w.dataset.lemma.replace(/ /g,'_'));
    play('w_'+w.dataset.lemma.replace(/ /g,'_'));}}
}});
window.showMode=function(id,btn){{document.querySelectorAll('section.mode').forEach(s=>s.classList.remove('on'));
  document.querySelectorAll('nav button').forEach(x=>x.classList.remove('on'));
  document.getElementById(id).classList.add('on');if(btn)btn.classList.add('on');window.scrollTo(0,0);}};
window.addEventListener('error',function(e){{var d=document.getElementById('diag');
  if(d){{d.style.display='block';d.style.background='#ffe3e3';d.textContent='程序出错：'+e.message+' 请截图发给老师。';}}}});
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


/* listening: options locked until audio ends; Next appears after correct */
(function(){{
  const box=document.getElementById('listen');
  let idx=0;
  function render(){{
    box.innerHTML='';
    if(idx>=DATA.listen.length){{
      box.innerHTML='<div class="fb">🎉 听力挑战完成！</div>';play('fb_done');return;}}
    const item=DATA.listen[idx];
    const wrap=document.createElement('div');wrap.className='card';
    const qt=document.createElement('div');qt.className='q';
    qt.textContent='第 '+(idx+1)+' / '+DATA.listen.length+' 题：'+item.q;
    const playBtn=document.createElement('button');playBtn.className='act';
    playBtn.textContent='▶ 播放音频';
    const fb=document.createElement('div');fb.className='fb';
    const opts=shuffle(item.opts);
    window.__posLog.push(opts.findIndex(o=>o.ok));
    const btns=[];
    let unlocked=false,done=false;
    playBtn.onclick=()=>{{
      if(curAudio)curAudio.pause();
      curAudio=new Audio('assets/audio/'+item.audio+'.mp3');
      playBtn.textContent='🔊 播放中…';
      curAudio.onended=()=>{{unlocked=true;playBtn.textContent='▶ 再听一次';
        btns.forEach(b=>b.disabled=false);}};
      curAudio.play().catch(()=>{{unlocked=true;btns.forEach(b=>b.disabled=false);}});
    }};
    wrap.appendChild(qt);wrap.appendChild(playBtn);
    opts.forEach(o=>{{const b=document.createElement('button');b.className='opt';
      b.textContent=o.t;b.disabled=true;
      b.onclick=()=>{{if(!unlocked||done)return;
        if(o.ok){{done=true;b.classList.add('right');fb.textContent='✅ 答对了！';
          play('fb_yes');award('li'+idx);
          const nx=document.createElement('button');nx.className='act';
          nx.textContent=idx===DATA.listen.length-1?'完成':'下一题';
          nx.onclick=()=>{{idx++;render();}};wrap.appendChild(nx);}}
        else{{b.classList.add('wrong');fb.textContent='❌ 再听一次，想一想';play('fb_try');}}}};
      btns.push(b);wrap.appendChild(b);}});
    wrap.appendChild(fb);box.appendChild(wrap);
  }}
  render();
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
var _d=document.getElementById('diag');if(_d)_d.style.display='none';
</script><script src="../../shared/lumi-account.js"></script><script>if(window.LumiAccount)LumiAccount.watchUnit("ref-unit11b");</script></body></html>'''

with open('/home/hatch/workspace/lumistone-apps/ref/unit11b/index.html','w') as f:
    f.write(HTML)
print('written', len(HTML))
