# prop1~3을 dict로 읽어 고친 뒤 같은 파일에 다시 쓴다(한 곳에서 관리). 사용: import 후 load()/save()
import importlib,sys,os
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W); os.chdir(W)
NAMES=['_reviewB_or-sterile-field_prop1','_reviewB_or-sterile-field_prop2','_reviewB_or-sterile-field_prop3']
HEAD={NAMES[0]:"# 검토 B 새 값 — 상황 0~5. c: 필드별 (분류, 원래 값의 문제). shape: 고친 뒤 오답 두 칸 모양(S 같은 틀·세부 / P 앞 단계 / N 뒤 단계 / F 사실)",
      NAMES[1]:"# 검토 B 새 값 — 상황 6~14. 형식은 prop1과 같다.",
      NAMES[2]:"# 검토 B 새 값 — 상황 15~20. 형식은 prop1과 같다. 19는 응급 장면이라 ①(더 보수적인 쪽)을 쓰지 않는다."}
def which(k):
    si=int(str(k).split('.')[0]); return NAMES[0] if si<=5 else NAMES[1] if si<=14 else NAMES[2]
def load():
    out={}
    for n in NAMES:
        m=importlib.import_module(n); out[n]=(dict(m.P),dict(m.ORD))
    return out
def r(v): return repr(v)
def save(data):
    for n,(P,O) in data.items():
        L=[HEAD[n],'P = {']
        for k in sorted(P,key=lambda k:tuple(map(int,k.split('.')))):
            v=P[k]; L.append(f"{r(k)}: {{")
            for f in ('d0','d1','blank','decoy','tag','why'):
                if f in v: L.append(f"  {r(f)}: {r(v[f])},")
            L.append("  'c': {"+(",\n        ".join(f"{r(f)}: {r(v['c'][f])}" for f in ('d0','d1','blank','decoy','tag','why') if f in v['c']))+"},")
            L.append(f"  'shape': {r(v['shape'])}}},")
        L.append('}'); L.append(''); L.append('ORD = {')
        for k in sorted(O,key=int):
            v=O[k]; L.append(f"{r(k)}: {{'lines': {{")
            for i in sorted(v['lines']): L.append(f"      {i}: {r(v['lines'][i])},")
            L.append("    },")
            if 'why' in v: L.append(f"  'why': {r(v['why'])},")
            L.append(f"  'c': {r(v['c'])}}},")
        L.append('}')
        open(n+'.py','w').write('\n'.join(L)+'\n')
def setf(data,k,f,val,cls,why):
    n=which(k); P=data[n][0]
    if k not in P: P[k]={'c':{}}
    P[k][f]=val; P[k]['c'][f]=(cls,why)
def delf(data,k,f):
    n=which(k); P=data[n][0]; P[k].pop(f); P[k]['c'].pop(f)
    if not any(x in P[k] for x in ('d0','d1','blank','decoy','tag','why')): P.pop(k)
def shape(data,k,s):
    data[which(k)][0][k]['shape']=s
