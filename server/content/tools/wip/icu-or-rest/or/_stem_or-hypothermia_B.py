import yaml,re,collections
y=yaml.safe_load(open('or-hypothermia.B.yaml'))
stem=collections.defaultdict(list)
for i,s in enumerate(y['situations']):
    for j,x in enumerate(s['sentences']):
        mine=set(t[:2] for t in re.findall(r'[가-힣]+',x['ko']))
        for k,d in enumerate(x['distractorsKo']):
            for st in set(t[:2] for t in re.findall(r'[가-힣]+',d))-mine: stem[st].append(f'{i}.{j}{"ab"[k]}')
for k,v in sorted(stem.items(),key=lambda t:-len(t[1])):
    if len(v)>5: print(k,len(v),v)
