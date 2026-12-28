# -*- coding: utf-8 -*-
"""打包单文件：完整程序 + 音频耳检清单。用法 make_single.py 2|3"""
import os, json, base64, sys
G=sys.argv[1]; CN={"2":"二年级","3":"三年级","4":"四年级","5":"五年级","6":"六年级"}[G]
BASE=os.path.expanduser(f"~/workspace/lumistone-apps/placement/grade{G}")
OUT=os.path.expanduser("~/workspace/your_files")
man=json.load(open(os.path.join(BASE,"assets/audio/manifest.json")))
usage=json.load(open(os.path.join(BASE,"usage.json")))
def b64(path,mime): return f"data:{mime};base64,"+base64.b64encode(open(path,"rb").read()).decode()
audio_data={cid:b64(os.path.join(BASE,"assets/audio",cid+".mp3"),"audio/mpeg") for cid in man}
mascot=b64(os.path.join(BASE,"assets/mascot.png"),"image/png")
html=open(os.path.join(BASE,"index.html"),encoding="utf-8").read()
html=html.replace('src="assets/mascot.png"',f'src="{mascot}"')
inject="<script>window.AUDIO_DATA="+json.dumps(audio_data)+";</script>\n<script>"
html=html.replace("\n<script>\n\"use strict\";","\n"+inject+"\n\"use strict\";",1)
assert "AUDIO_DATA=" in html and "assets/mascot" not in html
p1=os.path.join(OUT,f"LumiStone_{CN}入学测试_样品.html")
open(p1,"w",encoding="utf-8").write(html)
rows_local,rows_single="",""
for i,(cid,text) in enumerate(man.items(),1):
    for kind,src in (("local",f"assets/audio/{cid}.mp3"),("single",audio_data[cid])):
        row=(f"<tr><td>{i}</td><td><b>{text}</b><br><small>{cid}.mp3 · {usage.get(cid,'')}</small></td>"
             f"<td><audio controls preload='none' src='{src}'></audio></td>"
             f"<td><label><input type='checkbox'> 通过</label><br><label><input type='checkbox'> 需重录</label></td></tr>")
        if kind=="local": rows_local+=row
        else: rows_single+=row
tmpl=f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>入学测试音频耳检清单 · {CN}</title>
<style>body{{font-family:system-ui,"PingFang SC","Microsoft YaHei",sans-serif;max-width:760px;margin:0 auto;padding:16px;color:#26324D;background:#FFF9EC}}
h1{{font-size:22px}}.warn{{background:#FFF0F0;border:2px solid #FF6B6B;border-radius:14px;padding:12px 14px;font-weight:700}}
table{{width:100%;border-collapse:collapse;background:#fff;border-radius:14px;overflow:hidden}}
td,th{{padding:10px;border-bottom:1px solid #eee;text-align:left;vertical-align:middle}}audio{{width:200px;max-width:42vw}}</style></head><body>
<h1>🎧 {CN}入学测试 · 音频真人耳检清单（共{len(man)}条）</h1>
<p class="warn">待 Lucian 真人耳检：逐条点播放，核对发音是否准确、自然、清晰。未耳检前不算通过；有问题的勾「需重录」告诉我哪几条即可。</p>
<table><tr><th>#</th><th>应读文本 / 用途</th><th>播放</th><th>耳检结果</th></tr>ROWS</table>
</body></html>"""
open(os.path.join(BASE,"earcheck.html"),"w",encoding="utf-8").write(tmpl.replace("ROWS",rows_local))
p2=os.path.join(OUT,f"LumiStone_{CN}入学测试_音频耳检清单.html")
open(p2,"w",encoding="utf-8").write(tmpl.replace("ROWS",rows_single))
for p in (p1,p2): print(p,os.path.getsize(p),"bytes")
