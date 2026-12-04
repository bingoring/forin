# 검토 B 세기(or-latex-allergy): 표지 틀·앞 단계 꼴·어미·덧붙이기·역할어(3인칭)·빈칸 정답 위치·decoy/빈칸 오답 되풀이·W19(앞 두 음절)
import yaml,re,collections,sys,os
W=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(W,'../../..'))
f=sys.argv[1] if len(sys.argv)>1 else os.path.join(W,'or-latex-allergy.yaml')
d=yaml.safe_load(open(f))
canon={x['title']:x for x in yaml.safe_load(open(os.path.join(ROOT,'../nurse/topics/or.yaml'))) if x.get('theme')=='or-latex-allergy'}
MARK={'려고/려면':r'(려고|으려고|려면)','~러(가다/오다)':r'[가-힣]러 (가|갈|와|올|갔|왔)','기 전에':r'기 전에','고 나서/한 뒤':r'(고 나서|한 뒤|ㄴ 뒤|은 뒤|난 뒤|운 뒤)',
      '동안':r'동안','도록':r'도록','먼저/부터':r'(먼저|부터)','답니다/랍니다':r'(답니다|랍니다|답니까|랍니까)','습니다/ㅂ니다':r'(습니다|니다)$'}
# 앞 단계 준비 꼴(부르는 쪽이 짚은 틀)
PREP={'사람을 정하':r'사람(을|부터)? ?정','서랍을 열':r'서랍','쓰레기통':r'쓰레기통','켜 주세요/켤게요':r'켜 ?(주세요|줄래요|둘게요|게요|요)|켤게요','챙기':r'챙기|챙길','가져오':r'가져(오|올|와)','꺼내':r'꺼내|꺼낼',
      '관형절 앞 단계(~할 X를)':r'[가-힣]+(할|을|ㄹ|붙일|넣을|뺄|쓸|볼|바꿀|읽을|확인할|교체할|투여할|연결할|잴) (사람|테이프|바구니|봉투|도구|물품|줄|자리|주사기|약|수액|라인|장갑|카트|상자|커프|라벨|목록|용지|표지|펜)'}
QTY=r'(두|세|네|한) ?(개|장|켤레|번|벌|세트|명)|한 명씩|하나씩|와 [가-힣]+에서|과 [가-힣]+에서|문과 벽|필드와 카트'
ROLE=r'(마취과|마취 ?의사|순회 ?간호사|순환 ?간호사|집도의|외과의|담당 간호사|환자분이|어머니가|어머님이|보호자가|따님이|아이가)'
ROLE_EN=r'\b(anesthesia|anesthesiologist|the circulator|the surgeon|your mom|her mother|the patient)\b'
def ends(t):
    t=t.strip().rstrip('.?!')
    return t[-3:]
cnt={k:[0,0] for k in MARK}; prep={k:[] for k in PREP}; qty=[]; role=[]; endc=collections.Counter(); endk=collections.Counter()
pos=collections.Counter(); dec=collections.Counter(); bw=collections.Counter()
stem=collections.Counter(); where=collections.defaultdict(list)
def st2(t): return {tok[:2] if len(tok)>=2 else tok for tok in re.findall(r'[가-힣]+',t or '')}
n=0
for si,s in enumerate(d['situations']):
    c=canon[s['title']]; sub=c['persona']['sub']; who=f"{c['role']}/{sub}"
    for j,x in enumerate(s['sentences']):
        n+=1; k=f'{si}.{j}'
        for m,r in MARK.items():
            if re.search(r,x['ko'].rstrip('.?!')): cnt[m][0]+=1
            for dk in x['distractorsKo']:
                if re.search(r,dk.rstrip('.?!')): cnt[m][1]+=1
        for i,dk in enumerate(x['distractorsKo']):
            for m,r in PREP.items():
                if re.search(r,dk) and not re.search(r,x['ko']): prep[m].append(f'{k}/{i}')
            if re.search(QTY,dk) and not re.search(QTY,x['ko']): qty.append((k,dk))
            mm=re.search(ROLE,dk)
            if mm and not re.search(ROLE,x['ko']): role.append((k,who,dk))
            endc[ends(dk)]+=1
        endk[ends(x['ko'])]+=1
        ops=[o['en'] for o in x['blank']['options']]
        pos[ops.index(x['blank']['answer'])+1]+=1
        dec[x['decoy'].strip().lower()]+=1
        for o in ops:
            if o!=x['blank']['answer']: bw[o.lower()]+=1
        mine=st2(x['ko'])
        for i,dk in enumerate(x['distractorsKo']):
            for t in st2(dk)-mine: stem[t]+=1; where[t].append(f'{k}/{i}')
    for li,l in enumerate(s['order']['lines']):
        if re.search(ROLE,l.get('ko') or '') or re.search(ROLE_EN,l['en'],re.I): role.append((f'{si}.order{li+1}',who,l['en']+' / '+(l.get('ko') or '')))
print('sentences',n)
print('표지 (정답 ko 문장 수 / 오답 칸 수):'); [print(f'  {m}: {a} / {b}') for m,(a,b) in cnt.items()]
print('앞 단계 준비 꼴(오답에만, 칸):'); [print(f'  {m}: {len(v)} {v}') for m,v in prep.items()]
print('수량·범위 덧붙이기:',len(qty)); [print('  ',q) for q in qty]
print('역할어(대화 상대와 대조):'); [print('  ',r) for r in role]
print('빈칸 정답 위치(1~4칸):',[pos[i] for i in (1,2,3,4)])
print('decoy 2회 이상:',[(k,v) for k,v in dec.items() if v>=2])
print('빈칸 오답 3회 이상:',sorted([(k,v) for k,v in bw.items() if v>=3],key=lambda x:-x[1]))
print('W19(앞 두 음절) 상위:',[(t,c) for t,c in stem.most_common(20)])
over=[(t,c,where[t]) for t,c in stem.items() if c>(7 if re.match(r'^(무엇|어디|언제|누가|누구|왜|어떻|몇|얼마|[0-9]|한|두|세|네|다섯)',t) else 5)]
print('W19 초과:',over)
print('어미(끝 세 글자) 오답 상위:',endc.most_common(12))
print('어미 정답 상위:',endk.most_common(12))
only=[e for e in endc if e not in endk]
print('오답에만 있는 어미:',[(e,endc[e]) for e in only if endc[e]>=2])
