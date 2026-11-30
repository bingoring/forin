# 오답 두 칸의 모양(손으로 단 표). S 같은 틀·세부 / P 앞 단계(정답 동사를 종속절·관형절에 남김) / N 뒤 단계 / F 사실·정답과 다른 말하기(요청·약속 대신 진술)
import os,importlib.util
BEFORE_RAW = """
0.0 SS 0.1 PF 0.2 PF 0.3 PF 0.4 FP
1.0 SS 1.1 SS 1.2 SS 1.3 SS 1.4 SS
2.0 SS 2.1 SS 2.2 SS 2.3 PF 2.4 SS
3.0 SS 3.1 PF 3.2 SS 3.3 SS 3.4 SS
4.0 SS 4.1 SF 4.2 SS 4.3 SS 4.4 SS
5.0 SS 5.1 SS 5.2 SS 5.3 SS 5.4 SS
6.0 PS 6.1 SS 6.2 SS 6.3 SS 6.4 SS
7.0 SS 7.1 SS 7.2 PF 7.3 SS 7.4 PF
8.0 SS 8.1 SS 8.2 SS 8.3 SS 8.4 SS
9.0 SS 9.1 SS 9.2 SS 9.3 SS 9.4 SS
10.0 SS 10.1 SS 10.2 SS 10.3 PF 10.4 FS
11.0 SS 11.1 SS 11.2 PF 11.3 SS 11.4 PF
12.0 SS 12.1 PF 12.2 SS 12.3 SS 12.4 SS
13.0 SS 13.1 SS 13.2 SS 13.3 SS 13.4 SS
14.0 SS 14.1 SS 14.2 SS 14.3 SS 14.4 SS
15.0 SS 15.1 SS 15.2 PF 15.3 SS 15.4 SS
16.0 FF 16.1 SS 16.2 SS 16.3 FF 16.4 SS
17.0 SS 17.1 SS 17.2 SS 17.3 SS 17.4 SS
18.0 FF 18.1 SS 18.2 SS 18.3 FF 18.4 SS
19.0 SS 19.1 SF 19.2 SS 19.3 SS 19.4 SS
20.0 FF 20.1 FF 20.2 SS 20.3 SS 20.4 FF
"""
t=BEFORE_RAW.split()
BEFORE={t[i]:t[i+1] for i in range(0,len(t),2)}
HERE=os.path.dirname(os.path.abspath(__file__))
_new={}
for n in (1,2,3):
    p=os.path.join(HERE,f'_reviewB_core-handoff-or_prop{n}.py')
    if not os.path.exists(p): continue
    s=importlib.util.spec_from_file_location(f'tp{n}',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
    for (k,fld,c,w,new,shape) in m.FIX:
        if fld in ('D1','D2'): _new[(k,fld)]=shape
def after(k):
    b=BEFORE[k]
    return _new.get((k,'D1'),b[0])+_new.get((k,'D2'),b[1])
AFTER={k:after(k) for k in BEFORE}
