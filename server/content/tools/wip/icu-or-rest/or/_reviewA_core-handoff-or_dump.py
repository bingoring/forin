import yaml, json, sys
T = 'core-handoff-or'
d = yaml.safe_load(open(f'{T}.yaml'))
b = yaml.safe_load(open(f'base-{T}.yaml'))
inp = json.load(open(f'in-{T}.json'))
kp = {s['title']: s['keyPhrases'] for s in inp['situations']}
mode = sys.argv[1]
if mode == 'words':
    for w in d['words']:
        print(f"{w['id']} | {w['en']} | {w['ko']} | icon={w.get('icon')} | tag={w.get('tag')}\n   cue={w.get('cue')}\n   dEn={w.get('distractorsEn')} dKo={w.get('distractorsKo')} chips={w.get('chips')} decoy={w.get('decoyChips')}\n   ex={w.get('example')} / {w.get('exKo')}")
elif mode == 'sents':
    for si, s in enumerate(d['situations']):
        print(f"## {si} {s['title']}")
        for i, x in enumerate(s['sentences']):
            k = 'KP' if x['en'] in kp[s['title']] else '  '
            print(f"{si}.{i} {k} {x['en']} | {x['ko']} | {' / '.join(x['chunks'])} | {x['words']} | g{x.get('goal')}")
elif mode == 'nuance':
    for si, s in enumerate(d['situations']):
        print(f"## {si} {s['title']}  words: {sorted(set(w for x in s['sentences'] for w in x['words']))}")
        for n in s.get('nuance', []):
            print(json.dumps(n, ensure_ascii=False, indent=None))
            print()
elif mode == 'order':
    for si, s in enumerate(d['situations']):
        o = s.get('order')
        print(f"## {si} {s['title']} :: {o.get('ko')} | {o.get('why')}")
        for l in o['lines']:
            print('   ', l)
elif mode == 'diff':
    bw = {w['id']: w for w in b['words']}
    dw = {w['id']: w for w in d['words']}
    print('removed:', sorted(set(bw) - set(dw)))
    print('added:', sorted(set(dw) - set(bw)))
    for i in dw:
        if i in bw:
            for f in ['en', 'ko', 'ipa', 'icon', 'example']:
                if bw[i].get(f) != dw[i].get(f):
                    print('W', i, f, repr(bw[i].get(f)), '->', repr(dw[i].get(f)))
    for si, (bs, ds) in enumerate(zip(b['situations'], d['situations'])):
        assert bs['title'] == ds['title']
        for i, (x, y) in enumerate(zip(bs['sentences'], ds['sentences'])):
            for f in ['en', 'ko', 'chunks', 'words']:
                if x.get(f) != y.get(f):
                    print(f'S {si}.{i}', f, x.get(f), '->', y.get(f))
        if len(bs['sentences']) != len(ds['sentences']):
            print('LEN DIFF', si)
