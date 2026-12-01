# 후보 길이 재기: python3 _len.py 0.5 '후보1' '후보2' ...
import yaml,re,sys
d=yaml.safe_load(open('or-preop-meds.yaml'))
L=lambda s:len(re.sub(r'\s','',s))
si,j=map(int,sys.argv[1].split('.')); ko=d['situations'][si]['sentences'][j]['ko']; a=L(ko)
print(f'ko {a}: {ko}')
for t in sys.argv[2:]:
    b=L(t); ok=not(abs(a-b)>3 and max(a,b)>1.25*min(a,b))
    print(f"  {b} {'ok ' if ok else 'V20'} {'<=' if b<=a else '> '} {t}")
