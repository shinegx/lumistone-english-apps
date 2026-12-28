# -*- coding: utf-8 -*-
"""逐题程序化核对：答案词在选项中且唯一、音频存在、选项位置分布模拟。用法 qc.py 2|3"""
import os, json, random, subprocess, sys
from collections import Counter
G=sys.argv[1]
BASE=os.path.expanduser(f"~/workspace/lumistone-apps/placement/grade{G}")
html=open(os.path.join(BASE,"index.html"),encoding="utf-8").read()
js=html.split("var Q=")[1].split("\n];")[0]+"\n]"
open("/tmp/q.js","w").write("console.log(JSON.stringify("+js+"))")
Q=json.loads(subprocess.check_output(["node","/tmp/q.js"]))
man=json.load(open(os.path.join(BASE,"assets/audio/manifest.json")))
print(f"总题数 {len(Q)}"); print("各部分",Counter(q['sec'] for q in Q))
pos=Counter(); N=20000; random.seed(42)
def fy(a):
    a=a[:]
    for k in range(len(a)-1,0,-1):
        j=random.randint(0,k);a[k],a[j]=a[j],a[k]
    return a
for i,q in enumerate(Q,1):
    tag=f"Q{i} [{q['sec']}/{q['type']}]"
    if q['type']=='speak':
        assert os.path.exists(os.path.join(BASE,"assets/audio",q['audio']+".mp3")),tag
        assert man[q['audio']]==q['word'],tag+" 跟读文本与音频不一致"
        print(tag,"跟读句:",q['word'],"✓"); continue
    if q['type']=='order':
        assert len(set(q['answer']))==len(q['answer']),tag+" 词卡重复"
        assert 3<=len(q['answer'])<=7,tag+" 句长"
        for _ in range(N): pos[fy(q['answer']).index(q['answer'][0])]+=1
        print(tag,"排序答案句:"," ".join(q['answer']),"图片:",q['pic'],"✓"); continue
    vals=[o[0] for o in q['opts']]
    assert q['answer'] in vals,tag+" 答案不在选项"
    assert len(set(vals))==len(vals),tag+" 选项重复"
    if 'audio' in q:
        assert os.path.exists(os.path.join(BASE,"assets/audio",q['audio']+".mp3")),tag
    for _ in range(N): pos[fy(vals).index(q['answer'])]+=1
    print(tag,"答案词:",q['answer'],"选项:",vals,("音频:"+man[q['audio']]) if 'audio' in q else "","✓")
# 仅选择题位置分布（0/1/2）
pos3=Counter(); random.seed(7)
for q in Q:
    if 'opts' in q:
        vals=[o[0] for o in q['opts']]
        for _ in range(N): pos3[fy(vals).index(q['answer'])]+=1
tot=sum(pos3.values())
print("选择题正确答案位置分布(模拟%d次/题):"%N,{k:f"{v/tot*100:.1f}%" for k,v in sorted(pos3.items())})
print("全部断言通过")
