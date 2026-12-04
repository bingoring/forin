import yaml,re,collections,sys,json
sys.path.insert(0,'../../..')
T='or-latex-allergy'
d=yaml.safe_load(open(f'{T}.B.yaml',encoding='utf-8'))
kinds=json.load(open(f'_kinds_{T}_B.json'))
def toks(s): return re.findall(r'[가-힣]+',s)
cnt=collections.defaultdict(list)
for i,sit in enumerate(d['situations']):
    for j,s in enumerate(sit['sentences']):
        kt=set(t[:2] if len(t)>=2 else t for t in toks(s['ko']))
        for k,o in enumerate(s['distractorsKo']):
            for t in set(t[:2] if len(t)>=2 else t for t in toks(o)):
                if t not in kt: cnt[t].append(f'{i}.{j}.{k}')
cap=lambda st:7 if re.match(r'^(무엇|어디|언제|누가|누구|왜|어떻|몇|얼마|[0-9]|한|두|세|네|다섯|여섯|일곱|여덟|아홉|열)',st) else 5
print('--- W19 over')
for t,v in sorted(cnt.items(), key=lambda x:-len(x[1])):
    if len(v)>cap(t): print(t,len(v),v)
print('--- top stems (<=cap) near')
for t,v in sorted(cnt.items(), key=lambda x:-len(x[1]))[:15]:
    print(t,len(v))
ff=[k for k,v in kinds.items() if v[0]=='ff']
print('ff count',len(ff),ff)
# blank wrong counts
bw=collections.Counter(); dc=collections.Counter()
for sit in d['situations']:
    for s in sit['sentences']:
        dc[s['decoy']]+=1
        for o in s['blank']['options']:
            if o['en']!=s['blank']['answer']: bw[o['en']]+=1
print('blank wrong >=3',[(k,v) for k,v in bw.items() if v>=3])
print('decoy >=2',[(k,v) for k,v in dc.items() if v>=2])
# 려고 counts
n=0;m=0
for sit in d['situations']:
    for s in sit['sentences']:
        if '려고' in s['ko']: m+=1
        for o in s['distractorsKo']:
            if '려고' in o: n+=1
print('려고 distractors',n,'in correct ko',m)
# endings in distractors only
end=collections.Counter()
for sit in d['situations']:
    for s in sit['sentences']:
        for o in s['distractorsKo']:
            e=re.sub(r'[^가-힣]','',o)[-3:]; end[e]+=1
print(end.most_common(8))
