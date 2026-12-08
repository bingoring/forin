# 검토 B 세기(or-esu-grounding): 사실 둘·문형 단서·표지(정답/오답 칸)·표지 치우침·길이·문체·holster 표기·역할어·빈칸 위치·W18·W19
# 사용: python3 _reviewB_or-esu-grounding_stats.py [yaml] [before|after] [-v]
import yaml,re,collections,sys,os,json
W=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(W,'../../..'))
sys.path.insert(0,ROOT)
import verify_lesson_content as v
T='or-esu-grounding'
args=[a for a in sys.argv[1:] if not a.startswith('-')]
f=args[0] if args else os.path.join(W,f'{T}.yaml')
MODE=args[1] if len(args)>1 else 'before'
VERB='-v' in sys.argv
d=yaml.safe_load(open(f))
import importlib; K=importlib.import_module('_reviewB_or-esu-grounding_kinds'); kinds=K.BEFORE if MODE=='before' else K.after()
canon={x['title']:x for x in yaml.safe_load(open(os.path.join(ROOT,'../nurse/topics/or.yaml'))) if x.get('theme')==T}

def form(t):
    t=t.strip()
    if re.search(r'(게요|께요)[.!]?$',t): return '약속'
    if re.search(r'(세요|시겠어요\?|주실래요\?|시다|맙시다)[.!]?$',t): return '요청'
    if t.endswith('?'): return '질문'
    return '상태'
def style(t):
    t=t.strip().rstrip('.?!')
    if re.search(r'(니다|니까)$',t) or re.search(r'시다$',t): return '합쇼'
    if t.endswith('요'): return '해요'
    return '기타'
# 표지(문장 안 선택지 수 기준: 정답 ko 문장 수 / 오답 칸 수)
MARK={
 '조건·때 절(「~면」·「~ㄹ 때」, 「~려면」「~고 나면」 제외)':r'((?<!려)(?<!고 나)면[ ,]|때)',
 '다음 단계(「~고 나서」「~고 나면」「~뒤에」「~다음에」)':r'(고 나서|고 나면|뒤에|뒤엔|다음에)',
 '「~기에 앞서」':r'앞서',
 '관형절+「부터」':r'부터',
 '「~기 전에」(「전에」 전부)':r'전에',
 '「~도록」':r'도록',
 '「~려고」':r'려고',
}
cnt={k:[0,0] for k in MARK}; only_d=[]; only_a=[]
tell=[]; tell2=[]; ff=[]; style_mis=[]; lenbad=[]; noshort=[]; holster=[]; role=[]
pos=collections.Counter(); dec=collections.Counter(); bw=collections.Counter()
stem=collections.Counter(); where=collections.defaultdict(list)
endd=collections.Counter(); enda=collections.Counter()
ROLE={'마취과 의사':r'마취과|마취 ?의사|마취팀','생체의공 담당자':r'생체의공|의공팀|의공 담당','스크럽테크':r'스크럽'}
n=0
def has(r,t): return bool(re.search(r,t))
for si,s in enumerate(d['situations']):
    c=canon[s['title']]; sub=c['persona']['sub']
    for j,x in enumerate(s['sentences']):
        n+=1; k=f'{si}.{j}'; ko=x['ko']; dk=x['distractorsKo']
        a_any=False; d_any=[False,False]
        for m,r in MARK.items():
            if has(r,ko): cnt[m][0]+=1; a_any=True
            for i,t in enumerate(dk):
                if has(r,t): cnt[m][1]+=1; d_any[i]=True
        if not a_any and any(d_any): only_d.append(k)
        if a_any and not any(d_any): only_a.append(k)
        if kinds.get(k)=='FF': ff.append(k)
        fk=form(ko)
        if fk in ('약속','요청') and all(form(t)!=fk for t in dk): tell.append(k)
        if fk=='상태' and all(form(t) in ('약속','요청') for t in dk): tell2.append(k)
        sk=style(ko)
        for i,t in enumerate(dk):
            if style(t)!=sk: style_mis.append(f'{k}/{i+1}:{sk}->{style(t)}')
            if v.length_tell(ko,t): lenbad.append(f'{k}/{i+1}')
            endd[t.strip().rstrip('.?!')[-2:]]+=1
        enda[ko.strip().rstrip('.?!')[-2:]]+=1
        L=lambda z: len(re.sub(r'\s','',z))
        if min(L(t) for t in dk)>L(ko): noshort.append(k)
        hk='holster' in ko; hh='홀스터' in ko
        for i,t in enumerate(dk):
            if ('홀스터' in t and not hh) or ('holster' in t and not hk): holster.append(f'{k}/{i+1}')
        for nm,r in ROLE.items():
            if sub==nm:
                for i,t in enumerate(dk):
                    if has(r,t): role.append(f'{k}/오답{i+1}:{t}')
        ops=[o['en'] for o in x['blank']['options']]
        pos[ops.index(x['blank']['answer'])+1]+=1
        dec[x['decoy'].strip().lower()]+=1
        for o in ops:
            if o!=x['blank']['answer']: bw[o.lower()]+=1
        mine=v._ko_stems(ko)
        for i,t in enumerate(dk):
            for st in v._ko_stems(t)-mine: stem[st]+=1; where[st].append(f'{k}/{i+1}')
    for li,l in enumerate(s['order']['lines']):
        for nm,r in ROLE.items():
            if sub==nm and (has(r,l.get('ko') or '') ):
                role.append(f'{si}.order{li+1}:{l["en"]} / {l.get("ko")}')
        if sub=='마취과 의사' and re.search(r'\banesthesia\b',l['en'],re.I) and not l['en'].startswith('Anesthesia,'):
            role.append(f'{si}.order{li+1}(en):{l["en"]}')
print('문장',n)
print(f'오답 둘 다 사실문(ff): {len(ff)}'+(f' {ff}' if VERB else ''))
print(f'문형 단서(정답 약속·요청인데 오답 둘 다 다른 문형): {len(tell)} {tell}')
print(f'반대 문형 단서(정답 상태인데 오답 둘 다 약속·요청): {len(tell2)} {tell2}')
print('표지 (정답 ko 문장 수 / 오답 칸 수):')
for m,(a,b) in cnt.items(): print(f'  {m}: {a} / {b}')
print(f'정답 표지 없음·오답에만 표지: {len(only_d)} {only_d}')
print(f'정답에만 표지·오답 둘 다 없음: {len(only_a)} {only_a}')
print(f'V20 길이: {len(lenbad)} {lenbad}')
print(f'오답 둘 다 정답보다 김(한쪽 ≤ 정답 규칙 위반): {len(noshort)} {noshort}')
print(f'문체 어긋남(정답 해요/합쇼와 다른 오답 칸): {len(style_mis)}'+(f' {style_mis}' if VERB else ''))
print(f'holster 표기 어긋남: {holster}')
print(f'대화 상대 3인칭: {role}')
print('빈칸 정답 위치(1~4칸):',[pos[i] for i in (1,2,3,4)])
print('decoy 2회 이상:',[(k,c) for k,c in dec.items() if c>=2])
print('빈칸 오답 3회 이상:',sorted([(k,c) for k,c in bw.items() if c>=3],key=lambda z:-z[1]))
print('W19(어간) 상위:',stem.most_common(12))
over=[(t,c) for t,c in stem.items() if c>(7 if v._KO_QUESTION_OR_NUMBER.match(t) else 5)]
print('W19 초과:',over)
only=[(e,endd[e]) for e in endd if e not in enda]
print('오답에만 있는 어미(끝 두 글자):',sorted(only,key=lambda z:-z[1]))
if VERB:
    print('어미 정답:',enda.most_common(20)); print('어미 오답:',endd.most_common(25))
    for t,c in stem.most_common(8): print('  ',t,c,where[t])
