# 오답 두 칸 모양 표 — BEFORE는 저작자 판단(_kinds_or-surgical-fire_B.json)을 S/P/N/F로 옮긴 뒤 이 검토가 고친 것(FIXB),
# AFTER는 prop의 shape(바꾸지 않은 문장은 BEFORE 그대로). S 같은 틀·세부(저작자 v=전달 동사 바꾸기·e=기준 바꾸기 포함) / P 앞 단계 / N 뒤 단계 / F 사실
import json,os,sys,importlib
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W)
MAP={'s':'S','v':'S','e':'S','p':'P','f':'F','n':'N'}
BEFORE={k:''.join(MAP[c] for c in v[0]) for k,v in json.load(open(os.path.join(W,'_kinds_or-surgical-fire_B.json'))).items()}
# 이 검토가 저작자 표와 다르게 본 칸(원본 값 기준)
FIXB={}
BEFORE.update(FIXB)
AFTER=dict(BEFORE)
for m in ['_reviewB_or-surgical-fire_prop1','_reviewB_or-surgical-fire_prop2','_reviewB_or-surgical-fire_prop3','_reviewB_or-surgical-fire_prop4']:
    if not os.path.exists(os.path.join(W,m+'.py')): continue
    for k,v in importlib.import_module(m).P.items(): AFTER[k]=v['shape']
if __name__=='__main__':
    import collections
    for name,T in (('BEFORE',BEFORE),('AFTER',AFTER)):
        ff=[k for k,v in T.items() if v=='FF']
        cells=collections.Counter(c for v in T.values() for c in v)
        print(name,'FF',len(ff),sorted(ff,key=lambda k:tuple(map(int,k.split('.')))),'cells',dict(cells))
