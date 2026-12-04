import glob,sys,yaml
subs=yaml.safe_load(open(sys.argv[1],encoding='utf-8'))
for f in sorted(glob.glob('add_or-positioning_B_*.yaml')):
    d=yaml.safe_load(open(f,encoding='utf-8'))
    ch=0
    for e in d:
        for s in e['s']:
            for i,o in enumerate(s['dk']):
                for a,b in subs.items():
                    if o==a: s['dk'][i]=b; ch+=1
    if ch:
        yaml.safe_dump(d,open(f,'w',encoding='utf-8'),allow_unicode=True,sort_keys=False,width=1000); print(f,ch)
used=set()
