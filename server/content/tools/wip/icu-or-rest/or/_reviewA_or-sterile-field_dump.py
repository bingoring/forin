import yaml, sys, json
d=yaml.safe_load(open('or-sterile-field.yaml'))
b=yaml.safe_load(open('base-or-sterile-field.yaml'))
bw={w['id']:w for w in b['words']}
# word usage
use={}
for si,s in enumerate(d['situations']):
    for ji,t in enumerate(s['sentences']):
        for w in t['words']:
            use.setdefault(w,[]).append(f"{si}.{ji}")
out=[]
for w in d['words']:
    def ln(x): return len(x.replace(' ',''))
    flag=[]
    for k in ('distractorsEn','distractorsKo'):
        ref=w['en'] if k=='distractorsEn' else w['ko']
        for x in w[k]:
            a,bb=ln(ref),ln(x)
            if not (max(a,bb)<=1.25*min(a,bb) or abs(a-bb)<=3): flag.append(f'LEN {k} {x}')
    old=bw.get(w['id'],{})
    chg=[k for k in ('en','ko','ipa','icon','example') if old.get(k)!=w.get(k)]
    out.append(f"{w['id']} | {w['en']} | ko={w['ko']} | tag={w['tag']} | icon={w['icon']}\n   cue={w['cue']}\n   dEn={w['distractorsEn']} dKo={w['distractorsKo']}\n   chips={w['chips']} decoy={w['decoyChips']}\n   ex={w['example']} / {w['exKo']}\n   used={use.get(w['id'])} {('CHANGED:'+str(chg)+' old='+str({k:old.get(k) for k in chg})) if chg else ''} {flag if flag else ''}")
open('_reviewA_or-sterile-field_words.txt','w').write('\n'.join(out))
removed=[k for k in bw if k not in {w['id'] for w in d['words']}]
print('removed',removed)
