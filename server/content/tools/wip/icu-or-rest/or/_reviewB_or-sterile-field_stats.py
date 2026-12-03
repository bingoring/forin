# 검토 B 세기: 표지 틀·어미·수량 틀·역할어(3인칭)·빈칸 정답 위치·decoy/빈칸 오답 되풀이·W19(앞 두 음절)
import yaml,re,collections,sys,os
W=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(W,'../../..'))
f=sys.argv[1]
d=yaml.safe_load(open(f))
canon={x['title']:x for x in yaml.safe_load(open(os.path.join(ROOT,'../nurse/topics/or.yaml'))) if x.get('theme')=='or-sterile-field'}
MARK={'려고/려면':r'(려고|으려고|려면)','기 전에':r'기 전에','고 나서/한 뒤':r'(고 나서|한 뒤|ㄴ 뒤|은 뒤|난 뒤)','동안':r'동안','도록':r'도록','먼저/부터':r'(먼저|부터)',
      '답니다/랍니다':r'(답니다|랍니다|답니까)','습니다/ㅂ니다':r'(습니다|니다)$','~편이에요/곤 해요':r'(편이에요|곤 해요|기도 해요)'}
QTY=r'(두|세|네|한) ?(개|장|켤레|번|벌|세트)'
ROLE=r'(스크럽|소독 ?간호사|순회 ?간호사|순환 ?간호사|집도의|외과의|참관자|담당자|안내 직원)'
def ends(t):
    t=t.strip().rstrip('.?!')
    return t[-3:]
cnt={k:[0,0] for k in MARK}; qty=[]; role=[]; endc=collections.Counter(); endk=collections.Counter()
pos=collections.Counter(); dec=collections.Counter(); bw=collections.Counter()
stem=collections.Counter(); where=collections.defaultdict(list)
def st2(t): return {tok[:2] if len(tok)>=2 else tok for tok in re.findall(r'[가-힣]+',t or '')}
n=0
for si,s in enumerate(d['situations']):
    sub=canon[s['title']]['persona']['sub']
    for j,x in enumerate(s['sentences']):
        n+=1; k=f'{si}.{j}'
        for m,r in MARK.items():
            if re.search(r,x['ko'].rstrip('.?!')): cnt[m][0]+=1
            for dk in x['distractorsKo']:
                if re.search(r,dk.rstrip('.?!')): cnt[m][1]+=1
        for dk in x['distractorsKo']:
            if re.search(QTY,dk) and not re.search(QTY,x['ko']): qty.append((k,dk))
            mm=re.search(ROLE,dk)
            if mm: role.append((k,sub,dk))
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
    for l in s['order']['lines']:
        if re.search(ROLE,l.get('ko') or ''): role.append((f'{si}.order',sub,l['ko']))
print('sentences',n)
print('표지 (정답 ko 문장 수 / 오답 칸 수):'); [print(f'  {m}: {a} / {b}') for m,(a,b) in cnt.items()]
print('수량 덧붙이기:',len(qty),qty)
print('역할어(대화 상대 sub와 대조):'); [print('  ',r) for r in role]
print('빈칸 정답 위치:',sorted(pos.items()))
print('decoy 3회 이상:',[(k,v) for k,v in dec.items() if v>=3])
print('빈칸 오답 3회 이상:',sorted([(k,v) for k,v in bw.items() if v>=3],key=lambda x:-x[1]))
print('W19(앞 두 음절) 상위:',[(t,c) for t,c in stem.most_common(15)])
over=[(t,c,where[t]) for t,c in stem.items() if c>(7 if re.match(r'^(무엇|어디|언제|누가|누구|왜|어떻|몇|얼마|[0-9]|한|두|세|네|다섯)',t) else 5)]
print('W19 초과:',over)
print('어미(끝 세 글자) 오답 상위:',endc.most_common(12))
print('어미 정답 상위:',endk.most_common(12))
