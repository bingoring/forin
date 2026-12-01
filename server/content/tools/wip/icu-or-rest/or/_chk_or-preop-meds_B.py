import yaml,re,collections,sys
d=yaml.safe_load(open('or-preop-meds.B.yaml'))
def stems(t):
    return {w[:2] if len(w)>=2 else w for w in re.findall(r"[가-힣]+",t or '')}
c=collections.Counter();where=collections.defaultdict(list)
for si,s in enumerate(d['situations']):
    for j,x in enumerate(s['sentences']):
        mine=stems(x['ko'])
        for dk in x['distractorsKo']:
            for st in stems(dk)-mine: c[st]+=1; where[st].append(f'{si}.{j}')
bad=[(k,v) for k,v in c.items() if v>5]
print(sorted(bad,key=lambda x:-x[1]))
print(sum(v-5 for k,v in bad),'excess')
if len(sys.argv)>1:
    for k,v in sorted(bad,key=lambda x:-x[1]): print(k,where[k])
L=lambda s:len(re.sub(r'\s','',s))
print('--- V20')
for si,s in enumerate(d['situations']):
    for j,x in enumerate(s['sentences']):
        a=L(x['ko'])
        for dk in x['distractorsKo']:
            b=L(dk)
            if max(a,b)/min(a,b)>1.25 and abs(a-b)>3: print(f'{si}.{j} ko{a} dk{b} {dk}')
