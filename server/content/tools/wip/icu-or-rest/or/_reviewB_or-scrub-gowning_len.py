# 후보 길이: python3 _reviewB_or-scrub-gowning_len.py 0.3 "후보1" "후보2" ...  (정답 ko 길이와 V20 범위)
import yaml,re,sys,os
W=os.path.dirname(os.path.abspath(__file__))
d=yaml.safe_load(open(os.path.join(W,'or-scrub-gowning.yaml')))
def ln(s): return len(re.sub(r'\s','',s))
si,j=map(int,sys.argv[1].split('.')); ko=d['situations'][si]['sentences'][j]['ko']; a=ln(ko)
lo=min(a-3,int(a/1.25+0.9999)); hi=max(a+3,int(a*1.25))
print(f'ko {a} [{lo}..{hi}] {ko}')
for t in sys.argv[2:]:
    b=ln(t); ok=not(abs(a-b)>3 and max(a,b)>1.25*min(a,b))
    print(('ok ' if ok else 'BAD'),b,('<=ko' if b<=a else '>ko'),t)
