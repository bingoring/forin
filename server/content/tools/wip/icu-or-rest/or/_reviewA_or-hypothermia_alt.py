"""A 검토(or-hypothermia) 대안 검증·모의 반영 — 읽기 전용. 대상 파일은 메모리에서만 고친다."""
import sys, re, copy, pathlib, itertools, collections, difflib, yaml
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import verify_lesson_content as V
D0 = yaml.safe_load(open(HERE / 'or-hypothermia.yaml'))
BAD = set(V.OFFENSIVE_CHIPS) | set("""chick dolt fart gay nerd nance jerry gin spit rat lover abuse hate hurt coven pot crap poo pee sex kill die dead
dumb fool idiot loser jerk pig cow hag twit git nob booze meth queer retard spaz bitch damn fat ugly stupid weed crack bang abort lick ginger choke cull
gook spic kike chink wop dago paki tranny shemale pussy boob boobs nipple horny sexy""".split())
def sent(D, k):
    i, j = map(int, k.split('.')); return D['situations'][i]['sentences'][j]
fail = 0
def chk(tag, ok, msg=''):
    global fail
    if not ok: fail += 1
    print(('OK  ' if ok else 'FAIL'), tag, msg)

print('## 1. 단어 — 새 distractorsEn / distractorsKo / ko / decoy / cue')
W = {w['id']: w for w in D0['words']}
NEW_DEN = {  # W1·W3·W4·W5·W6·W11 + §7 품사 대안
 'w-check': ['chase', 'chuck'], 'w-maximal': ['marginal', 'minimal'], 'w-maximize': ['minimized', 'memorized'],
 'w-backoff': ['pack off', 'kick off'], 'w-gounder': ['go over', 'go up'], 'w-gentle': ['jointly', 'evenly'],
 'w-need': ['kneel', 'heed'], 'w-monitor': ['mentor', 'mutter'], 'w-keep': ['peek', 'seep'], 'w-place': ['plead', 'glaze'],
 'w-cold': ['bold', 'calm'], 'w-fast': ['last', 'past'], 'w-setup': ['set down', 'sit up'], 'w-cover': ['hover', 'covet'],
 'w-add': ['ask', 'aid'], 'w-rightaway': ['far away', 'right way'], 'w-during': ['barring', 'daring'], 'w-surgery': ['surgeon', 'sorcery'],
 'w-long': ['lone', 'lung'], 'w-higher': ['tighter', 'lighter'], 'w-every': ['ever', 'very'], 'w-soon': ['once', 'spoon'],
 'w-close': ['clear', 'cloth'], 'w-begin': ['beckon', 'bargain'], 'w-first': ['worst', 'fist'], 'w-ready': ['steady', 'readily'],
 'w-child': ['chill', 'chime'], 'w-lose': ['lure', 'loosen'], 'w-adult': ['adage', 'idol'], 'w-early': ['nearly', 'yearly'],
 'w-closely': ['loosely', 'clearly'], 'w-small': ['smart', 'tall'], 'w-prone': ['proud', 'proven'], 'w-arrive': ['derive', 'arise'],
 'w-run': ['rub', 'ruin'], 'w-down': ['dawn', 'drown'], 'w-open': ['overt', 'oven'], 'w-abdomen': ['abode', 'acumen'],
 'w-major': ['meager', 'minor'], 'w-above': ['aboard', 'about'], 'w-degree': ['decree', 'debris'], 'w-lower': ['cower', 'lure'],
 'w-hit': ['hint', 'hid'], 'w-team': ['tram', 'term'], 'w-low': ['slow', 'loud'], 'w-increase': ['decrease', 'incise'],
 'w-high': ['shy', 'dry'], 'w-handle': ['dangle', 'tangle'], 'w-heart': ['hearth', 'harp'], 'w-climb': ['clamp', 'clip'],
 'w-trendv': ['tremble', 'tread'], 'w-exposed': ['expired', 'exploded'], 'w-uncover': ['discovered', 'recovered'],
 'w-trend': ['tent', 'trench'], 'w-appropriate': ['approximate', 'appreciable'], 'w-fluid': ['flute', 'flu'],
 'w-throughout': ['thereabout', 'thoroughly'], 'w-target': ['tartan', 'market'], 'w-shiver': ['shimmer', 'slither'],
 'w-medication': ['meditation', 'dedication'], 'w-saturation': ['situation', 'salutation'], 'w-despite': ['beside', 'respite'],
 'w-underlying': ['outlying', 'undermining'], 'w-arrest': ['unrest', 'errand'], 'w-sign': ['sigh', 'sine'], 'w-core': ['coarse', 'cord'],
 'w-blanket': ['bracket', 'basket'], 'w-overheat': ['overeat', 'overrate'],
}
NEW_EN = {'w-gentle': 'gently'}
NEW_KO = {'w-warmer': ('가온기', None), 'w-put': ('처하게 하다', ['벗어나게 하다', '알려 주다']), 'w-close': ('곁에', ['멀리', '밖에']),
          'w-gentle': ('부드럽게', ['거칠게', '재빨리']), 'w-start': ('시작하다', ['중단하다', '미루다']), 'w-trendv': ('추이를 보다', None),
          'w-backoff': ('늦추다', None), 'w-drop': ('떨어뜨리다(하강)', ['끌어올리다(상승)', '붙잡아 두다(정체)'])}
NEW_DECOY = {'w-irrigation': ['er', 'ge'], 'w-comfortable': ['cam', 'fert'], 'w-adult': ['e', 'dalt']}
NEW_CHIPS = {'w-gentle': [['gen', 'tly']]}
NEW_CUE = {
 'w-soon': '오래 기다리게 하지 않고 머지않아 — 환자에게 다시 오겠다고 할 때',
 'w-throughout': '수술이 시작될 때부터 끝날 때까지 한 번도 끊기지 않고',
 'w-early': '늦기 전에 앞당겨서 — 열을 잃기 시작하기 전부터',
 'w-first': '다른 일에 앞서 맨 처음 순서로 — 쓰기 전에 해 둘 일',
 'w-comfortable': '춥거나 아프지 않아 몸과 마음이 놓이는 상태 — 환자에게 해 주고 싶은 것',
 'w-close': '환자 옆을 떠나지 않고 손이 닿을 만큼 바짝 붙어서',
 'w-start': '일을 처음 손대어 출발하는 때, 또는 그렇게 출발하는 것',
 'w-handle': '환자를 손으로 만지고 들어 옮길 때 — 저체온 환자는 살살 해야 한다',
 'w-backoff': '하던 것을 한 단계 덜 세게 하도록 손을 뗄 때 — 가온이 지나칠 때',
 'w-demand': '몸이 더 많이 필요로 해서 채워야 하는 양 — 떨면 산소가 더 든다',
 'w-cardiac': '가슴 속에서 피를 뿜는 기관에 관한 — 정지·리듬 앞에 붙는 말',
 'w-surgeon': '수술을 직접 맡아 칼을 잡는 의사 — 세척액도 이 사람이 쓴다',
}
for wid, lst in NEW_DEN.items():
    en = NEW_EN.get(wid, W[wid]['en'])
    for o in lst:
        bad = o.lower() in BAD or any(t in BAD for t in o.lower().split())
        chk(f'dEn {wid} {o!r}', not V.length_tell(en, o) and not bad and o.lower() != en.lower(), 'len/offensive')
for wid, (ko, dko) in NEW_KO.items():
    for o in (dko or W[wid]['distractorsKo']):
        chk(f'dKo {wid} {ko!r}~{o!r}', not V.length_tell(ko, o))
for wid, dec in NEW_DECOY.items():
    chips = NEW_CHIPS.get(wid, W[wid]['chips'])
    real = [f for w in chips for f in w]
    target = NEW_EN.get(wid, W[wid]['en']).replace(' ', '').lower()
    alt = []
    pieces = real + dec
    for r in range(1, 6):
        for combo in itertools.permutations(pieces, r):
            if any(c in dec for c in combo) and ''.join(combo).lower() == target:
                alt.append(combo)
    off = [c for r in (1, 2, 3) for c in itertools.permutations(pieces, r)
           if any(x in dec for x in c) and ''.join(c).lower() in BAD]
    chk(f'decoy {wid} {dec}', not alt and not off and not (set(dec) & set(real)), f'alt={alt[:2]} off={off[:2]}')
wid = 'w-gentle'
chips = NEW_CHIPS[wid]; dec = W[wid]['decoyChips']
real = [f for w in chips for f in w]
alt = [c for r in range(1, 5) for c in itertools.permutations(real + dec, r) if any(x in dec for x in c) and ''.join(c) == 'gently']
chk('gently chips join', V.join_chips(chips) == 'gently' and not alt, f'decoys {dec} alt={alt}')
for wid, cue in NEW_CUE.items():
    ko = NEW_KO.get(wid, (W[wid]['ko'], None))[0]
    core = re.sub(r'\(.*?\)', '', ko).replace('~', '').strip()
    stems = {core[:2]} if len(core) >= 2 else {core}
    chk(f'cue {wid}', not any(s in cue for s in stems) and W[wid]['en'].lower() not in cue.lower(), f'ko={ko} cue={cue}')

print('\n## 2. 문장 대안 — V5·V8·V9·word_appears')
ALT = {  # key: (en, chunks, words, ko, kind)
 'K1 5.2': ("We'll work to keep you warm and comfortable during surgery.",
            ["We'll work to", "keep you", "warm and comfortable", "during surgery", "."],
            ['w-keep', 'w-warm', 'w-comfortable', 'w-during', 'w-surgery'], '수술하는 동안 따뜻하고 편안하시도록 계속 신경 쓸게요.'),
 'K2 12.2': ("Let's warm her before she goes under.", ["Let's", "warm her", "before she goes under", "."],
             ['w-warm', 'w-gounder'], '마취되기 전에 환자를 데웁시다.'),
 'K3 15.0': ("Her hypothermia may be impairing coagulation.", ["Her hypothermia", "may be impairing", "coagulation", "."],
             ['w-hypothermia', 'w-impair', 'w-coagulation'], '저체온 때문에 응고가 잘 안 되는 것일 수 있어요.'),
 'K4 19.2': ("I'll handle her gently — cold hearts are irritable.", ["I'll handle her", "gently", "— cold hearts are irritable", "."],
             ['w-handle', 'w-gentle', 'w-cold', 'w-heart', 'w-irritable'], '부드럽게 다룰게요 — 차가운 심장은 과민하니까요.'),
 'S1 5.3': ("Your temperature reads normal right now.", ["Your temperature", "reads normal", "right now", "."],
            ['w-temperature', 'w-normal'], '재 보니 지금 체온은 정상이에요.'),
 'S2 9.2': ("Let's pre-warm him early, while he's still awake.", ["Let's pre-warm him", "early,", "while he's still awake", "."],
            ['w-warm', 'w-early'], '아직 깨어 있을 때 일찍 미리 가온합시다.'),
 'S4 17.4': ("I'll watch his saturation closely and ask about medication.",
             ["I'll watch", "his saturation closely", "and ask", "about medication", "."],
             ['w-watch', 'w-saturation', 'w-closely', 'w-medication'], '산소포화도를 면밀히 보고 약물에 대해 물어볼게요.'),
 'S5 0.5': ("I'll flag it to the team if the trend keeps dropping.", ["I'll flag it", "to the team", "if", "the trend keeps dropping", "."], None, None),
 'S5 6.3': ("We should start warming her before we even begin.", ["We should start", "warming her", "before", "we even begin", "."], None, None),
 'S5 11.3': ("I'll keep monitoring until it stabilizes.", ["I'll keep monitoring", "until", "it stabilizes", "."], None, None),
 'R 0.1': ("I'll watch for any downward trend.", ["I'll watch", "for", "any downward trend", "."], None, None),
 'R 1.2': ("I'll set it to the appropriate temperature.", ["I'll set it", "to", "the appropriate temperature", "."], None, None),
 'R 2.1': ("Cold fluids drop the core temperature fast.", ["Cold fluids", "drop", "the core temperature", "fast", "."], None, None),
 'R 3.1': ("A warmer room reduces the patient's heat loss.", ["A warmer room", "reduces", "the patient's heat loss", "."], None, None),
 'R 5.0': ("Let me check your temperature before we go in.", ["Let me check", "your temperature", "before", "we go in", "."], None, None),
 'R 11.1': ("I'm escalating our warming measures.", ["I'm", "escalating", "our warming measures", "."], None, None),
 'R 12.2': ("Let's warm her before we go under.", ["Let's warm her", "before", "we go under", "."], None, None),
 'R 14.0': ("Our target is to keep her above 36 degrees.", ["Our target", "is", "to keep her", "above 36 degrees", "."], None, None),
 'R 18.1': ("Let's look for an underlying cause.", ["Let's look", "for", "an underlying cause", "."], None, None),
 'R 18.2': ("We may need advanced rewarming methods.", ["We", "may need", "advanced rewarming methods", "."], None, None),
 'R 19.0': ("She's at high risk for a hypothermic cardiac arrest.", ["She's", "at high risk", "for", "a hypothermic cardiac arrest", "."], None, None),
 'R 10.0': ("Let's warm all the blood products.", ["Let's", "warm", "all the blood products", "."], None, None),
 'R 12.0': ("Heat redistributes right after induction.", ["Heat", "redistributes", "right after induction", "."], None, None),
 'R 14.1': ("Normothermia lowers infection and bleeding risk.", ["Normothermia", "lowers", "infection and bleeding risk", "."], None, None),
 'R 0.2': ("Keeping her normothermic is the goal.", ["Keeping her normothermic", "is", "the goal", "."], None, None),
}
for k, (en, ch, words, ko) in ALT.items():
    key = k.split()[1]
    cur = sent(D0, key)
    if words is None:
        chk(f'{k} same en', cur['en'] == en, cur['en'])
        words = cur['words']
    ok5 = V.assembles_to(ch, en); m = V.meaningful_chunks(ch); need = V.min_chunks_for(en); dang = V.dangling_chunks(ch)
    wa = [w for w in words if not V.word_appears(en, NEW_EN.get(w, W[w]['en']))]
    chk(f'{k} V5/V8/V9/words', ok5 and m >= need and not dang and not wa, f'V5={ok5} chunks={m}/{need} dangling={dang} missing={wa} :: {" / ".join(ch)}')

print('\n## 3. 모의 반영 — V3·V15·고아·example')
def mock(acceptK):
    D = copy.deepcopy(D0)
    WW = {w['id']: w for w in D['words']}
    for wid, en in NEW_EN.items(): WW[wid]['en'] = en
    sent(D, '3.1')['words'] = [w for w in sent(D, '3.1')['words'] if w != 'w-warmer']  # W8
    for k, (en, ch, words, ko) in ALT.items():
        tag, key = k.split()
        if tag.startswith('K') and not acceptK: continue
        if tag in ('R',): continue
        s = sent(D, key); s['en'] = en; s['chunks'] = ch
        if words: s['words'] = words
    # example 옮김: 바뀐 문장을 example로 쓰던 단어
    ens = {s['en'] for st in D['situations'] for s in st['sentences']}
    moved = []
    for w in D['words']:
        ex = w.get('example', '')
        if ex not in ens or not V.word_appears(ex, w['en']):
            cands = [s['en'] for st in D['situations'] for s in st['sentences'] if w['id'] in s['words']]
            moved.append((w['id'], ex, cands[:2]))
    used = collections.Counter(w for st in D['situations'] for s in st['sentences'] for w in s['words'])
    orphan = [w for w in WW if not used[w]]
    counts = []; v15 = []
    for i, st in enumerate(D['situations']):
        sw = {w for s in st['sentences'] for w in s['words']}
        counts.append(len(sw))
        for n in st['nuance']:
            for w in n.get('words', []):
                if w not in sw: v15.append((i, n['kind'], w))
        for s in st['sentences']:
            for w in s['words']:
                if not V.word_appears(s['en'], WW[w]['en']): v15.append((i, 'SENTWORD', s['en'], w))
    return counts, v15, orphan, moved
for acc in (True, False):
    counts, v15, orphan, moved = mock(acc)
    print(f'K {"모두 받음" if acc else "모두 유지"}: counts={counts} min={min(counts)}')
    chk(f'  V3/V15/orphan K={acc}', min(counts) >= 8 and not v15 and not orphan, f'v15={v15} orphan={orphan}')
    for m in moved: print('   example 옮김:', m)

print('\n## 4. 같은 ko(고친 뒤)')
ko = collections.defaultdict(list)
for w in D0['words']:
    k = NEW_KO.get(w['id'], (w['ko'], None))[0]
    for part in re.split(r'[()/]', k):
        p = part.strip()
        if p: ko[p].append(w['id'])
for k, v in ko.items():
    if len(set(v)) > 1: print('  같은 ko', k, sorted(set(v)))

print('\n## 5. slider 새 scale')
SL = {
 3: (["Could we raise the room temperature a bit?", "Let's crank the heat way up for her.", "Turn the thermostat all the way up and leave it."], 0,
     "Could we raise the room temperature a bit before she comes in?", ['w-raise', 'w-temperature', 'w-bit']),
 10: (["Should we maybe warm the blood at some point?", "I'm running the blood through the warmer now.", "Nobody hangs a unit unless I've warmed it myself."], 1,
      "I'm running the blood through the warmer now.", ['w-blood', 'w-warmer', 'w-run']),
 2: (["Can we warm this bag before it goes in?", "This bag has to go through the warmer first.", "Hold this bag until it's through the warmer."], 0,
     "Can we warm this bag before it goes in?", ['w-fluid', 'w-warm', 'w-infuse']),
 13: (["Can we cover what's not needed?", "We need to cover her up right now.", "Cover everything now or she'll keep losing heat."], 0,
      "Can we cover what's not needed?", ['w-cover', 'w-exposed', 'w-area']),
 12: (["Would it be okay to warm her before induction?", "Can we pre-warm her before induction?", "I'm starting her pre-warming now, before induction."], 2,
      "I'm starting her pre-warming now, before induction.", ['w-warm', 'w-induction', 'w-redistribute']),
}
pos = collections.Counter(); longest = 0
for i, st in enumerate(D0['situations']):
    for n in st['nuance']:
        if n['kind'] != 'slider': continue
        sc, at = (SL[i][0], SL[i][1]) if i in SL else (n['scale'], n['answerAt'])
        pos[at] += 1
        if len(sc[at]) >= max(len(x) for x in sc) and len({len(x) for x in sc}) > 1: longest += 1
        if i in SL:
            ex, words = SL[i][2], SL[i][3]
            wa = [w for w in words if not V.word_appears(ex, W[w]['en'])]
            sims = [(s['en'], round(difflib.SequenceMatcher(None, o.lower(), s['en'].lower()).ratio(), 2))
                    for o in sc if o != sc[at] for s in st['sentences']]
            hi = [x for x in sims if x[1] >= 0.72]
            print(f'  slider {i}: words missing in example {wa}; wrong≈sentence {hi}')
print('  answerAt 분포(고친 뒤)', dict(pos), ' 정답이 가장 긴 것', longest, '/21')
print('\nFAIL', fail)
