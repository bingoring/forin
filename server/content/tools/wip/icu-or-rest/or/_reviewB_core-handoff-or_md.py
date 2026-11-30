# fix-core-handoff-or-B.md 생성: 머리(_reviewB_core-handoff-or_head.md) + 상황별 고칠 것(prop1~3)
import yaml,sys,os,importlib.util,collections
HERE=os.path.dirname(os.path.abspath(__file__))
d=yaml.safe_load(open(os.path.join(HERE,'core-handoff-or.yaml')))
def load(n):
    p=os.path.join(HERE,f'_reviewB_core-handoff-or_prop{n}.py')
    if not os.path.exists(p): return [],{}
    s=importlib.util.spec_from_file_location(f'prop{n}',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
    return m.FIX, m.ORDER
FIX=[];ORDER={}
for n in (1,2,3):
    f,o=load(n); FIX+=f; ORDER.update(o)
sys.path.insert(0,HERE)
from importlib import import_module
T=import_module('_reviewB_core-handoff-or_tags')
by=collections.defaultdict(list)
for x in FIX: by[x[0]].append(x)
LBL={'D1':'오답1','D2':'오답2','blank':'빈칸','decoy':'decoy','why':'why','tag':'tag'}
cnt=collections.Counter(); cat=collections.Counter()
L=[]
done_sits=sorted({int(k.split('.')[0]) for k in by}|set(ORDER))
for si,s in enumerate(d['situations']):
    keys=[f'{si}.{j}' for j in range(len(s['sentences'])) if f'{si}.{j}' in by]
    if not keys and si not in ORDER: continue
    L.append(f"\n### {si}. {s['title']}")
    for k in keys:
        j=int(k.split('.')[1]); x=s['sentences'][j]
        b=T.BEFORE[k]; a=T.after(k)
        L.append(f"- **{k}** `{x['en']}` — {x['ko']}  (모양 {b}→{a})")
        for (_,fld,c,why,new,shape) in sorted(by[k],key=lambda t:['D1','D2','blank','decoy','why','tag'].index(t[1])):
            cnt[fld]+=1; cat[(fld,c)]+=1
            if fld in ('D1','D2'):
                old=x['distractorsKo'][0 if fld=='D1' else 1]
                L.append(f"  - {LBL[fld]} [{c}] \"{old}\" — {why}")
                L.append(f"    - 새 값: **\"{new}\"**")
            elif fld=='blank':
                ob=x['blank']; ops=' / '.join(o['en'] for o in ob['options'])
                L.append(f"  - 빈칸 [{c}] {ops} (정답 {ob['answer']}) — {why}")
                L.append(f"    - 새 값: answer `{new['answer']}` · {' / '.join(new['options'])}")
            elif fld=='decoy':
                L.append(f"  - decoy [{c}] `{x['decoy']}` — {why}")
                L.append(f"    - 새 값: `{new}`")
            elif fld=='why':
                L.append(f"  - why [{c}] — {why}")
                L.append(f"    - 원래: {x['why']}")
                L.append(f"    - 새 값: {new}")
            else:
                L.append(f"  - {fld} [{c}] `{x.get(fld)}` — {why}")
                L.append(f"    - 새 값: `{new}`")
    if si in ORDER:
        c,why,ch=ORDER[si]; cnt['order']+=1; cat[('order',c)]+=1
        o=s['order']
        L.append(f"- **order** [{c}] {why}")
        for i,ln in ch['lines'].items():
            L.append(f"  - {i+1}줄 \"{o['lines'][i]['en']}\" → **\"{ln['en']}\"** (ko: {ln['ko']} · note {ln['note']} · icon {ln['icon']})")
        L.append(f"  - 고친 뒤 네 줄: " + ' | '.join((ch['lines'][i]['en'] if i in ch['lines'] else o['lines'][i]['en']) for i in range(4)))
        L.append(f"  - why → {ch['why']}")
head_p=os.path.join(HERE,'_reviewB_core-handoff-or_head.md')
head=open(head_p).read() if os.path.exists(head_p) else "# core-handoff-or — B 검토\n\n(머리 절 작성 중)\n"
tot=sum(cnt.values())
cats=collections.Counter(c for (_,c) in cat.elements())
summ=' · '.join(f"{k} {v}" for k,v in [('안전',cats['안전']),('정답 둘',cats['정답둘']),('기타',cats['기타'])])
per=' · '.join(f"{LBL.get(f,f)} {cnt[f]}(안전 {cat[(f,'안전')]} · 정답둘 {cat[(f,'정답둘')]} · 기타 {cat[(f,'기타')]})" for f in ['D1','D2','blank','decoy','order','why','tag'] if cnt[f])
nsent=len(by)
body=(f"\n## 고칠 것 — {tot}건 ({summ})\n{per}\n\n"
      f"문장 {nsent}개 · order {cnt['order']}장. [안전]·[정답둘]·[기타]의 사유는 **원래 값**에 대한 것이고, 모양은 오답 두 칸(S 같은 틀·세부 / P 앞 단계 / N 뒤 단계 / F 사실) 원본→권고 뒤입니다. "
      f"빈칸 선택지는 적은 순서 그대로 넣고, 정답 칸 자리는 원래와 같게 두었습니다. 여기 없는 문장·칸은 통과입니다.\n")
open(os.path.join(HERE,'fix-core-handoff-or-B.md'),'w').write(head.rstrip()+'\n'+body+'\n'.join(L)+'\n')
print('written',tot,dict(cats))
