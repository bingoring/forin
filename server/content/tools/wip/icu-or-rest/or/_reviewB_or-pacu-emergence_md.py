# 고칠 것 목록을 만들고 머리(_head.md)·꼬리(_tail.md)를 붙여 fix-or-pacu-emergence-B.md를 쓴다.
import yaml,collections,sys,os,importlib,json
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W); os.chdir(W); T='or-pacu-emergence'
S=importlib.import_module(f'_reviewB_{T}_seed'); M=importlib.import_module(f'_reviewB_{T}_patch'); TG=importlib.import_module(f'_reviewB_{T}_tags')
P,O=M.load(); orig,base,d=M.build(P,O); A=TG.after(P)
assert yaml.safe_load(open(f'_reviewB_{T}_after.yaml'))==d,'사본이 낡음 — patch를 다시 돌릴 것'
FN={'d0':'오답1','d1':'오답2','blank':'빈칸','decoy':'decoy','why':'why','icon':'icon','tag':'tag'}
cnt=collections.Counter(); by=collections.defaultdict(collections.Counter); fromA=collections.Counter(); L=[]; J=lambda v: json.dumps(v,ensure_ascii=False)
for si,s in enumerate(orig['situations']):
    b,y0=base['situations'][si],d['situations'][si]; B=[]
    for j,x in enumerate(s['sentences']):
        k=f'{si}.{j}'; v=P.get(k,{}); m,y=b['sentences'][j],y0['sentences'][j]; R=[]
        fs=[f for f in ('en','ko','chunks','words') if x[f]!=m[f]]
        if fs:
            fromA['문장']+=1; R.append(f"  - 문장 [A {'§5-1' if 'en' in fs else '§5-1·§5-2 ko만'}] 새 값: {J({f:m[f] for f in fs})}")
        if x['why']!=m['why'] and 'why' not in v:
            fromA['why']+=1; R.append(f"  - why [A {'§5-1' if k in S.NEW else '§5-4'}] `{x['why']}`\n    - 새 값: `{m['why']}`")
        if 'note' in v: R.append(f"  - 교체 단계에서 피할 것(새 en `{S.KP[k]['en']}` / {S.KP[k]['ko']}): {v['note']}"); fromA['메모']+=1
        for f in FN:
            if f not in v or f=='note': continue
            cls,why=v['c'][f]; cls={'정답둘':'정답 둘','새문장':'새 문장'}.get(cls,cls); cnt[cls]+=1; by[FN[f]][cls]+=1
            if f in ('d0','d1'):
                i=int(f[1]); R.append(f"  - {FN[f]} [{cls}] \"{x['distractorsKo'][i]}\" — {why}\n    - 새 값: **\"{y['distractorsKo'][i]}\"**")
            elif f=='blank':
                ob=[o['en'] for o in x['blank']['options']]; nb=[o['en'] for o in y['blank']['options']]
                R.append(f"  - 빈칸 [{cls}] {' / '.join(ob)} (정답 {x['blank']['answer']}) — {why}\n    - 새 값: answer `{y['blank']['answer']}` · {' / '.join(nb)}")
            else: R.append(f"  - {FN[f]} [{cls}] `{m[f]}` — {why}\n    - 새 값: `{y[f]}`")
        if R:
            sh=f"  (모양 {TG.BEFORE[k]}→{A[k]})" if 'd0' in v or 'd1' in v else ''
            B.append(f"- **{k}** `{x['en']}` — {x['ko']}{sh}"); B+=R
    if si in O:
        v=O[si]; cls,why=v['c']; cls={'정답둘':'정답 둘','새문장':'새 문장'}.get(cls,cls); cnt[cls]+=1; by['order'][cls]+=1
        src={'A':'A §4-4 값 그대로','B':'B가 정한 값','AB':'A의 사실·역할 + B의 묶음'}[v['src']]
        B.append(f"- **order** [{cls}] ({src}) {why}")
        for i,ch in sorted(v.get('lines',{}).items()):
            ol,nl=s['order']['lines'][i],y0['order']['lines'][i]
            B.append(f"  - {i+1}줄 \"{ol['en']}\" → 새 값 {J({f:nl[f] for f in ch})}")
        for f in ('ko','why'):
            if f in v: B.append(f"  - {f} → {v[f]}")
    if B:
        L.append(f"\n### {si}. {s['title']}"+(f" — 새 tagline: \"{S.TAG[si]}\"" if si in S.TAG else ' (환자)')); L+=B
WL=[]
for x,y in zip(orig['words'],d['words']):
    if x.get('exKo')!=y.get('exKo'): fromA['단어 exKo']+=1; WL.append(f"- `{x['id']}` 예문 `{x['example']}` · exKo 「{x['exKo']}」 → 새 값 「{y['exKo']}」")
tot=sum(cnt.values()); C=('안전','정답 둘','기타','새 문장')
head=f"## 상황별 고칠 것 — {tot}건 ("+' · '.join(f'{c} {cnt[c]}' for c in C)+")\n"
head+='\n'.join(f"- {f} {sum(c.values())}("+' · '.join(f'{a} {c[a]}' for a in C if c[a])+')' for f,c in by.items())
n=len([k for k,v in P.items() if 'note' not in v])
head+=(f"\n\n문장 {n}개와 order {len(O)}장입니다. 이 밖에 A의 값을 그대로 옮긴 것이 문장 en·ko·chunks·words {fromA['문장']}개, why {fromA['why']}개, 단어 exKo {fromA['단어 exKo']}개이고 위 건수에는 넣지 않았습니다. "
 f"en이 바뀔 keyPhrase {fromA['메모']}개는 메모만 있습니다. 여기 적은 새 값은 전부 사본에 들어 있습니다.\n\n"
 "- [안전]·[정답 둘]·[기타]의 사유는 **원래 값**에 대한 것입니다. [새 문장]은 A가 en·ko를 바꿔서 원래 값이 맞지 않게 된 것입니다.\n"
 "- 모양은 오답 두 칸의 전→후입니다. 전은 저작자가 붙인 A(정답과 같은 행동·상태 꼴)·F(사실문)이고, 후는 새로 쓴 칸만 S(같은 틀에서 세부·이유·상태를 바꿈)·P(앞 단계)·N(뒤 단계)·F(사실문)입니다.\n"
 "- 빈칸 선택지 순서는 사본과 같고, 정답 칸 자리는 원래와 같습니다. 문장과 order 줄의 새 값은 JSON이며 적힌 필드만 바뀝니다.")
body=head+'\n'+'\n'.join(L)+f"\n\n### 단어 exKo — 검사(V17) 때문에 사본에 넣은 값 {len(WL)}개\nko만 바뀐 문장을 예문으로 쓰는 카드입니다. en까지 바뀐 문장의 예문 카드(A §3-2)는 검사에 걸리지 않아 사본에는 옛 값이 있고, 수정 단계가 A §3-2대로 바꿉니다.\n\n"+'\n'.join(WL)+'\n'
rd=lambda p: open(p).read().strip('\n')+'\n\n' if os.path.exists(p) else ''
open(f'fix-{T}-B.md','w').write((rd(f'_reviewB_{T}_head.md') or f'# {T} — B 검토 (작성 중)\n\n')+body+'\n'+rd(f'_reviewB_{T}_tail.md').rstrip('\n')+'\n')
print(head.split('\n\n')[0]); print(dict(fromA)); print('안전 자리',[f'{k}:{FN[f]}' for k in sorted(P,key=TG.key) if 'c' in P[k] for f in FN if f in P[k] and P[k]['c'][f][0]=='안전'])
print('정답둘',[f'{k}:{FN[f]}' for k in sorted(P,key=TG.key) if 'c' in P[k] for f in FN if f in P[k] and P[k]['c'][f][0]=='정답둘'],'order',{k:(v['src'],v['c'][0]) for k,v in sorted(O.items())})
