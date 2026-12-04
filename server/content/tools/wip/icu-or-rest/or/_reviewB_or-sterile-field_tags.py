# 오답 두 칸 모양 표 — BEFORE는 저작자 판단(_kinds_or-sterile-field_B.json, 대문자), AFTER는 prop의 shape(바꾸지 않은 문장은 BEFORE 그대로).
import json,os,sys,importlib
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W)
BEFORE={k:v[0].upper() for k,v in json.load(open(os.path.join(W,'_kinds_or-sterile-field_B.json'))).items()}
AFTER=dict(BEFORE)
for m in ['_reviewB_or-sterile-field_prop1','_reviewB_or-sterile-field_prop2','_reviewB_or-sterile-field_prop3']:
    for k,v in importlib.import_module(m).P.items(): AFTER[k]=v['shape']
if __name__=='__main__':
    import collections
    for name,T in (('BEFORE',BEFORE),('AFTER',AFTER)):
        ff=[k for k,v in T.items() if v=='FF']
        cells=collections.Counter(c for v in T.values() for c in v)
        print(name,'FF',len(ff),sorted(ff,key=lambda k:tuple(map(int,k.split('.')))),'cells',dict(cells))
