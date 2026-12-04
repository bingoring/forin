"""A 검토(or-positioning) 모의 반영 — 읽기 전용(메모리에서만 바꾼다). 상황별 단어 수(V3)·뉘앙스 words(V15)·고아 단어·새 오답 길이·새 조각을 본다."""
import sys, pathlib, yaml, copy, itertools, collections, json
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import verify_lesson_content as V
D0 = yaml.safe_load(open(HERE / 'or-positioning.yaml'))

S = {  # 비KP: (en, words)
 '1.3': ("I'll place the safety strap above the knees — can you hold his leg?", ['w-strap', 'w-knee', 'w-leg', 'w-hold']),
 '3.3': ("I'll pad under his calves so his heels stay off the mattress.", ['w-pad', 'w-calf', 'w-heel', 'w-mattress']),
 '5.4': ("His muscles relax after he's induced, so let's check his pressure points.", ['w-induce', 'w-check', 'w-pressure', 'w-point']),
 '8.5': ("I'll make sure the axillary roll isn't pressing into his armpit.", ['w-axillary', 'w-roll', 'w-press']),
 '9.4': ("Let's make sure his arms are secured at his sides before we tilt.", ['w-arm', 'w-secure', 'w-tilt']),
 '10.3': ("He's a larger patient — let's get extra hands and the right supports before we position him.", ['w-support', 'w-position']),
 '10.4': ("Let's use the bariatric table so we can distribute his weight evenly.", ['w-bariatric', 'w-table', 'w-distribute', 'w-weight']),
 '15.4': ("Let's tell the surgeon his pressure is dropping.", ['w-pressure', 'w-drop']),
 '16.5': ("Once you give the okay, we'll lower his legs together.", ['w-lower', 'w-leg']),
 '17.5': ("If we lose the airway, we'll turn him supine on your call.", ['w-lose', 'w-airway', 'w-turn', 'w-supine']),
 '19.4': ("I just noticed the pressure on his arm.", ['w-notice', 'w-pressure', 'w-arm']),
 '20.3': ("He's got a possible spine injury — we log-roll as one unit on the count.", ['w-spine', 'w-injury', 'w-logroll', 'w-unit', 'w-count']),
 '20.5': ("We move only on the count to keep his spine in line.", ['w-move', 'w-count', 'w-spine', 'w-inline']),
}
TAGS = {'20.1': ['w-spine', 'w-inline'], '9.0': ['w-check', 'w-slip'], '9.5': ['w-check', 'w-secure', 'w-tilt']}
K = {
 '2.1': ("Palm up, with the arm in neutral alignment.", ['w-palm', 'w-arm', 'w-neutral', 'w-alignment']),
 '9.2': ("Watch his shoulders — he shouldn't slide toward the head.", ['w-watch', 'w-shoulder', 'w-slide']),
 '15.2': ("Do you want me to grab some fluids?", ['w-grab', 'w-fluid']),
 '16.2': ("I'm concerned about compartment syndrome — can we lower the legs?", ['w-concern', 'w-compartment', 'w-syndrome', 'w-lower', 'w-leg']),
 '17.2': ("Should we get ready to turn him supine if we lose the airway?", ['w-ready', 'w-turn', 'w-supine', 'w-lose', 'w-airway']),
 '20.2': ("Move only on the count.", ['w-move', 'w-count']),
}
NU = {(9, 'swap'): ['w-confirm', 'w-slip', 'w-tilt'], (15, 'swap'): ['w-grab', 'w-fluid', 'w-drop']}
NEWWORD = {'id': 'w-inline', 'en': 'in line'}

def run(label, with_k):
    D = copy.deepcopy(D0)
    D['words'].append(dict(NEWWORD))
    for i, s in enumerate(D['situations']):
        for j, t in enumerate(s['sentences']):
            k = f'{i}.{j}'
            if k in S: t['en'], t['words'] = S[k]
            if k in TAGS: t['words'] = TAGS[k]
            if with_k and k in K: t['en'], t['words'] = K[k]
        for n in s['nuance']:
            if (i, n['kind']) in NU: n['words'] = NU[(i, n['kind'])]
    Wd = {w['id']: w for w in D['words']}
    used = collections.Counter(); bad = []
    for i, s in enumerate(D['situations']):
        ids = {w for t in s['sentences'] for w in t['words']}
        for t in s['sentences']:
            for w in t['words']:
                if not V.word_appears(t['en'], Wd[w]['en']): bad.append(f'{i} WORD-MISS {w} in {t["en"]!r}')
        if len(ids) < 8: bad.append(f'{i} V3 only {len(ids)}')
        for n in s['nuance']:
            for w in n.get('words') or []:
                if w not in ids: bad.append(f'{i} V15 {n["kind"]} word {w} not in sentences')
        for w in ids: used[w] += 1
    orphan = [w for w in Wd if used[w] == 0]
    counts = [len({w for t in s['sentences'] for w in t['words']}) for s in D['situations']]
    print(f'[{label}] 문제 {bad if bad else "없음"} · 고아 {orphan} · 상황별 단어 수 {counts}')

run('K 전부 받음', True)
run('K 전부 유지', False)

print('\n## 새 오답·조각 길이·경로')
W = {w['id']: w for w in D0['words']}
NEW_DEN = {
 'w-check': ['chase', 'chuck'], 'w-slide': ['slice', 'stride'], 'w-displace': ['disgraced', 'dispersed'],
 'w-straight': ['strictly', 'slightly'], 'w-hang': ['hug', 'haul'], 'w-supine': ['supple', 'sublime'], 'w-drape': ['drip', 'scrape'],
 'w-knee': ['knot', 'niece'], 'w-snug': ['smug', 'snide'], 'w-tight': ['tidy', 'trite'], 'w-finger': ['fringe', 'figure'],
 'w-hold': ['fold', 'hoard'], 'w-abduct': ['adduct', 'induct'], 'w-board': ['beard', 'boar'], 'w-secure': ['seclude', 'sever'],
 'w-mattress': ['matrix', 'actress'], 'w-bony': ['bossy', 'phony'], 'w-move': ['prove', 'mope'], 'w-watch': ['match', 'wash'],
 'w-shift': ['sift', 'shove'], 'w-free': ['fresh', 'frail'], 'w-prone': ['proud', 'prime'], 'w-turn': ['burn', 'churn'],
 'w-flex': ['flick', 'fix'], 'w-rotate': ['relate', 'donate'], 'w-down': ['dull', 'damp'], 'w-bag': ['bug', 'badge'],
 'w-tilt': ['till', 'tint'], 'w-weight': ['height', 'freight'], 'w-pull': ['pool', 'poll'], 'w-call': ['coil', 'crawl'],
 'w-elbow': ['elder', 'eyebrow'], 'w-extend': ['expand', 'attend'], 'w-limb': ['lamb', 'lime'], 'w-document': ['dominate', 'decorate'],
 'w-blood': ['bloom', 'flood'], 'w-drop': ['drip', 'prop'], 'w-grab': ['grub', 'grade'], 'w-fluid': ['flurry', 'fluke'],
 'w-concern': ['conceited', 'concrete'], 'w-lower': ['cower', 'lure'], 'w-worry': ['wordy', 'weary'], 'w-lose': ['loose', 'lease'],
 'w-firm': ['fine', 'foamy'], 'w-lock': ['look', 'lack'], 'w-sedate': ['seated', 'sedentary'], 'w-sign': ['sigh', 'scene'],
 'w-notice': ['nodded', 'knotted'], 'w-heel': ['hill', 'hall'], 'w-pad': ['pat', 'pack'], 'w-reposition': ['repossess', 'reorganize'],
}
for wid, opts in NEW_DEN.items():
    en = W[wid]['en']
    fl = [o for o in opts if V.length_tell(en, o)]
    clash = [o for o in opts if o.lower() in {x['en'].lower() for x in D0['words']}]
    print(f"  {wid} {en!r} -> {opts}  {'LEN:'+str(fl) if fl else ''} {'BANK:'+str(clash) if clash else ''}")
NEW_DKO = {'w-case': ('수술 건', ['원인', '병실']), 'w-board': ('받침대', ['덮개', '쿠션']), 'w-line': ('라인(관)', ['붕대', '시트']),
           'w-roll': ('롤(굴리다)', ['패드(덧대다)', '띠(묶다)']), 'w-move': ('움직이다', ['멈추다', '고정하다']),
           'w-concern': ('우려하는', ['확신하는', '무시하는']), 'w-worry': ('걱정되는', ['안심되는', '확신하는']),
           'w-displace': ('이탈된', ['삽입된', '고정된']), 'w-count': ('구령(세다)', ['측정(재다)', '표시(적다)']),
           'w-shift': ('밀리다(움직이다)', ['고정되다(굳다)', '가라앉다(잠기다)']), 'w-support': ('지지하다(받침)', ['내려놓다(바닥)', '치료하다(약)']),
           'w-position': ('자세(자세를 잡다)', ['방향(방향을 틀다)', '간격(간격을 두다)']), 'w-brace': ('어깨 받침', ['덮개', '손잡이']),
           'w-inline': ('일직선으로', ['비스듬히', '차례대로'])}
for wid, (ko, opts) in NEW_DKO.items():
    fl = [o for o in opts if V.length_tell(ko, o)]
    print(f"  {wid} ko {ko!r} -> {opts} {'LEN:'+str(fl) if fl else ''}")
print('  w-inline en "in line" dEn [in time, in turn]:', [o for o in ['in time', 'in turn'] if V.length_tell('in line', o)])

NEW_DECOY = {'w-recheck': [['re', 'check'], ['ra', 'cheek']], 'w-prominence': [['prom', 'i', 'nence'], ['pram', 'nince']],
             'w-injury': [['in', 'ju', 'ry'], ['un', 'jary']], 'w-inline': [['in', 'line'], ['en', 'lane']],
             'w-notice': [['no', 'tice'], ['na', 'tissue']]}
BAD = V.OFFENSIVE_CHIPS | {'fool', 'oaf', 'troll', 'chick', 'nance', 'jerry', 'loser', 'idiot', 'pig', 'cow'}
for wid, (real, dec) in NEW_DECOY.items():
    target = ''.join(real); pieces = real + dec; alt = []
    for r in range(1, len(pieces) + 1):
        for combo in itertools.permutations(range(len(pieces)), r):
            if ''.join(pieces[i] for i in combo) == target and any(i >= len(real) for i in combo):
                alt.append([pieces[i] for i in combo])
    off = [d + f for d in dec for f in real if (d + f).lower() in BAD] + [f + d for d in dec for f in real if (f + d).lower() in BAD] + [d for d in dec if d in BAD]
    print(f"  decoy {wid} {dec}: alt={alt[:2]} offensive={off}")
print('  지금 decoy 가운데 목록에 없는 불쾌한 말(눈으로 찾음): w-prominence nance, w-injury jerry 확인:', [w['id'] for w in D0['words'] if set(w['decoyChips']) & {'nance', 'jerry', 'chick'}])
