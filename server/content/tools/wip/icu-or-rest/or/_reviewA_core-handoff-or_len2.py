import sys, yaml, json, itertools
sys.path.insert(0, '/Users/ywyeom/private/forin/.claude/worktrees/charming-maxwell-cf577d/server/content/tools')
import verify_lesson_content as v
d = yaml.safe_load(open('core-handoff-or.yaml'))
W = {w['id']: w for w in d['words']}
# (answer, [options]) — new answers where ko/en changes
cases = {
 'W2 response ko': ('치료 반응', ['원인', '위험']),
 'W4 bleeding ko': ('출혈', ['응고', '부종']),
 'W4 bleeding en': ('bleeding', ['breeding', 'blending']),
 'W11 take ko': ('(인계를) 맡다', ['(인계를) 거절하다', '(인계를) 미루다']),
 'W11 log ko': ('장부에 적다', ['읽어 주다', '서명하다']),
 'W12 report ko': ('보고(하다)', ['환자 명단', '근무 일정']),
 'W13 mark ko': ('표시(하다)', ['지우다', '소독하다']),
 'W14 file en': ('on file', ['on hold', 'on call']),
 'W14 file ko': ('기록에 올라 있는', ['기록에서 빠진', '결과를 기다리는']),
 'W15 sure en': ('make sure', ['make sense', 'make way']),
 'W15 sure ko': ('확실히 하다', ['짐작하다', '미루다']),
 'give en': ('give', ['live', 'dive']),
 'sure en(no W15)': ('sure', ['sour', 'pure']),
 'handoff en': ('handoff', ['handout', 'standoff']),
}
P = json.load(open('_reviewA_core-handoff-or_proposals.json'))
for k, (f, vals) in P.items():
    w = W[k.strip()]
    cases[f'{k.strip()} {f}'] = (w['ko'] if f == 'distractorsKo' else w['en'], vals)
bad = 0
for k, (a, opts) in cases.items():
    for o in opts:
        if v.length_tell(a, o):
            bad += 1; print('LEN', k, a, o)
print('length_tell fails:', bad, 'of', sum(len(o) for _, o in cases.values()))
# alternate assembly: can decoys + answer chips assemble the answer en (case-insens, no hyphen) using >=1 decoy?
alt = 0
for w in d['words']:
    target = w['en'].replace(' ', '').lower()
    chips = [c for wd in w['chips'] for c in wd]
    dec = list(w.get('decoyChips', []))
    pool = chips + dec
    n = len(chips)
    for r in range(1, min(len(pool), n + 2) + 1):
        for combo in itertools.permutations(range(len(pool)), r):
            if not any(i >= len(chips) for i in combo):
                continue
            s = ''.join(pool[i] for i in combo).lower()
            if s == target:
                alt += 1; print('ALT', w['id'], [pool[i] for i in combo])
print('alternate assemblies using a decoy:', alt)
# near-same ko
pairs = [('w-med', 'w-drug'), ('w-discrepancy', 'w-mismatch'), ('w-info', 'w-information'), ('w-bp', 'w-pressure'), ('w-receive', 'w-take'), ('w-log', 'w-chart')]
for a, b in pairs:
    print(a, W[a]['ko'], W[a]['distractorsKo'], '|', b, W[b]['ko'], W[b]['distractorsKo'])
# chip splits
for w in d['words']:
    print('CHIPS', w['id'], w['en'], w['chips'])
