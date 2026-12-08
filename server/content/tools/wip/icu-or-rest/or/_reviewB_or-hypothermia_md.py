# 고칠 것 목록 생성 → _reviewB_or-hypothermia_fixlist.md, 머리(_head.md)가 있으면 합쳐 fix-or-hypothermia-B.md
import yaml,collections,sys,os,importlib,glob
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W); os.chdir(W)
P={};ORD={}
for m in sorted(os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(W,'_reviewB_or-hypothermia_prop*.py'))):
    mod=importlib.import_module(m); P.update(mod.P); ORD.update(getattr(mod,'ORD',{}))
T=importlib.import_module('_reviewB_or-hypothermia_tags')
A,_,_=T.after(P)
src=yaml.safe_load(open('or-hypothermia.yaml')); aft=yaml.safe_load(open('_reviewB_or-hypothermia_after.yaml'))
cnt=collections.Counter(); byfield=collections.defaultdict(collections.Counter)
FN={'d0':'오답1','d1':'오답2','blank':'빈칸','decoy':'decoy','tag':'tag','why':'why'}
L=[]
for si,s in enumerate(src['situations']):
    keys=sorted([k for k in P if int(k.split('.')[0])==si],key=lambda k:int(k.split('.')[1]))
    if not keys and str(si) not in ORD: continue
    L.append(f"\n### {si}. {s['title']}")
    for k in keys:
        j=int(k.split('.')[1]); x=s['sentences'][j]; y=aft['situations'][si]['sentences'][j]; v=P[k]
        L.append(f"- **{k}** `{x['en']}` — {x['ko']}  (모양 {T.BEFORE[k]}→{A[k]})")
        for f in ('d0','d1','blank','decoy','tag','why'):
            if f not in v: continue
            cls,why=v['c'][f]; cnt[cls]+=1; byfield[FN[f]][cls]+=1
            if f in ('d0','d1'):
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
        for i,ch in sorted(v['lines'].items()):
            ol=s['order']['lines'][i]; nl=aft['situations'][si]['order']['lines'][i]
            extra=''.join(f", {f}: {nl.get(f)}" for f in ('note','icon') if f in ch)
            L.append(f"  - {i+1}줄 \"{ol['en']}\" → **\"{nl['en']}\"** (ko: {nl.get('ko')}{extra})")
        if 'why' in v: L.append(f"  - why → {v['why']}")
tot=sum(cnt.values())
head=f"## 상황별 고칠 것 — {tot}건 (안전 {cnt['안전']} · 정답 둘 {cnt['정답둘']} · 기타 {cnt['기타']})\n"
head+=' · '.join(f"{f} {sum(c.values())}(안전 {c['안전']} · 정답둘 {c['정답둘']} · 기타 {c['기타']})" for f,c in byfield.items())
head+=(f"\n\n문장 {len(P)}개 · order {len(ORD)}장. 값은 전부 사본 `_reviewB_or-hypothermia_after.yaml`에 들어 있습니다. "
       "[안전]·[정답둘]·[기타]의 사유는 **원래 값**에 대한 것이고, 모양은 오답 두 칸(S 같은 틀·세부·덜 안심되는 상태 / W 더 엄격·넓은 범위 / P 앞 단계 / N 뒤 단계 / F 사실) 전→후입니다"
       "(전은 검토 B가 224칸을 손으로 매긴 `_reviewB_or-hypothermia_tags.py` — 저작자 notes의 사실 둘 29문장과 같음을 assert로 확인). 빈칸 선택지 순서는 사본과 같고 정답 칸 자리는 원래와 같습니다.")
open('_reviewB_or-hypothermia_fixlist.md','w').write(head+'\n'+'\n'.join(L)+'\n')
hp='_reviewB_or-hypothermia_head.md'
body=(open(hp).read().rstrip('\n')+'\n\n' if os.path.exists(hp) else '# or-hypothermia — B 검토 (작성 중: 상황별 고칠 것을 이어 쓰는 중)\n\n')
open('fix-or-hypothermia-B.md','w').write(body+head+'\n'+'\n'.join(L)+'\n')
print(head)
