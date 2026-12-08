"""A 검토(or-esu-grounding) 뉘앙스 간략 덤프 — 읽기 전용."""
import yaml, pathlib
HERE = pathlib.Path(__file__).resolve().parent
D = yaml.safe_load(open(HERE / 'or-esu-grounding.yaml'))
for i, s in enumerate(D['situations']):
    print(f"=== {i} {s['title']}")
    for n in s['nuance']:
        k = n['kind']
        if k == 'slider':
            print(f"  [slider] words={n['words']} answerAt={n['answerAt']}")
            print(f"    cue: {n['cue']}")
            for j, x in enumerate(n['scale']):
                print(f"    {'*' if j==n['answerAt'] else ' '}[{j}] {x}")
            print(f"    why: {n['why']}")
            print(f"    ex: {n.get('example')} / {n.get('exKo')}")
        elif k == 'context':
            print(f"  [context] word={n['word']} ko={n['ko']} words={n['words']}")
            for sc in n['scenes']:
                print(f"    {'OK ' if sc['ok'] else 'BAD'} ({sc['who']}, {sc.get('icon')}) {sc['en']}" + ('' if sc['ok'] else f"\n        fix: {sc.get('fix')}"))
            print(f"    why: {n['why']}")
        elif k == 'swap':
            b = n['before']
            print(f"  [swap] who={n['who']} icon={n.get('icon')} words={n['words']}")
            print(f"    before: {b!r}")
            for o in n['options']:
                print(f"    {'*' if o==n['answer'] else ' '} {b[0]}{o}{b[2]}  — {n['notes'].get(o)}")
            print(f"    ko: {n.get('ko')}")
            print(f"    why: {n['why']}")
        else:
            print('  OTHER', n)
