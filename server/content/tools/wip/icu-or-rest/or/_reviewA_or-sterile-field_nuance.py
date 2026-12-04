import yaml
d=yaml.safe_load(open('or-sterile-field.yaml'))
out=[]
for si,s in enumerate(d['situations']):
    sw=set(w for t in s['sentences'] for w in t['words'])
    out.append(f"===== {si} {s['title']}")
    for n in s.get('nuance',[]):
        bad=[w for w in n.get('words',[]) if w not in sw]
        k=n['kind']
        out.append(f"--- {k} words={n.get('words')} {'V15!!'+str(bad) if bad else ''}")
        if k=='slider':
            out.append(f"  cue={n['cue']}")
            for i,x in enumerate(n['scale']): out.append(f"   [{i}]{'*' if i==n['answerAt'] else ' '} {x} ({len(x)})")
            out.append(f"  why={n['why']}\n  ex={n.get('example')} / {n.get('exKo')}")
        elif k=='pair':
            out.append(f"  pairs={n['pairs']} decoys={n['decoys']}\n  why={n['why']}")
            L=[p[0] for p in n['pairs']]; R=[p[1] for p in n['pairs']]+n['decoys']
            for l in L:
                for r in R: out.append(f"     {l} {r}")
        elif k=='context':
            out.append(f"  word={n.get('word')} ko={n.get('ko')}")
            for sc in n['scenes']:
                has = n.get('word','').lower() in sc['en'].lower()
                out.append(f"   {'OK ' if sc['ok'] else 'BAD'} [{sc['who']}|{sc.get('icon')}] {sc['en']} {'' if has else '<<NO WORD>>'}" + (f"\n       fix={sc.get('fix')}" if not sc['ok'] else ''))
            out.append(f"  why={n['why']}")
        elif k=='swap':
            out.append(f"  who={n['who']} icon={n.get('icon')}\n  before={n['before']}")
            for o in n['options']:
                out.append(f"   {'*' if o==n['answer'] else ' '} {n['before'][0]}{o}{n['before'][2]}\n        note={n['notes'].get(o)}")
            out.append(f"  why={n['why']}\n  ko={n.get('ko')}")
        else:
            out.append(str(n))
    o=s.get('order')
    out.append(f"--- order ko={o['ko']} why={o['why']}")
    for l in o['lines']: out.append(f"   {l['en']} | {l.get('ko')} | {l.get('note')}")
open('_reviewA_or-sterile-field_nuance.txt','w').write('\n'.join(out))
