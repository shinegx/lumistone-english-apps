# -*- coding: utf-8 -*-
"""四五六年级逐题程序化核对。用法 qc456.py 4|5|6"""
import os, json, random, subprocess, sys
from collections import Counter
G=sys.argv[1]
BASE=os.path.expanduser(f"~/workspace/lumistone-apps/placement/grade{G}")
html=open(os.path.join(BASE,"index.html"),encoding="utf-8").read()
js=html.split("var Q=")[1].split("\n];")[0]+"\n]"
open("/tmp/q456.js","w").write("console.log(JSON.stringify("+js+"))")
Q=json.loads(subprocess.check_output(["node","/tmp/q456.js"]))
man=json.load(open(os.path.join(BASE,"assets/audio/manifest.json")))
print(f"总题数 {len(Q)} 各部分 {dict(Counter(q['sec'] for q in Q))}")
assert "TEST_MINUTES=45" in html and "开始测试（45分钟）" in html
def fy(a):
    a=a[:]
    for k in range(len(a)-1,0,-1):
        j=random.randint(0,k);a[k],a[j]=a[j],a[k]
    return a
pos=Counter(); N=20000; random.seed(42)
for i,q in enumerate(Q,1):
    tag=f"Q{i} [{q['sec']}/{q['type']}]"
    if q['type']=='speak':
        assert os.path.exists(os.path.join(BASE,"assets/audio",q['audio']+".mp3")),tag
        assert man[q['audio']]==q['word'],tag
        print(tag,("话题:" if q.get('topic') else "跟读:"),q['word'],"✓"); continue
    if q['type'].startswith('write'):
        assert q['keys'] and all(g for g in q['keys']),tag
        print(tag,q['cn'][:40],"重点词:",[g[0] for g in q['keys']],"✓"); continue
    vals=[o[0] for o in q['opts']]
    assert q['answer'] in vals and len(set(vals))==len(vals),tag
    assert all(not any('\u4e00'<=c<='\u9fff' for c in v) for v in vals),tag+" 选项含中文"
    if 'audio' in q:
        assert os.path.exists(os.path.join(BASE,"assets/audio",q['audio']+".mp3")),tag
    for _ in range(N): pos[fy(vals).index(q['answer'])]+=1
    extra=("音频:"+man[q['audio']][:60]) if 'audio' in q else (q.get('en') or q.get('word',''))
    print(tag,"答案词:",q['answer'],"|",extra,"✓")
tot=sum(pos.values())
print("选择题正确答案位置分布(模拟%d次/题):"%N,{k:f"{v/tot*100:.1f}%" for k,v in sorted(pos.items())})
print("全部断言通过")
