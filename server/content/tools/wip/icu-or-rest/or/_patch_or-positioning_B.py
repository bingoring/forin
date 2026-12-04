# usage: python3 _patch_or-positioning_B.py <data file> <patchfile.yaml>  (patch: list of {sit,idx,dk,kk,...fields})
import yaml,sys
f,p=sys.argv[1],sys.argv[2]
d=yaml.safe_load(open(f,encoding='utf-8'))
by={e['sit']:e for e in d}
for q in yaml.safe_load(open(p,encoding='utf-8')):
    s=by[q['sit']]['s'][q['idx']]
    for k,v in q.items():
        if k in('sit','idx'): continue
        if k=='order': by[q['sit']]['order']=v
        else: s[k]=v
yaml.safe_dump(d,open(f,'w',encoding='utf-8'),allow_unicode=True,sort_keys=False,width=1000)
