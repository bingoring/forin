# 오답 두 칸 모양 표 — BEFORE는 저작자 판단(_kinds_or-positioning_B.json)을 S/W/P/N/F로 옮긴 것(D 세부·Q 묻는 길·T 전달 방식·S → S),
# AFTER는 prop의 shape(바꾸지 않은 문장은 BEFORE 그대로). 칸 순서는 오답1·오답2.
import json,os,sys,importlib,glob
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W)
MAP={'P':'P','F':'F','N':'N','D':'S','Q':'S','T':'S','S':'S','W':'W'}
BEFORE={k:''.join(MAP[c] for c in v) for k,v in json.load(open(os.path.join(W,'_kinds_or-positioning_B.json'))).items()}
AFTER=dict(BEFORE)
for m in sorted(os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(W,'_reviewB_or-positioning_prop*.py'))):
    mod=importlib.import_module(m)
    for k,v in getattr(mod,'RETAG',{}).items(): AFTER[k]=v
    for k,v in mod.P.items(): AFTER[k]=v['shape']
def summary(T):
    import collections
    ff=sorted([k for k,v in T.items() if v=='FF'],key=lambda k:tuple(map(int,k.split('.'))))
    pc=[k for k,v in T.items() for c in v if c=='P']
    crisis=[k for k in pc if int(k.split('.')[0])>=15]
    two=[k for k,v in T.items() if v=='PP']
    cells=collections.Counter(c for v in T.values() for c in v)
    return ff,pc,crisis,two,cells
if __name__=='__main__':
    for name,T in (('BEFORE',BEFORE),('AFTER',AFTER)):
        ff,pc,crisis,two,cells=summary(T)
        print(name,'FF',len(ff),ff,'| P칸',len(pc),'위기',len(crisis),sorted(set(crisis)),'PP',two,'| cells',dict(cells))
