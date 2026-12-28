# -*- coding: utf-8 -*-
"""打包单文件自包含版：音频+logo内嵌base64。产出 your_files 两份：完整程序 + 音频耳检清单。
耳检清单页同时生成一份在 grade1/earcheck.html（引用assets，供本地预览）。"""
import os, json, base64
BASE = os.path.expanduser("~/workspace/lumistone-apps/placement/grade1")
OUT = os.path.expanduser("~/workspace/your_files")
man = json.load(open(os.path.join(BASE, "assets/audio/manifest.json")))

def b64(path, mime):
    return f"data:{mime};base64," + base64.b64encode(open(path, "rb").read()).decode()

audio_data = {cid: b64(os.path.join(BASE, "assets/audio", cid + ".mp3"), "audio/mpeg") for cid in man}
mascot = b64(os.path.join(BASE, "assets/mascot.png"), "image/png")

# 1) 完整程序单文件
html = open(os.path.join(BASE, "index.html"), encoding="utf-8").read()
html = html.replace('src="assets/mascot.png"', f'src="{mascot}"')
inject = "<script>window.AUDIO_DATA=" + json.dumps(audio_data) + ";</script>\n<script>"
html = html.replace("\n<script>\n\"use strict\";", "\n" + inject + "\n\"use strict\";", 1)
assert "AUDIO_DATA=" in html and "assets/mascot" not in html
p1 = os.path.join(OUT, "LumiStone_一年级入学测试_样品.html")
open(p1, "w", encoding="utf-8").write(html)

# 2) 耳检清单页（本地版引用assets；单文件版内嵌）
rows_local, rows_single = "", ""
usage = {
 "w_cat":"Q1听力 / 拼读无","w_apple":"Q2听力","w_dog":"Q3听力","w_banana":"Q4听力",
 "w_book":"Q5听力","w_bird":"Q6听力","w_sun":"Q7拼读","w_pig":"Q8拼读","w_egg":"Q9拼读",
 "w_fish":"Q10拼读","w_ten":"Q11拼读","w_milk":"备用（未用题）",
 "s_hello":"Q22口语跟读","s_apples":"Q23口语跟读","s_cat":"Q24口语跟读"}
for i, (cid, text) in enumerate(man.items(), 1):
    for rows, src in (("local", f"assets/audio/{cid}.mp3"), ("single", audio_data[cid])):
        row = (f"<tr><td>{i}</td><td><b>{text}</b><br><small>{cid}.mp3 · {usage.get(cid,'')}</small></td>"
               f"<td><audio controls preload='none' src='{src}'></audio></td>"
               f"<td><label><input type='checkbox'> 通过</label><br><label><input type='checkbox'> 需重录</label></td></tr>")
        if rows == "local": rows_local += row
        else: rows_single += row

tmpl = """<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>入学测试音频耳检清单 · 一年级</title>
<style>body{font-family:system-ui,"PingFang SC","Microsoft YaHei",sans-serif;max-width:760px;margin:0 auto;padding:16px;color:#26324D;background:#FFF9EC}
h1{font-size:22px}.warn{background:#FFF0F0;border:2px solid #FF6B6B;border-radius:14px;padding:12px 14px;font-weight:700}
table{width:100%;border-collapse:collapse;background:#fff;border-radius:14px;overflow:hidden}
td,th{padding:10px;border-bottom:1px solid #eee;text-align:left;vertical-align:middle}audio{width:200px;max-width:42vw}</style></head><body>
<h1>🎧 一年级入学测试 · 音频真人耳检清单（共15条）</h1>
<p class="warn">待 Lucian 真人耳检：逐条点播放，核对发音是否准确、自然、清晰。未耳检前不算通过；有问题的勾「需重录」告诉我哪几条即可。</p>
<table><tr><th>#</th><th>应读文本 / 用途</th><th>播放</th><th>耳检结果</th></tr>ROWS</table>
<p>注：w_milk 为备用音频，当前题目未使用，一并请耳检。</p>
</body></html>"""
open(os.path.join(BASE, "earcheck.html"), "w", encoding="utf-8").write(tmpl.replace("ROWS", rows_local))
p2 = os.path.join(OUT, "LumiStone_一年级入学测试_音频耳检清单.html")
open(p2, "w", encoding="utf-8").write(tmpl.replace("ROWS", rows_single))
for p in (p1, p2):
    print(p, os.path.getsize(p), "bytes")
