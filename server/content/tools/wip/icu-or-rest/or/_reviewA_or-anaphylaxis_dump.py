"""A 검토 2단계(or-anaphylaxis) — 합친 파일을 단어·뉘앙스·문장으로 나눠 읽기 쉽게 출력. 읽기 전용."""
import sys, yaml, pathlib
from collections import Counter, defaultdict
H = pathlib.Path(__file__).resolve().parent
D = yaml.safe_load(open(H/'or-anaphylaxis.yaml')); B = yaml.safe_load(open(H/'base-or-anaphylaxis.yaml'))
W = {w['id']: w for w in D['words']}; BW = {w['id']: w for w in B['words']}
tagged = defaultdict(list)
for i, s in enumerate(D['situations']):
    for j, t in enumerate(s['sentences']):
        for w in t['words']: tagged[w].append(f'{i}.{j}')
mode = sys.argv[1]
if mode == 'words':
    for w in D['words']:
        b = BW.get(w['id'], {})
        ch = ' '.join(f"{k}:{b.get(k)}→{w[k]}" for k in ('en','ko','ipa','example') if b.get(k) != w.get(k))
        print(f"{w['id']} | {w['en']} {w['ipa']} | {w['ko']} | {w.get('tag')} | cue {w['cue']} | dE {w['distractorsEn']} | dK {w['distractorsKo']} | ch {w['chips']} - {w['decoyChips']} | ex {w['example']} / {w['exKo']} | {','.join(tagged[w['id']])}" + (f" | ◆{ch}" if ch else ''))
elif mode == 'nuance':
    a, z = map(int, sys.argv[2].split('-'))
    for i, s in enumerate(D['situations'][a:z+1], a):
        print(f"\n#### {i} {s['title']}")
        for t in s['nuance']:
            k = t['kind']; print(f"[{k}] words {t['words']}")
            for f, v in t.items():
                if f in ('kind','words'): continue
                if f == 'scenes':
                    for x in v: print('    ·', x)
                elif f == 'notes':
                    for a1, b1 in v.items(): print('    -', a1, '→', b1)
                else: print('   ', f, ':', v)
elif mode == 'sent':
    a, z = map(int, sys.argv[2].split('-'))
    for i, s in enumerate(D['situations'][a:z+1], a):
        print(f"\n#### {i} {s['title']}")
        for j, t in enumerate(s['sentences']):
            print(f"{i}.{j} {t['en']} | {t['ko']} | why: {t['why']} | dK {t['distractorsKo']} | decoy {t.get('decoy')} | blank {t.get('blank')} | tag {t.get('tag')} | words {t['words']} goal {t.get('goal')} | {' / '.join(t['chunks'])}")
        o = s['order']; print('ORDER', o['ko'], '| why', o['why'])
        for l in o['lines']: print('   ', l)
