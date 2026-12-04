import glob,sys,yaml
subs=yaml.safe_load(open(sys.argv[1],encoding='utf-8'))
for f in sorted(glob.glob('add_or-positioning_B_*.yaml')):
    d=yaml.safe_load(open(f,encoding='utf-8')); ch=0
    for e in d:
        for j,s in enumerate(e['s']):
            k=f"{e['sit']}.{j}"
            if k in subs:
                for fld,v in subs[k].items(): s[fld]=v
                ch+=1
    if ch: yaml.safe_dump(d,open(f,'w',encoding='utf-8'),allow_unicode=True,sort_keys=False,width=1000); print(f,ch)
