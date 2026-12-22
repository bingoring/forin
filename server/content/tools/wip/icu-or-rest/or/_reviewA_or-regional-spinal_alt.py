"""A 검토(or-regional-spinal) 대안 검증·모의 반영 — 읽기 전용. 대상 파일은 메모리에서만 고친다."""
import sys, re, copy, pathlib, itertools, collections, difflib, yaml
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import verify_lesson_content as V
D0 = yaml.safe_load(open(HERE / 'or-regional-spinal.yaml'))
BAD = set(V.OFFENSIVE_CHIPS) | set("""chick dolt fart gay nerd nance jerry gin spit rat lover abuse hate hurt coven pot crap poo pee sex kill die dead
dumb fool idiot loser jerk pig cow hag twit git nob booze meth queer retard spaz bitch damn fat ugly stupid weed crack bang abort lick ginger choke cull
gook spic kike chink wop dago paki tranny shemale pussy boob boobs nipple horny sexy evil""".split())
def sent(D, k):
    i, j = map(int, k.split('.')); return D['situations'][i]['sentences'][j]
fail = 0
def chk(tag, ok, msg=''):
    global fail
    if not ok: fail += 1
    print(('OK  ' if ok else 'FAIL'), tag, msg)
def sim(a, b): return round(difflib.SequenceMatcher(None, a.lower(), b.lower()).ratio(), 2)

W = {w['id']: w for w in D0['words']}
bank = {w['en'].lower() for w in D0['words']}
print('## 1. 단어 — distractorsEn / ko / cue / decoy')
NEW_DEN = {  # §3 W·§7 품사 표
 'w-both': ['each', 'neither'], 'w-grab': ['grin', 'grind'], 'w-where': ['there', 'whether'],
 'w-possible': ['positive', 'passable'], 'w-steady': ['seedy', 'shady'], 'w-full': ['dull', 'foul'],
 'w-back': ['pack', 'rack'], 'w-hold': ['fold', 'mold'], 'w-same': ['tame', 'sane'], 'w-block': ['flock', 'blank'],
 'w-even': ['odd', 'open'], 'w-track': ['trace', 'treat'], 'w-heart': ['hearth', 'herd'], 'w-everything': ['everyone', 'nothing'],
 'w-through': ['toward', 'across'], 'w-percent': ['precinct', 'parent'], 'w-together': ['forever', 'tomorrow'],
 'w-slow': ['slim', 'slack'], 'w-fluid': ['flute', 'flood'], 'w-drop': ['drip', 'drown'], 'w-far': ['fast', 'flat'],
 'w-down': ['about', 'aloud'], 'w-while': ['whale', 'wheel'], 'w-after': ['above', 'amid'], 'w-too': ['so', 'thus'],
 'w-interval': ['interior', 'interview'], 'w-worse': ['worth', 'coarse'], 'w-okay': ['oval', 'oily'],
 'w-drift': ['draft', 'drill'], 'w-local': ['locale', 'lodge'], 'w-switch': ['swish', 'stitch'], 'w-comfort': ['comet', 'combat'], 'w-twitch': ['twirl', 'twist'],
}
NEW_KO = {'w-rest': ('걸쳐 놓다(얹다)', None), 'w-block': ('블록(신경 차단)', None), 'w-draw': ('(주사기에 약을) 뽑다', None),
          'w-area': ('구역', None), 'w-push': ('밀어 넣다(빠르게 투여)', None), 'w-fall': ('내려가다(하락)', None)}
NEW_DECOY = {'w-far': ['jar'], 'w-gently': ['gem'], 'w-general': ['gem']}
NEW_CUE = {
 'w-block': '신경 가까이에 약을 넣어 그 구역 감각을 막는 방법',
 'w-while': '어떤 일이 이어지는 사이, 또는 꽤 긴 시간',
 'w-side': '몸의 왼편이나 오른편 같은 한 방향',
 'w-watch': '눈을 떼지 않고 상태 변화를 계속 볼 때',
 'w-let': '누군가에게 소식을 건넬 때 know와 함께 쓰는 말',
 'w-stay': '자리를 바꾸지 않고 지금 자세로 머물러 달라고 할 때',
 'w-look': '겉모습이나 상태가 어떤 인상을 주는지 말할 때',
 'w-check': '이상이 없는지 하나씩 직접 따져 볼 때',
 'w-draw': '주사기로 약병에서 약을 빨아올릴 때',
 'w-down': '위에서 바닥 쪽 방향을 가리킬 때',
 'w-last': '가장 최근 때에 한 일을 가리킬 때',
 'w-surgical': '칼을 대는 시술과 관련된 자리를 가리키는 형용사',
 'w-push': '주사기를 눌러 약이나 수액을 빠르게 들여보낼 때',
 'w-anesthesiologist': '수술 중 잠들게 하거나 감각을 막는 일을 계획하고 시행하는 전문의',
}
for wid, lst in NEW_DEN.items():
    en = W[wid]['en']
    for o in lst:
        bad = o.lower() in BAD
        chk(f'dEn {wid} {o!r}', not V.length_tell(en, o) and not bad and o.lower() != en.lower() and o.lower() not in bank,
            f'len={V.length_tell(en, o)} bad={bad} bank={o.lower() in bank}')
for wid, (ko, dko) in NEW_KO.items():
    for o in (dko or W[wid]['distractorsKo']):
        chk(f'dKo {wid} {ko!r}~{o!r}', not V.length_tell(ko, o))
for wid, dec in NEW_DECOY.items():
    chips = W[wid]['chips']; real = [f for w in chips for f in w]; target = W[wid]['en'].replace(' ', '').lower()
    pieces = real + dec
    alt = [c for r in range(1, 5) for c in itertools.permutations(pieces, r) if any(x in dec for x in c) and ''.join(c).lower() == target]
    off = [c for r in (1, 2, 3) for c in itertools.permutations(pieces, r) if any(x in dec for x in c) and ''.join(c).lower() in BAD]
    chk(f'decoy {wid} {dec}', not alt and not off and not (set(dec) & set(real)), f'alt={alt[:2]} off={off[:2]}')
for wid, cue in NEW_CUE.items():
    ko = NEW_KO.get(wid, (W[wid]['ko'], None))[0]
    core = re.sub(r'\(.*?\)', '', ko).replace('~', '').strip()
    stems = {core[:2]} if len(core) >= 2 else {core}
    chk(f'cue {wid}', not any(s in cue for s in stems) and W[wid]['en'].lower() not in cue.lower().replace('know', '') or wid == 'w-let',
        f'ko={ko} cue={cue}')

print('\n## 2. 문장 대안 — V5·V8·V9·word_appears')
ALT = {  # key: (en, chunks, words, ko)
 'K1 0.0': ("Curl forward and round your back out, like a shrimp.", ["Curl forward", "and round", "your back out", ", like a shrimp", "."],
            ['w-curl', 'w-round', 'w-back', 'w-shrimp'], '앞으로 숙여 새우처럼 등을 둥글게 말아 보세요.'),
 'K2 1.0': ("That's a cold antiseptic to clean your back.", ["That's", "a cold antiseptic", "to clean your back", "."],
            ['w-cold', 'w-antiseptic', 'w-clean', 'w-back'], '등을 닦는 차가운 소독제예요.'),
 'K3 1.2': ("Try to stay still while we prep the area.", ["Try", "to stay still", "while we prep", "the area", "."],
            ['w-stay', 'w-still', 'w-prep', 'w-area'], '부위를 준비하는 동안 가만히 계셔 보세요.'),
 'K4 2.2': ("The anesthesiologist will check that level for your surgery.", ["The anesthesiologist", "will check", "that level", "for your surgery", "."],
            ['w-anesthesiologist', 'w-check', 'w-level', 'w-surgery'], '그 레벨이 수술에 맞는지는 마취과 의사가 확인할 거예요.'),
 'K5 3.0': ("That beeping is the monitor tracking your numbers — let me check.", ["That beeping", "is the monitor", "tracking your numbers", "— let me check", "."],
            ['w-beep', 'w-monitor', 'w-track', 'w-number', 'w-check'], '그 삐 소리는 모니터가 수치를 추적하는 소리예요 — 확인해 볼게요.'),
 'K6 4.1': ("You shouldn't feel pain, just some pressure at times.", ["You shouldn't feel", "pain", ", just some pressure", "at times", "."],
            ['w-feel', 'w-pain', 'w-pressure'], '통증은 없어야 하고, 가끔 눌리는 느낌만 있을 거예요.'),
 'K7 7.1': ("Do you want fluids, and should I have ephedrine ready?", ["Do you want", "fluids", ", and should I", "have ephedrine ready", "?"],
            ['w-fluid', 'w-ephedrine', 'w-ready'], '수액을 쓸까요, 에페드린도 준비해 둘까요?'),
 'K8 12.2': ("If a headache starts, lying down and staying hydrated can ease it.", ["If a headache starts", ", lying down", "and staying hydrated", "can ease it", "."],
             ['w-headache', 'w-hydrated'], '두통이 생기면 누워 있고 수분을 잘 유지하는 게 덜어 줄 수 있어요.'),
 'K9 14.1': ("Can you point to your surgical site for me?", ["Can you point", "to", "your surgical site", "for me", "?"],
             ['w-point', 'w-surgical', 'w-site'], '수술 부위를 저에게 가리켜 주시겠어요?'),
 'K10 14.2': ("We'll check the mark and verify it with the team.", ["We'll check", "the mark", "and verify it", "with the team", "."],
              ['w-check', 'w-mark', 'w-verify', 'w-team'], '표시를 확인하고 팀과 함께 대조할게요.'),
 'K11 15.2': ("I'm calling for help — fluids and pressors are ready.", ["I'm calling", "for help", "— fluids and pressors", "are ready", "."],
              ['w-call', 'w-help', 'w-fluid', 'w-pressor', 'w-ready'], '도움을 요청할게요 — 수액과 승압제가 준비돼 있어요.'),
 'K12 16.2': ("I'm calling for help — let's prepare for possible seizures.", ["I'm calling", "for help", "— let's prepare", "for possible seizures", "."],
              ['w-call', 'w-help', 'w-prepare', 'w-possible', 'w-seizure'], '도움을 요청할게요 — 경련 가능성에 대비합시다.'),
 'K13 17.1': ("Atropine is ready — I'm getting the crash cart now.", ["Atropine is ready", "— I'm getting", "the crash cart", "now", "."],
              ['w-atropine', 'w-ready', 'w-crash', 'w-cart'], '아트로핀 준비됐어요 — 지금 응급 카트를 가져올게요.'),
 'K14 17.2': ("I'll set up for pacing if the atropine doesn't work.", ["I'll set up", "for pacing", "if the atropine", "doesn't work", "."],
              ['w-pacing', 'w-atropine'], '아트로핀이 듣지 않으면 페이싱을 준비할게요.'),
 'K15 19.1': ("I'm getting suction and oxygen ready.", ["I'm getting", "suction and oxygen", "ready", "."],
              ['w-suction', 'w-oxygen', 'w-ready'], '흡인기와 산소를 준비할게요.'),
 'K16 19.2': ("I'm calling for help — want me to draw up a benzodiazepine?", ["I'm calling", "for help", "— want me", "to draw up", "a benzodiazepine", "?"],
              ['w-call', 'w-help', 'w-draw', 'w-benzodiazepine'], '도움을 요청할게요 — 벤조디아제핀을 준비할까요?'),
 'K17 20.1': ("The anesthesiologist will explain the switch — it's for your comfort and safety.",
              ["The anesthesiologist", "will explain", "the switch", "— it's for your comfort and safety", "."],
              ['w-anesthesiologist', 'w-switch', 'w-comfort', 'w-safety'], '전환은 마취과 의사가 설명해 드릴 거예요 — 편안함과 안전을 위한 거예요.'),
 'K18 20.2': ("You'll be fully asleep, and the team will watch you closely.", ["You'll be", "fully asleep", ", and the team", "will watch you closely", "."],
              ['w-fully', 'w-asleep', 'w-team', 'w-watch', 'w-closely'], '완전히 잠드시고, 팀이 곁에서 자세히 지켜볼 거예요.'),
 # 비KP
 'S1 1.4': ("You'll feel a small pinch next, so hold still for me.", ["You'll feel", "a small pinch next", ", so hold still", "for me", "."],
            ['w-feel', 'w-still'], '다음에 살짝 따끔할 거예요, 그러니 가만히 계셔 주세요.'),
 'S2 3.3': ("Beeping means the monitor is working, but I'll still check it.", ["Beeping means", "the monitor is working", ", but I'll still", "check it", "."],
            ['w-beep', 'w-mean', 'w-monitor', 'w-work', 'w-check'], '삐 소리는 모니터가 작동한다는 뜻이지만, 그래도 확인해 볼게요.'),
 'S3 7.4': ("I'm keeping fluids and ephedrine ready for you.", ["I'm keeping", "fluids and ephedrine", "ready", "for you", "."],
            ['w-keep', 'w-fluid', 'w-ephedrine', 'w-ready'], '수액과 에페드린을 준비해 두고 있어요.'),
 'S4 8.4': ("Thank you for telling me — anesthesia can add more coverage.", ["Thank you", "for telling me", "— anesthesia can add", "more coverage", "."],
            ['w-thank', 'w-tell', 'w-anesthesia', 'w-add', 'w-coverage'], '말씀해 주셔서 감사해요 — 마취과에서 마취를 보강할 수 있어요.'),
 'S5 9.4': ("Stay still — I'm letting anesthesia know right now.", ["Stay still", "— I'm letting", "anesthesia know", "right now", "."],
            ['w-stay', 'w-still', 'w-let', 'w-anesthesia', 'w-right'], '가만히 계세요 — 지금 바로 마취과에 알리고 있어요.'),
 'S6 10.3': ("That full feeling after a spinal is worth checking.", ["That full feeling", "after a spinal", "is worth", "checking", "."],
             ['w-full', 'w-feel', 'w-after', 'w-spinal', 'w-check'], '척추마취 후의 가득 찬 느낌은 확인해 봐야 해요.'),
 'S7 17.4': ("The crash cart is here in case she doesn't respond.", ["The crash cart", "is here", "in case", "she doesn't respond", "."],
             ['w-crash', 'w-cart', 'w-respond'], '반응이 없을 경우를 대비해 응급 카트가 여기 있어요.'),
 'S8 19.3': ("I'm protecting his head while he's seizing.", ["I'm protecting", "his head", "while", "he's seizing", "."],
             ['w-protect', 'w-while', 'w-seize'], '경련하는 동안 머리를 보호하고 있어요.'),
 'S9 20.3': ("The anesthesiologist will talk with you about general anesthesia.", ["The anesthesiologist", "will talk with you", "about", "general anesthesia", "."],
             ['w-anesthesiologist', 'w-talk', 'w-general', 'w-anesthesia'], '전신마취에 대해서는 마취과 의사가 말씀드릴 거예요.'),
 'S10 20.4': ("Once you're fully asleep, the anesthesiologist stays with you.", ["Once", "you're fully asleep", ", the anesthesiologist", "stays with you", "."],
              ['w-fully', 'w-asleep', 'w-anesthesiologist', 'w-stay'], '완전히 잠드시면 마취과 의사가 계속 곁에 있어요.'),
 'S11 2.4': ("We're checking both sides to see if the block feels even.", ["We're checking", "both sides", "to see if", "the block feels even", "."],
             ['w-check', 'w-both', 'w-block', 'w-feel', 'w-even'], '마취가 고르게 됐는지 보려고 양쪽을 확인하고 있어요.'),
 # chunks만(비KP)
 'C 0.3': ("Curl your back like a cat would.", ["Curl", "your back", "like a cat would", "."], None, None),
 'C 0.4': ("Try not to move, but tell me if you need to.", ["Try not to move", ", but", "tell me", "if you need to", "."], None, None),
 'C 0.5': ("I've got you — lean into my arms.", ["I've got you", "— lean", "into my arms", "."], None, None),
 'C 4.4': ("I'll talk you through every step.", ["I'll talk you", "through", "every step", "."], None, None),
 'C 5.3': ("The dose and concentration match what's ordered.", ["The dose and concentration", "match", "what's ordered", "."], None, None),
 'C 5.4': ("Let's confirm the expiration date before we draw it up.", ["Let's confirm", "the expiration date", "before", "we draw it up", "."], None, None),
 'C 12.3': ("It's uncommon, but let us know if it happens.", ["It's uncommon", ", but", "let us know", "if it happens", "."], None, None),
 # KP chunks만(§9-3, 유지할 때)
 'R 0.0': ("Round your back out toward me, like a shrimp.", ["Round", "your back out", "toward me", ", like a shrimp", "."], None, None),
 'R 5.1': ("Bupivacaine 0.5 percent — is that what's drawn up?", ["Bupivacaine 0.5 percent", "— is that", "what's drawn up", "?"], None, None),
 'R 6.1': ("Take a slow, easy breath for me — how does that feel?", ["Take", "a slow, easy breath", "for me", "— how does that feel", "?"], None, None),
 'R 8.1': ("You shouldn't feel anything sharp — thank you for telling me.", ["You shouldn't feel", "anything sharp", "— thank you", "for telling me", "."], None, None),
 'R 9.1': ("Which leg, and how far down did it go?", ["Which leg", ", and", "how far down", "did it go", "?"], None, None),
 'R 10.1': ("Let me check your bladder with a quick scan.", ["Let me check", "your bladder", "with", "a quick scan", "."], None, None),
 'R 13.1': ("Take a nice deep breath for me now and then.", ["Take", "a nice deep breath", "for me", "now and then", "."], None, None),
 'R 14.0': ("Let's confirm together — which side are we blocking?", ["Let's confirm together", "— which side", "are we blocking", "?"], None, None),
 'R 15.1': ("Let's support her airway and get ready to bag her.", ["Let's support", "her airway", "and get ready", "to bag her", "."], None, None),
 'R 17.1': ("Let's give atropine now and get the crash cart.", ["Let's give atropine", "now", "and get", "the crash cart", "."], None, None),
 'R 1.2': ("Try to stay still while I prep the area.", ["Try", "to stay still", "while I prep", "the area", "."], None, None),
}
for k, (en, ch, words, ko) in ALT.items():
    key = k.split()[1]
    cur = sent(D0, key)
    if words is None:
        chk(f'{k} same en', cur['en'] == en, cur['en'])
        words = cur['words']
    ok5 = V.assembles_to(ch, en); m = V.meaningful_chunks(ch); need = V.min_chunks_for(en); dang = V.dangling_chunks(ch)
    wa = [w for w in words if not V.word_appears(en, W[w]['en'])]
    chk(f'{k} V5/V8/V9/words', ok5 and m >= need and not dang and not wa, f'V5={ok5} chunks={m}/{need} dangling={dang} missing={wa} :: {" / ".join(ch)}')

print('\n## 3. 모의 반영 — V3·V15·고아·example')
NUANCE_WORD_DROP = {(7, 'swap'): ['w-give']}  # 7.1·7.4에서 give가 빠지면 swap 7 words에서 뺀다
def mock(acceptK):
    D = copy.deepcopy(D0)
    WW = {w['id']: w for w in D['words']}
    for k, (en, ch, words, ko) in ALT.items():
        tag, key = k.split()
        if tag.startswith('K') and not acceptK: continue
        if tag in ('R', 'C'): continue
        s = sent(D, key); s['en'] = en; s['chunks'] = ch
        if words: s['words'] = words
    if acceptK:
        for (i, kind), drop in NUANCE_WORD_DROP.items():
            for n in D['situations'][i]['nuance']:
                if n['kind'] == kind: n['words'] = [w for w in n['words'] if w not in drop]
    ens = {s['en'] for st in D['situations'] for s in st['sentences']}
    moved = []
    for w in D['words']:
        ex = w.get('example', '')
        if ex not in ens or not V.word_appears(ex, w['en']) or not any(w['id'] in s['words'] and s['en'] == ex for st in D['situations'] for s in st['sentences']):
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
    return D, counts, v15, orphan, moved
for acc in (True, False):
    D, counts, v15, orphan, moved = mock(acc)
    print(f'K {"모두 받음" if acc else "모두 유지"}: counts={counts} min={min(counts)}')
    chk(f'  V3/V15/orphan K={acc}', min(counts) >= 8 and not v15 and not orphan, f'v15={v15} orphan={orphan}')
    for m in moved: print('   example 옮김:', m)
DK, *_ = mock(True)

print('\n## 4. 같은 ko(고친 뒤)')
ko = collections.defaultdict(list)
for w in D0['words']:
    k = NEW_KO.get(w['id'], (w['ko'], None))[0]
    core = re.sub(r'\(.*?\)', '', k).strip()
    ko[core].append(w['id'])
for k, v in ko.items():
    if len(set(v)) > 1: print('  같은 ko 핵심', k, sorted(set(v)))

print('\n## 5. slider 새 scale (K 받은 뒤 문장과 대조)')
SL = {
 0: (["I'll hold your shoulders, so you can lean on me.", "Just breathe, and try to relax your shoulders.", "Stay still, and don't say a word."], 0),
 3: (["Let me look at your numbers, then I'll explain the beeping.", "That's just the monitor doing its job, nothing more.", "Ignore that beeping — it's nothing at all."], 0),
 5: (["I'll trust that it's right and stay out of the way.", "It looks right from here, so go ahead.", "Let's read the label together and match it to the order."], 2),
 9: (["Let's wait and see if it happens a second time.", "He may have felt a little something in his leg.", "Doctor, he just felt a sharp shock in his leg."], 2),
 12: (["I can't really say anything about headaches.", "It can happen, so tell us if sitting up makes it worse.", "You definitely won't get a headache, I promise."], 1),
 14: (["Yes, the right shoulder — that's what I have in my notes too.", "I'll look at your chart on my own in a bit.", "Let's check that together against your chart and the mark."], 2),
 15: (["I'll keep watching and wait until you tell me what to do.", "I'm calling for help and bringing the airway cart.", "I'll take over her airway myself until help arrives."], 1),
 16: (["She seems a bit uneasy, but it's probably nothing serious.", "She mentioned her ears feel a little funny right now.", "Ringing ears and twitching — I'm worried this is LAST."], 2),
 19: (["Um, should I go and find someone?", "He's shaking a lot — is there anything I can do?", "Suction and oxygen are ready — what do you need?"], 2),
 20: (["I'm not sure — you'll have to ask someone else.", "The anesthesiologist will explain the switch and your options.", "I'll explain the whole general anesthesia plan to you myself."], 1),
}
pos = collections.Counter(); seq = []
for i, st in enumerate(DK['situations']):
    for n in st['nuance']:
        if n['kind'] != 'slider': continue
        sc, at = (SL[i][0], SL[i][1]) if i in SL else (n['scale'], n['answerAt'])
        pos[at] += 1; seq.append(at)
        wrong = [o for j, o in enumerate(sc) if j != at]
        hi = [(o[:40], s['en'][:40], sim(o, s['en'])) for o in wrong for s in st['sentences'] if sim(o, s['en']) >= 0.72]
        miss = [w for w in n['words'] if not V.word_appears(sc[at], W[w]['en'])] if i in SL else []
        if i in SL or hi: print(f'  slider {i} at={at} wrong≈sentence {hi}  words-not-in-answer {miss}')
print('  answerAt 분포', dict(pos), ''.join(map(str, seq)))

print('\n## 6. swap·context 새 칸')
SW_NEW = [int(c) for c in '220121010120012002112']
CX_NEW = [int(c) for c in '010110122012021220102']
for name, s in (('swap', SW_NEW), ('context', CX_NEW), ('slider', seq)):
    run = max(len(list(g)) for _, g in itertools.groupby(s))
    conc = max(sum(1 for i in range(21) if s[i] == v and i % 3 == r) for v in (0, 1, 2) for r in range(3))
    chk(f'{name} 7/7/7 run<=2 conc<=5', sorted(s.count(x) for x in (0, 1, 2)) == [7, 7, 7] and run <= 2 and conc <= 5, f'{"".join(map(str, s))} run={run} conc={conc}')
cur_sw = [i % 3 for i in range(21)]
cur_cx = [next(j for j, sc in enumerate(n['scenes']) if not sc['ok']) for st in D0['situations'] for n in st['nuance'] if n['kind'] == 'context']
cur_sw2 = [n['options'].index(n['answer']) for st in D0['situations'] for n in st['nuance'] if n['kind'] == 'swap']
print('  swap 지금', ''.join(map(str, cur_sw2)), '→', ''.join(map(str, SW_NEW)), '옮김', [i for i in range(21) if cur_sw2[i] != SW_NEW[i]])
print('  context 지금', ''.join(map(str, cur_cx)), '→', ''.join(map(str, CX_NEW)), '옮김', [i for i in range(21) if cur_cx[i] != CX_NEW[i]])

print('\n## 7. swap 16 새 오답·swap 20 새 정답')
sw16 = "I'll push the lipid emulsion myself right now."
for s in DK['situations'][16]['sentences']:
    if sim(sw16, s['en']) >= 0.6: print('  swap16 new wrong ~', s['en'], sim(sw16, s['en']))
sw20 = "I hear you — the anesthesiologist will explain the switch, and I'm right here."
print('  swap20 answer words', [w for w in ('w-switch', 'w-anesthesiologist', 'w-right') if V.word_appears(sw20, W[w]['en'])])
for n in D0['situations'][20]['nuance']:
    if n['kind'] == 'swap': print('  swap20 words', n['words'], n['notes'])
print('\nFAIL', fail)
