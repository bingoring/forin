import yaml, json
d=yaml.safe_load(open('or-sterile-field.yaml'))
b=yaml.safe_load(open('base-or-sterile-field.yaml'))
inp=json.load(open('in-or-sterile-field.json'))
kp={}
for s in inp['situations']:
    for k in s['keyPhrases']: kp[k]=s['title']
out=[]
for si,s in enumerate(d['situations']):
    bs=b['situations'][si]
    out.append(f"===== {si} {s['title']}")
    for ji,t in enumerate(s['sentences']):
        bt=bs['sentences'][ji]
        chg=[k for k in ('en','ko','chunks','words') if bt.get(k)!=t.get(k)]
        mark='KP' if t['en'] in kp else '  '
        out.append(f"{si}.{ji} {mark} {t['en']}\n      ko={t['ko']}\n      ch={' / '.join(t['chunks'])}\n      w={t['words']} g={t['goal']} {('CHG '+str(chg)+' old_w='+str(bt['words'])) if chg else ''}\n      tag={t.get('tag')} why={t.get('why')}\n      dKo={t.get('distractorsKo')} decoy={t.get('decoy')} blank={t.get('blank',{}).get('answer')}:{[o['en'] for o in t.get('blank',{}).get('options',[])]}")
open('_reviewA_or-sterile-field_sents.txt','w').write('\n'.join(out))
# KP count check
n=sum(1 for s in d['situations'] for t in s['sentences'] if t['en'] in kp)
print('kp in file', n, 'kp total', len(kp))
