# 검토 B 세기(or-positioning): 「부터」 꼴·표지 틀·문형 단서·어미·역할어(3인칭)·빈칸 정답 위치·decoy/빈칸 되풀이·W19(어간)
import yaml,re,collections,sys,os
W=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(W,'../../..'))
sys.path.insert(0,ROOT)
from verify_lesson_content import _ko_stems
f=sys.argv[1] if len(sys.argv)>1 else os.path.join(W,'or-positioning.yaml')
VERB='-v' in sys.argv
d=yaml.safe_load(open(f))
canon={x['title']:x for x in yaml.safe_load(open(os.path.join(ROOT,'../nurse/topics/or.yaml'))) if x.get('theme')=='or-positioning'}
def form(t):
    t=t.strip()
    if re.search(r'(게요|께요)[.!]?$',t): return '약속'
    if re.search(r'(세요|시겠어요\?|줄래요\?|실래요\?|합시다|읍시다|맙시다)[.!]?$',t): return '요청'
    if t.endswith('?'): return '질문'
    return '상태'
# 「부터」 꼴: 관형절(ㄹ/을/할 …) + 명사 + 부터
BUTEO=r'부터'
BUTEO_REL=r'[가-힣]+(ㄹ|을|할|볼|놓을|잡을|부를|모을|챙길|찾을|걷을|비울|켤|꺼낼|맞출|세울|살필|돌릴|옮길|댈|채울|확인할|지지할|유지할|보호할|패딩할|잠글|붙잡을|분산할|평가할|적을|고정할|올릴|낮출|굽힐|정할|알릴|쓸) [가-힣 ]*?부터'
MARK={'부터':r'부터','먼저':r'먼저','려고/려면':r'(려고|려면)','기 전에':r'기 전에','고 나서/한 뒤/나면':r'(고 나서|한 뒤|ㄴ 뒤|은 뒤|난 뒤|운 뒤|고 나면)',
      '도록':r'도록','답니다/랍니다':r'(답니다|랍니다)','합쇼체(습니다/ㅂ니다)':r'(습니다|니다)[.?!]?$'}
ROLE=r'(마취과|마취 ?의사|마취 ?간호사|마취팀|순회 ?간호사|수술 ?테크|집도의|외과 ?의사|정형외과|의사에게|의사한테|선생님께|이송팀|이송 ?담당)'
ROLE_EN=r'\b(anesthesia|anesthesiologist|the circulator|the surgeon|the doctor|transport)\b'
cnt={k:[0,0] for k in MARK}; buteo_d=[]; buteo_a=[]; role=[]
pos=collections.Counter(); dec=collections.Counter(); bw=collections.Counter()
stem=collections.Counter(); where=collections.defaultdict(list)
fa=collections.Counter(); fd=collections.Counter(); tell=[]; endc=collections.Counter(); endk=collections.Counter()
n=0
def ends(t): return t.strip().rstrip('.?!')[-2:]
for si,s in enumerate(d['situations']):
    c=canon[s['title']]; sub=c['persona']['sub']
    for j,x in enumerate(s['sentences']):
        n+=1; k=f'{si}.{j}'; ko=x['ko']; dk=x['distractorsKo']
        for m,r in MARK.items():
            if re.search(r,ko): cnt[m][0]+=1
            for t in dk:
                if re.search(r,t): cnt[m][1]+=1
        if re.search(BUTEO,ko): buteo_a.append(k)
        for i,t in enumerate(dk):
            if re.search(BUTEO,t): buteo_d.append(f'{k}/{i+1}')
            if re.search(ROLE,t) and not re.search(ROLE,ko): role.append((k,sub,f'오답{i+1}',t))
            endc[ends(t)]+=1
        endk[ends(ko)]+=1
        fa[form(ko)]+=1
        for t in dk: fd[form(t)]+=1
        fk=form(ko)
        if fk in ('약속','요청') and all(form(t)!=fk for t in dk): tell.append(k)
        if re.search(ROLE,ko) : role.append((k,sub,'정답',ko))
        ops=[o['en'] for o in x['blank']['options']]
        pos[ops.index(x['blank']['answer'])+1]+=1
        dec[x['decoy'].strip().lower()]+=1
        for o in ops:
            if o!=x['blank']['answer']: bw[o.lower()]+=1
        mine=_ko_stems(ko)
        for i,t in enumerate(dk):
            for st in _ko_stems(t)-mine: stem[st]+=1; where[st].append(f'{k}/{i+1}')
    for li,l in enumerate(s['order']['lines']):
        if re.search(ROLE,l.get('ko') or '') or re.search(ROLE_EN,l['en'],re.I): role.append((f'{si}.order{li+1}',sub,'order',l['en']+' / '+(l.get('ko') or '')))
print('sentences',n)
print(f"「부터」: 정답 {len(buteo_a)} {buteo_a}")
print(f"「부터」: 오답 칸 {len(buteo_d)} (위기 15~20 안 {sum(1 for x in buteo_d if int(x.split('.')[0])>=15)})")
if VERB: print('   ',buteo_d)
print('표지 (정답 ko 문장 수 / 오답 칸 수):'); [print(f'  {m}: {a} / {b}') for m,(a,b) in cnt.items()]
print('문형 정답:',dict(fa),' 오답 칸:',dict(fd))
print(f'문형 단서(정답 약속·요청인데 오답 둘 다 다른 문형): {len(tell)}'); 
if VERB: print('   ',tell)
print('역할어(대화 상대를 3인칭으로?):'); [print('  ',r) for r in role]
print('빈칸 정답 위치(1~4칸):',[pos[i] for i in (1,2,3,4)])
print('decoy 2회 이상:',[(k,v) for k,v in dec.items() if v>=2])
print('빈칸 오답 3회 이상:',sorted([(k,v) for k,v in bw.items() if v>=3],key=lambda x:-x[1]))
print('W19(어간) 상위:',stem.most_common(15))
over=[(t,c,where[t]) for t,c in stem.items() if c>(7 if re.match(r'^(무엇|어디|언제|누가|누구|왜|어떻|몇|얼마|[0-9]|한|두|세|네|다섯)',t) else 5)]
print('W19 초과:',over)
print('어미(끝 두 글자) 오답 상위:',endc.most_common(14))
print('어미 정답 상위:',endk.most_common(14))
only=[(e,endc[e]) for e in endc if e not in endk and endc[e]>=2]
print('오답에만 있는 어미(2회 이상):',only)
