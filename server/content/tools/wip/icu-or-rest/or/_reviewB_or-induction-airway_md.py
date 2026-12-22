# 고칠 것 목록 → _reviewB_or-induction-airway_fixlist.md, 머리(_head.md)를 붙여 fix-or-induction-airway-B.md
import yaml,collections,sys,os,importlib,glob,json
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W); os.chdir(W)
T='or-induction-airway'
P={};ORD={}
for m in sorted(os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(W,f'_reviewB_{T}_prop*.py'))):
    mod=importlib.import_module(m); P.update(mod.P); ORD.update(getattr(mod,'ORD',{}))
TG=importlib.import_module(f'_reviewB_{T}_tags'); A=TG.after(P)
src=yaml.safe_load(open(f'{T}.yaml')); aft=yaml.safe_load(open(f'_reviewB_{T}_after.yaml'))
cnt=collections.Counter(); byfield=collections.defaultdict(collections.Counter)
FN={'d0':'오답1','d1':'오답2','blank':'빈칸','decoy':'decoy','why':'why','icon':'icon','tag':'tag'}
L=[]; done=sorted({int(k.split('.')[0]) for k in P}|{int(k) for k in ORD})
for si,s in enumerate(src['situations']):
    keys=sorted([k for k in P if int(k.split('.')[0])==si],key=lambda k:int(k.split('.')[1]))
    if not keys and str(si) not in ORD: continue
    L.append(f"\n### {si}. {s['title']}")
    for k in keys:
        j=int(k.split('.')[1]); x=s['sentences'][j]; y=aft['situations'][si]['sentences'][j]; v=P[k]
        sh=f"  (모양 {TG.BEFORE[k]}→{A[k]})" if any(f in v for f in ('d0','d1')) else ''
        L.append(f"- **{k}** `{x['en']}` — {x['ko']}{sh}")
        for f in FN:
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
        for i,ch in sorted(v.get('lines',{}).items()):
            ol=s['order']['lines'][i]; nl=aft['situations'][si]['order']['lines'][i]
            L.append(f"  - {i+1}줄 \"{ol['en']}\" → 새 값 {json.dumps({f:nl[f] for f in ch},ensure_ascii=False)}")
        for f in ('ko','why'):
            if f in v: L.append(f"  - {f} → {v[f]}")
tot=sum(cnt.values())
head=f"## 상황별 고칠 것 — {tot}건 (안전 {cnt['안전']} · 정답 둘 {cnt['정답둘']} · 기타 {cnt['기타']})\n"
head+=' · '.join(f"{f} {sum(c.values())}(안전 {c['안전']} · 정답둘 {c['정답둘']} · 기타 {c['기타']})" for f,c in byfield.items())
head+=(f"\n\n문장 {len(P)}개 · order {len(ORD)}장 · 지금까지 쓴 상황 {done}. 값은 전부 사본 `_reviewB_{T}_after.yaml`에 들어 있습니다. "
       "[안전]·[정답둘]·[기타]의 사유는 **원래 값**에 대한 것입니다. 모양은 오답 두 칸의 전→후입니다(S 같은 틀·세부·덜 안심되는 상태·참인 다른 이유 / W 더 엄격·넓은 범위 / P 앞 단계 / N 뒤 단계 / F 사실). "
       "전 모양은 저작자 `_kinds_or-induction-airway_B.json`에서 M을 S로 옮기고 10.2를 FF로 바로잡은 것입니다(`_reviewB_or-induction-airway_tags.py`가 지시문의 사실 둘 23문장과 같은지 assert로 확인). "
       "빈칸 선택지 순서는 사본과 같고, 정답 칸 자리는 원래와 같습니다. order 줄의 새 값은 JSON으로 적었고, 적힌 필드만 바뀝니다.")
open(f'_reviewB_{T}_fixlist.md','w').write(head+'\n'+'\n'.join(L)+'\n')
hp=f'_reviewB_{T}_head.md'
body=(open(hp).read().rstrip('\n')+'\n\n' if os.path.exists(hp) else f'# {T} — B 검토 (작성 중: 상황별 고칠 것을 이어 쓰는 중)\n\n')
open(f'fix-{T}-B.md','w').write(body+head+'\n'+'\n'.join(L)+'\n')
print(head.splitlines()[0]); print(head.splitlines()[1])
