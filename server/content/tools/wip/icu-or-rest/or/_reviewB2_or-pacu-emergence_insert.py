# 끝난 상황에 항목을 끼워 넣고(끝 줄 앞) 번호와 「결함 M건」을 다시 센다. 사용: insert.py <at> <분류> <이유> <새 값>
import sys,json,re,yaml,importlib.util
from pathlib import Path
H=Path(__file__).parent; s=importlib.util.spec_from_file_location('a',H/'_reviewB2_or-pacu-emergence_add.py'); a=importlib.util.module_from_spec(s); s.loader.exec_module(a)
def renum():
    t=a.MD.read_text(); n=[0]
    def f(m): n[0]+=1; return f"- **{n[0]}. "
    t=re.sub(r'^- \*\*\d+\. ',f,t,flags=re.M); its=a.items()
    for i in range(21):
        c=len([x for x in its if x['at'].split('.')[0]==str(i)]); t=re.sub(rf'^- 상황 {i} 끝, 결함 \d+건',f'- 상황 {i} 끝, 결함 {c}건',t,flags=re.M)
    a.MD.write_text(t); print('항목',n[0],len(its))
if __name__=='__main__' and len(sys.argv)>4:
    at,cls,why,new=sys.argv[1:5]; t0=a.MD.read_text(); i=at.split('.')[0]
    sys.argv=['x','item',at,cls,why,new]
    import subprocess; print(subprocess.run([sys.executable,a.__file__,'item',at,cls,why,new],capture_output=True,text=True).stdout.strip())
    t1=a.MD.read_text(); assert t1.startswith(t0); add=t1[len(t0):]
    m=re.search(rf'^- 상황 {i} 끝',t0,re.M); a.MD.write_text(t0[:m.start()]+add+t0[m.start():])
renum()
