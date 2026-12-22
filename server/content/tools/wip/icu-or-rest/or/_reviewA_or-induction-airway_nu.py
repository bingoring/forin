"""A 검토(or-induction-airway) 뉘앙스 간추려 보기 — 읽기 전용. 사용: python3 _reviewA_or-induction-airway_nu.py [slider|context|swap]"""
import sys, pathlib, yaml
HERE = pathlib.Path(__file__).resolve().parent
D = yaml.safe_load(open(HERE / 'or-induction-airway.yaml'))
k = sys.argv[1]
for i, s in enumerate(D['situations']):
    for n in s.get('nuance', []):
        if n['kind'] != k:
            continue
        if k == 'slider':
            print(f"[{i}] words={n['words']} ans={n['answerAt']}\n  cue: {n['cue']}")
            for j, x in enumerate(n['scale']):
                print(f"   {'*' if j == n['answerAt'] else ' '}{j} {x}")
            print(f"  why: {n['why']}\n  ex: {n.get('example')} / {n.get('exKo')}")
        elif k == 'context':
            print(f"[{i}] word={n['word']!r} ko={n['ko']} words={n['words']}")
            for j, sc in enumerate(n['scenes']):
                print(f"   {j} {'OK ' if sc['ok'] else 'BAD'} ({sc['who']}/{sc['icon']}) {sc['en']}" + (f"\n       fix: {sc['fix']}" if 'fix' in sc else ''))
            print(f"  why: {n['why']}")
        else:
            print(f"[{i}] who={n['who']} words={n['words']}\n  before={n['before']}\n  ko: {n['ko']}")
            for o in n['options']:
                print(f"   {'*' if o == n['answer'] else ' '} {o}  -- {n['notes'][o]}")
            print(f"  why: {n['why']}")
