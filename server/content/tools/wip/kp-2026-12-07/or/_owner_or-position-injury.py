"""결과 검토 오너 결정 반영(2026-12-07, 오너 「추천대로·묶음 13 시작」, 중재자 경유) — _fable_or-position-injury.py 다음에 돌린다(다시 돌려도 같음).

정할 것 2(추천대로, 이 PR에서 반영):
  (1) keyPhrase 1.0 (b): `The fibular head can compress the peroneal nerve.` → `The peroneal nerve can get compressed at the fibular head.`
      해부로는 신경을 누르는 것이 등자 가장자리 같은 바깥 물체이고 신경은 비골두에 대어 눌린다(RECHECK-opus-b12.md 오너 확인 항목).
      1.0의 ko·chunks·빈칸·decoy·why, w-fibular·w-compress·w-peroneal 예문, order 1 줄 2(재확인자 값)를 맞춘다. 오답 둘은 en과 갈려 그대로.
  (2) keyPhrase 6.2·10.1 (b): `lower`·`bring … down`(받침대 높이로 읽히면 상완신경총이 당겨지는 쪽을 가르침) → 각도 말 `in`.
      6.2 `Let's reposition the arm board a bit closer in.`, 10.1 `Let's bring the arm board in a notch.`(오너가 든 꼴). 같은 혼동이 이어지는
      비KP 6.4·10.4 en, 6.2·6.4·10.1·10.4 오답, 6.3 decoy `the board height`, order 6·10 줄 3·4와 why, 뉘앙스 6(slider·swap)·10(slider·context·swap)을
      각도 말로 맞춘다. 6.4·10.4의 높이 사실문 오답은 받침대 높이를 바르게 가르치는 사실문으로 바꿈(매트와 같은 높이 — 낮추면 어깨가 젖혀짐).
      w-lower 예문은 9.4(`…to lower the pressure at the sacrum.`)로 옮기고, 뉘앙스 6·10의 w-lower 태그는 w-bring으로.
정할 것 3: positioning 5 personality 「효율을 중시함」 그대로(이 스크립트와 무관).
positioning tagline 12 (a)는 seed r2(`seed-or-positioning-r2.yaml`, `_apply_canon.py seed r2`)로 정본에만 적용 — lesson yaml에는 tagline이 없다.
"""
import io, json, os, sys
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from kp_common import load, dump

T = 'or-position-injury'
P = os.path.join(HERE, f'{T}.yaml')
d = load(P)
S = d['situations']
W = {w['id']: w for w in d['words']}
CH_ENT = []


def sent(i, j, heads):
    x = S[i]['sentences'][j]
    assert any(x['en'].startswith(h) for h in heads), (i, j, x['en'])
    return x


def setf(x, key, old, new):
    if x[key] == new:
        return
    assert x[key] == old, (key, x[key])
    x[key] = new


def dk(x, k, old, new):
    if x['distractorsKo'][k] == new:
        return
    assert x['distractorsKo'][k] == old, (x['en'], k, x['distractorsKo'][k])
    x['distractorsKo'][k] = new


def nu(i, kind):
    n = [n for n in S[i]['nuance'] if n['kind'] == kind]
    assert len(n) == 1, (i, kind)
    return n[0]


def line(oi, li, old_en, new):
    l = S[oi]['order']['lines'][li]
    assert l['en'] in (old_en, new.get('en', old_en)), (oi, li, l['en'])
    l.update(new)


def owhy(oi, old, new):
    o = S[oi]['order']
    if o['why'] != new:
        assert o['why'] == old, (oi, o['why'])
        o['why'] = new


def swap_opt(n, old, new):
    """swap 보기 문자열을 options·answer·before·notes 키에서 함께 바꾼다."""
    if old not in n['options']:
        assert new in n['options'], (n['who'], new)
        return
    n['options'] = [new if o == old else o for o in n['options']]
    n['before'] = [new if o == old else o for o in n['before']]
    if n['answer'] == old:
        n['answer'] = new
    n['notes'] = {(new if k == old else k): v for k, v in n['notes'].items()}


def retag(n, old, new):
    n['words'] = [new if w == old else w for w in n['words']]


def kp_sentence(i, j, old_en, new):
    """keyPhrase 문장 en·ko·chunks 등을 바꾸고 in-json keyPhrases도 맞춘다."""
    x = sent(i, j, (old_en[:20], new['en'][:20]))
    if x['en'] == old_en:
        x.update(new)
    assert all(x[k] == v for k, v in new.items()), (i, j)
    return x


# ======== (1) keyPhrase 1.0 — 비골두
OLD10 = 'The fibular head can compress the peroneal nerve.'
NEW10 = 'The peroneal nerve can get compressed at the fibular head.'
KO10 = '비골신경은 비골두에서 눌릴 수 있어요.'
x = kp_sentence(1, 0, OLD10, {
    'en': NEW10, 'ko': KO10,
    'chunks': ['The peroneal nerve', 'can get', 'compressed', 'at the fibular head', '.'],  # V8: 10낱말이면 의미 조각 4개 이상
    'decoy': 'at the outer thigh',
    'why': 'can get compressed는 눌릴 수 있다는 가능성을 말해 단정하지 않고 위험을 알려요. 신경 이름과 눌리는 자리(fibular head)를 한 문장에 묶어 말해요.',
})
b = x['blank']
if b['answer'] == 'compress':
    assert [o['en'] for o in b['options']] == ['cover', 'guide', 'compress', 'follow']
    b['answer'] = 'compressed'
    b['options'] = [{'en': o} for o in ('covered', 'guided', 'compressed', 'followed')]
assert b['answer'] == 'compressed'
for wid in ('w-fibular', 'w-compress', 'w-peroneal'):
    w = W[wid]
    if w['example'] == OLD10:
        w['example'], w['exKo'] = NEW10, KO10
    assert w['example'] == NEW10 and w['exKo'] == KO10
CH_ENT.append({'kind': 'sentence', 'situation': S[1]['title'], 'index': 0, 'fields': ['en', 'ko', 'chunks'],
               'why': 'keyPhrase 1.0 교체(오너 결정, 결과 검토 정할 것 2-(b)) — 뼈가 신경을 누른다는 말은 해부로 거꾸로(신경이 비골두에 대어 눌림)'})
for wid in ('w-fibular', 'w-compress', 'w-peroneal'):
    CH_ENT.append({'kind': 'word', 'id': wid, 'fields': ['example', 'exKo'], 'why': '예문 1.0 교체에 맞춤'})
line(1, 1, 'The outer side presses on the nerve, so please take a look too.',
     {'en': 'The nerve runs along the outer side, so please take a look too.', 'ko': '바깥쪽으로 신경이 지나가니 같이 봐 주세요'})

# ======== (2) keyPhrase 6.2·10.1 — 높이 말 → 각도 말
# ---- 6.2 (keyPhrase)
OLD62 = "Let's reposition the arm board a bit lower."
NEW62 = "Let's reposition the arm board a bit closer in."
KO62 = '팔 받침대를 몸 쪽으로 조금 모아서 다시 놓을게요.'
x = kp_sentence(6, 2, OLD62, {
    'en': NEW62, 'ko': KO62,
    'chunks': ["Let's reposition", 'the arm board', 'a bit', 'closer in', '.'],  # V8: 9낱말이면 의미 조각 4개 이상
    'why': "Let's reposition…a bit closer in은 정도를 조금으로 줄여 부드럽게 제안해요. closer in은 받침대를 몸 쪽으로 모아 팔이 덜 벌어지게 한다는 뜻이에요.",
})
dk(x, 0, '팔 받침대를 낮추기에 앞서 팔을 받쳐 들게요.', '팔 받침대를 모으기에 앞서 팔을 받쳐 들게요.')
dk(x, 1, '팔 받침대 높이는 옆에서 바로 조절돼요.', '팔 받침대 각도는 잠금을 풀고 조절해요.')
for wid in ('w-reposition', 'w-board'):
    w = W[wid]
    if w['example'] == OLD62:
        w['example'], w['exKo'] = NEW62, KO62
    assert w['example'] == NEW62 and w['exKo'] == KO62
CH_ENT.append({'kind': 'sentence', 'situation': S[6]['title'], 'index': 2, 'fields': ['en', 'ko', 'chunks'],
               'why': 'keyPhrase 6.2 교체(오너 결정, 정할 것 2-(b)) — a bit lower가 받침대 높이로 읽히면 매트보다 낮춰 상완신경총을 당기는 쪽을 가르침 → 각도 말'})
for wid in ('w-reposition', 'w-board'):
    CH_ENT.append({'kind': 'word', 'id': wid, 'fields': ['example', 'exKo'], 'why': '예문 6.2 교체에 맞춤'})
# ---- 6.3 decoy
setf(sent(6, 3, ("Let's check the arm angle",)), 'decoy', 'the board height', 'the hip angle')
# ---- 6.4 (비KP)
OLD64 = "I'll lower the board so we don't stretch the plexus."
x = sent(6, 4, (OLD64[:12], "I'll bring the board in"))
if x['en'] == OLD64:
    x.update({'en': "I'll bring the board in so we don't stretch the plexus.",
              'ko': '신경총이 당겨지지 않도록 받침대를 몸 쪽으로 모을게요.',
              'chunks': ["I'll bring", 'the board in', "so we don't", 'stretch the plexus', '.'],
              'words': ['w-bring', 'w-board', 'w-stretch', 'w-plexus'],
              'tag': '조정 이유',
              'why': "I'll bring…in so we don't…는 하겠다고 알리고 이유를 곧바로 붙여요. stretch the plexus가 피하려는 결과예요."})
dk(x, 0, '받침대를 낮추고 나서 팔 끈을 고정할게요.', '받침대를 몸 쪽으로 모으고 나서 팔 끈을 고정할게요.')  # V20 길이
dk(x, 1, '받침대를 낮추면 팔이 몸 쪽에 가까워요.', '팔 받침대 높이는 매트와 같은 높이로 맞춰 둬요.')  # V20 길이
CH_ENT.append({'kind': 'sentence', 'situation': S[6]['title'], 'index': 4, 'fields': ['en', 'ko', 'chunks', 'words'],
               'why': 'keyPhrase 6.2를 각도 말로 바꾼 연쇄 — I\'ll lower the board도 높이로 읽힘 → bring the board in(w-lower 대신 w-bring)'})
# ---- order 6
line(6, 2, "With the team's okay, we'll bring the board down.",
     {'en': "With the team's okay, we'll bring the board in.", 'ko': '팀이 동의하면 받침대를 몸 쪽으로 모을게요'})
line(6, 3, "Once it's lower, I'll check the angle again.",
     {'en': "Once it's in, I'll check the angle again.", 'ko': '모으고 나면 각도를 다시 확인할게요'})
# ---- 뉘앙스 6
n = nu(6, 'slider')
setf(n, 'cue', '순회간호사 → 동료 간호사: 팔을 막 놓은 직후 팔 받침대가 조금 높아 보인다. 부담 주지 않고 각도를 같이 보자고 말한다.',
     '순회간호사 → 동료 간호사: 팔을 막 놓은 직후 팔 받침대가 조금 많이 벌어져 보인다. 부담 주지 않고 각도를 같이 보자고 말한다.')
n['scale'] = [('Stop — that arm board comes in now.' if v == 'Stop — that arm board comes down now.' else v) for v in n['scale']]
n = nu(6, 'swap')
swap_opt(n, 'That arm looks way too high — fix it before we do anything else.', 'That arm looks way too wide — fix it before we do anything else.')
swap_opt(n, 'The angle looks high to me — can we lower the board together?', 'The angle looks wide to me — can we bring the board in together?')
retag(n, 'w-lower', 'w-bring')
setf(n, 'ko', '각도가 높아 보여요, 받침대를 같이 낮출까요?', '각도가 넓어 보여요, 받침대를 같이 모을까요?')
setf(n, 'why', '팔 각도는 팀 계획과 함께 맞추는 일이에요. 본 것을 말하고 같이 낮추자고 제안하면 동료도 편하고 예방 기회도 놓치지 않아요.',
     '팔 각도는 팀 계획과 함께 맞추는 일이에요. 본 것을 말하고 같이 모으자고 제안하면 동료도 편하고 예방 기회도 놓치지 않아요.')

# ---- 10.1 (keyPhrase)
OLD101 = "Let's bring the arm board down a notch."
NEW101 = "Let's bring the arm board in a notch."
KO101 = '팔 받침대를 몸 쪽으로 한 칸 모을게요.'
x = kp_sentence(10, 1, OLD101, {
    'en': NEW101, 'ko': KO101,
    'chunks': ["Let's bring", 'the arm board', 'in a notch', '.'],
    'tag': '받침대 모음',
    'why': "Let's bring…in은 받침대를 함께 몸 쪽으로 모으자는 제안이에요. a notch가 눈금 한 칸 정도의 작은 정도예요.",
})
dk(x, 0, '내리려고 잠금을 풀게요.', '받침대를 몸 쪽으로 모으려고 잠금을 풀게요.')  # V20 길이
for wid in ('w-bring', 'w-notch'):
    w = W[wid]
    if w['example'] == OLD101:
        w['example'], w['exKo'] = NEW101, KO101
    assert w['example'] == NEW101 and w['exKo'] == KO101
CH_ENT.append({'kind': 'sentence', 'situation': S[10]['title'], 'index': 1, 'fields': ['en', 'ko', 'chunks'],
               'why': 'keyPhrase 10.1 교체(오너 결정, 정할 것 2-(b)) — bring…down이 받침대 높이로 읽힘 → 각도 말 in a notch'})
for wid in ('w-bring', 'w-notch'):
    CH_ENT.append({'kind': 'word', 'id': wid, 'fields': ['example', 'exKo'], 'why': '예문 10.1 교체에 맞춤'})
# ---- 10.4 (비KP)
OLD104 = "I'll lower the board a bit more to protect the nerve."
x = sent(10, 4, (OLD104[:12], "I'll bring the board in"))
if x['en'] == OLD104:
    x.update({'en': "I'll bring the board in a bit more to protect the nerve.",
              'ko': '신경을 보호하도록 받침대를 조금 더 모을게요.',
              'chunks': ["I'll bring", 'the board in', 'a bit more', 'to protect the nerve', '.'],
              'words': ['w-bring', 'w-board', 'w-protect', 'w-nerve'],
              'tag': '추가 조정',
              'why': "I'll bring…in a bit more는 이미 모은 받침대를 조금 더 모은다는 뜻이에요. to protect the nerve가 이유예요."})
dk(x, 0, '받침대를 조금 더 낮추고 나면 각도를 잴게요.', '받침대를 조금 더 모으고 나면 각도를 잴게요.')
dk(x, 1, '받침대를 낮추면 팔이 어깨 아래로 내려와요.', '받침대가 매트보다 낮으면 어깨가 뒤로 젖혀져요.')
CH_ENT.append({'kind': 'sentence', 'situation': S[10]['title'], 'index': 4, 'fields': ['en', 'ko', 'chunks', 'words'],
               'why': 'keyPhrase 10.1을 각도 말로 바꾼 연쇄 — I\'ll lower the board도 높이로 읽힘 → bring the board in(w-lower 대신 w-bring)'})
# ---- order 10
line(10, 2, "With their okay, I'll lower the board a notch.",
     {'en': "With their okay, I'll bring the board in a notch.", 'ko': '동의를 받아 받침대를 몸 쪽으로 한 칸 모을게요'})
line(10, 3, "Once it's down, I'll look at the angle again.",
     {'en': "Once it's in, I'll look at the angle again.", 'ko': '모으고 나면 각도를 다시 볼게요'})
owhy(10, '벌어진 정도를 보고, 이유를 알리고, 받침대를 낮춘 뒤 각도를 다시 확인하는 순서예요.',
     '벌어진 정도를 보고, 이유를 알리고, 받침대를 모은 뒤 각도를 다시 확인하는 순서예요.')
# ---- 뉘앙스 10
n = nu(10, 'slider')
setf(n, 'cue', '순회간호사 → 동료 간호사: 수술포를 덮기 직전에 팔 받침대가 높은 것이 보인다. 망설이지 않고 바로 낮추자고 분명히 말한다.',
     '순회간호사 → 동료 간호사: 수술포를 덮기 직전에 팔 받침대가 너무 벌어진 것이 보인다. 망설이지 않고 바로 몸 쪽으로 모으자고 분명히 말한다.')
OLDSC = ['The board might be a little high.', 'I think the board should come down.', "The board's too high — let's lower it."]
NEWSC = ['The board might be out a little far.', 'I think the board should come in.', "The board's out too far — let's bring it in."]
if n['scale'] == OLDSC:
    n['scale'] = NEWSC
assert n['scale'] == NEWSC
retag(n, 'w-lower', 'w-bring')
setf(n, 'why', "덮고 나면 각도를 보기 어려워서, 보이는 지금 분명히 말하는 것이 가장 쉬워요. '일지도 몰라요'나 '내려야 할 것 같아요'는 동료가 그냥 지나칠 수 있고, '낮추자'는 바로 움직이게 해요. 실제 조정은 팀과 함께 해요.",
     "덮고 나면 각도를 보기 어려워서, 보이는 지금 분명히 말하는 것이 가장 쉬워요. '일지도 몰라요'나 '모아야 할 것 같아요'는 동료가 그냥 지나칠 수 있고, '모으자'는 바로 움직이게 해요. 실제 조정은 팀과 함께 해요.")
setf(n, 'example', "The board's too high — let's lower it before we drape.", "The board's out too far — let's bring it in before we drape.")
setf(n, 'exKo', '받침대가 너무 높아요, 수술포 덮기 전에 낮춰요.', '받침대가 너무 벌어졌어요, 수술포 덮기 전에 모아요.')
n = nu(10, 'context')
OLDSN = ['The arm board is a notch too high.', 'Arm board lowered; angle rechecked before draping.',
         'Your arm board will be lowered to prevent brachial plexus traction.']
NEWSN = ['The arm board is out a notch too far.', 'Arm board brought in; angle rechecked before draping.',
         'Your arm board will be brought in to prevent brachial plexus traction.']
for sc, o, nw in zip(n['scenes'], OLDSN, NEWSN):
    if sc['en'] == o:
        sc['en'] = nw
    assert sc['en'] == nw
sc = n['scenes'][2]
setf(sc, 'fix', "We'll rest your arm at a comfortable level so nothing pulls on it.", "We'll rest your arm at a comfortable angle so nothing pulls on it.")
setf(n, 'why', "동료끼리는 '상완신경총 견인'이라는 말이 정확해요. 환자에게 풀이 없이 쓰면 무슨 뜻인지 알 수 없고 겁이 나요. 환자에게는 팔이 편한 높이에 놓이고 당겨지지 않는다고 말해요.",
     "동료끼리는 '상완신경총 견인'이라는 말이 정확해요. 환자에게 풀이 없이 쓰면 무슨 뜻인지 알 수 없고 겁이 나요. 환자에게는 팔이 편한 각도로 놓이고 당겨지지 않는다고 말해요.")
n = nu(10, 'swap')
swap_opt(n, 'It looks a bit high — can we bring the board down before we drape?', 'It looks a bit wide — can we bring the board in before we drape?')
swap_opt(n, "It's a little high, but I'm sure it'll probably be fine for now.", "It's a little wide, but I'm sure it'll probably be fine for now.")
n['notes']['It looks a bit wide — can we bring the board in before we drape?'] = '본 것을 말하고 덮기 전에 같이 모으자고 제안해서, 시기와 방법이 분명하다.'
setf(n, 'why', '팔 각도는 덮기 전에 맞춰야 해요. 본 것을 말하고 같이 내리자고 하면 동료도 편하고, 덮은 뒤 놓치는 일도 없어요.',
     '팔 각도는 덮기 전에 맞춰야 해요. 본 것을 말하고 같이 모으자고 하면 동료도 편하고, 덮은 뒤 놓치는 일도 없어요.')
setf(n, 'ko', '조금 높아 보여요, 수술포 전에 받침대를 내릴까요?', '조금 벌어져 보여요, 수술포 전에 받침대를 모을까요?')

# ---- w-lower 예문 → 9.4(6.4가 w-lower를 내려놓음)
x = sent(9, 4, ("Let's add extra padding to lower",))
w = W['w-lower']
if w['example'] != x['en']:
    assert w['example'] == OLD64
    w['example'], w['exKo'] = x['en'], x['ko']
CH_ENT.append({'kind': 'word', 'id': 'w-lower', 'fields': ['example', 'exKo'], 'why': '예문 6.4가 bring the board in으로 바뀌어 w-lower를 쓰는 9.4로 옮김'})

dump(d, P)
raw = io.open(P, encoding='utf-8').read()
for bad in ('The fibular head can compress', 'a bit lower', 'down a notch', "I'll lower the board", 'board height', 'comes down now',
            'too high', 'a bit high', 'a little high', 'board down', 'lowered', '받침대를 낮', '받침대가 높', '편한 높이'):
    assert bad not in raw, bad

# in-json keyPhrases(kpcheck·_apply_canon kp가 읽음)
IJ = os.path.join(HERE, f'in-{T}.json')
inj = json.load(io.open(IJ, encoding='utf-8'))
for si, o, nw in ((1, OLD10, NEW10), (6, OLD62, NEW62), (10, OLD101, NEW101)):
    kp = inj['situations'][si]['keyPhrases']
    if o in kp:
        kp[kp.index(o)] = nw
    assert nw in kp
io.open(IJ, 'w', encoding='utf-8').write(json.dumps(inj, ensure_ascii=False, indent=1))  # 원래 형식(들여쓰기 1, 끝 줄바꿈 없음)

TAG = '오너 결정 반영(2026-12-07, 묶음 12 결과 검토)'
CH = os.path.join(HERE, f'changes-{T}.yaml')
raw = io.open(CH, encoding='utf-8').read()
if TAG in raw:
    lines = raw.split('\n')
    k = next(i for i, l in enumerate(lines) if TAG in l)
    while not lines[k].startswith('- '):
        k -= 1
    raw = '\n'.join(lines[:k]) + '\n'
for c in CH_ENT:
    c['why'] = f"{TAG}: {c['why']}"
if not raw.endswith('\n'):
    raw += '\n'
io.open(CH, 'w', encoding='utf-8').write(raw + yaml.safe_dump(CH_ENT, allow_unicode=True, sort_keys=False, width=10000))
print('changes', len(CH_ENT))
print('ok')
