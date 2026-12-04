# 오답 두 칸 모양 표 — BEFORE는 저작자 판단(_kinds_or-latex-allergy_B.json, 대문자), AFTER는 prop의 shape(바꾸지 않은 문장은 BEFORE 그대로).
import json,os,sys,importlib,glob
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W)
BEFORE={k:v[0].upper() for k,v in json.load(open(os.path.join(W,'_kinds_or-latex-allergy_B.json'))).items()}
AFTER=dict(BEFORE)
for m in sorted(os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(W,'_reviewB_or-latex-allergy_prop*.py'))):
    mod=importlib.import_module(m)
    for k,v in getattr(mod,'RETAG',{}).items(): AFTER[k]=v[0]
    for k,v in mod.P.items(): AFTER[k]=v['shape']
if __name__=='__main__':
    import collections
    for name,T in (('BEFORE',BEFORE),('AFTER',AFTER)):
        ff=[k for k,v in T.items() if v=='FF']
        cells=collections.Counter(c for v in T.values() for c in v)
        print(name,'FF',len(ff),sorted(ff,key=lambda k:tuple(map(int,k.split('.')))),'cells',dict(cells))
