import yaml,re,sys,collections
T='or-induction-airway'
sys.path.insert(0,'../../..')
import glob
data={}
for f in sorted(glob.glob(f'add_{T}_B_*.yaml')):
    for e in yaml.safe_load(open(f)): data[e['sit']]=e
base=yaml.safe_load(open(f'base-{T}.yaml'))
L=lambda x:len(re.sub(r'\s','',x))
def tell(a,b): return max(a,b)/min(a,b)>1.25 and abs(a-b)>3
bad=0
for i,sit in enumerate(base['situations']):
    if i not in data: continue
    for j,(s,r) in enumerate(zip(sit['sentences'],data[i]['rows'])):
        tag,icon,why,decoy,d1,d2,kd,ans,*w=r[:11]
        a=L(s['ko']); l1,l2=L(d1),L(d2); m=[]
        if tell(a,l1) or tell(a,l2): m.append('V20')
        if min(l1,l2)>a: m.append('NOSHORT')
        if decoy.lower() in s['en'].lower() or decoy in s['chunks']: m.append('DECOY')
        if len(re.findall(r'(?<![\w-])'+re.escape(ans)+r'(?![\w-])',s['en']))!=1: m.append('ANS')
        if len(tag)>10: m.append('TAG')
        if m: bad+=1; print(f'{i}.{j}',m,a,l1,l2)
print('bad',bad)
