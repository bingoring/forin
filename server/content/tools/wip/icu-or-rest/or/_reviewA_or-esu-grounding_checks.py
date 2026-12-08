"""A 검토(or-esu-grounding) 기계적 전수 확인 — 읽기 전용. 사용: python3 _reviewA_or-esu-grounding_checks.py"""
import sys, re, json, pathlib, itertools, difflib, collections, yaml
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))  # tools/
import verify_lesson_content as V

D = yaml.safe_load(open(HERE / 'or-esu-grounding.yaml'))
IN = json.load(open(HERE / 'in-or-esu-grounding.json'))
KP = {k for s in IN['situations'] for k in s['keyPhrases']}
W = {w['id']: w for w in D['words']}

print('## A. 단어')
EXTRA_BAD = {'nance','jerry','dyke','fag','homo','spaz','tard','gook','chink','jap','paki','wop','kike','coon','spic','slut','whore','tit','cock','dick','cum','ass','piss','crap','shit','fuck','bitch','damn','hell','sex','porn','nude','rape','kill','true','false','yes','no','on','off','null','fool', 'oaf', 'troll', 'chick', 'swear', 'idiot', 'dumb', 'loser', 'jerk', 'pork', 'hag', 'pig', 'cow', 'git', 'twit', 'nob', 'arse'}
for w in D['words']:
    en, ko = w['en'], w['ko']
    real = [f for word in w['chips'] for f in word]
    pieces = real + list(w['decoyChips'])
    target = en.replace(' ', '')
    # 다른 경로로 정답 만들기: 조각(정답+decoy, 각 한 번) 순서 조합 중 decoy를 하나라도 쓰고 정답이 되는 것
    alt = []
    for r in range(1, min(len(pieces), 5) + 1):
        for combo in itertools.permutations(range(len(pieces)), r):
            s = ''.join(pieces[i] for i in combo)
            if s == target and any(i >= len(real) for i in combo):
                alt.append([pieces[i] for i in combo])
    if alt:
        print(f"  ALT-PATH {w['id']}: {alt[:3]}")
    for d in w['decoyChips']:
        if d.lower().strip('-') in V.OFFENSIVE_CHIPS | EXTRA_BAD:
            print(f"  DECOY-WORD {w['id']}: decoy {d!r}")
        for f in real:
            for s in (d + f, f + d):
                if s.lower().strip('-') in V.OFFENSIVE_CHIPS | EXTRA_BAD:
                    print(f"  DECOY-COMBO {w['id']}: {s!r}")
    for o in w['distractorsEn']:
        if o.lower() in EXTRA_BAD:
            print(f"  dEn-WORD {w['id']}: {o!r}")
        if V.length_tell(en, o):
            print(f"  LEN dEn {w['id']}: {en!r} vs {o!r}")
    for o in w['distractorsKo']:
        if V.length_tell(ko, o):
            print(f"  LEN dKo {w['id']}: {ko!r} vs {o!r}")
    core = re.sub(r'\(.*?\)', '', ko).strip()
    if core and core in w['cue']:
        print(f"  CUE-KO {w['id']}: ko {core!r} in cue: {w['cue']}")
    # 예문에 단어가 있나
    if not V.word_appears(w['example'], en):
        print(f"  EX-MISS {w['id']}: {en!r} not in example {w['example']!r}")

print('\n## B. 문장 chunks·blank')
for i, s in enumerate(D['situations']):
    for j, t in enumerate(s['sentences']):
        en, ch = t['en'], t['chunks']
        flags = []
        if not V.assembles_to(ch, en): flags.append('V5')
        if V.meaningful_chunks(ch) < V.min_chunks_for(en): flags.append('V8')
        if V.dangling_chunks(ch): flags.append(f"V9{V.dangling_chunks(ch)}")
        bl = t.get('blank') or {}
        opts = [o['en'] if isinstance(o, dict) else o for o in bl.get('options', [])]
        for o in opts:
            if o != bl.get('answer') and V.length_tell(bl.get('answer', ''), o):
                flags.append(f"blankLEN:{o}")
        for o in t.get('distractorsKo') or []:
            if V.length_tell(t['ko'], o):
                flags.append(f"dKoLEN:{o}")
        for wid in t['words']:
            if not V.word_appears(en, W[wid]['en']):
                flags.append(f"WORD-MISS:{wid}")
        print(f"{i}.{j} {'KP' if en in KP else '  '} {' / '.join(ch)}  {flags if flags else ''}")

print('\n## C. 뉘앙스 분포·context word·자기모순')
sl = collections.Counter(); bad = collections.Counter(); sw = collections.Counter()
sents = [(f"{i}.{j}", t['en']) for i, s in enumerate(D['situations']) for j, t in enumerate(s['sentences'])]
def near(x):
    out = []
    for k, e in sents:
        r = difflib.SequenceMatcher(None, x.lower(), e.lower()).ratio()
        if r >= 0.72:
            out.append((k, round(r, 2), e))
    return out
for i, s in enumerate(D['situations']):
    for n in s['nuance']:
        if n['kind'] == 'slider':
            sl[n['answerAt']] += 1
            for j, x in enumerate(n['scale']):
                if j != n['answerAt'] and near(x):
                    print(f"  slider[{i}] WRONG[{j}] {x!r} ~ {near(x)}")
        elif n['kind'] == 'context':
            for j, sc in enumerate(n['scenes']):
                if not sc['ok']:
                    bad[j] += 1
                if not V.word_appears(sc['en'], n['word']):
                    print(f"  context[{i}] word {n['word']!r} not in scene {j}: {sc['en']!r}")
        elif n['kind'] == 'swap':
            sw[n['options'].index(n['answer'])] += 1
            if n['before'][1] not in n['options'] or n['before'][1] == n['answer']:
                print(f"  swap[{i}] before not a wrong option")
            for o in n['options']:
                if o != n['answer'] and near(o):
                    print(f"  swap[{i}] WRONG {o!r} ~ {near(o)}")
            if not any(V.word_appears(n['answer'], W[w]['en']) for w in n['words']):
                print(f"  swap[{i}] answer has none of its words")
print('  slider answerAt:', dict(sorted(sl.items())), ' context bad-scene idx:', dict(sorted(bad.items())), ' swap answer idx:', dict(sorted(sw.items())))

print('\n## D. 단어 쓰임(상황별 개수·고아)')
used = collections.Counter()
for i, s in enumerate(D['situations']):
    ids = {w for t in s['sentences'] for w in t['words']}
    for w in ids: used[w] += 1
    print(f"  {i}: {len(ids)} words")
print('  orphan:', [w for w in W if used[w] == 0])

print('\n## E. swap before+option 이어 읽기')
for i, s in enumerate(D['situations']):
    for n in s['nuance']:
        if n['kind'] == 'swap':
            b0, b1, b2 = n['before']
            for o in n['options']:
                mark = 'ANS' if o == n['answer'] else '   '
                print(f"  swap[{i}] {mark} {b0}{o}{b2}")

print('\n## F. 역할 단어가 든 문장(anesthesia/surgeon/magnet/ICD/oxygen/bipolar/holster/nozzle/suction/setting)')
pat = re.compile(r"anesthesia|surgeon|magnet|ICD|oxygen|bipolar|holster|nozzle|suction|setting|extinguisher|consult|programming|suspend|disable", re.I)
for i, s in enumerate(D['situations']):
    for j, t in enumerate(s['sentences']):
        if pat.search(t['en']):
            print(f"  {i}.{j} {'KP' if t['en'] in KP else '  '} {t['en']}")
    for n in s['nuance']:
        txt = json.dumps(n, ensure_ascii=False)
        for m in set(x.lower() for x in pat.findall(txt)):
            pass
    o = s['order']
    for l in o['lines']:
        if pat.search(l['en']):
            print(f"  order[{i}] {l['en']}")
