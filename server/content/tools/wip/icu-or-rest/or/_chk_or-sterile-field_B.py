import yaml,re,collections,sys
T='or-sterile-field'
d=yaml.safe_load(open(f'{T}.B.yaml',encoding='utf-8'))
josa=re.compile(r'(은|는|이|가|을|를|에|에서|으로|로|과|와|의|도|만)$')
def toks(s): return re.findall(r'[가-힣]+',s)
cnt=collections.defaultdict(list)
for i,sit in enumerate(d['situations']):
    for j,s in enumerate(sit['sentences']):
        kt=set(t[:2] for t in toks(s['ko']))
        for k,o in enumerate(s['distractorsKo']):
            for t in set(t[:2] for t in toks(o)):
                if t not in kt: cnt[t].append((i,j,k))
for t,v in sorted(cnt.items(), key=lambda x:-len(x[1]))[:int(sys.argv[1]) if len(sys.argv)>1 else 12]:
    print(t,len(v),v)
