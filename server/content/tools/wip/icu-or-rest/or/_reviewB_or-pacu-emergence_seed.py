# 검토 B 대조용 값(읽기만): 새 tagline·KP는 kp-2026-12-22b의 seed·kpdata, 비KP 새 문장·ko·why는 fix-or-pacu-emergence-A.md §5-1·§5-2·§5-4에서 바로 읽는다.
import os,re,yaml,json
W=os.path.dirname(os.path.abspath(__file__)); T='or-pacu-emergence'
K=os.path.abspath(os.path.join(W,'../../kp-2026-12-22b/or'))
TAG={};SUB={};TITLE={}
for x in yaml.safe_load(open(f'{K}/seed-{T}.yaml')):
    i=x['situation']
    if x['field']=='tagline': TAG[i]=x['new']
    if x['field']=='persona.sub': SUB[i]=x['new']
    if x['field']=='title': TITLE[i]=x['new']
KP={};CH={}
for x in yaml.safe_load(open(f'{K}/kpdata-{T}.yaml')):
    if x['kind']=='en': KP[x['sentence']]=dict(en=x['en'],ko=x['ko'],chunks=x['chunks'])
    else: CH[x['sentence']]=x['chunks']
FROZEN='2.2 6.2 8.2 9.2 11.2 16.0 18.0 18.1 20.1'.split()
assert sorted(KP)==sorted(FROZEN) and len(CH)==11 and len(TAG)==15
_a=open(os.path.join(W,f'fix-{T}-A.md')).read()
def _sec(a,b): i=_a.index(a); return _a[i:_a.index(b,i)]
NEW={}   # 비KP 18문장: en ko chunks words why
_s=_sec('### 5-1.','### 5-2.')
for m in re.finditer(r'^- \*\*S\d+ · (\d+\.\d+) .*?(?=^- \*\*S\d+ |^\*\*en은)',_s,re.S|re.M):
    b=m.group(0); g=lambda r: re.search(r,b,re.M).group(1)
    NEW[m.group(1)]=dict(en=g(r'^  - en `(.*)`$'),ko=g(r'^  - ko 「(.*)」$'),chunks=json.loads(g(r'^  - chunks `(\[.*?\])` · words')),
        words=[w.strip() for w in g(r'words `\[(.*?)\]`').split(',')],why=g(r'^  - why 「(.*)」$'))
assert len(NEW)==18,len(NEW)
KO={}    # en은 두고 ko만: 1.3·19.4와 KP 아홉
for m in re.finditer(r'^\| S\d+ \| \w+ \| (\d+\.\d+) \| ko \| .*? \| (.*?) \|',_s,re.M): KO[m.group(1)]=m.group(2)
for m in re.finditer(r'^\| (\d+\.\d+)(?:\(약\))? \| (.*?) \| (.*?) \| .*\|$',_sec('### 5-2.','### 5-3.'),re.M): KO[m.group(1)]=m.group(3)
assert len(KO)==11,(len(KO),KO)
WHY={}   # §5-4. en이 바뀔 KP의 why는 교체 단계 몫이라 뺀다
for m in re.finditer(r'^\| Y\d+ \| \w+ \| (\d+\.\d+) \| (.*?) \| .*\|$',_sec('### 5-4.','## 6.'),re.M):
    if m.group(1) not in FROZEN: WHY[m.group(1)]=m.group(2)
assert len(WHY)==14,(len(WHY),sorted(WHY))
def overlay(d):
    for k,v in NEW.items():
        si,j=map(int,k.split('.')); d['situations'][si]['sentences'][j].update({f:v[f] for f in ('en','ko','chunks','words','why')})
    for k,v in KO.items():
        si,j=map(int,k.split('.')); d['situations'][si]['sentences'][j]['ko']=v
    for k,v in WHY.items():
        si,j=map(int,k.split('.')); d['situations'][si]['sentences'][j]['why']=v
    return d
if __name__=='__main__':
    print(SUB,TITLE)
    for n,D in (('TAG',TAG),('KP',KP),('CH',CH),('NEW',NEW),('KO',KO),('WHY',WHY)):
        print('##',n,len(D)); [print(k,v) for k,v in D.items()]
