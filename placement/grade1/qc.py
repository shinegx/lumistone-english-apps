# -*- coding: utf-8 -*-
"""逐题程序化核对：答案词在选项中且唯一、音频文件存在、选项位置分布模拟"""
import re, os, json, random
BASE=os.path.expanduser("~/workspace/lumistone-apps/placement/grade1")
html=open(os.path.join(BASE,"index.html"),encoding="utf-8").read()
# 用node抽取Q数组
js=html.split("var Q=")[1].split("];")[0]+"]"
open("/tmp/q.js","w").write("console.log(JSON.stringify("+js+"))")
import subprocess
Q=json.loads(subprocess.check_output(["node","/tmp/q.js"]))
man=json.load(open(os.path.join(BASE,"assets/audio/manifest.json")))
print(f"总题数 {len(Q)}")
from collections import Counter
print("各部分",Counter(q['sec'] for q in Q))
pos=Counter(); N=20000; random.seed(42)
for i,q in enumerate(Q,1):
    tag=f"Q{i} [{q['sec']}/{q['type']}]"
    if q['type']=='speak':
        assert os.path.exists(os.path.join(BASE,"assets/audio",q['audio']+".mp3")),tag
        print(tag,"跟读句:",q['word'],"音频:",man[q['audio']],"✓"); continue
    if q['type']=='order':
        assert len(set(q['answer']))==len(q['answer']),tag+" 词卡重复"
        assert 3<=len(q['answer'])<=4,tag+" 句长"
        # 词卡打乱后位置分布：首词位置模拟
        for _ in range(N):
            a=q['answer'][:]
            for k in range(len(a)-1,0,-1):
                j=random.randint(0,k);a[k],a[j]=a[j],a[k]
            pos[a.index(q['answer'][0])]+=1
        print(tag,"排序答案句:"," ".join(q['answer']),"图片:",q['pic'],"✓"); continue
    vals=[o[0] for o in q['opts']]
    assert q['answer'] in vals,tag+" 答案不在选项"
    assert len(set(vals))==len(vals),tag+" 选项重复"
    if 'audio' in q:
        assert os.path.exists(os.path.join(BASE,"assets/audio",q['audio']+".mp3")),tag
    # Fisher-Yates位置模拟
    for _ in range(N):
        a=vals[:]
        for k in range(len(a)-1,0,-1):
            j=random.randint(0,k);a[k],a[j]=a[j],a[k]
        pos[a.index(q['answer'])]+=1
    print(tag,"答案词:",q['answer'],"选项:",vals,("音频:"+man[q['audio']]) if 'audio' in q else "","✓")
tot=sum(pos.values())
print("正确答案位置分布(模拟%d次/题):"%N,{k:f"{v/tot*100:.1f}%" for k,v in sorted(pos.items())})
print("全部断言通过")
