import yaml, json, sys
D=yaml.safe_load(open('or-position-injury.yaml'))
IN=json.load(open('in-or-position-injury.json'))
KP=set(k for s in IN['situations'] for k in s['keyPhrases'])
mode=sys.argv[1]
if mode=='words':
    for w in D['words']:
        chips='|'.join('+'.join(x) for x in w['chips'])
        print(f"{w['id']} | {w['en']} | {w['ko']} | {w.get('tag')} | icon={w['icon']} | dEn={w['distractorsEn']} | dKo={w['distractorsKo']} | chips={chips} | decoy={w['decoyChips']}")
        print(f"    cue: {w['cue']}")
        print(f"    ex: {w['example']} / {w['exKo']}")
elif mode=='sents':
    for i,s in enumerate(D['situations']):
        print(f"=== {i} {s['title']}")
        for j,t in enumerate(s['sentences']):
            kp='KP' if t['en'] in KP else '  '
            print(f"{i}.{j} {kp} {t['en']}  || {t['ko']}  || {' / '.join(t['chunks'])} || {t['words']} g{t['goal']}")
elif mode=='nuance':
    for i,s in enumerate(D['situations']):
        print(f"=== {i} {s['title']}")
        for n in s.get('nuance',[]):
            print(json.dumps(n, ensure_ascii=False, indent=1))
elif mode=='order':
    for i,s in enumerate(D['situations']):
        o=s.get('order')
        print(f"=== {i} {s['title']} | {o.get('ko')} | {o.get('why')}")
        for l in o['lines']:
            print('   ', l['en'], '|', l.get('ko'), '|', l.get('note'))
elif mode=='v46':
    for i,s in enumerate(D['situations']):
        print(f"=== {i} {s['title']}")
        for j,t in enumerate(s['sentences']):
            kp='KP' if t['en'] in KP else '  '
            print(f"{i}.{j} {kp} {t['en']} | tag={t['tag']} | why={t['why']} | dKo={t['distractorsKo']} | blank={t['blank']} | decoy={t['decoy']}")
