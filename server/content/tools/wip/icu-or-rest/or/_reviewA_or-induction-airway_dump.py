"""A 검토(or-induction-airway) 덤프 — 읽기 전용. 사용: python3 _reviewA_or-induction-airway_dump.py <mode>
mode: seed | sents | words | nuance | order | base_diff
"""
import json, sys, pathlib, yaml

HERE = pathlib.Path(__file__).resolve().parent
TOPICS = HERE.parents[3] / 'nurse' / 'topics' / 'or.yaml'
D = yaml.safe_load(open(HERE / 'or-induction-airway.yaml'))
B = yaml.safe_load(open(HERE / 'base-or-induction-airway.yaml'))
IN = json.load(open(HERE / 'in-or-induction-airway.json'))
CANON = [t for t in yaml.safe_load(open(TOPICS)) if t.get('theme') == 'or-induction-airway']
KP = {k for s in IN['situations'] for k in s['keyPhrases']}
mode = sys.argv[1]

if mode == 'seed':
    for i, (s, c, inn) in enumerate(zip(D['situations'], CANON, IN['situations'])):
        assert s['title'] == c['title'] == inn['title']
        p = c.get('persona', {})
        print(f"=== {i} {s['title']} | room={c.get('room')} role={c.get('role')} acuity={c.get('acuity')} diff={c.get('difficulty')}")
        print(f"  persona: {p}")
        print(f"  tagline: {c['tagline']}")
        print(f"  brief: {c['brief']}")
        print(f"  goals: {c['goals']}")
        print(f"  skills: {c.get('skills')}")
        for j, t in enumerate(s['sentences']):
            mark = ('KP' if t['en'] in KP else '  ') + ('=TAG' if t['en'] == c['tagline'] else '')
            print(f"  {i}.{j} {mark} {t['en']}  || {t['ko']}")
        o = s['order']
        print(f"  order1: {o['lines'][0]['en']}")
elif mode == 'sents':
    for i, s in enumerate(D['situations']):
        print(f"=== {i} {s['title']}")
        for j, t in enumerate(s['sentences']):
            kp = 'KP' if t['en'] in KP else '  '
            bl = t.get('blank', {})
            opts = [o['en'] for o in bl.get('options', [])]
            print(f"{i}.{j} {kp} {t['en']}")
            print(f"     ko: {t['ko']}")
            print(f"     chunks: {' / '.join(t['chunks'])}   words={t['words']} goal={t['goal']}")
            print(f"     tag={t.get('tag')} icon={t.get('icon')} decoy={t.get('decoy')!r} blank={bl.get('answer')!r} opts={opts}")
            print(f"     dKo: {t.get('distractorsKo')}")
            print(f"     why: {t.get('why')}")
elif mode == 'words':
    for w in D['words']:
        chips = '|'.join('+'.join(x) for x in w['chips'])
        print(f"{w['id']} | {w['en']} | {w['ko']} | tag={w.get('tag')} | icon={w['icon']} | dEn={w['distractorsEn']} | dKo={w['distractorsKo']} | chips={chips} | decoy={w['decoyChips']}")
        print(f"    cue: {w['cue']}")
        print(f"    ex: {w['example']} / {w['exKo']}")
elif mode == 'nuance':
    for i, s in enumerate(D['situations']):
        print(f"=== {i} {s['title']}")
        for n in s.get('nuance', []):
            print(json.dumps(n, ensure_ascii=False, indent=1))
elif mode == 'order':
    for i, s in enumerate(D['situations']):
        o = s['order']
        print(f"=== {i} {s['title']} | {o.get('ko')} | {o.get('why')}")
        for l in o['lines']:
            print('   ', l['en'], '|', l.get('ko'), '|', l.get('note'))
elif mode == 'base_diff':
    bw = {w['id']: w for w in B['words']}
    dw = {w['id']: w for w in D['words']}
    print('removed:', sorted(set(bw) - set(dw)))
    print('added:', sorted(set(dw) - set(bw)))
    for k in sorted(set(bw) & set(dw)):
        for f in ('en', 'ko', 'ipa', 'icon', 'example'):
            if bw[k].get(f) != dw[k].get(f):
                print(f"word {k}.{f}: {bw[k].get(f)!r} -> {dw[k].get(f)!r}")
    for i, (bs, ds) in enumerate(zip(B['situations'], D['situations'])):
        for j, (a, b) in enumerate(zip(bs['sentences'], ds['sentences'])):
            for f in ('en', 'ko', 'chunks', 'words'):
                if a.get(f) != b.get(f):
                    print(f"sent {i}.{j}.{f}: {a.get(f)!r} -> {b.get(f)!r}")
