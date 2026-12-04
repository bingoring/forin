import yaml,json,collections,sys,os
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W); os.chdir(W)
from importlib import import_module
P={};ORD={}
for m in ['_reviewB_or-scrub-gowning_prop1','_reviewB_or-scrub-gowning_prop2','_reviewB_or-scrub-gowning_prop3']:
    if os.path.exists(m+'.py'):
        mod=import_module(m); P.update(mod.P); ORD.update(mod.ORD)
src=yaml.safe_load(open('or-scrub-gowning.yaml')); aft=yaml.safe_load(open('_reviewB_or-scrub-gowning_after.yaml'))
T=import_module('_reviewB_or-scrub-gowning_tags'); AFT=json.load(open('_reviewB_or-scrub-gowning_proposal.json'))['AFTER']
cnt=collections.Counter(); byfield=collections.defaultdict(collections.Counter)
L=[]
FN={'d0':'오답1','d1':'오답2','blank':'빈칸','decoy':'decoy','tag':'tag','icon':'icon','why':'why'}
for si,s in enumerate(src['situations']):
    keys=[k for k in P if int(k.split('.')[0])==si]; keys.sort(key=lambda k:int(k.split('.')[1]))
    if not keys and str(si) not in ORD: continue
    L.append(f"\n### {si}. {s['title']}")
    for k in keys:
        j=int(k.split('.')[1]); x=s['sentences'][j]; y=aft['situations'][si]['sentences'][j]; v=P[k]
        L.append(f"- **{k}** `{x['en']}` — {x['ko']}  (모양 {T.BEFORE[k]}→{AFT[k]})")
        for f in ('d0','d1','blank','decoy','tag','icon','why'):
            if f not in v: continue
            cls,why=v['c'][f]; cnt[cls]+=1; byfield[FN[f]][cls]+=1
            if f in('d0','d1'):
                i=0 if f=='d0' else 1
                L.append(f"  - {FN[f]} [{cls}] \"{x['distractorsKo'][i]}\" — {why}\n    - 새 값: **\"{y['distractorsKo'][i]}\"**")
            elif f=='blank':
                ob=[o['en'] for o in x['blank']['options']]; nb=[o['en'] for o in y['blank']['options']]
                L.append(f"  - 빈칸 [{cls}] {' / '.join(ob)} (정답 {x['blank']['answer']}) — {why}\n    - 새 값: answer `{y['blank']['answer']}` · {' / '.join(nb)}")
            else:
                L.append(f"  - {FN[f]} [{cls}] `{x[f]}` — {why}\n    - 새 값: `{y[f]}`")
    if str(si) in ORD:
        v=ORD[str(si)]; cls,why=v['c']; cnt[cls]+=1; byfield['order'][cls]+=1
        L.append(f"- **order** [{cls}] {why}")
        for i,ch in sorted(v.get('lines',{}).items()):
            ol=s['order']['lines'][i]; nl=aft['situations'][si]['order']['lines'][i]
            extra=''.join(f", {f}: {nl.get(f)}" for f in ('note','icon') if f in ch)
            L.append(f"  - {i+1}줄 \"{ol['en']}\" → **\"{nl['en']}\"** (ko: {nl.get('ko')}{extra})")
        for f in ('ko','why'):
            if f in v: L.append(f"  - {f} → {v[f]}")
tot=sum(cnt.values())
head=f"## 고칠 것 — {tot}건 (안전 {cnt['안전']} · 정답 둘 {cnt['정답둘']} · 기타 {cnt['기타']})\n"
head+=' · '.join(f"{f} {sum(c.values())}(안전 {c['안전']} · 정답둘 {c['정답둘']} · 기타 {c['기타']})" for f,c in byfield.items())
head+=f"\n\n문장 {len(P)}개 · order {len(ORD)}장. 값은 전부 사본 `_reviewB_or-scrub-gowning_after.yaml`에 들어 있습니다. [안전]·[정답둘]·[기타]의 사유는 **원래 값**에 대한 것이고, 모양은 오답 두 칸(S 같은 틀·세부 / P 앞 단계 / N 뒤 단계 / F 사실문) 전→후입니다. 빈칸 선택지 순서는 사본과 같고 정답 칸 자리는 원래와 같습니다."
body=head+'\n'+'\n'.join(L)+'\n'
open('_reviewB_or-scrub-gowning_fixlist.md','w').write(body)
hd=open('_reviewB_or-scrub-gowning_head.md').read() if os.path.exists('_reviewB_or-scrub-gowning_head.md') else ''
open('fix-or-scrub-gowning-B.md','w').write(hd.rstrip()+'\n\n'+body)
print(head.splitlines()[0]); print(head.splitlines()[1])
