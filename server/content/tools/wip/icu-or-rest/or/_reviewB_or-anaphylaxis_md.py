# 상황별 고칠 것 목록 → _reviewB_or-anaphylaxis_fixlist.md, 머리(_head.md)·꼬리(_tail.md)를 붙여 fix-or-anaphylaxis-B.md
import yaml,collections,sys,os,importlib,json
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W); os.chdir(W); T='or-anaphylaxis'
B=importlib.import_module(f'_reviewB_{T}_base'); P,ORD=importlib.import_module(f'_reviewB_{T}_patch').props()
AB=importlib.import_module(f'_reviewB_{T}_abase'); src,base,cadd=AB.build(); aft=yaml.safe_load(open(f'_reviewB_{T}_after.yaml'))
cnt=collections.Counter(); by=collections.defaultdict(collections.Counter)
FN={'d0':'오답1','d1':'오답2','blank':'빈칸','decoy':'decoy','why':'why','icon':'icon','tag':'tag'}
L=[]; done=sorted({int(k.split('.')[0]) for k in P}|{int(k) for k in ORD})
for si,s in enumerate(src['situations']):
    if si not in done: continue
    L.append(f"\n### {si}. {s['title']}\n상대 {B.SUB[si]} · tagline 「{B.TAG[si]}」")
    for j,x in enumerate(s['sentences']):
        k=f'{si}.{j}'; y=aft['situations'][si]['sentences'][j]
        if k in B.NEWEN:
            en,ko,av=B.NEWEN[k]
            L.append(f"- **{k}** (en이 바뀌는 문장, 사본은 옛 값) 새 en `{en}` — {ko}\n  - 피할 것 → {av}"); continue
        if k not in P and not (k in AB.SENT or k in AB.KO or k in AB.WHY): continue
        v=P.get(k,{}); sh=f"  (모양 {B.SHAPE0[k]}→{v['shape']})" if 'shape' in v else ''
        kot=x['ko']
        L.append(f"- **{k}** `{x['en']}` — {kot}{sh}")
        af={f:y[f] for f in (('en','chunks','words','ko','why') if k in AB.SENT else ('ko',) if k in AB.KO else ())}
        if k in AB.WHY: af['why']=y['why']
        if af: L.append(f"  - {'코디네이터 값' if k=='17.3' else '검토 A 값'} → {json.dumps(af,ensure_ascii=False)}")
        for f in FN:
            if f not in v: continue
            cls,why=v['c'][f]; cnt[cls]+=1; by[FN[f]][cls]+=1; cl='정답 둘' if cls=='정답둘' else cls
            if f in('d0','d1'):
                i='d0d1'.index(f)//2
                L.append(f"  - {FN[f]} [{cl}] \"{x['distractorsKo'][i]}\" — {why}\n    - 새 값: **\"{y['distractorsKo'][i]}\"**")
            elif f=='blank':
                ob=[o['en'] for o in x['blank']['options']]; nb=[o['en'] for o in y['blank']['options']]
                L.append(f"  - 빈칸 [{cl}] {' / '.join(ob)} (정답 {x['blank']['answer']}) — {why}\n    - 새 값: answer `{y['blank']['answer']}` · {' / '.join(nb)}")
            else: L.append(f"  - {FN[f]} [{cl}] `{x[f]}` — {why}\n    - 새 값: `{y[f]}`")
    if str(si) in ORD:
        v=ORD[str(si)]; cls,why=v['c']; cnt[cls]+=1; by['order'][cls]+=1
        L.append(f"- **order** [{'정답 둘' if cls=='정답둘' else cls}] {why}")
        for i,ch in sorted(v.get('lines',{}).items()):
            ol=s['order']['lines'][i]; nl=aft['situations'][si]['order']['lines'][i]
            L.append(f"  - {i+1}줄 \"{ol['en']}\" → 새 값 {json.dumps({f:nl[f] for f in ('en','ko','note','icon') if nl[f]!=ol.get(f)},ensure_ascii=False)}")
        for f in('ko','why'):
            if f in v: L.append(f"  - {f} → {v[f]}")
tot=sum(cnt.values())
_n=[c for v in P.values() for c in v['c'].values() if c[1].startswith(('새 en:','새 ko:'))]; nw=len(_n); ns=sum(c[0]=='안전' for c in _n); assert not [c for c in _n if c[0]=='정답둘']; print('새 en·ko 때문',nw,'안전',ns)
h=f"## 상황별 고칠 것 — {tot}건 (안전 {cnt['안전']} · 정답 둘 {cnt['정답둘']} · 기타 {cnt['기타']})\n"
h+=' · '.join(f"{f} {sum(c.values())}(안전 {c['안전']} · 정답 둘 {c['정답둘']} · 기타 {c['기타']})" for f,c in by.items())
h+=(f"\n\n문장 {len(P)}개 · order {len(ORD)}장 · en이 바뀌는 keyPhrase {len(B.NEWEN)}개(피할 것만, 사본은 옛 값). 새 값은 모두 사본 `_reviewB_{T}_after.yaml`에 들어 있습니다. 「검토 A 값」 줄(문장 {len(set(AB.SENT)|set(AB.KO)|set(AB.WHY))}개, 17.3은 「코디네이터 값」)은 A의 결정을 옮긴 것이라 건수에 넣지 않았고, 완결된 값이므로 그대로 넣으면 됩니다. "
    f"[안전]·[정답 둘]·[기타]와 사유는 **원래 값**에 대한 것입니다. 다만 사유가 「새 en:」이나 「새 ko:」로 시작하는 {nw}건은 원본의 결함이 아니라 문장이 바뀌어서 생긴 것입니다(안전 {ns} · 기타 {nw-ns}). 모양은 오답 두 칸의 전→후입니다(S 장면 속 상태·행동의 세부·참인 다른 이유·묻는 길 / P 앞 단계 / N 뒤 단계 / F 장면 밖에서도 그대로인 일반 사실). "
    "빈칸 정답 칸의 자리는 원래와 같습니다. order 줄은 적힌 필드만 바뀝니다.")
L.append("\n### 단어 카드(새 문장 때문에 검사가 요구한 것만)\n예문으로 쓰는 문장이 바뀐 카드의 `example`·`exKo`와, 쓰는 문장이 없어진 카드의 삭제입니다. 단어의 나머지 값은 검토 A §3에서 가져옵니다.")
bw={w['id']:w for w in aft['words']}
for w in src['words']:
    n=bw.get(w['id'])
    if n is None: L.append(f"- **단어** `{w['id']}` → 삭제"); continue
    df={f:n[f] for f in n if n[f]!=w.get(f)}
    if df: L.append(f"- **단어** `{w['id']}` → {json.dumps(df,ensure_ascii=False)}")
out=h+'\n'+'\n'.join(L)+'\n'
open(f'_reviewB_{T}_fixlist.md','w').write(out)
rd=lambda p: open(p).read().rstrip('\n') if os.path.exists(p) else ''
head=rd(f'_reviewB_{T}_head.md') or f'# {T} — B 검토 (작성 중: 상황별 고칠 것을 이어 쓰는 중)'
tail=rd(f'_reviewB_{T}_tail.md')
open(f'fix-{T}-B.md','w').write(head+'\n\n'+out+('\n'+tail+'\n' if tail else ''))
print(h.splitlines()[0]); print(h.splitlines()[1])
