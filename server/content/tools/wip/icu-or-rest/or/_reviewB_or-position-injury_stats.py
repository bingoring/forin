# 검토 B 세기(or-position-injury): 사실 둘(FF)·표지 틀·앞 단계 꼴·되풀이 틀·어미·역할어(3인칭)·빈칸 정답 위치·decoy/빈칸 되풀이·W19(검사기 어간)
import yaml,re,collections,sys,os,json,importlib,glob
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W)
ROOT=os.path.abspath(os.path.join(W,'../../..')); sys.path.insert(0,ROOT)
import verify_lesson_content as V
f=sys.argv[1] if len(sys.argv)>1 else os.path.join(W,'or-position-injury.yaml')
d=yaml.safe_load(open(f))
after = os.path.basename(f).startswith('_reviewB')
canon={x['title']:x for x in yaml.safe_load(open(os.path.join(ROOT,'../nurse/topics/or.yaml'))) if x.get('theme')=='or-position-injury'}
NF=json.load(open(os.path.join(W,'_nf_or-position-injury_B.json')))
if after:
    for m in sorted(os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(W,'_reviewB_or-position-injury_prop*.py'))):
        mod=importlib.import_module(m)
        for k,v in mod.P.items():
            if 'nf' in v: NF[k]=v['nf']
MARK={'려고/려면':r'(려고|으려고|려면)','기 전에':r'기 전에','고 나서/한 뒤':r'(고 나서|고 나면|한 뒤|ㄴ 뒤|은 뒤|운 뒤|린 뒤|른 뒤|친 뒤|낸 뒤)',
      '동안':r'동안','도록':r'도록','먼저/부터':r'(먼저|부터)','편이에요':r'편이에요','답니다/랍니다':r'(답니다|랍니다|답니까|랍니까)','합쇼체':r'(습니다|ㅂ니다|십시오)'}
PREP={'관형절+준비 동사(~할 X를 꺼내/챙기/가져오…)':r'[가-힣]*(ㄹ|할|을|볼|쓸|댈|낄|칠|낮출|살필|맞출|붙일|추가할|확인할|기록할|적어둘|덜어낼|올릴|재평가할) [가-힣 ]*(을|를) [가-힣 ]*(꺼내|꺼낼|챙기|챙길|가져오|가져올|가져와|잘라|접을|고를|모아|옮길|걷을|올릴|드러낼|벗길|끼세요|낄게요|맞출|표시할|볼게요|정리할)',
      '관형절 X의 시트/수술포(~할 곳의)':r'(할|볼) (곳|자리)의',
      '잘 보이게/조명':r'(잘 보이게|조명)',
      '살갗·피부 가까이/바로 밑':r'(살갗|피부) (가까이|바로 밑)',
      '지나가요/지나요(해부)':r'지나(가요|요)'}
ROLE=r'(순회 ?간호사|회복실 ?간호사|동료|담당 간호사|환자분|그분|그녀|그 환자)'
ROLE_EN=r'\b(the circulator|the PACU nurse|my colleague|the patient|she|he|her|him)\b'
def ends(t):
    t=t.strip().rstrip('.?!')
    return t[-3:]
cnt={k:[0,0,0] for k in MARK}; prep={k:[] for k in PREP}; role=[]; endc=collections.Counter(); endk=collections.Counter()
pos=collections.Counter(); dec=collections.Counter(); bw=collections.Counter()
stem=collections.Counter(); where=collections.defaultdict(list)
n=0
for si,s in enumerate(d['situations']):
    c=canon[s['title']]; sub=c['persona']['sub']; who=f"{c['role']}/{sub}"
    for j,x in enumerate(s['sentences']):
        n+=1; k=f'{si}.{j}'
        for m,r in MARK.items():
            if re.search(r,x['ko']): cnt[m][0]+=1
            for dk in x['distractorsKo']:
                if re.search(r,dk): cnt[m][1]+=1
                if re.search(r,dk) and not re.search(r,x['ko']): cnt[m][2]+=1
        for i,dk in enumerate(x['distractorsKo']):
            for m,r in PREP.items():
                if re.search(r,dk) and not re.search(r,x['ko']): prep[m].append(f'{k}/{i}')
            mm=re.search(ROLE,dk)
            if mm and not re.search(ROLE,x['ko']): role.append((k,who,dk))
            endc[ends(dk)]+=1
        endk[ends(x['ko'])]+=1
        ops=[o['en'] for o in x['blank']['options']]
        pos[ops.index(x['blank']['answer'])+1]+=1
        dec[x['decoy'].strip().lower()]+=1
        for o in ops:
            if o!=x['blank']['answer']: bw[o.lower()]+=1
        mine=V._ko_stems(x['ko'])
        for i,dk in enumerate(x['distractorsKo']):
            for t in V._ko_stems(dk)-mine: stem[t]+=1; where[t].append(f'{k}/{i}')
    for li,l in enumerate(s['order']['lines']):
        hit=re.search(ROLE,l.get('ko') or '') or re.search(ROLE_EN,l['en'],re.I)
        if hit: role.append((f'{si}.order{li+1}',who,l['en']+' / '+(l.get('ko') or '')))
ff=sorted([k for k,v in NF.items() if v==2],key=lambda k:tuple(map(int,k.split('.'))))
print('sentences',n,'| 오답 둘 다 사실문(FF):',len(ff),ff)
print('사실 칸 수:',sum(NF.values()))
print('표지 (정답 ko 문장 / 오답 칸 / 그 문장 정답에 없는데 오답에만 있는 칸):'); [print(f'  {m}: {a} / {b} / {c}') for m,(a,b,c) in cnt.items()]
print('되풀이 틀(오답에만, 칸):'); [print(f'  {m}: {len(v)} {v}') for m,v in prep.items()]
print('역할어·대명사(대화 상대와 대조):'); [print('  ',r) for r in role]
print('빈칸 정답 위치(1~4칸):',[pos[i] for i in (1,2,3,4)])
print('decoy 2회 이상:',[(k,v) for k,v in dec.items() if v>=2])
print('빈칸 오답 3회 이상:',sorted([(k,v) for k,v in bw.items() if v>=3],key=lambda x:-x[1]))
print('W19(검사기 어간) 상위:',[(t,c) for t,c in stem.most_common(25)])
over=[(t,c,where[t]) for t,c in stem.items() if c>(7 if V._KO_QUESTION_OR_NUMBER.match(t) else 5)]
print('W19 초과:',over)
print('5회:',[(t,where[t]) for t,c in stem.items() if c==5])
print('어미(끝 세 글자) 오답 상위:',endc.most_common(14))
print('어미 정답 상위:',endk.most_common(14))
only=[e for e in endc if e not in endk]
print('오답에만 있는 어미(2회 이상):',[(e,endc[e]) for e in only if endc[e]>=2])
