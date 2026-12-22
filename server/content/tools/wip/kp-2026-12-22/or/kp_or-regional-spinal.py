"""or-regional-spinal — keyPhrase 18문장 교체 + keyPhrase chunks 다시 자르기 8문장 + seed(tagline 13·말투 5·brief 3·goals 3상황·제목 12) 변경에 맞춘 정리
(2026-12-22 OR 묶음 14 결정 4~6, '권고대로').
base-or-regional-spinal.yaml → or-regional-spinal.yaml (+ in-or-regional-spinal.json, changes 이어 적기,
seed-or-regional-spinal.yaml — 메인 세션이 정본에 적용할 seed 변경 목록)
근거: kp-2026-12-22/BRIEF.md 「or-regional-spinal」, 요청서 prompts/batch14/owner-decisions.md 결정 4~6,
wip/icu-or-rest/or/fix-or-regional-spinal-A.md §9-2(K1~K18)·§9-1-2·§9-3·§10. 오답·빈칸·decoy 판정은 fix-or-regional-spinal-B.md 「판정 기준」.
옛 값은 검토 A가 적은 값이 아니라 지금 base의 값이다."""
import collections, io, json, os, re, sys
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch14-18d230/server/content/tools'
assert HERE == os.path.join(TOOLS, 'wip', 'kp-2026-12-22', 'or'), HERE
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, TOOLS)
import kp_common
from kp_common import *  # noqa
import verify_lesson_content as V
assert V.__file__.startswith(TOOLS + '/'), V.__file__
assert kp_common.__file__.startswith(os.path.dirname(HERE) + '/'), kp_common.__file__
assert kp_common.MARK == 'keyPhrase 교체(2026-12-22 사용자 결정, 묶음 14)', kp_common.MARK

T = 'or-regional-spinal'

# en이 바뀌는 keyPhrase 18 — (상황, 문장, 옛 en, 새 en). _verify_kp_도 이 표를 읽어 쓴다(다른 곳에 다시 적지 않는다)
K18 = [
    (0, 0, "Round your back out toward me, like a shrimp.",
     "Curl forward and round your back out, like a shrimp."),
    (1, 0, "I'm cleaning your back with a cold antiseptic.",
     "That's a cold antiseptic to clean your back."),
    (1, 2, "Try to stay still while I prep the area.",
     "Try to stay still while we prep the area."),
    (2, 2, "That level looks just right for your surgery.",
     "The anesthesiologist will check that level for your surgery."),
    (3, 0, "The beeping is just the monitor tracking your numbers.",
     "That beeping is the monitor tracking your numbers — let me check."),
    (4, 1, "You won't feel pain, just some pressure at times.",
     "You shouldn't feel pain, just some pressure at times."),
    (7, 1, "Let's give fluids and have ephedrine ready.",
     "Do you want fluids, and should I have ephedrine ready?"),
    (12, 2, "Staying hydrated and resting can help.",
     "If a headache starts, lying down and staying hydrated can ease it."),
    (14, 1, "The right shoulder, matching your surgical site?",
     "Can you point to your surgical site for me?"),
    (14, 2, "I'll mark it and verify with the team.",
     "We'll check the mark and verify it with the team."),
    (15, 2, "Push fluids and pressors — I'll call for help.",
     "I'm calling for help — I'll bring the fluids and pressors."),
    (16, 2, "Call for help and prepare for possible seizures.",
     "I'm calling for help — let's prepare for possible seizures."),
    (17, 1, "Let's give atropine now and get the crash cart.",
     "I'll grab the atropine and the crash cart right now."),
    (17, 2, "Be ready for pacing if she doesn't respond.",
     "I'll set up for pacing if the atropine doesn't work."),
    (19, 1, "Get suction and oxygen ready.",
     "I'm getting suction and oxygen ready."),
    (19, 2, "I'll draw up a benzodiazepine — call for help.",
     "I'm calling for help — want me to draw up a benzodiazepine?"),
    (20, 1, "For your comfort and safety, we'll switch to general anesthesia.",
     "The anesthesiologist will explain the switch — it's for your comfort and safety."),
    (20, 2, "You'll be fully asleep and won't feel anything.",
     "You'll be fully asleep, and the team will watch you closely."),
]
# 상황 제목 — (상황, 옛 제목, 새 제목). _verify_kp_도 읽는다
TITLE = (12, '두통 예방 소통', '두통 안내 소통')

doc = load(os.path.join(HERE, f'base-{T}.yaml'))
BASE = load(os.path.join(HERE, f'base-{T}.yaml'))  # 비교용(고치지 않음)
CANON = [s for s in load(os.path.join(TOOLS, '..', 'nurse', 'topics', 'or.yaml')) if s.get('theme') == T]  # 정본 — 읽기만
BRIEF = io.open(os.path.join(os.path.dirname(HERE), 'BRIEF.md'), encoding='utf-8').read()
REVIEW_A = io.open(os.path.join(TOOLS, 'wip', 'icu-or-rest', 'or', f'fix-{T}-A.md'), encoding='utf-8').read()
OWNER = io.open(os.path.join(TOOLS, 'wip', 'icu-or-rest', 'prompts', 'batch14', 'owner-decisions.md'), encoding='utf-8').read()
SRC = BRIEF + REVIEW_A + OWNER
assert len(CANON) == 21 and [s['title'] for s in CANON] == [s['title'] for s in doc['situations']]
TT = [s['title'] for s in CANON]
assert TT[TITLE[0]] == TITLE[1]
KPS = [k for s in CANON for k in s['keyPhrases']]
assert len(KPS) == 63 and len(set(KPS)) == 63
KP = {o: n for _, _, o, n in K18}
assert len(K18) == 18 and len(KP) == 18 and all(o in KPS for o in KP)
CH, NOTE, READ = [], [], []


def blank_pos(s):
    return [o['en'] for o in s['blank']['options']].index(s['blank']['answer'])


def nuance_pos(n):
    if n['kind'] == 'slider':
        return n['answerAt']
    if n['kind'] == 'swap':
        return n['options'].index(n['answer'])
    return tuple(i for i, sc in enumerate(n['scenes']) if not sc['ok'])


def positions(d):
    return (collections.Counter(blank_pos(se) for s in d['situations'] for se in s['sentences']),
            collections.Counter((n['kind'], nuance_pos(n)) for s in d['situations'] for n in s['nuance']))


BASE_POS, BASE_NU = positions(doc)
assert BASE_POS == collections.Counter({0: 26, 1: 27, 2: 27, 3: 26}), BASE_POS


def klen(s):
    return len(re.sub(r'\s', '', s))


def blank_of(options):
    """'*'가 붙은 것이 정답 — 적은 칸 순서 그대로."""
    ans = [o[1:] for o in options if o.startswith('*')]
    opts = [o.lstrip('*') for o in options]
    assert len(ans) == 1 and len(opts) == 4 == len(set(opts)), options
    return {'answer': ans[0], 'options': [{'en': o} for o in opts]}


def _has_final_l(syl):
    o = ord(syl) - 0xAC00
    return 0 <= o < 11172 and o % 28 == 8


_PREP_N = r'(자리|라인|곳|길|천|공간|위치|장비|도구|물건|시트|패드|담요|이불)'


def _prep_rel(t):
    for m in re.finditer(r'([가-힣]+) ' + _PREP_N + r'(?=[를을에가이도은는]|\s|$|[.,?!])', t):
        w = m.group(1)
        if _has_final_l(w[-1]) and w[-1] != '를' and w not in ('일', '말', '길', '발', '팔', '달'):
            return True
    return False


# 모양 단서 표지 — 검토 B 통계(_reviewB_or-regional-spinal_stats.py)의 MARK와 같은 정규식 + 지시문의 「~려고」 「~수 있어요」
MARKS = {
    '~면': lambda t: re.search(r'(?<![려화표])면(?!서|밀)', t),
    '~ㄹ 때': lambda t: re.search(r'때(?!문)', t),
    '~았/었으면': lambda t: re.search(r'(았|었|했|웠|렸|켰|졌)으면', t),
    '~고 나서/나면': lambda t: re.search(r'고 (나서|나면)', t),
    '앞서': lambda t: re.search(r'앞서', t),
    '~기 전에': lambda t: re.search(r'전에', t),
    '부터': lambda t: re.search(r'부터', t),
    '동사+ㄹ+명사': _prep_rel,
    '~게/~도록+동작': lambda t: re.search(r'(기 쉽게|수 있게|보이게|해지게|되게|되도록|이도록|도록) [가-힣]', t),
    '먼저': lambda t: re.search(r'먼저', t),
    '~러 (가다)': lambda t: re.search(r'러 (갈|가|올)', t),
    '~려고': lambda t: re.search(r'려고', t),
    '~수 있어요': lambda t: re.search(r'수 있(어요|습니다)', t),
}


def mark_counts(d):
    c = collections.Counter({m: 0 for m in MARKS})
    for s in d['situations']:
        for se in s['sentences']:
            for dk in se['distractorsKo']:
                for m, f in MARKS.items():
                    c[m] += bool(f(dk))
    return c


def ko_family(x):
    x = x.strip()
    if re.search(r'니다[.!?]?$', x):
        return '합쇼'
    return '청유' if re.search(r'시다[.!?]?$', x) else '해요'


# 동료 상황(상대가 마취과 의사) — 오답·정답 말에 상대를 3인칭으로 부르는 말을 넣지 않는다
COLLEAGUE = {5, 7, 11, 15, 16, 17, 19}


def wrong_with(chunks, slot, decoy):
    assert slot in chunks, (slot, chunks)
    return join_chunks([decoy if c == slot else c for c in chunks])


def check_new(si, i, s, pos, slot):
    a = s['blank']['answer']
    assert V.count_word_occurrences(s['en'], a) == 1, (s['en'], a)
    assert blank_pos(s) == pos, (s['en'], blank_pos(s), pos)                      # 빈칸 정답 칸은 base 자리
    assert any(V.count_word_occurrences(c, a) == 1 for c in s['chunks']), (a, s['chunks'])
    assert s['decoy'] not in s['chunks'] and s['decoy'] not in s['en'], s['decoy']
    assert s['decoy'][:1] in ',—' and slot[:1] == s['decoy'][:1] or slot[:1] not in ',—', (slot, s['decoy'])  # 구두점 모양도 같은 자리
    assert len(s['distractorsKo']) == 2 == len(set(s['distractorsKo'])) and s['ko'] not in s['distractorsKo']
    for x in s['distractorsKo']:
        assert not V.length_tell(s['ko'], x), (s['ko'], klen(s['ko']), x, klen(x))  # V20
        assert ko_family(x) == ko_family(s['ko']), (x, s['ko'])
        assert not re.search('답니다|랍니다|려고', x), x
        assert x.endswith('?') == s['ko'].endswith('?'), (x, s['ko'])             # 질문 문장은 오답도 질문 꼴
        if si in COLLEAGUE:
            assert not re.search('마취과|마취 ?의사|선생님', x), x
    assert min(klen(x) for x in s['distractorsKo']) <= klen(s['ko']), ('오답 하나는 정답 길이 이하', s['ko'])
    assert len(s['tag']) <= 10 and s['icon'] in V.NB_ICONS, (s['tag'], s['icon'])
    assert '상황을 보고 써요' not in s['why'] and '말투' not in s['why'] and s['ko'] not in s['why'], s['why']
    assert V.meaningful_chunks(s['chunks']) >= V.min_chunks_for(s['en']), s['chunks']
    assert not V.dangling_chunks(s['chunks']) and V.assembles_to(s['chunks'], s['en']), s['chunks']
    for w in s['words']:
        assert V.word_appears(s['en'], word(doc, w)['en']), (w, s['en'])
    READ.append((f'{si}.{i}', s, wrong_with(s['chunks'], slot, s['decoy'])))


V44_FIELDS = ('en', 'ko', 'chunks', 'words')
OLD_SENT = {(si, i): BASE['situations'][si]['sentences'][i] for si, i, _, _ in K18}


def newkp(si, i, reason, slot, **f):
    """K18 표의 문장 하나를 바꾼다. blank는 '*정답'이 든 네 칸, moved는 새 문장에 없는 단어의 새 예문."""
    (o, n), = [(o, n) for a, b, o, n in K18 if (a, b) == (si, i)]
    old = OLD_SENT[(si, i)]
    pos = blank_pos(old)
    new = {'en': n, **f}
    new['blank'] = blank_of(f['blank'])
    for v in (n, new['ko'].rstrip('.?')):  # 값의 출처 대조
        assert v in SRC, (si, i, v)
    assert join_chunks(new['chunks']) == n
    fields = [k for k in V44_FIELDS if new.get(k, old[k]) != old[k]]
    s = replace(doc, CH, si, TT[si], i, o, new, fields, reason)
    check_new(si, i, s, pos, slot)
    return s


def ex(ref):
    """'상황.문장' → (en, ko): 단어 예문을 옮길 문장(base에서 바뀌지 않는 문장)."""
    si, i = map(int, ref.split('.'))
    assert (si, i) not in OLD_SENT, ref
    se = BASE['situations'][si]['sentences'][i]
    return se['en'], se['ko']


# ── 1. keyPhrase 문장 교체 18 (en·chunks·words·ko는 BRIEF·검토 A §9-2 값) ─────────────

# K1 0.0 — 「저를 향해」는 등 뒤에서 시술하는 쪽의 말. 간호사는 앞에서 어깨를 잡는다
newkp(0, 0, '간호사는 환자 앞에서 지지하므로 「저를 향해」를 빼고 몸을 숙이라는 말을 넣음(검토 A K1); +w-curl',
      ', like a shrimp',
      ko='앞으로 숙여 새우처럼 등을 둥글게 말아 보세요.',
      chunks=['Curl forward', 'and round', 'your back out', ', like a shrimp', '.'],
      words=['w-curl', 'w-round', 'w-back', 'w-shrimp'],
      tag='체위 안내', icon='board',
      why='Curl forward와 round your back out을 and로 이어 몸을 어떻게 움직일지 차례로 말해요. '
          'like a shrimp는 눈에 그려지는 비유라 긴장한 환자도 따라 하기 쉬워요.',
      decoy=', like a snail',
      distractorsKo=['앞으로 숙여 공처럼 등을 둥글게 말아 보세요.', '침대 끝에 앉아 발을 받침대에 올려 보세요.'],
      # 모두 평평하거나 곧은 것 — round와 맞지 않는다(base의 bridge는 등을 둥글게 하는 비유로도 읽혀 뺌)
      blank=['*shrimp', 'table', 'stretcher', 'statue'])

# K2 1.0 — 소독 주체를 간호사로 단정하지 않고, tagline 1의 질문(무엇을 바르느냐)에 답한다
newkp(1, 0, '신경축 시술의 소독은 시술자의 무균술에 들어가 간호사가 닦는다고 하지 않고 무엇인지 답하는 말로(검토 A K2)',
      'a cold antiseptic',
      ko='등을 닦는 차가운 소독제예요.',
      chunks=["That's", 'a cold antiseptic', 'to clean your back', '.'],
      words=['w-cold', 'w-antiseptic', 'w-clean', 'w-back'],
      tag='절차 설명', icon='shield',
      why="무엇을 바르느냐는 질문에 That's a cold antiseptic으로 정체를 먼저 답해요. "
          'to clean your back이 왜 바르는지 목적을 붙여 줘요.',
      decoy='a gauze pad',
      distractorsKo=['팔을 닦는 차가운 소독제예요.', '등에 덮는 파란 수술포예요.'],
      # base의 lotion·ointment·gel은 「등을 닦는 차가운 젤」처럼 그럴듯한 다른 답이 된다
      blank=['blanket', 'pillow', 'monitor', '*antiseptic'])

# K3 1.2 — I → we. ko는 그대로
newkp(1, 2, 'K2와 같은 이유로 I → we(검토 A K3); ko·words 그대로',
      'the area',
      ko='부위를 준비하는 동안 가만히 계셔 보세요.',
      chunks=['Try', 'to stay still', 'while we prep', 'the area', '.'],
      words=['w-stay', 'w-still', 'w-prep', 'w-area'],
      tag='자세 유지', icon='shield',
      why='Try to stay still은 명령이 아니라 부탁처럼 들려서 환자가 덜 긴장해요. '
          'while we prep the area가 가만히 있어야 하는 때를 알려 주고, we는 팀이 함께 준비한다는 뜻이에요.',
      decoy='the tray',
      # ko가 그대로라 검토 B가 판정한 base 오답을 둔다
      distractorsKo=['부위를 살피는 동안 가만히 계셔 보세요.', '부위를 준비하는 동안 소독제가 차갑게 닿아요.'],
      blank=['room', 'tray', '*area', 'chart'])  # base 그대로 — 빈칸 앞뒤가 같고 검토 B가 통과시킨 값

# K4 2.2 — 레벨 판정은 마취과
newkp(2, 2, '블록 레벨이 수술에 맞는지는 마취과가 판정함(검토 A K4); +w-anesthesiologist·w-check, −w-look·w-right',
      'will check',
      ko='그 레벨이 수술에 맞는지는 마취과 의사가 확인할 거예요.',
      chunks=['The anesthesiologist', 'will check', 'that level', 'for your surgery', '.'],
      words=['w-anesthesiologist', 'w-check', 'w-level', 'w-surgery'],
      tag='확인 연결', icon='check',
      why='The anesthesiologist will로 누가 확인하는지 밝혀요. 레벨이 수술에 맞는지 판정하는 일은 마취과가 해서, '
          '간호사는 맞다고 말하지 않고 이어 줘요.',
      decoy='will rinse',
      distractorsKo=['그 레벨이 수술에 맞는지는 마취과 의사가 설명할 거예요.', '느끼신 곳을 마취과 의사에게 그대로 전할게요.'],
      # level 자리의 rash·bruise는 「발진을 확인할 거예요」로 그럴듯해 check 자리로 옮김
      blank=['fold', 'staple', '*check', 'pour'],
      _moved={'w-look': ex('3.1'), 'w-right': ex('4.2')})

# K5 3.0 — 확인 전에 just로 소리를 깎아내리지 않는다
newkp(3, 0, '확인하기 전에 just로 소리를 깎아내리지 않고 확인하겠다는 말을 붙임(검토 A K5); +w-check',
      'is the monitor',
      ko='그 삐 소리는 모니터가 수치를 추적하는 소리예요 — 확인해 볼게요.',
      chunks=['That beeping', 'is the monitor', 'tracking your numbers', '— let me check', '.'],
      words=['w-beep', 'w-monitor', 'w-track', 'w-number', 'w-check'],
      tag='소리 설명', icon='monitor',
      why='That beeping is the monitor로 소리의 정체를 먼저 알려요. '
          'let me check를 붙여 설명으로 끝내지 않고 수치를 직접 보겠다고 말해요.',
      decoy='is the pump',
      distractorsKo=['그 삐 소리는 모니터가 맥박을 세는 소리예요 — 확인해 볼게요.', '그 삐 소리가 왜 나는지 모니터와 전극을 함께 확인해 볼게요.'],
      blank=['*monitor', 'pump', 'cuff', 'bed'])  # base 그대로

# K6 4.1 — 아프지 않다는 약속 대신
newkp(4, 1, '블록이 실패할 수 있어 아프지 않다고 약속하지 않음(검토 A K6); words 그대로',
      'at times',
      ko='통증은 없어야 하고, 가끔 눌리는 느낌만 있을 거예요.',
      chunks=["You shouldn't feel", 'pain', ', just some pressure', 'at times', '.'],
      words=['w-feel', 'w-pain', 'w-pressure'],
      tag='감각 안내', icon='faceWorried',
      why="You shouldn't feel pain은 아프지 않다는 약속이 아니라 아프면 예상과 다른 일이라는 뜻이에요. "
          'just some pressure로 느낄 수 있는 감각을 미리 알려요.',
      decoy='at night',  # base 그대로
      distractorsKo=['통증은 없어야 하고, 가끔 차가운 느낌만 있을 거예요.', '통증은 없어야 하고, 계속 눌리는 느낌만 있을 거예요.'],
      blank=['warmth', 'tapping', 'buzzing', '*pressure'])  # base 그대로

# K7 7.1 — 쓸지는 마취과가 정한다. 묻는 말로
newkp(7, 1, '수액·승압제를 쓸지는 마취과가 정해 제안이 아니라 질문으로(검토 A K7); −w-give',
      'have ephedrine ready',
      ko='수액을 쓸까요, 에페드린도 준비해 둘까요?',
      chunks=['Do you want', 'fluids', ', and should I', 'have ephedrine ready', '?'],
      words=['w-fluid', 'w-ephedrine', 'w-ready'],
      tag='대응 질문', icon='pill',
      why='Do you want fluids로 쓸지를 묻고 should I have ephedrine ready로 내가 준비할 일을 물어요. '
          '수액과 약을 쓸지는 마취과가 정해요.',
      decoy='have ephedrine folded',  # 검토 B가 a warmer ready를 약 바꾸기로 떨어뜨림
      distractorsKo=['수액 속도를 올릴까요, 에페드린도 준비해 둘까요?', '수액을 쓸까요, 에페드린 라벨도 읽을까요?'],
      # 질문 꼴에서는 base의 blankets·towels·pillows가 「담요가 필요하세요?」로 그럴듯해 ready 자리로 옮김
      blank=['*ready', 'draped', 'stapled', 'scrubbed'],
      _moved={'w-give': ex('11.4')})

# K8 12.2 — 두통이 생긴 뒤의 완화(예방이 아님)
newkp(12, 2, '눕기·수분은 예방 근거가 없어 두통이 생긴 뒤 덜어 주는 방법으로(검토 A K8); +w-headache, −w-help',
      'and staying hydrated',
      ko='두통이 생기면 누워 있고 수분을 잘 유지하는 게 덜어 줄 수 있어요.',
      chunks=['If a headache starts', ', lying down', 'and staying hydrated', 'can ease it', '.'],
      words=['w-headache', 'w-hydrated'],
      tag='완화 안내', icon='coffee',
      why='If a headache starts로 두통이 생긴 뒤의 이야기라고 먼저 밝혀요. '
          'can ease it은 없애 준다는 약속이 아니라 덜어 줄 수 있다는 말이에요.',
      decoy='and staying warm',
      distractorsKo=['두통이 생기면 누워 있고 저희에게 알리는 게 좋아요.', '두통이 생기면 누워 계시고 물을 손 닿는 곳에 두세요.'],
      # resting이 새 문장에 없어 hydrated 자리로
      blank=['*hydrated', 'sore', 'feverish', 'anxious'])

# K9 14.1 — 부위를 먼저 말해 주지 않고 환자가 직접 가리키게
newkp(14, 1, '답을 넣어 묻지 않고 환자가 수술 부위를 직접 가리키게 함(검토 A K9); +w-point, −w-shoulder·w-match',
      'your surgical site',
      ko='수술 부위를 저에게 가리켜 주시겠어요?',
      chunks=['Can you point', 'to', 'your surgical site', 'for me', '?'],
      words=['w-point', 'w-surgical', 'w-site'],
      tag='부위 확인', icon='compass',
      why='Can you point to로 환자가 수술 부위를 직접 가리키게 해요. '
          '부위 이름을 먼저 말하지 않아야 환자가 맞다고만 답하는 일을 피할 수 있어요.',
      decoy='your surgical gown',
      distractorsKo=['수술 부위를 말로 알려 주시겠어요?', '수술 부위에 표시된 걸 저에게 보여 주시겠어요?'],
      # base의 team·bed는 가리킬 수 있는 것이라 뺌 — 모두 가리킬 수 없는 것
      blank=['date', 'history', '*site', 'schedule'])

# K10 14.2 — 표시는 시술하는 사람이 한다
newkp(14, 2, '부위 표시는 시술하는 사람이 하므로 간호사는 있는 표시를 확인하고 대조함(검토 A K10); +w-check',
      'with the team',
      ko='표시를 확인하고 팀과 함께 대조할게요.',
      chunks=["We'll check", 'the mark', 'and verify it', 'with the team', '.'],
      words=['w-check', 'w-mark', 'w-verify', 'w-team'],
      tag='표시와 대조', icon='check',
      why="We'll check the mark는 이미 되어 있는 표시를 확인한다는 말이에요. "
          '표시는 시술하는 사람이 하고, 간호사는 팀과 함께 그 표시를 대조해요.',
      decoy='with the curtain',  # base(검토 B 값) 그대로
      distractorsKo=['표시를 확인하고 동의서와 함께 대조할게요.', '표시가 안 보이면 팀에 바로 말할게요.'],
      # mark가 명사가 되면서 site·chart류가 그럴듯해져 team 자리로 옮김
      blank=['pillow', '*team', 'blanket', 'drape'])

# K11 15.2 — 승압제 투여를 의사에게 지시하지 않는다
newkp(15, 2, '마취과 의사에게 투여를 지시하지 않고 도움을 부르고 가져오는 말로(검토 A K11, 요청서 결정 4); −w-push',
      'the fluids and pressors',
      ko='도움을 요청할게요 — 수액과 승압제를 가져올게요.',
      chunks=["I'm calling", 'for help', "— I'll bring", 'the fluids and pressors', '.'],
      words=['w-call', 'w-help', 'w-fluid', 'w-pressor'],
      tag='대응 보고', icon='siren',
      why="I'm calling for help로 도움 요청을 먼저 알리고 I'll bring으로 내가 가져올 것을 말해요. "
          '승압제를 쓸지와 용량은 마취과가 정해요.',
      decoy='the fluids and numbness',
      distractorsKo=['도움을 요청할게요 — 수액과 기도 카트를 가져올게요.', '도움을 요청할게요 — 승압제 용량을 복창할게요.'],
      # bring 뒤에서는 base의 lines·bags·pads가 그럴듯한 다른 준비물이 된다
      blank=['scrubs', '*pressors', 'clipboards', 'gowns'],
      _moved={'w-push': ex('15.4')})

# K12 16.2 — 도움 요청은 간호사가 스스로
newkp(16, 2, '의사에게 도움을 부르라고 시키지 않고 스스로 부른다고 말함(검토 A K12); words 그대로',
      'for possible seizures',
      ko='도움을 요청할게요 — 경련 가능성에 대비합시다.',
      chunks=["I'm calling", 'for help', "— let's prepare", 'for possible seizures', '.'],
      words=['w-call', 'w-help', 'w-prepare', 'w-possible', 'w-seizure'],
      tag='대응 제안', icon='siren',
      why="I'm calling for help로 내가 하는 일을 먼저 말하고 let's prepare로 함께 대비하자고 제안해요. "
          'for possible seizures는 아직 일어나지 않은 일에 대비한다는 뜻이에요.',
      decoy='for possible pillows',
      distractorsKo=['도움을 요청할게요 — 심정지 가능성에도 대비합시다.', '도움을 요청할게요 — 흡인기와 산소를 챙깁시다.'],
      # base의 parades·picnics는 장면과 동떨어진 말 — 병원 낱말이지만 약물 독성에 대비할 일이 아닌 것으로(visitors는 base)
      blank=['stitches', '*seizures', 'checkups', 'visitors'])

# K13 17.1 — 아트로핀 투여를 간호사가 정하지 않는다
newkp(17, 1, '아트로핀 투여를 정하지 않고 가져오는 말로(검토 A K13, 요청서 결정 4); +w-grab·w-right, −w-give',
      'and the crash cart',
      ko='지금 바로 아트로핀과 응급 카트를 가져올게요.',
      chunks=["I'll grab", 'the atropine', 'and the crash cart', 'right now', '.'],
      words=['w-grab', 'w-atropine', 'w-crash', 'w-cart', 'w-right'],
      tag='대응 보고', icon='pill',
      why="I'll grab은 내가 바로 움직이겠다는 짧은 말이에요. right now가 지금 곧바로 가져온다는 뜻을 더해요. "
          '아트로핀을 쓸지는 마취과가 정해요.',
      decoy='and the meal cart',
      distractorsKo=['지금 바로 아트로핀과 응급 카트, 패드를 가져올게요.', '응급 카트를 침대 바로 옆에 붙여 둘게요.'],
      blank=['linen', 'laundry', '*crash', 'lab'])  # base 그대로

# K14 17.2 — 의사에게 하는 명령형이 아니라 내가 준비한다는 말
newkp(17, 2, '의사에게 하는 명령형을 내가 준비한다는 말로(검토 A K14); +w-atropine, −w-ready·w-respond',
      'for pacing',
      ko='아트로핀이 듣지 않으면 페이싱을 준비할게요.',
      chunks=["I'll set up", 'for pacing', 'if the atropine', "doesn't work", '.'],
      words=['w-pacing', 'w-atropine'],
      tag='대비 보고', icon='monitor',
      why="if the atropine doesn't work로 다음 단계로 가는 조건을 붙여요. set up은 준비한다는 말이고, "
          '페이싱을 시작할지는 마취과가 정해요.',
      decoy='for questions',  # base(검토 B 값) 그대로
      # 옛 오답2 「아트로핀은 이미 들어가는 중이에요」는 지시 없이 약이 들어갔다는 말이라 버림
      distractorsKo=['아트로핀이 듣지 않으면 페이싱과 CPR을 준비할게요.', '페이싱 패드가 피부에 잘 붙는지 눌러 볼게요.'],
      blank=['singing', 'sneezing', '*pacing', 'sleeping'],  # base 그대로(검토 B 값)
      _moved={'w-respond': ex('17.4')})

# K15 19.1 — 명령형 → 내가 준비하고 있다는 말
newkp(19, 1, '의사에게 하는 명령형을 내가 준비한다는 말로(검토 A K15); words 그대로',
      'suction and oxygen',
      ko='흡인기와 산소를 준비할게요.',
      chunks=["I'm getting", 'suction and oxygen', 'ready', '.'],
      words=['w-suction', 'w-oxygen', 'w-ready'],
      tag='준비 보고', icon='siren',
      why="I'm getting ... ready는 부탁이 아니라 내가 지금 준비한다고 알리는 말이에요. "
          '장비 이름 둘을 and로 이어 빠르게 전해요.',
      decoy='suction and gently',
      distractorsKo=['흡인기와 백 마스크를 준비할게요.', '흡인기를 켜서 바로 건넬게요.'],
      blank=['scissors', 'tape', 'linen', '*suction'])  # base 그대로

# K16 19.2 — 항경련제는 묻고, 도움은 스스로 부른다
newkp(19, 2, '항경련제를 준비할지 묻고 도움은 스스로 부름(검토 A K16, 요청서 결정 4); words 그대로',
      'a benzodiazepine',
      ko='도움을 요청할게요 — 벤조디아제핀을 준비할까요?',
      chunks=["I'm calling", 'for help', '— want me', 'to draw up', 'a benzodiazepine', '?'],
      words=['w-draw', 'w-benzodiazepine', 'w-call', 'w-help'],
      tag='대응 질문', icon='siren',
      why="I'm calling for help로 도움 요청을 먼저 알리고 want me to로 약을 준비할지 물어요. "
          '항경련제를 쓸지는 마취과가 정해서 간호사는 묻고 준비해요.',
      decoy='a bath towel',  # base(검토 B 값) 그대로
      distractorsKo=['도움을 요청할게요 — 벤조디아제핀을 가져올까요?', '도움을 요청할게요 — 벤조디아제핀 용량을 복창할까요?'],
      # base의 lock은 lock up(약을 잠가 두다)으로 말이 된다 — 모두 up과 어울리지만 약에는 맞지 않는 동사로
      blank=['fold', 'wrap', '*draw', 'tie'])

# K17 20.1 — 전환 통보가 아니라 마취과 의사의 설명으로 잇는다
newkp(20, 1, '전환 결정·설명·동의는 마취과 의사 몫이라 통보하지 않고 설명으로 이음(검토 A K17); +w-anesthesiologist, −w-general·w-anesthesia',
      'the switch',
      ko='전환은 마취과 의사가 설명해 드릴 거예요 — 편안함과 안전을 위한 거예요.',
      chunks=['The anesthesiologist', 'will explain', 'the switch', "— it's for your comfort and safety", '.'],
      words=['w-anesthesiologist', 'w-switch', 'w-comfort', 'w-safety'],
      tag='전환 안내', icon='shield',
      why='The anesthesiologist will explain으로 전환을 설명할 사람을 먼저 알려요. '
          "it's for your comfort and safety는 결과를 약속하지 않고 왜 바꾸는지를 말해요.",
      decoy='the stretcher',
      distractorsKo=['전환은 마취과 의사가 설명해 드릴 거예요 — 궁금한 점을 모두 물어보세요.',
                     '전환은 마취과 의사가 결정해요 — 저는 곁에서 손을 잡고 있을게요.'],
      # general이 새 문장에 없어 safety 자리로(역할 이름 자리는 다른 직종이 그럴듯해 피함)
      blank=['gauze', 'wristband', 'tubing', '*safety'],
      _moved={'w-general': ex('20.3')})

# K18 20.2 — 아무것도 못 느낀다는 약속 대신
newkp(20, 2, '아무것도 느끼지 않는다고 약속하지 않고 팀이 지켜본다고 말함(검토 A K18); +w-team·w-watch·w-closely, −w-feel',
      'will watch you closely',
      ko='완전히 잠드시고, 팀이 곁에서 자세히 지켜볼 거예요.',
      chunks=["You'll be", 'fully asleep', ', and the team', 'will watch you closely', '.'],
      words=['w-fully', 'w-asleep', 'w-team', 'w-watch', 'w-closely'],
      tag='감시 안내', icon='magnify',
      why="You'll be fully asleep으로 어떤 상태가 되는지 말하고 the team will watch you closely로 잠든 뒤에도 "
          '팀이 지켜본다고 알려요. 느낌을 약속하지 않고 팀이 하는 일을 말해요.',
      decoy='will call you shortly',
      distractorsKo=['완전히 잠드시고, 팀이 곁에서 호흡을 지켜볼 거예요.', '잠드시기까지 팀이 곁에서 말을 걸어 드릴 거예요.'],
      blank=['bravely', 'loudly', '*fully', 'proudly'])  # base 그대로 — 빈칸 앞뒤(You'll be ___ asleep)가 바뀌지 않음

# ── 2. keyPhrase chunks 다시 자르기 8 (en 그대로, §9-3 값) ────────────────────────


def recut(ref, chunks, slot, decoy=None, why_decoy=''):
    si, i = map(int, ref.split('.'))
    s = sit(doc, si, TT[si])['sentences'][i]
    old = list(s['chunks'])
    assert s['en'] in KPS and s['en'] not in KP, s['en']
    assert join_chunks(old) == s['en'] == join_chunks(chunks), (old, chunks)  # base en = 새 chunks를 이은 값
    assert ' / '.join(chunks) in REVIEW_A, chunks
    assert old != chunks
    pos, od = blank_pos(s), s['decoy']
    s['chunks'] = chunks
    CH.append({'kind': 'sentence', 'situation': TT[si], 'index': i, 'fields': ['chunks'],
               'why': f"keyPhrase chunks가 구 경계를 끊음({' / '.join(old[:-1])}) → {' / '.join(chunks[:-1])} — 문장은 그대로"})
    if decoy:
        s['decoy'] = decoy
        NOTE.append(f'재절단 {ref} decoy {od!r} → {decoy!r}: {why_decoy}')
    assert s['decoy'] not in chunks and s['decoy'] not in s['en']
    assert (s['decoy'][:1] if s['decoy'][:1] in ',—' else '') == (slot[:1] if slot[:1] in ',—' else ''), (slot, s['decoy'])
    assert V.meaningful_chunks(chunks) >= V.min_chunks_for(s['en']) and not V.dangling_chunks(chunks)
    assert V.assembles_to(chunks, s['en']) and blank_pos(s) == pos
    assert any(V.count_word_occurrences(c, s['blank']['answer']) == 1 for c in chunks)  # blank가 새 chunks와 어긋나지 않음
    READ.append((ref + ' 재절단', s, wrong_with(chunks, slot, s['decoy'])))


recut('5.1', ['Bupivacaine 0.5 percent', '— is that', "what's drawn up", '?'], "what's drawn up", "what's cleaned up",
      '새 조각 자리에 그대로 끼우면 「is that what\'s labeled?」로 라벨을 확인하는 그럴듯한 다른 말이 됨')
recut('6.1', ['Take', 'a slow, easy breath', 'for me', '— how does that feel', '?'], 'a slow, easy breath')
recut('8.1', ["You shouldn't feel", 'anything sharp', '— thank you', 'for telling me', '.'], 'for telling me', 'for asking me',
      '조각이 for telling me로 묶여 for asking은 모양이 모자람(틀린 조립문은 base와 같음)')
recut('9.1', ['Which leg', ', and', 'how far down', 'did it go', '?'], 'Which leg')
recut('10.1', ['Let me check', 'your bladder', 'with', 'a quick scan', '.'], 'a quick scan', 'a quick press',
      '조각이 a quick scan으로 묶여 press는 모양이 모자람(틀린 조립문은 base와 같음)')
recut('13.1', ['Take', 'a nice deep breath', 'for me', 'now and then', '.'], 'a nice deep breath', 'a nice long look',
      'Take가 따로 떨어져 Wiggle your toes가 들어갈 자리가 없어짐')
recut('14.0', ["Let's confirm together", '— which side', 'are we blocking', '?'], '— which side', '— which day',
      '조각이 대시를 달고 있어 같은 모양으로(틀린 조립문의 낱말은 base와 같음)')
recut('15.1', ["Let's support", 'her airway', 'and get ready', 'to bag her', '.'], 'to bag her', 'to pour it',
      'of the window는 새 조각 어느 자리에도 맞지 않음')

# ── 3. order 연쇄와 seed에 맞춘 정리 ────────────────────────────────────


def order_line(si, li, old_en, **new):
    l = sit(doc, si, TT[si])['order']['lines'][li]
    assert l['en'] == old_en, (si, li, l['en'])
    before = dict(l)
    l.update(new)
    assert len(l['en'].split()) <= 15 and l['icon'] in V.NB_ICONS
    NOTE.append(f'order {si} 줄{li + 1}: ' + ' · '.join(f'{k} {before[k]!r} → {l[k]!r}' for k in new if before[k] != l[k]))


def order_why(si, old_part, new_part):
    od = sit(doc, si, TT[si])['order']
    assert od['why'].count(old_part) == 1, (si, od['why'])
    od['why'] = od['why'].replace(old_part, new_part)
    NOTE.append(f'order {si} why: {old_part!r} → {new_part!r}')


# 0 — K1
order_line(0, 1, 'First, round your back out toward me, like a shrimp.',
           en='First, curl forward and round your back out, like a shrimp.', ko='먼저 앞으로 숙여 새우처럼 등을 둥글게 말아 보세요')
# 1 — K2
order_line(1, 0, "I'm cleaning your back with a cold antiseptic.",
           en="That's a cold antiseptic to clean your back.", ko='등을 닦는 차가운 소독제예요')
order_why(1, '무엇을 하는지 알리고', '등에 닿는 것이 무엇인지 알리고')
#  새 줄 1이 That's로 시작해 줄 2와 바꿔 읽어도 자연스러워짐(느낌을 말하고 그게 소독제라고 설명) → 줄 2가 it으로 줄 1을 받게
order_line(1, 1, "You'll feel cold and some pressure, but no cutting.",
           en="As we wipe it on, you'll feel cold and some pressure, but no cutting.",
           ko='그걸 바르는 동안 차갑고 약간 눌리는 느낌이 들 텐데, 칼로 자르는 건 없어요')
# 2 — 새 tagline(얼마나 무뎌졌는지 본다던데 무엇을 하면 되느냐)을 첫 줄이 「마비가 어디까지 되었는지 확인할게요」로 되풀이 → 묻는 말에 답한다
order_line(2, 0, "I'm going to check how far the numbness goes.",
           en="I'll touch you with something cold, starting low and moving up.", ko='차가운 것을 아래쪽에서 위로 올라가며 대 볼게요')
order_why(2, '무엇을 확인할지 알리고', '차가운 것을 어떻게 대 볼지 알리고')
# 7 — K7
order_line(7, 1, "Let's give fluids and have ephedrine ready.",
           en='Do you want fluids, and should I have ephedrine ready?', ko='수액을 쓸까요, 에페드린도 준비해 둘까요', note='질문')
order_why(7, '수액과 에페드린 대응을 제안하고', '수액과 약을 쓸지 묻고')
# 9 — 새 tagline은 「이상한 느낌」이라고만 말한다. 줄 3의 that shooting feeling은 옛 tagline(zing shoot down)에 기댄 말
order_line(9, 2, 'As I tell them, let me know right away if that shooting feeling returns.',
           en='As I tell them, let me know right away if that feeling returns.', ko='제가 알리는 동안 그 느낌이 다시 들면 바로 말씀해 주세요')
order_why(9, '알리는 동안 다시 찌릿하면', '알리는 동안 그 느낌이 다시 들면')
# 12 — 제목(ko는 제목을 되풀이)
od12 = sit(doc, 12, TT[12])['order']
assert od12['ko'] == '두통 예방 소통 4문장 순서'
od12['ko'] = '두통 안내 소통 4문장 순서'
NOTE.append("order 12 ko: '두통 예방 소통 4문장 순서' → '두통 안내 소통 4문장 순서'")
# 14 — K9. 줄 3·4는 그대로
order_line(14, 1, 'The right shoulder, matching your surgical site?',
           en='On that side, can you point to your surgical site for me?', ko='그쪽에서 수술 부위를 저에게 가리켜 주시겠어요')
order_why(14, '함께 확인하자며 쪽을 묻고, 그 쪽이 수술 부위와 맞는지 되묻고, 그 자리를',
          '어느 쪽인지 함께 확인하고, 수술 부위를 직접 가리키게 한 뒤, 그 자리를')
order_why(14, '대조한 뒤, 셋이 맞으면', '대조하고, 셋이 맞으면')
# 17 — K13. 줄 3은 그대로
order_line(17, 1, "Let's give atropine now and get the crash cart.",
           en="I'll grab the atropine and the crash cart.", ko='아트로핀과 응급 카트를 가져올게요')
order_why(17, '아트로핀과 카트를 준비하자고 말하고', '아트로핀과 카트를 가져오겠다고 알리고')


def reblank(ref, options, why):
    """en과 정답·정답 칸은 그대로 두고 빈칸 오답만 바꾼다 — 옛 tagline이 있어야 정답이 하나였던 곳."""
    si, i = map(int, ref.split('.'))
    assert si in SEED_SITS, ref
    s = sit(doc, si, TT[si])['sentences'][i]
    old, new = s['blank'], blank_of(options)
    assert old['answer'] == new['answer'] and (si, i) not in OLD_SENT, ref
    p = blank_pos(s)
    s['blank'] = new
    assert blank_pos(s) == p, ref
    NOTE.append(f"blank {ref} {[o['en'] for o in old['options']]} → {[o['en'] for o in new['options']]}: {why}")
    READ.append((ref + ' 빈칸', s, '-'))


SEED_SITS = {2, 5, 6, 7, 9, 11, 14, 15, 16, 17, 18, 19, 20}  # tagline이 바뀌는 상황
reblank('15.1', ['knee', 'leg', '*airway', 'foot'], '새 tagline이 팔에 힘이 없다고 말해 「팔을 받치자」가 그럴듯해짐')
reblank('20.0', ['*spinal', 'monitor', 'sedative', 'catheter'],
        '옛 tagline이 척추마취라고 말해 epidural이 걸러졌음 — 새 tagline(다리가 아직 느껴진다)과 제목(블록 실패)만으로는 epidural도 맞는 말이 됨')


def nuance(si, kind):
    n, = [n for n in sit(doc, si, TT[si])['nuance'] if n['kind'] == kind]
    return n


# N14 — 7.1에서 give가 사라져 swap 7의 words에서 뺀다
sw7 = nuance(7, 'swap')
assert sw7['words'] == ['w-fluid', 'w-ephedrine', 'w-ready', 'w-give']
sw7['words'] = ['w-fluid', 'w-ephedrine', 'w-ready']
NOTE.append('swap 7 words: w-give를 뺌(N14)')
# swap 20의 오답 앞부분 you'll be completely asleep이 새 K18(You'll be fully asleep…)과 같은 말 → 새 keyPhrase를 오답으로 가르치지 않게
# 전환 통보로 바꾼다(note 「전환 결정과 결과 장담을 간호사가 하는 말」과 그대로 맞음)
sw20 = nuance(20, 'swap')
o20 = "Yes, you'll be completely asleep, and you won't feel a single thing."
n20 = "Yes, we're switching you over now, and you won't feel a single thing."
assert sw20['options'].count(o20) == 1 and sw20['before'] == ['', o20, ''] and o20 in sw20['notes']
sw20['options'] = [n20 if o == o20 else o for o in sw20['options']]
sw20['before'] = ['', n20, '']
sw20['notes'] = {(n20 if k == o20 else k): v for k, v in sw20['notes'].items()}
NOTE.append(f'swap 20 오답: {o20!r} → {n20!r}')

# 제목 12 — 옛 제목으로 하는 고침이 모두 끝난 뒤 바꾼다
sit(doc, *TITLE[:2])['title'] = TITLE[2]
CH.append({'kind': 'title', 'situation': TITLE[1], 'to': TITLE[2],
           'why': '눕기·수분은 두통을 막지 못해 「예방」을 「안내」로(요청서 결정 5, 12.2 새 문장과 같은 이유)'})

# 메인 세션(2026-12-22) — keyPhrase가 바뀌어 예문의 쓰임이 달라진 단어 카드 셋. 뜻·단서·한국어 오답을 지금 문장들의 쓰임에 맞춘다
WORD_FIX = {
    'w-right': ({'ko': '바로', 'cue': "'지금', '여기' 같은 말 앞에 붙어 곧장 그때, 그 자리임을 힘주어 말할 때", 'distractorsKo': ['나중에', '천천히']},
                '「딱 맞는」 쓰임(옛 2.2 just right)이 없어짐 — 남은 문장은 모두 right now·right here·right away'),
    'w-mark': ({'ko': '표시', 'cue': '나중에 알아보도록 펜 따위로 남겨 둔 자국', 'distractorsKo': ['흉터', '붕대']},
               '14.2가 I\'ll mark it에서 check the mark로 바뀌어 문장 둘 다 명사로 쓰임'),
    'w-switch': ({'ko': '전환', 'cue': '한 방식에서 다른 방식으로 바꿔 가는 일', 'distractorsKo': ['고정', '복원']},
                 '20.1이 we\'ll switch to에서 explain the switch로 바뀌어 명사로만 쓰임'),
}
for wid, (vals, why) in WORD_FIX.items():
    w, = [w for w in doc['words'] if w['id'] == wid]
    assert all(w[k] != v for k, v in vals.items()), (wid, w)
    assert vals['ko'] not in [x['ko'] for x in doc['words']], wid
    NOTE.append(f"word {wid}: " + ' · '.join(f'{k} {w[k]!r} → {v!r}' for k, v in vals.items()))
    w.update(vals)
    CH.append({'kind': 'word', 'id': wid, 'fields': ['ko'], 'why': why})

# ── 4. 전체 확인 ────────────────────────────────────────────────
check(doc, list(KP))
raw = yaml.safe_dump(doc, allow_unicode=True, width=10000)
for bad in ('두통 예방', 'toward me', '저를 향해', '딱 맞아 보이', '이미 들어가는 중', 'completely asleep', 'that shooting feeling',
            'The right shoulder, matching', '오른쪽 어깨, ', '크래시 카트를', 'DOAC'):
    assert bad not in raw, bad
ens = [se['en'] for s in doc['situations'] for se in s['sentences']]
for k in KPS:
    assert ens.count(KP.get(k, k)) == 1, k
for si, s in enumerate(doc['situations']):
    ws = {w for se in s['sentences'] for w in se['words']}
    assert len(ws) >= 8, (si, len(ws))                                     # V3
    for n in s['nuance']:
        assert set(n['words']) <= ws, (si, n['kind'], n['words'])          # V15
pos, nu = positions(doc)
assert (pos, nu) == (BASE_POS, BASE_NU), (pos, nu)                         # 빈칸·뉘앙스 정답 칸 분포 그대로
for w in doc['words']:                                                     # 예문은 모두 그 단어가 든 문장이고 뜻은 그 문장의 ko(바뀐 단어)
    if w['example'] in ens:
        se, = [se for s in doc['situations'] for se in s['sentences'] if se['en'] == w['example']]
        assert w['id'] in se['words'], (w['id'], w['example'])


def bad_list_values(x, path=''):
    out = []
    if isinstance(x, dict):
        for k, v in x.items():
            out += bad_list_values(v, f'{path}.{k}')
    elif isinstance(x, list):
        for i, v in enumerate(x):
            if isinstance(v, bool) or v in ('True', 'False'):
                out.append(f'{path}[{i}]={v!r}')
            out += bad_list_values(v, f'{path}[{i}]')
    elif isinstance(x, bool) and not path.endswith('.ok'):
        out.append(f'{path}={x!r}')
    return out


assert bad_list_values(doc) == [], bad_list_values(doc)


def ko_only(d):
    c = collections.Counter()
    for s in d['situations']:
        for se in s['sentences']:
            for dk in se['distractorsKo']:
                c.update(V._ko_stems(dk) - V._ko_stems(se['ko']))
    return c


kb, kn = ko_only(BASE), ko_only(doc)
for st, c in kn.items():
    assert c <= (7 if V._KO_QUESTION_OR_NUMBER.match(st) else 5), (st, c)  # W19
decoys = collections.Counter(se['decoy'].strip().lower() for s in doc['situations'] for se in s['sentences'])
bw = collections.Counter(o['en'].strip().lower() for s in doc['situations'] for se in s['sentences']
                         for o in se['blank']['options'] if o['en'] != se['blank']['answer'])
assert max(decoys.values()) <= 3 and max(bw.values()) <= 3, (decoys.most_common(3), bw.most_common(3))  # W18
assert not set(bw) & V.NEGATING_BLANKS                                                                 # W21
mb, mn = mark_counts(BASE), mark_counts(doc)
for m in MARKS:
    assert mn[m] <= mb[m], (m, mb[m], mn[m])                               # 모양 단서 표지가 base보다 늘지 않음
hanzi = re.findall(r'[\u3040-\u30ff\u3400-\u9fff\u0400-\u04ff\u0600-\u06ff]', raw)
assert not hanzi, hanzi                                                    # 한국어 산문에 섞인 외국 글자

dump(doc, os.path.join(HERE, f'{T}.yaml'))

# ── 5. seed 변경 목록(old는 정본에서 읽음) ────────────────────────────────
TAGLINE = {
    2: "They said you'd check how numb I am — what do I need to do?",
    5: "Here's the local for the spinal — can you check it with me?",
    6: 'My chest feels a little tight — is that supposed to happen?',
    7: "We're laying her back now — tell me how her numbers look.",
    9: 'Whoa, a weird feeling just went down my leg — is that normal?',
    11: "I'm about to start her spinal — can you go over her meds with me?",
    14: 'Is this where you double-check everything before the block?',
    15: 'She says her arms feel weak now — what are you seeing?',
    16: "I'm still injecting — how's she doing on your side?",
    17: "The spinal's in — how's her heart rate doing?",
    18: 'My legs feel weak, and now my back really hurts.',
    19: "Something's wrong — he just stopped answering me!",
    20: "I can still feel my legs — does that mean you'll put me all the way to sleep now?",
}
BRIEFS = {
    1: '무균 준비 동안 환자에게 절차를 설명하고 안심시키세요.',
    12: '척추마취 후 두통 안내와 대처를 환자에게 설명하세요.',
    20: '부위마취 실패로 전신마취 전환이 필요한 환자의 걱정을 듣고 마취과 의사의 설명으로 이어 주세요.',
}
GOALS = {
    4: [None, '느낄 수 있는 감각을 미리 알리고 곁을 지킨다'],
    17: [None, 'atropine과 응급 장비를 신속히 준비한다'],
    20: ['블록이 충분하지 않았음을 알리고 전환 설명을 마취과 의사에게 잇는다', '잠든 뒤에도 팀이 곁에 있음을 알려 안심시킨다'],
}
SEED = []


def seed(si, field, new):
    c = CANON[si]
    old = c['persona'][field.split('.')[1]] if field.startswith('persona.') else c[field]
    assert old != new, (si, field)
    for v in (new if isinstance(new, list) else [new]):
        if not (isinstance(old, list) and v in old):
            assert v in OWNER or v in BRIEF, (si, field, v)                # 값은 요청서·BRIEF 그대로
    SEED.append({'situation': si, 'title': c['title'], 'field': field, 'old': old, 'new': new})


for si in range(21):
    if si == TITLE[0]:
        seed(si, 'title', TITLE[2])
    if si == 5:
        seed(si, 'persona.speakingStyle', '확인을 청하고 함께 읽는다')
    if si in TAGLINE:
        seed(si, 'tagline', TAGLINE[si])
    if si in BRIEFS:
        seed(si, 'brief', BRIEFS[si])
    if si in GOALS:
        cur = CANON[si]['goals']
        assert len(cur) == len(GOALS[si])
        seed(si, 'goals', [g or c for g, c in zip(GOALS[si], cur)])
assert collections.Counter(x['field'] for x in SEED) == {'tagline': 13, 'brief': 3, 'goals': 3, 'persona.speakingStyle': 1, 'title': 1}
with io.open(os.path.join(HERE, f'seed-{T}.yaml'), 'w', encoding='utf-8') as f:
    f.write(f'# {T} seed 변경 목록 — 메인 세션이 정본 nurse/topics/or.yaml(theme: {T})에 적용한다.\n'
            '# situation은 0부터(정본의 이 주제 항목 순서), old는 지금 정본 값 그대로(kp 스크립트가 정본에서 읽음), goals는 목록 전체.\n'
            '# title은 참고용(지금 정본 제목). 값은 요청서 결정 5와 BRIEF 그대로 — 더하거나 바꾼 값 없음.\n'
            '# keyPhrases 18줄(같은 상황의 keyPhrases 목록에서 옛 → 새, 순서 그대로 — in-json과 같음):\n')
    for si, _, o, n in K18:
        f.write(f'#   {si}: {o}  →  {n}\n')
    yaml.safe_dump(SEED, f, allow_unicode=True, sort_keys=False, width=10000)

# ── 6. 저작 입력 in-json — 상황은 번호로 찾고, 지금 값은 옛 값이거나 새 값이어야 한다(다시 돌려도 같음) ─────────
JP = os.path.join(HERE, f'in-{T}.json')
jraw = io.open(JP, encoding='utf-8').read()
JD = json.loads(jraw)
assert json.dumps(JD, ensure_ascii=False, indent=1) == jraw                # 서식이 같다
assert len(JD['situations']) == 21
for si, js in enumerate(JD['situations']):
    assert 'persona' not in js
    want = [KP.get(k, k) for k in CANON[si]['keyPhrases']]
    assert js['keyPhrases'] in (CANON[si]['keyPhrases'], want), si
    js['keyPhrases'] = want
    mine = {x['field']: x for x in SEED if x['situation'] == si}
    for k in ('title', 'tagline', 'brief', 'goals', 'room', 'role', 'skills'):
        if k in mine:
            assert js[k] in (mine[k]['old'], mine[k]['new']), (si, k, js[k])
            js[k] = mine[k]['new']
        elif k in js:
            assert js[k] == CANON[si][k], (si, k)
io.open(JP, 'w', encoding='utf-8').write(json.dumps(JD, ensure_ascii=False, indent=1))

append_changes(os.path.join(HERE, f'changes-{T}.yaml'), CH)

# ── 7. 읽을 거리 ─────────────────────────────────────────────────
if '-v' in sys.argv:
    for ref, s, wrong in READ:
        print(f"\n[{ref}] {s['en']} | {s['ko']}  ({klen(s['ko'])}자) {s['tag']}·{s['icon']}")
        for x in s['distractorsKo']:
            print(f'    X {x}  ({klen(x)}자)')
        print(f"    decoy {s['decoy']!r}: {wrong}")
        for o in s['blank']['options']:
            print(f"    blank {'*' if o['en'] == s['blank']['answer'] else ' '} "
                  + re.sub(r'(?<![\w-])' + re.escape(s['blank']['answer']) + r'(?![\w-])', '[' + o['en'] + ']', s['en'], count=1))
    for x in SEED:  # 새 tagline과 학습자 말이 세 낱말 넘게 겹치는 곳
        if x['field'] == 'tagline':
            s = doc['situations'][x['situation']]
            def tri(t):
                k = re.findall(r"[a-z'-]+", t.lower())
                return {' '.join(k[i:i + 3]) for i in range(len(k) - 2)}
            for t in [se['en'] for se in s['sentences']] + [l['en'] for l in s['order']['lines']]:
                if tri(t) & tri(x['new']):
                    print('  tagline 겹침', x['situation'], sorted(tri(t) & tri(x['new'])), '|', t)
print('\n'.join('  note: ' + n for n in NOTE))
print('  모양 단서 표지(base → 지금):', {m: (mb[m], mn[m]) for m in MARKS if mb[m] or mn[m]})
print('  오답 전용 어간 5회:', {k: v for k, v in kn.items() if v >= 5}, '· 늘어난 것:', {k: (kb[k], v) for k, v in kn.items() if v > kb[k] and v >= 3})
print('  빈칸 오답 3회:', {k: v for k, v in bw.items() if v >= 3}, '· decoy 2회:', {k: v for k, v in decoys.items() if v >= 2})
print('  빈칸 정답 칸:', dict(sorted(pos.items())), '· 단어', len(doc['words']))
moved = [c for c in CH if c['kind'] == 'word']
print(f"  changes {len(CH)}건(문장 {sum(c['kind'] == 'sentence' for c in CH)} · 단어 예문 {len(moved)} · 제목 {sum(c['kind'] == 'title' for c in CH)}) · seed {len(SEED)}항목")
print(f'{T}.yaml 저장')
