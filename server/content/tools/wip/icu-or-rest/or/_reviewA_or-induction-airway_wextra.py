"""A 검토(or-induction-airway) 단어 추가 확인 — 읽기 전용: 같은 ko·같은 en, cue가 ko 어간을 되풀이, 불쾌 조각, 뜻이 다른 태그 후보."""
import sys, re, pathlib, itertools, collections, yaml
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import verify_lesson_content as V
D = yaml.safe_load(open(HERE / 'or-induction-airway.yaml'))
W = {w['id']: w for w in D['words']}
print('## 같은 en / 같은 ko(괄호 뺀 핵심)')
en = collections.defaultdict(list); ko = collections.defaultdict(list)
for w in D['words']:
    en[w['en'].lower()].append(w['id'])
    for part in re.split(r'[()/]', w['ko']):
        p = part.strip()
        if p: ko[p].append(w['id'])
for k, v in en.items():
    if len(v) > 1: print('  EN', k, v)
for k, v in ko.items():
    if len(set(v)) > 1: print('  KO', k, sorted(set(v)))
# dKo가 다른 단어의 ko와 같음
allko = {k for k in ko}
for w in D['words']:
    for d in w['distractorsKo']:
        if d in allko and W.get(ko[d][0], {}).get('id') != w['id']:
            print('  dKo=other ko', w['id'], d, ko[d])
print('## cue가 ko 어간(2자)을 되풀이')
for w in D['words']:
    core = re.sub(r'\(.*?\)', '', w['ko']).replace('~', '').strip()
    stem = core[:2] if len(core) >= 2 else core
    if stem and stem in w['cue']:
        print(f"  {w['id']} ko={w['ko']} | {w['cue']}")
print('## 불쾌·민감 조각(확장 목록)')
BAD = set(V.OFFENSIVE_CHIPS) | {'chick','dolt','fart','gay','nerd','rim','spit','nance','jerry','dumb','fool','oaf','idiot','loser','jerk','pig','cow','hag','twit','git','nob','arse','ass','butt','crap','poo','pee','sex','gin','booze','kill','die','dead','hate','abuse','lover','coven','hurt','meth','cock','dick','tit','fag','homo','queer','retard','spaz','slut','whore','bitch','damn','hell','piss','shit','fat','ugly','stupid','weed','pot','crack','rat'}
for w in D['words']:
    real = [f for word in w['chips'] for f in word]
    for d in w['decoyChips'] + w['distractorsEn']:
        if d.lower() in BAD or any(b == d.lower() for b in BAD):
            print('  ITEM', w['id'], repr(d))
    pieces = real + list(w['decoyChips'])
    for r in (2, 3):
        for combo in itertools.permutations(pieces, r):
            s = ''.join(combo).lower()
            if s in BAD and any(c in w['decoyChips'] for c in combo):
                print('  COMBO', w['id'], combo)
