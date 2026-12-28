# -*- coding: utf-8 -*-
"""由一年级已通过样品模板生成二/三年级入学测试（格式合同不自创）。用法: python3 build_grade.py 2|3"""
import os, sys, json
G = sys.argv[1]
BASE = os.path.expanduser("~/workspace/lumistone-apps/placement")
tpl = open(os.path.join(BASE, "grade1/index.html"), encoding="utf-8").read()

DATA = {
"2": dict(
  title="二年级", mins="约12分钟",
  cards=[
    ("listen","第一部分","👂 听力 Listen","听句子，选出对应的图片（6题）"),
    ("phonics","第二部分","🔤 拼读 Phonics","听单词，选出开头的字母组合（5题）"),
    ("read","第三部分","📖 阅读 Reading","认词、读句子、读小短文（6题）"),
    ("sentence","第四部分","🧩 组句 Sentence","点词卡排句子，看图选句子（5题）"),
    ("speak","第五部分","🎤 口语 Speaking","听一听，跟着说，录下来（3题）"),
  ],
  Q=[
    # 听力：听句子选图，无文字标签，干扰同类
    dict(sec="listen",type="hear-pic",audio="l_reading",answer="girl-reading",opts=[["girl-reading","👧📖"],["boy-ball","👦⚽"],["girl-paint","👧🎨"]]),
    dict(sec="listen",type="hear-pic",audio="l_bike",answer="bike",opts=[["bike","🚴"],["swim","🏊"],["run","🏃"]]),
    dict(sec="listen",type="hear-pic",audio="l_three",answer="three",opts=[["three","🍎🍎🍎"],["two","🍎🍎"],["four","🍎🍎🍎🍎"]]),
    dict(sec="listen",type="hear-pic",audio="l_rain",answer="rain",opts=[["rain","🌧️"],["sun","☀️"],["snow","❄️"]]),
    dict(sec="listen",type="hear-pic",audio="l_banana",answer="girl-banana",opts=[["girl-banana","👧🍌"],["girl-apple","👧🍎"],["boy-banana","👦🍌"]]),
    dict(sec="listen",type="hear-pic",audio="l_dogrun",answer="dog-run",opts=[["dog-run","🐶💨"],["dog-sleep","🐶💤"],["cat-run","🐱💨"]]),
    # 拼读：听词选开头字母组合
    dict(sec="phonics",type="hear-letter",audio="w_ship",answer="sh",opts=[["sh"],["ch"],["th"]]),
    dict(sec="phonics",type="hear-letter",audio="w_frog",answer="fr",opts=[["fr"],["fl"],["gr"]]),
    dict(sec="phonics",type="hear-letter",audio="w_tree",answer="tr",opts=[["tr"],["dr"],["br"]]),
    dict(sec="phonics",type="hear-letter",audio="w_swim",answer="sw",opts=[["sw"],["st"],["sn"]]),
    dict(sec="phonics",type="hear-letter",audio="w_clap",answer="cl",opts=[["cl"],["gl"],["pl"]]),
    # 阅读
    dict(sec="read",type="pic-word",pic="🦋",answer="butterfly",opts=[["butterfly"],["bee"],["bird"]]),
    dict(sec="read",type="word-pic",word="elephant",answer="elephant",opts=[["elephant","🐘"],["lion","🦁"],["monkey","🐵"]]),
    dict(sec="read",type="pic-word",pic="🏫",answer="school",opts=[["school"],["home"],["shop"]]),
    dict(sec="read",type="sent-pic",word="Tom has two pencils.",answer="two-pencils",opts=[["two-pencils","✏️✏️"],["one-pencil","✏️"],["two-pens","🖊️🖊️"]]),
    dict(sec="read",type="passage",word="Mia has a small dog. It likes to run in the park.",en="Where does the dog like to run?",cn="读短文，回答问题",answer="in the park",opts=[["in the park"],["at home"],["at school"]]),
    dict(sec="read",type="sent-pic",word="The bird can fly.",answer="bird",opts=[["bird","🐦"],["fish","🐟"],["rabbit","🐰"]]),
    # 组句（不考写作）
    dict(sec="sentence",type="order",pic="👧📖",answer=["She","is","reading","a","book"]),
    dict(sec="sentence",type="order",pic="✏️",answer=["I","have","two","red","pencils"]),
    dict(sec="sentence",type="order",pic="🐱",answer=["A","cat","is","under","the","chair"]),
    dict(sec="sentence",type="order",pic="⚽",answer=["We","play","football","after","school"]),
    dict(sec="sentence",type="pic-sent",pic="👦⚽",answer="The boy is playing football.",opts=[["The boy is playing football."],["The boy is reading a book."],["The boy is eating an apple."]]),
    # 口语
    dict(sec="speak",type="speak",audio="s_bike",word="I can ride a bike."),
    dict(sec="speak",type="speak",audio="s_friend",word="She is my friend."),
    dict(sec="speak",type="speak",audio="s_park",word="We play in the park."),
  ],
  clips={
    "l_reading":("The girl is reading a book.",0.9),"l_bike":("He is riding a bike.",0.9),
    "l_three":("There are three apples on the table.",0.9),"l_rain":("It is raining today.",0.9),
    "l_banana":("She is eating a banana.",0.9),"l_dogrun":("The dog is running fast.",0.9),
    "w_ship":("Ship.",0.95),"w_frog":("Frog.",0.95),"w_tree":("Tree.",0.95),
    "w_swim":("Swim.",0.95),"w_clap":("Clap.",0.95),
    "s_bike":("I can ride a bike.",0.9),"s_friend":("She is my friend.",0.9),"s_park":("We play in the park.",0.9),
  },
  usage={"l_reading":"Q1听力","l_bike":"Q2听力","l_three":"Q3听力","l_rain":"Q4听力","l_banana":"Q5听力","l_dogrun":"Q6听力",
         "w_ship":"Q7拼读","w_frog":"Q8拼读","w_tree":"Q9拼读","w_swim":"Q10拼读","w_clap":"Q11拼读",
         "s_bike":"Q23口语跟读","s_friend":"Q24口语跟读","s_park":"Q25口语跟读"},
  praise={"listen":"听力很灵，听完整句子能马上对上图片，说明平时输入积累得不错",
          "phonics":"拼读意识扎实，听单词能分辨开头的字母组合，这是认词拼写的好地基",
          "read":"阅读很稳，认词、读句子、读小短文都能找到关键信息",
          "sentence":"句子感很好，长一点的句子也能排对语序，说明句型掌握得不错"},
  gap={"listen":"听力还要多磨耳朵：这次听力 {listen}，整句里抓关键词还不够快",
       "phonics":"拼读是目前的短板：开头字母组合辨音 {phonics}，sh、fr、tr这类组合还要多练",
       "read":"阅读需要加量：这次阅读 {read}，短文里找答案、长单词认读还要加强",
       "sentence":"组句还要多练：这次组句 {sentence}，句子一长词序容易乱，多读多排会有帮助"},
  rec_js="""  if(overall>=85&&(pct("read")===null||pct("read")>=80)){
    rec="Super Minds 2 后半程起步，衔接 Super Minds 3";
    recWhy="基础已经超过二年级平均水平，可以加快进度往 Super Minds 3 走，别在太简单的内容上耗时间。";
  }else if(overall<55||(pct("phonics")!==null&&pct("phonics")<60)){
    rec="Super Minds 1 补基础 + 拼读同步强化";
    recWhy="先把一年级的基础句型和拼读补牢，再进 Super Minds 2 主线会顺很多，不容易越学越吃力。";
  }else{
    rec="Super Minds 2 主线";
    recWhy="正适合二年级的孩子：主线课文带核心词汇和基础句型，听说读写一起往上走。";
  }""",
),
"3": dict(
  title="三年级", mins="约15分钟",
  cards=[
    ("listen","第一部分","👂 听力 Listen","听句子，选出对应的图片（6题）"),
    ("phonics","第二部分","🔤 语音 Phonics","听单词，选出押韵的词（5题）"),
    ("read","第三部分","📖 阅读 Reading","认词、读句子、读短文答题（7题）"),
    ("sentence","第四部分","🧩 组句 Sentence","点词卡排句子，看图选句子（6题）"),
    ("speak","第五部分","🎤 口语 Speaking","听一听，跟着说，录下来（3题）"),
  ],
  Q=[
    dict(sec="listen",type="hear-pic",audio="l_zoo",answer="zoo",opts=[["zoo","🦒"],["beach","🏖️"],["school","🏫"]]),
    dict(sec="listen",type="hear-pic",audio="l_sunny",answer="sunny-play",opts=[["sunny-play","☀️⚽"],["rain-home","🌧️🏠"],["snowman","❄️⛄"]]),
    dict(sec="listen",type="hear-pic",audio="l_dress",answer="dress",opts=[["dress","👗"],["shirt","👕"],["shoes","👟"]]),
    dict(sec="listen",type="hear-pic",audio="l_baby",answer="baby-sleep",opts=[["baby-sleep","👶💤"],["baby-milk","👶🍼"],["girl-read","👧📖"]]),
    dict(sec="listen",type="hear-pic",audio="l_swimfast",answer="swim",opts=[["swim","🏊"],["bike","🚴"],["run","🏃"]]),
    dict(sec="listen",type="hear-pic",audio="l_lunch",answer="lunch",opts=[["lunch","🍽️🥪"],["study","📚✏️"],["game","🎮"]]),
    # 语音：听词选押韵词
    dict(sec="phonics",type="hear-rhyme",audio="w_cake",answer="lake",opts=[["lake"],["cat"],["cup"]]),
    dict(sec="phonics",type="hear-rhyme",audio="w_night",answer="light",opts=[["light"],["net"],["nose"]]),
    dict(sec="phonics",type="hear-rhyme",audio="w_boat",answer="goat",opts=[["goat"],["ball"],["book"]]),
    dict(sec="phonics",type="hear-rhyme",audio="w_rain",answer="train",opts=[["train"],["red"],["run"]]),
    dict(sec="phonics",type="hear-rhyme",audio="w_book",answer="look",opts=[["look"],["ball"],["bed"]]),
    # 阅读
    dict(sec="read",type="passage",word="Last Sunday, Ben visited his grandma. They made a cake together.",en="What did they make?",cn="读短文，回答问题",answer="a cake",opts=[["a cake"],["some bread"],["some soup"]]),
    dict(sec="read",type="passage",word="Lucy lost her umbrella on the bus. The driver found it and gave it back to her.",en="Who found the umbrella?",cn="读短文，回答问题",answer="the driver",opts=[["the driver"],["the teacher"],["the doctor"]]),
    dict(sec="read",type="pic-word",pic="🌈",answer="rainbow",opts=[["rainbow"],["cloud"],["snow"]]),
    dict(sec="read",type="word-pic",word="mountain",answer="mountain",opts=[["mountain","⛰️"],["beach","🏖️"],["tree","🌳"]]),
    dict(sec="read",type="sent-pic",word="The children were happy because it was sunny.",answer="sunny-happy",opts=[["sunny-happy","☀️😊"],["rain-sad","🌧️😢"],["snow-cold","❄️🥶"]]),
    dict(sec="read",type="sent-pic",word="Please close the window. It is cold.",answer="window",opts=[["window","🪟"],["door","🚪"],["lamp","💡"]]),
    dict(sec="read",type="word-pic",word="hospital",answer="hospital",opts=[["hospital","🏥"],["school","🏫"],["shop","🏪"]]),
    # 组句（不考写作）
    dict(sec="sentence",type="order",pic="🦒",answer=["Yesterday","we","went","to","the","zoo"]),
    dict(sec="sentence",type="order",pic="🍲",answer=["She","didn't","like","the","soup"]),
    dict(sec="sentence",type="order",pic="🌳",answer=["My","friends","are","playing","in","the","garden"]),
    dict(sec="sentence",type="order",pic="📖",answer=["He","was","reading","when","I","came","home"]),
    dict(sec="sentence",type="order",pic="🙋",answer=["Can","you","help","me","please"]),
    dict(sec="sentence",type="pic-sent",pic="👧👗",answer="She bought a new dress.",opts=[["She bought a new dress."],["She is buying a new dress."],["She lost her new dress."]]),
    # 口语
    dict(sec="speak",type="speak",audio="s_park",word="Yesterday I went to the park."),
    dict(sec="speak",type="speak",audio="s_subject",word="My favourite subject is English."),
    dict(sec="speak",type="speak",audio="s_swim",word="I can swim very fast."),
  ],
  clips={
    "l_zoo":("Yesterday, Tom went to the zoo.",0.9),"l_sunny":("It was sunny, so we played outside.",0.9),
    "l_dress":("She bought a new dress.",0.9),"l_baby":("The baby is sleeping.",0.9),
    "l_swimfast":("He can swim very fast.",0.9),"l_lunch":("They are having lunch now.",0.9),
    "w_cake":("A cake.",0.95),"w_night":("Night.",0.95),"w_boat":("Boat.",0.95),
    "w_rain":("Rain.",0.95),"w_book":("Book.",0.95),
    "s_park":("Yesterday I went to the park.",0.9),"s_subject":("My favourite subject is English.",0.9),
    "s_swim":("I can swim very fast.",0.9),
  },
  usage={"l_zoo":"Q1听力","l_sunny":"Q2听力","l_dress":"Q3听力","l_baby":"Q4听力","l_swimfast":"Q5听力","l_lunch":"Q6听力",
         "w_cake":"Q7语音","w_night":"Q8语音","w_boat":"Q9语音","w_rain":"Q10语音","w_book":"Q11语音",
         "s_park":"Q25口语跟读","s_subject":"Q26口语跟读","s_swim":"Q27口语跟读"},
  praise={"listen":"听力很灵，过去时、整句信息都能听准，说明平时输入积累得不错",
          "phonics":"语音意识扎实，听单词能马上找到押韵的词，说明音形对应掌握得好",
          "read":"阅读很稳，短文里找关键信息、理解因果都做得好",
          "sentence":"句子感很好，过去时、长句语序都排得对，说明核心句型掌握得不错"},
  gap={"listen":"听力还要多磨耳朵：这次听力 {listen}，整句里抓时间、地点等关键信息还不够快",
       "phonics":"语音是目前的短板：押韵辨音 {phonics}，词尾发音的分辨还要多练",
       "read":"阅读需要加量：这次阅读 {read}，短文细节题和长单词认读还要加强",
       "sentence":"组句还要多练：这次组句 {sentence}，过去时和长句词序容易出错，多读多排会有帮助"},
  rec_js="""  if(overall>=85&&(pct("read")===null||pct("read")>=80)){
    rec="Super Minds 3 主线 + KET 方向预备";
    recWhy="基础已经超过三年级平均水平，可以在 Super Minds 3 的同时开始往 KET 方向储备词汇和题型。";
  }else if(overall<55){
    rec="Super Minds 2 补基础，再进 Super Minds 3";
    recWhy="先把二年级的核心词汇、基础句型和过去时补牢，再进 Super Minds 3 会顺很多，不容易越学越吃力。";
  }else{
    rec="Super Minds 3 主线";
    recWhy="正适合三年级的孩子：短篇阅读、核心语法在句子里练，听说读写一起往上走。";
  }""",
),
}

d = DATA[G]
html = tpl
html = html.replace("一年级入学测试", d["title"] + "入学测试")
html = html.replace("<h1>一年级入学测试</h1>", "<h1>" + d["title"] + "入学测试</h1>")
html = html.replace("听力 · 拼读 · 阅读 · 组句 · 口语小测评 · 约10分钟 · 家长陪同完成",
                    ("听力 · 拼读 · 阅读 · 组句 · 口语小测评 · " if G=="2" else "听力 · 语音 · 阅读 · 组句 · 口语小测评 · ") + d["mins"] + " · 家长陪同完成")
# 首页五卡
import re
cards = "\n".join(
  f'<button class="mode" data-start="{s}"><span class="tag">{tag}</span><h2>{h}</h2><p>{p}</p></button>'
  for s, tag, h, p in d["cards"])
html = re.sub(r'<button class="mode" data-start="listen">.*?</button>\n<button class="mode" data-start="speak">.*?</button>',
              cards, html, flags=re.S)
# 题库
q_js = "var Q=" + json.dumps(d["Q"], ensure_ascii=False, indent=1) + ";"
html = re.sub(r"var Q=\[.*?\n\];", q_js, html, flags=re.S)
# 渲染：新增 hear-rhyme / passage 题型头（其余照一年级）
html = html.replace(
  'else if(q.type==="speak")',
  'else if(q.type==="hear-rhyme"){head.innerHTML=\'<p class="qen">Listen. Which word rhymes?</p><p class="qcn">听单词，选出和它押韵的词</p><div class="center"><button class="spk" id="spk">🔊</button></div>\';}\n'
  '  else if(q.type==="passage"){head.innerHTML=\'<div class="display" style="font-size:24px;text-align:left">\'+q.word+\'</div><p class="qen">\'+q.en+\'</p><p class="qcn">\'+q.cn+\'</p>\';}\n'
  '  else if(q.type==="speak")')
html = html.replace('wrap.className="opts"+(q.type==="pic-sent"?" wide":"")',
                    'wrap.className="opts"+((q.type==="pic-sent"||q.type==="passage")?" wide":"")')
# 拼读题头文案随年级
if G == "2":
    html = html.replace("Listen. What is the first letter?</p><p class=\"qcn\">听单词，选出第一个字母",
                        "Listen. How does the word start?</p><p class=\"qcn\">听单词，选出开头的字母组合")
# 报告文案
for sec, txt in d["praise"].items():
    html = re.sub(r'(praiseMap=\{[^}]*?' + sec + r':")[^"]*(")', lambda m: m.group(1) + txt + m.group(2), html, flags=re.S)
for sec, txt in d["gap"].items():
    # gapMap 每项形如 sec:"..."+(results.sec?...)+"..."
    pat = re.compile(sec + r':"[^"]*"\+\(results\.' + sec + r'\?results\.' + sec + r'\.right\+"/"\+results\.' + sec + r'\.total:""\)\+"[^"]*"')
    pre, post = txt.split("{" + sec + "}")
    repl = f'{sec}:"{pre}"+(results.{sec}?results.{sec}.right+"/"+results.{sec}.total:"")+"{post}"'
    html, n = pat.subn(repl, html)
    assert n == 1, (sec, n)
# 推荐逻辑
html = re.sub(r"  if\(overall>=85.*?\n  \}\n  var html=", d["rec_js"] + "\n  var html=", html, flags=re.S)
if G == "3":
    html = html.replace('phonics:"拼读"', 'phonics:"语音"').replace("🔤 拼读 Phonics", "🔤 语音 Phonics")
out = os.path.join(BASE, "grade" + G, "index.html")
open(out, "w", encoding="utf-8").write(html)
json.dump(d["clips"], open(os.path.join(BASE, "grade" + G, "clips.json"), "w"), ensure_ascii=False, indent=1)
json.dump(d["usage"], open(os.path.join(BASE, "grade" + G, "usage.json"), "w"), ensure_ascii=False, indent=1)
print(out, len(d["Q"]), "题", len(d["clips"]), "条音频")
