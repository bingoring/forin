"""or-hypothermia — keyPhrase 3문장 교체 + keyPhrase chunks 다시 자르기 15문장 + seed(tagline 20·말투 16·성격 7·mood 2·goals·brief) 변경에 맞춘 정리
(2026-12-08 OR 묶음 13 결정 4~6, '권고대로').
base-or-hypothermia.yaml → or-hypothermia.yaml (+ in-or-hypothermia.json keyPhrases 3줄·tagline 20·brief 1·goals 2, changes 이어 적기,
seed-or-hypothermia.yaml — 메인 세션이 정본에 적용할 seed 변경 목록)
근거: wip/icu-or-rest/or/fix-or-hypothermia-A.md §9-1(seed)·§9-2(K1·K3·K4)·§9-3(KP chunks), kp-2026-12-08/BRIEF.md 「or-hypothermia」.
수정 단계에서 바뀐 값(order 15 줄 2·19 줄 2, context 19 등)과 메인 세션이 정한 두 칸(20.3 오답1, 9.2 빈칸 보기 hourly)을 기준으로 한다.
seed: persona.sub·name·ageRange·gender는 21상황 모두 그대로. 5(환자)는 아무것도 바꾸지 않는다. 상황 제목도 그대로. role은 바꾸지 않는다."""
import io, json, os, re, sys, collections
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch13-1e3ed5/server/content/tools'
assert HERE == os.path.join(TOOLS, 'wip', 'kp-2026-12-08', 'or'), HERE
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, TOOLS)
import kp_common
from kp_common import *  # noqa
import verify_lesson_content
from verify_lesson_content import min_chunks_for, meaningful_chunks, dangling_chunks
assert verify_lesson_content.__file__.startswith(TOOLS + '/'), verify_lesson_content.__file__
assert kp_common.__file__.startswith(os.path.dirname(HERE) + '/'), kp_common.__file__
assert kp_common.MARK == 'keyPhrase 교체(2026-12-08 사용자 결정, 묶음 13)', kp_common.MARK

T = 'or-hypothermia'
doc = load(os.path.join(HERE, f'base-{T}.yaml'))
BASE = load(os.path.join(HERE, f'base-{T}.yaml'))  # 비교용(고치지 않음)
CANON = [s for s in load(os.path.join(TOOLS, '..', 'nurse', 'topics', 'or.yaml')) if s.get('theme') == T]  # 정본 — 읽기만
REVIEW_A = io.open(os.path.join(TOOLS, 'wip', 'icu-or-rest', 'or', f'fix-{T}-A.md'), encoding='utf-8').read()
BRIEF = io.open(os.path.join(os.path.dirname(HERE), 'BRIEF.md'), encoding='utf-8').read()
SRC = BRIEF + REVIEW_A
assert len(CANON) == 21 and [s['title'] for s in CANON] == [s['title'] for s in doc['situations']]
TT = [s['title'] for s in CANON]
CH = []
NOTE = []  # v45·v46 필드(order·nuance·decoy·why·distractorsKo·blank) 고침과 확인 — changes 목록 대상이 아님(V16은 v44만 봄)
OLD = []
KP = {}    # 옛 keyPhrase → 새 keyPhrase (in-json·_verify와 같은 값)
NEW = []   # 새 3문장(위치, 문장)

# 메인 세션이 정한 두 칸 — 그대로 둔다(끝에서 다시 확인)
PIN_203 = '체온이 아까부터 너무 높으니 가온을 늦춥시다.'
assert doc['situations'][20]['sentences'][3]['distractorsKo'][0] == PIN_203
assert [o['en'] for o in doc['situations'][9]['sentences'][2]['blank']['options']] == ['hourly', 'loudly', 'quietly', 'early']
PIN_92 = json.dumps(doc['situations'][9]['sentences'][2], ensure_ascii=False, sort_keys=True)


def blank_pos(s):
    return [o['en'] for o in s['blank']['options']].index(s['blank']['answer'])


def nuance_pos(n):
    """뉘앙스 정답 칸(slider answerAt · swap 정답 자리 · context 틀린 장면 자리)."""
    if n['kind'] == 'slider':
        return n['answerAt']
    if n['kind'] == 'swap':
        return n['options'].index(n['answer'])
    if n['kind'] == 'context':
        return tuple(i for i, sc in enumerate(n['scenes']) if not sc['ok'])
    return None


BASE_POS = collections.Counter(blank_pos(se) for s in doc['situations'] for se in s['sentences'])
assert BASE_POS == collections.Counter({0: 28, 1: 28, 2: 28, 3: 28}), BASE_POS
BASE_NU = collections.Counter((n['kind'], nuance_pos(n)) for s in doc['situations'] for n in s['nuance'])
BASE_SLIDER = collections.Counter(n['answerAt'] for s in doc['situations'] for n in s['nuance'] if n['kind'] == 'slider')


def klen(s):
    return len(re.sub(r'\s', '', s))


def blank_at(answer, others, pos):
    """정답 칸을 base 자리 그대로(blank()는 정답을 맨 앞에 둔다)."""
    b = blank(answer, others)
    o = b['options'][1:]
    o.insert(pos, {'en': answer})
    b['options'] = o
    return b


def blank_in_one_chunk(s):
    """빈칸 정답이 조각 하나 안에 낱말 경계로 들어 있는지(조각 경계를 가로지르지 않는지)."""
    a = s['blank']['answer']
    return any(verify_lesson_content.count_word_occurrences(c, a) == 1 for c in s['chunks'])


def wrong_sentences(chunks, decoy):
    """decoy를 조각 자리 하나에 바꿔 넣어 만든 조립문들(구두점 자리는 빼고)."""
    return [join_chunks(chunks[:i] + [decoy] + chunks[i + 1:]) for i, c in enumerate(chunks) if c not in ('.', '?', '!', '—')]


# ── 모양 단서 표지(BRIEF 「v46 필드 기준」) — 오답에 있고 그 문장의 정답 ko에는 없는 표지만 센다 ─────
def past_if(x):  # 받침 ㅆ + '으면'(했으면·낮췄으면)
    return any(0xAC00 <= ord(ch) <= 0xD7A3 and (ord(ch) - 0xAC00) % 28 == 20 and x[i + 1:i + 3] == '으면'
               for i, ch in enumerate(x))


def final_of(w):
    hs = [ch for ch in w if 0xAC00 <= ord(ch) <= 0xD7A3]
    return (ord(hs[-1]) - 0xAC00) % 28 if hs else None


def markers(x):
    m = set()
    if past_if(x):
        m.add('았/었으면')
    for k in ('고 나면', '고 나서', '뒤에', '다음에', '후에', '기에 앞서', '도록', '려고', '물어볼게요', '전에'):
        if k in x:
            m.add(k)
    if re.search(r'[가-힣]면(?=[\s,.?!]|$)', x):
        m.add('~면')
    if re.search(r'[가-힣] 때(?=[\s,.?!]|에|는|$)', x):
        m.add('~ㄹ 때')
    toks = x.split()
    for prev, w in zip(toks, toks[1:]):
        if '부터' in w and final_of(prev) in (4, 8):  # 받침 ㄴ·ㄹ 관형형 + 「…부터」
            m.add('관형절+부터')
    return m


def marker_counts(d):
    c = collections.Counter()
    for s in d['situations']:
        for se in s['sentences']:
            mine = markers(se['ko'])
            for dk in se['distractorsKo']:
                for k in markers(dk) - mine:
                    c[k] += 1
    return c


BASE_MARK = marker_counts(doc)

# 대화 상대를 그 사람 앞에서 부르는 역할어 — 새로 쓰는 오답(말로 하는 부분)에는 넣지 않는다
ROLE_WORDS = re.compile('마취과|마취 쪽|마취팀|마취의|순회|스크럽|동료|간호사|집도의|외과|이송|테크')


def ko_ending(x):
    x = x.rstrip('.?!')
    return '시다' if x.endswith('시다') else '요' if x.endswith('요') else x[-2:]


def check_dko(s, fact_ok=False):
    """오답 ko 기준(BRIEF 「v46 필드 기준」·지시문 「오답과 안전」).
    fact_ok: 청유(…시다) 정답에 해요체 사실문 오답 — 이 주제에서 검토 B가 쓴 꼴(base 20문장 전례)."""
    assert len(s['distractorsKo']) == 2 and s['ko'] not in s['distractorsKo']
    assert len(set(s['distractorsKo'])) == 2
    a = klen(s['ko'])
    mine = markers(s['ko'])
    for x in s['distractorsKo']:
        b = klen(x)
        assert max(a, b) / min(a, b) <= 1.25 or abs(a - b) <= 3, (s['ko'], x, a, b)  # V20
        assert not re.search(r'니다[.?!]?$', x), x                 # 합쇼체 없음(정답은 해요체·청유)
        assert not re.search('답니다|랍니다', x), x
        assert '절반' not in x, x
        if not (fact_ok and ko_ending(s['ko']) == '시다' and ko_ending(x) == '요'):
            assert ko_ending(x) == ko_ending(s['ko']), (x, s['ko'])  # 정답과 같은 어미 계열
        assert not ROLE_WORDS.search(x), x                          # 대화 상대를 3인칭으로 부르지 않음
        assert not (markers(x) - mine), ('정답에 없는 모양 단서 표지', x, markers(x) - mine)
        if '만' not in s['ko']:
            assert not re.search(r'만(?=[\s.?!,]|$)', x), x          # 오답 전용 표지 '~만'
    assert min(klen(x) for x in s['distractorsKo']) <= a, ('오답 하나는 정답 길이 이하', s['ko'])


def check_new(s, pos):
    assert len(re.findall(r'(?<![\w-])' + re.escape(s['blank']['answer']) + r'(?![\w-])', s['en'])) == 1, s['en']
    assert s['blank']['answer'] in [o['en'] for o in s['blank']['options']]
    assert len(s['blank']['options']) == 4 and len({o['en'] for o in s['blank']['options']}) == 4
    assert blank_pos(s) == pos, (s['en'], blank_pos(s), pos)
    assert blank_in_one_chunk(s), (s['en'], s['blank']['answer'], s['chunks'])
    assert s['decoy'] not in s['chunks'] and s['decoy'] not in s['en'], s['decoy']
    check_dko(s)
    assert len(s['tag']) <= 10, s['tag']
    assert s['icon'] in verify_lesson_content.NB_ICONS, s['icon']
    assert '말투' not in s['why'] and s['ko'].rstrip('.') not in s['why'], s['why']
    assert 1 <= len(re.findall(r'[.?!](?=\s|$)', s['why'])) <= 2, s['why']
    assert meaningful_chunks(s['chunks']) >= min_chunks_for(s['en']), (s['en'], s['chunks'])
    assert not dangling_chunks(s['chunks']), s['chunks']
    assert verify_lesson_content.assembles_to(s['chunks'], s['en']), (s['chunks'], s['en'])
    for w in s['words']:
        assert w in {x['id'] for x in doc['words']}, w
        assert verify_lesson_content.word_appears(s['en'], word(doc, w)['en']), (w, s['en'])
    ws = wrong_sentences(s['chunks'], s['decoy'])
    assert s['en'] not in ws
    NOTE.append({'kind': 'new decoy', 'en': s['en'], 'decoy': s['decoy'], 'wrong': ws})


def recut(si, index, en, old_chunks, chunks, extra=None, intended=None, slot=None):
    """en은 그대로 두고 chunks만 구 경계로 다시 자른다(필요하면 decoy도 새 조각 자리에 맞춘다).
    old_chunks로 지금 base의 chunks와 같은지 먼저 확인한다.
    decoy를 바꿀 때는 base에서 decoy가 만들던 틀린 조립문을 그대로 남긴다(재절단이 오답의 뜻을 바꾸지 않게) —
    base decoy가 어느 자리에도 맞지 않던 문장은 intended(새 조각 하나에 끼운 틀린 조립문)를 준다.
    decoy를 그대로 둘 때는 slot(새 조각 하나)에 끼운 틀린 조립문을 note로 남긴다."""
    title = TT[si]
    s = sent(doc, si, title, index, en)
    assert en in KPS, ('keyPhrase가 아님', en)
    assert s['chunks'] == old_chunks, (title, index, s['chunks'])
    assert join_chunks(old_chunks) == en, (join_chunks(old_chunks), en)
    assert join_chunks(chunks) == en, (join_chunks(chunks), en)
    assert verify_lesson_content.assembles_to(chunks, en), (chunks, en)
    pos = blank_pos(s)
    old_decoy = s['decoy']
    s['chunks'] = chunks
    if extra:
        s.update(extra)
    assert blank_pos(s) == pos
    assert s['decoy'] not in s['chunks'] and s['decoy'] not in s['en'], s['decoy']
    assert meaningful_chunks(s['chunks']) >= min_chunks_for(s['en']), (s['en'], s['chunks'])
    assert not dangling_chunks(s['chunks']), s['chunks']
    assert blank_in_one_chunk(s), (title, index, s['blank']['answer'], s['chunks'])  # blank가 새 chunks와 어긋나지 않음
    assert json.dumps(chunks, ensure_ascii=False) in BRIEF, (si, index, chunks)      # BRIEF 값 그대로
    CH.append({'kind': 'sentence', 'situation': title, 'index': index, 'fields': ['chunks'],
               'why': f"keyPhrase chunks가 구 경계를 끊음({' / '.join(old_chunks[:-1])}) → {' / '.join(chunks[:-1])} — 문장은 그대로"})
    if extra and 'decoy' in extra:
        before = set(wrong_sentences(old_chunks, old_decoy))
        after = wrong_sentences(chunks, s['decoy'])
        same = [x for x in after if x in before]
        if intended:
            assert not same and intended in after, (title, index, before, after)
            same = [intended + ' (base decoy는 맞는 자리가 없었음: ' + ' | '.join(sorted(before)) + ')']
        assert same, (title, index, '새 decoy가 base의 틀린 조립문을 남기지 않음', before, after)
        NOTE.append({'kind': 'sentence', 'situation': title, 'index': f'{si}.{index}', 'fields': ['decoy'],
                     'decoy': f'{old_decoy!r} → {s["decoy"]!r}', 'wrong': same,
                     'why': '새 조각에 맞는 자리가 없어진 decoy를 같은 자리·같은 모양으로'})
    else:
        assert slot in s['chunks'], (title, index, slot, s['chunks'])
        wrong = join_chunks([s['decoy'] if c == slot else c for c in s['chunks']])
        NOTE.append({'kind': 'sentence', 'index': f'{si}.{index}', 'decoy 그대로': s['decoy'], 'slot': slot, 'wrong': wrong,
                     'base wrong': sorted(set(wrong_sentences(old_chunks, old_decoy)))})
    return s


def order_line(si, li, old_en, new):
    od = sit(doc, si, TT[si])['order']
    l = od['lines'][li]
    assert l['en'] == old_en, (si, li, l['en'])
    l.update(new)
    assert len(l['en'].split()) <= 15, l['en']
    assert l['icon'] in verify_lesson_content.NB_ICONS, l['icon']
    NOTE.append({'kind': 'order', 'situation': TT[si], 'line': li, 'fields': sorted(new), 'en': l['en'], 'ko': l['ko']})


def fix_dko(si, index, en, i, old, new, why, fact_ok=False):
    """tagline을 고친 뒤 정답이 둘로 읽히는 오답 하나를 바꾼다(lesson 파일만)."""
    s = sent(doc, si, TT[si], index, en)
    assert s['distractorsKo'][i] == old, (si, index, s['distractorsKo'])
    s['distractorsKo'][i] = new
    check_dko(s, fact_ok)
    NOTE.append({'kind': 'distractorsKo', 'index': f'{si}.{index}', 'old': old, 'new': new, 'why': why})


def fix_blank_option(si, index, en, old, new, why):
    s = sent(doc, si, TT[si], index, en)
    opts = [o['en'] for o in s['blank']['options']]
    assert old in opts and new not in opts and old != s['blank']['answer'], (si, index, opts)
    pos = blank_pos(s)
    s['blank']['options'][opts.index(old)] = {'en': new}
    assert blank_pos(s) == pos
    assert verify_lesson_content.count_word_occurrences(s['en'], new) == 0
    NOTE.append({'kind': 'blank option', 'index': f'{si}.{index}', 'old': old, 'new': new, 'why': why})


def nuance_of(si, kind):
    ns = [n for n in sit(doc, si, TT[si])['nuance'] if n['kind'] == kind]
    assert len(ns) == 1, (si, kind)
    return ns[0]


# 저작 입력 in-json(정본과 같은 keyPhrases 63문장) — 재절단 문장이 keyPhrase인지 대조
JP = os.path.join(HERE, f'in-{T}.json')
JD = json.loads(io.open(JP, encoding='utf-8').read())
KPS = [k for s in CANON for k in s['keyPhrases']]  # 정본 기준(in-json은 다시 돌리면 새 값이라 정본으로 본다)
assert len(KPS) == 63 and len(set(KPS)) == 63


def examples_of(o):
    return {w['id'] for w in doc['words'] if w.get('example') == o}


# ── 1. keyPhrase 문장 교체 3 (검토 A §9-2 K1·K3·K4, BRIEF 값) ─────────────────────────────

# 1-1. K1 5.2 — 결과를 장담하지 않는 약속(상대는 65세 여성 환자)
o = "We'll keep you warm and comfortable during surgery."
OLD.append(o)
assert examples_of(o) == {'w-comfortable', 'w-during', 'w-surgery'}
s52 = replace(doc, CH, 5, TT[5], 2, o, {
    'en': "We'll work to keep you warm and comfortable during surgery.",
    'ko': '수술 동안 따뜻하고 편안하시도록 힘쓸게요.',
    'chunks': ["We'll work to", 'keep you', 'warm and comfortable', 'during surgery', '.'],
    'words': ['w-keep', 'w-warm', 'w-comfortable', 'w-during', 'w-surgery'],
    'tag': '힘쓰겠다는 말',  # 안심 말 → 결과를 장담하지 않고 애쓰겠다는 약속
    'icon': 'shield',        # base 그대로
    'why': ("We'll work to는 결과를 장담하지 않고, 팀이 그렇게 되도록 애쓰겠다는 말이에요. "
            'warm and comfortable로 환자가 가장 바라는 두 가지를 짚어요.'),
    # base 그대로 — 'during surgery' 자리(전치사구): "…warm and comfortable in the unit."은 ko '수술 동안'과 어긋남
    'decoy': 'in the unit',
    # 하나는 같은 틀·한 군데(편안하시도록 힘쓸게요의 대상만 환자 → 보호자 — 여전히 장담하지 않는 약속),
    # 하나는 참인 사실(수술실 온도). 결과 보장·지킬 수 없는 약속·아이 대하듯 하는 말·걱정을 무시하는 말·
    # 5.0(체온 확인)·5.1(담요)과 겹치는 말은 쓰지 않음. 「~도록」은 정답에도 있어 오답에만 몰린 표지가 아님
    'distractorsKo': ['수술 동안 보호자분도 편안하시도록 힘쓸게요.',
                      '수술실은 대기실보다 조금 서늘해요.'],
    # base 정답·오답 그대로(정답 칸 0번) — 'warm and ___'에 confident·quiet·busy는 환자를 두고 애쓸 상태가 아님
    'blank': blank_at('comfortable', ['confident', 'quiet', 'busy'], 0),
}, ['en', 'ko', 'chunks'],
    "We'll keep you warm and comfortable during surgery → We'll work to keep you warm and comfortable during surgery."
    '(결과를 장담하지 않는 약속으로 — 검토 A K1); words 그대로')
check_new(s52, 0)
KP[o] = s52['en']
NEW.append(('5.2', s52))

# 1-2. K3 15.0 — 원인을 단정하지 않고 가능성으로(상대는 마취과 의사, 33도에서 출혈)
o = 'Her hypothermia is impairing coagulation.'
OLD.append(o)
assert examples_of(o) == {'w-impair', 'w-coagulation'}
s150 = replace(doc, CH, 15, TT[15], 0, o, {
    'en': 'Her hypothermia may be impairing coagulation.',
    'ko': '저체온 때문에 응고가 잘 안 되는 것일 수 있어요.',
    'chunks': ['Her hypothermia', 'may be impairing', 'coagulation', '.'],
    'words': ['w-hypothermia', 'w-impair', 'w-coagulation'],
    'tag': '원인 가능성',   # 원인 설명 → 단정하지 않는 가능성
    'icon': 'faceWorried',  # base 그대로
    'why': ('Her hypothermia를 주어로 의심되는 원인을 먼저 짚되, may be impairing으로 단정하지 않고 가능성으로 말해요. '
            '출혈의 원인 판단은 의사가 해요.'),
    # 'coagulation' 자리(명사): "Her hypothermia may be impairing the suction."은 ko '응고'와 어긋나고 처치를 대신하지 않음.
    # base 'in the field'는 새 조각 어느 자리에도 맞지 않고(전치사구), 새 tagline 15가 the field를 말함
    'decoy': 'the suction',
    # 하나는 같은 틀·한 군데(응고 → 약 대사 — 여전히 가능성으로 말하고, 응고 문제를 체온과 무관하다고 하지 않음),
    # 하나는 참인 사실(저체온과 상처 치유 — 응고가 아님). 원인 단정·재가온을 미루는 말·간호사가 혈액제제를 정하는 말은 쓰지 않음
    # (환자·회복·더는 오답 전용 어간 상한 5에 닿아 피함)
    'distractorsKo': ['저체온 때문에 약 대사가 늦어지는 것일 수 있어요.',
                      '저체온은 상처가 아무는 속도도 늦춰요.'],
    # base 정답·오답 그대로(정답 칸 1번) — 'impairing ___'에 digestion·vision·hearing은 출혈 장면의 원인이 아님
    'blank': blank_at('coagulation', ['digestion', 'vision', 'hearing'], 1),
}, ['en', 'ko', 'chunks'],
    'Her hypothermia is impairing coagulation → Her hypothermia may be impairing coagulation.'
    '(원인 단정을 가능성으로 낮춤 — 출혈 원인 판단은 의사; 검토 A K3); words 그대로')
check_new(s150, 1)
KP[o] = s150['en']
NEW.append(('15.0', s150))

# 1-3. K4 19.2 — 상대를 시키는 말 → 학습자가 자신의 행동을 알림(상대는 마취과 의사, 30도·서맥)
o = 'Handle her gently — cold hearts are irritable.'
OLD.append(o)
assert examples_of(o) == {'w-handle', 'w-gentle', 'w-heart', 'w-irritable'}
s192 = replace(doc, CH, 19, TT[19], 2, o, {
    'en': "I'll handle her gently — cold hearts are irritable.",
    'ko': '부드럽게 다룰게요 — 차가운 심장은 과민하니까요.',
    'chunks': ["I'll handle her", 'gently', '— cold hearts are irritable', '.'],
    'words': ['w-handle', 'w-gentle', 'w-cold', 'w-heart', 'w-irritable'],
    'tag': '조심 취급',  # base 그대로
    'icon': 'shield',    # base 그대로
    'why': ("I'll handle her gently로 지시 대신 내가 할 행동을 알리고, 대시 뒤에 그 이유를 붙여요. "
            '차가운 심장은 거칠게 움직이면 부정맥이 생기기 쉬워요.'),
    # base 그대로 — 'gently' 자리(부사 자리): "I'll handle her with both hands — …"는 ko '부드럽게'와 어긋남
    'decoy': 'with both hands',
    # 둘 다 같은 틀·한 군데(대시 뒤 이유의 대상만 심장 → 피부·손) — 부드럽게 다루는 행동은 그대로 두고(안전 우선),
    # base 두 오답의 어간을 그대로 쓰고 어미만 새 정답(…다룰게요 — …니까요)에 맞춤.
    # 빨리 옮기는 말·세게 다루는 말·차가운 심장이 안정적이라는 말·재가온과 알리기를 늦추는 말·
    # 상대를 시키는 꼴(다뤄 주세요)은 쓰지 않음
    'distractorsKo': ['부드럽게 다룰게요 — 차가운 피부는 약하니까요.',
                      '부드럽게 다룰게요 — 차가운 손은 감각이 둔하니까요.'],
    # base 정답·오답 그대로(정답 칸 2번)
    'blank': blank_at('cold', ['warm', 'young', 'strong'], 2),
}, ['en', 'ko', 'chunks'],
    "Handle her gently — cold hearts are irritable → I'll handle her gently — cold hearts are irritable."
    '(상대를 시키는 말을 학습자의 행동 알림으로 — 검토 A K4); words 그대로')
check_new(s192, 2)
KP[o] = s192['en']
NEW.append(('19.2', s192))

assert len(KP) == 3
# 새 3문장의 en·ko·chunks·words는 BRIEF·검토 A §9-2 값 그대로(옮겨 적다 틀리지 않게)
for _, s in NEW:
    assert s['en'] in SRC and s['ko'] in SRC, s['en']
    assert json.dumps(s['chunks'], ensure_ascii=False) in SRC, s['chunks']
    assert ', '.join(s['words']) in SRC, s['words']
# 예문 연쇄(지시문): example이 바뀐 3문장이던 단어 9개 → 새 문장
for wid, s in [('w-comfortable', s52), ('w-during', s52), ('w-surgery', s52), ('w-impair', s150), ('w-coagulation', s150),
               ('w-handle', s192), ('w-gentle', s192), ('w-heart', s192), ('w-irritable', s192)]:
    assert word(doc, wid)['example'] == s['en'] and word(doc, wid)['exKo'] == s['ko'], wid
# words는 3문장 모두 base 그대로
for key, s in NEW:
    si, i = map(int, key.split('.'))
    assert s['words'] == BASE['situations'][si]['sentences'][i]['words'], key

# 같은 상황 안에서 새 문장이 이웃 문장과 같은 연습으로 되풀이되지 않는지(blank 정답·decoy·오답)
for key, s in NEW:
    si = int(key.split('.')[0])
    ss = sit(doc, si, TT[si])['sentences']
    assert sum(1 for x in ss if x['blank']['answer'].lower() == s['blank']['answer'].lower()) == 1, key
    assert len({x['decoy'] for x in ss}) == len(ss), key
    assert len({d for x in ss for d in x['distractorsKo']}) == 2 * len(ss), key
    assert not set(s['distractorsKo']) & {x['ko'] for x in ss}, key
# 5.2 오답이 5.0(체온 확인)·5.1(담요)과 정답이 둘로 읽히지 않음
assert not any(k in d for d in s52['distractorsKo'] for k in ('체온', '담요', '확인'))

# ── 2. 바뀐 문장에 걸린 order 연쇄(BRIEF 값) ─────────────────────────────
order_line(5, 2, "With that on, we'll keep you warm and comfortable during surgery.",
           {'en': "With that on, we'll work to keep you warm and comfortable during surgery.",
            'ko': '그걸 덮고, 수술 동안 따뜻하게 해 드리려고 힘쓸게요'})
order_line(19, 3, 'As we do all that, handle her gently — cold hearts are irritable.',
           {'en': "As we do all that, I'll handle her gently — cold hearts are irritable.",
            'ko': '그동안 부드럽게 다룰게요 — 차가운 심장은 과민하니까요'})
for si, li in [(5, 2), (19, 3)]:
    l = sit(doc, si, TT[si])['order']['lines'][li]
    assert l['en'] in BRIEF and l['ko'] in BRIEF, (si, li)
# order 15 줄 2 — BRIEF 연쇄 값은 검토 B 전의 줄(Her hypothermia is impairing coagulation, so …)을 전제로 함.
#  수정 단계(검토 B)가 그 줄을 "As I make that call, let's rewarm her aggressively."로 이미 바꿔 keyPhrase가 줄에 없음 → 그대로 둔다(보고)
od15 = sit(doc, 15, TT[15])['order']
assert [l['en'] for l in od15['lines']] == [
    "I'll alert the team about the bleeding risk.", "As I make that call, let's rewarm her aggressively.",
    "Whatever you order, I'll run it through the warmer.", "As those go in, I'll recheck her temperature and chart it."]
assert od15['lines'] == BASE['situations'][15]['order']['lines']
# order why — 새 줄과 어긋나지 않아 그대로(5: 수술 중 계획을 설명 · 19: 다루는 동안 조심 · 15: 원인 단정 없음)
assert sit(doc, 5, TT[5])['order']['why'] == '체온을 먼저 재고, 담요를 가져오고, 수술 중 계획을 설명한 뒤 다시 오겠다고 알리는 순서예요.'
assert sit(doc, 19, TT[19])['order']['why'] == '도움을 부르고, 재가온과 코드 대비를 하고, 카트를 침상 옆에 두고, 다루는 동안 조심하는 순서예요.'
assert 'impair' not in od15['why'] and '손상' not in od15['why']

# ── 3. keyPhrase chunks 다시 자르기 15문장 (en 그대로) — 검토 A §9-3, BRIEF 목록 ─────
# decoy를 그대로 두는 문장: 지금 decoy가 새 조각 하나(slot)와 같은 자리·모양(부사구)으로 남는다
recut(2, 1, 'Cold fluids drop the core temperature fast.',
      ['Cold fluids', 'drop the core', 'temperature fast', '.'],
      ['Cold fluids', 'drop', 'the core temperature', 'fast', '.'], slot='fast')
recut(14, 0, 'Our target is to keep her above 36 degrees.',
      ['Our target', 'is to keep her', 'above', '36 degrees', '.'],
      ['Our target', 'is', 'to keep her', 'above 36 degrees', '.'], slot='above 36 degrees')
recut(12, 0, 'Heat redistributes right after induction.',
      ['Heat redistributes', 'right after', 'induction', '.'],
      ['Heat', 'redistributes', 'right after induction', '.'], slot='right after induction')

# decoy를 새 조각 모양으로 맞추는 문장 — base의 틀린 조립문을 그대로 남긴다
#  14.1 'for adults'는 옛 조각 'and bleeding risk' 자리에서 "Normothermia lowers infection for adults."였음 →
#  새 조각 'infection and bleeding risk' 자리에 같은 조립문이 되도록
recut(14, 1, 'Normothermia lowers infection and bleeding risk.',
      ['Normothermia lowers', 'infection', 'and bleeding risk', '.'],
      ['Normothermia', 'lowers', 'infection and bleeding risk', '.'],
      {'decoy': 'infection for adults'})

# base decoy가 어느 옛 조각에도 꼭 맞지 않던 문장 — 장면 안의 같은 모양 말로 새 조각 자리 하나에
#  0.1 'over time'(…for any over time) → 'any downward trend' 자리(any + 명사구), weekly는 수술 중 감시 주기가 아님(방향은 바꾸지 않음)
recut(0, 1, "I'll watch for any downward trend.",
      ["I'll watch", 'for any', 'downward trend', '.'],
      ["I'll watch", 'for', 'any downward trend', '.'],
      {'decoy': 'any weekly trend'}, intended="I'll watch for any weekly trend.")
#  1.2 'on the display' → 'the appropriate temperature' 자리(the + 형용사 + temperature)
recut(1, 2, "I'll set it to the appropriate temperature.",
      ["I'll set it", 'to the appropriate', 'temperature', '.'],
      ["I'll set it", 'to', 'the appropriate temperature', '.'],
      {'decoy': 'the previous temperature'}, intended="I'll set it to the previous temperature.")
#  3.1 'for the staff' → "the patient's heat loss" 자리(소유격 + heat loss) — base 낱말 staff로
recut(3, 1, "A warmer room reduces the patient's heat loss.",
      ['A warmer room', "reduces the patient's", 'heat loss', '.'],
      ['A warmer room', 'reduces', "the patient's heat loss", '.'],
      {'decoy': "the staff's heat loss"}, intended="A warmer room reduces the staff's heat loss.")
#  5.0 'with me' → 'we go in' 자리(주어 + 동사구) — 입실 전 장면 안의 다른 일
recut(5, 0, 'Let me check your temperature before we go in.',
      ['Let me check', 'your temperature', 'before we', 'go in', '.'],
      ['Let me check', 'your temperature', 'before', 'we go in', '.'],
      {'decoy': 'we start your IV'}, intended='Let me check your temperature before we start your IV.')
#  11.1 'for now' → 'our warming measures' 자리(our + 명사구)
recut(11, 1, "I'm escalating our warming measures.",
      ["I'm escalating", 'our', 'warming measures', '.'],
      ["I'm", 'escalating', 'our warming measures', '.'],
      {'decoy': 'our documentation'}, intended="I'm escalating our documentation.")
#  12.2 'near the head' → 'we go under' 자리(주어 + 동사구) — 유도 뒤로 미루는 말(방향 뒤집기)은 피함
recut(12, 2, "Let's warm her before we go under.",
      ["Let's warm her", 'before we', 'go under', '.'],
      ["Let's warm her", 'before', 'we go under', '.'],
      {'decoy': 'we start charting'}, intended="Let's warm her before we start charting.")
#  18.1 'on the left' → 'an underlying cause' 자리(an + 형용사 + 명사)
recut(18, 1, "Let's look for an underlying cause.",
      ["Let's look", 'for an underlying', 'cause', '.'],
      ["Let's look", 'for', 'an underlying cause', '.'],
      {'decoy': 'an easy answer'}, intended="Let's look for an easy answer.")
#  18.2 'from supply' → 'advanced rewarming methods' 자리(형용사 + 명사구) — 기본 가온(담요 등)으로 처치를 대신하는 말은 피함
recut(18, 2, 'We may need advanced rewarming methods.',
      ['We may need', 'advanced rewarming', 'methods', '.'],
      ['We', 'may need', 'advanced rewarming methods', '.'],
      {'decoy': 'extra supply carts'}, intended='We may need extra supply carts.')
#  19.0 'for a while' → 'a hypothermic cardiac arrest' 자리(a + 형용사 + 명사) — 30도에서 실제로 높은 다른 위험은 피함
recut(19, 0, "She's at high risk for a hypothermic cardiac arrest.",
      ["She's", 'at high risk', 'for a hypothermic', 'cardiac arrest', '.'],
      ["She's", 'at high risk', 'for', 'a hypothermic cardiac arrest', '.'],
      {'decoy': 'a minor rash'}, intended="She's at high risk for a minor rash.")
#  10.0 'for the case' → 'all the blood products' 자리(all the + 명사)
recut(10, 0, "Let's warm all the blood products.",
      ["Let's warm", 'all', 'the blood products', '.'],
      ["Let's", 'warm', 'all the blood products', '.'],
      {'decoy': 'all the instruments'}, intended="Let's warm all the instruments.")
#  0.2 'risk' → 'the goal' 자리(the + 명사) — base 낱말 risk로
recut(0, 2, 'Keeping her normothermic is the goal.',
      ['Keeping her', 'normothermic', 'is the goal', '.'],
      ['Keeping her normothermic', 'is', 'the goal', '.'],
      {'decoy': 'the risk'}, intended='Keeping her normothermic is the risk.')
RECUT15 = [(0, 1), (1, 2), (2, 1), (3, 1), (5, 0), (11, 1), (12, 2), (14, 0), (18, 1), (18, 2), (19, 0), (10, 0), (12, 0), (14, 1), (0, 2)]
assert sum(1 for c in CH if c['kind'] == 'sentence' and c['fields'] == ['chunks']) == 15
assert len(set(RECUT15)) == 15
for si, i in RECUT15:
    c = doc['situations'][si]['sentences'][i]['chunks']
    assert json.dumps(c, ensure_ascii=False) in BRIEF, (si, i, c)  # 재절단 chunks도 BRIEF 값 그대로
    assert doc['situations'][si]['sentences'][i]['en'] == BASE['situations'][si]['sentences'][i]['en']
assert sit(doc, 12, TT[12])['sentences'][2]['en'] == "Let's warm her before we go under."  # 12.2(K2)는 오너가 유지 — en 그대로

# ── 4. seed가 바뀌는 20상황 — nuance·order·why·오답 전부 읽은 결과(새 tagline과 지금 base 대조) ─────

# 상황 1 — 새 tagline(지금 덮지 않은 채 수술대 위)인데 context 첫 장면이 「덮기 전에 담요부터」라 거꾸로 말함 → 지금 덮자는 말로
c1 = nuance_of(1, 'context')
assert c1['scenes'][0]['en'] == "Let's get the blanket on before we uncover her." and c1['scenes'][0]['ok'] is True
c1['scenes'][0]['en'] = "Let's get the blanket on her now."
NOTE.append({'kind': 'context', 'situation': TT[1], 'scene': 0, 'old': "Let's get the blanket on before we uncover her.",
             'new': c1['scenes'][0]['en'], 'why': '새 tagline 1은 환자가 이미 덮이지 않은 채라 「덮기 전에」가 거꾸로 됨 — blanket은 그대로'})

# 상황 2 — 새 tagline(상대가 수액 백을 막 걸려는 참)과 slider cue(이미 걸려 있음)가 어긋남 → 걸려는 참으로
sl2 = nuance_of(2, 'slider')
assert sl2['cue'].startswith('간호사 → 순회간호사: 수액 백이 이미 걸려 있고 동료가 바쁘다.')
sl2['cue'] = '간호사 → 순회간호사: 동료가 수액 백을 바로 걸려는 참이고 바쁘다. 흐름을 끊지 않으면서 가온기를 거치게 해 달라고 가볍게 청한다.'
NOTE.append({'kind': 'slider cue', 'situation': TT[2], 'new': sl2['cue'],
             'why': '새 tagline 2(백을 꽂아 걸 준비가 됐다)와 「이미 걸려 있고」가 어긋남'})
#  2.3 오답1 「모든 백이 데워졌는지 확인하면 걸어 둡시다」는 새 tagline(곧 건다)에 이어 읽으면 바른 순서(확인하고 건다)라 정답이 둘 →
#  검토 B 꼴의 사실문으로(정답과 겹치는 처치·물건 없음, 「~면」 표지도 빠짐)
fix_dko(2, 3, "Let's make sure every bag is warmed before it goes in.", 0,
        '모든 백이 데워졌는지 확인하면 걸어 둡시다.', '수액 가온기는 수액을 체온 가까이 데워요.',
        '새 tagline 2(백을 걸 준비가 됐다)와 이어 읽으면 「확인하고 걸자」가 바른 말이라 정답이 둘', fact_ok=True)

# 상황 4 — 새 tagline(프렙할 때가 됐나)에 4.3 오답1 「수술 부위만 소독하면 돼요」가 그 답처럼 읽혀 정답이 둘 → 프렙과 무관한 말로
fix_dko(4, 3, 'We only need the surgical site exposed.', 0,
        '수술 부위만 소독하면 돼요.', '수술 부위만 표시하면 돼요.',
        '새 tagline 4(프렙할 때가 됐나)의 prepping = 소독 — 「소독하면 돼요」가 그 답처럼 읽힘')

# 상황 7 — 새 tagline(스크럽테크가 세척액 병을 열어 달라고 함)
#  slider cue(스크럽테크가 병을 들고 있다)가 어긋남 → 병을 더 열어 달라는 상대에게 먼저 올라간 병을 묻는 장면으로
sl7 = nuance_of(7, 'slider')
assert sl7['cue'] == '간호사 → 스크럽테크: 스크럽테크가 세척액 병을 들고 있다. 이미 데웠는지 흐름을 끊지 않고 가볍게 묻는다.'
sl7['cue'] = '간호사 → 스크럽테크: 스크럽테크가 세척액 병을 더 열어 달라고 한다. 필드에 먼저 올라간 병도 데운 것인지 흐름을 끊지 않고 가볍게 묻는다.'
NOTE.append({'kind': 'slider cue', 'situation': TT[7], 'new': sl7['cue'],
             'why': '새 tagline 7은 스크럽테크가 병을 열어 달라는 말 — 「병을 들고 있다」와 어긋남'})
#  7.0 오답1 「세척액 병을 꺼내 옵시다」는 새 tagline(병을 열어 달라)이 이미 청한 일이라 그 답처럼 읽힘 → 같은 틀·다른 동작
fix_dko(7, 0, "Let's warm the irrigation fluid first.", 0,
        '세척액 병을 꺼내 옵시다.', '먼저 세척액을 섞읍시다.',
        '새 tagline 7(병을 열어 달라)에 「병을 꺼내 오자」가 그 답처럼 읽힘')

# 상황 18 — 새 tagline(마취과 의사가 방에 막 돌아와 체온을 물음)인데 slider cue는 상대가 자리에 없는 듯 「와서 봐 달라」 →
#  방에 돌아온 상대에게 침상 곁으로 와 달라는 장면으로(말하는 보기·정답 "— I need you here."는 base 그대로)
sl18 = nuance_of(18, 'slider')
assert sl18['cue'] == '간호사 → 마취과 의사: 최대한 가온하는데도 체온이 계속 떨어진다. 마취과 의사에게 와서 봐 달라고 요청한다.'
sl18['cue'] = '간호사 → 마취과 의사: 최대한 가온하는데도 체온이 계속 떨어진다. 방금 돌아온 마취과 의사에게 침상 곁으로 와서 봐 달라고 요청한다.'
NOTE.append({'kind': 'slider cue', 'situation': TT[18], 'new': sl18['cue'],
             'why': '새 tagline 18은 상대가 방에 막 돌아온 말 — 「와서 봐 달라」를 침상 곁으로 와 달라는 뜻으로 고정'})
# 상황 19 — 새 tagline(마취과 의사가 머리 쪽 모니터에서 30도를 읽고 아래쪽을 물음)인데 slider cue는 「바로 와 달라」만 →
#  머리 쪽 상대에게 환자 곁으로 와 달라는 장면으로(말하는 보기·정답 "Come now — …"·swap 19 정답 "… please come now."는 base 그대로 — 메인 판정)
sl19 = nuance_of(19, 'slider')
assert sl19['cue'] == '간호사 → 마취과 의사: 환자의 체온이 아주 낮고 심박이 느려졌다. 위급함을 알리고 바로 와 달라고 한다.'
sl19['cue'] = '간호사 → 마취과 의사: 환자의 체온이 아주 낮고 심박이 느려졌다. 머리 쪽에서 모니터를 보던 마취과 의사에게 위급함을 알리고 바로 환자 곁으로 와 달라고 한다.'
NOTE.append({'kind': 'slider cue', 'situation': TT[19], 'new': sl19['cue'],
             'why': '새 tagline 19는 상대가 머리 쪽 화면을 보며 아래쪽을 묻는 말 — 「바로 와 달라」를 환자 곁으로 와 달라는 뜻으로 고정'})

# 상황 10 — 새 tagline(혈액을 많이·빨리 줄 것)에 빈칸 'Let's ___ all the blood products.'의 hang이 ko 없이 맞는 말 → spin
fix_blank_option(10, 0, "Let's warm all the blood products.", 'hang', 'spin',
                 '새 tagline 10(혈액을 많이·빨리 준다)에 hang all the blood products가 ko 없이 맞는 말')
# 상황 11 — 새 tagline(카운트에 매여 있었다)에 'Let's ___ in ten minutes.'의 recount가 ko 없이 맞는 말 → reprint
fix_blank_option(11, 2, "Let's reassess in ten minutes.", 'recount', 'reprint',
                 '새 tagline 11(카운트 중)에 recount in ten minutes가 ko 없이 맞는 말')

# 나머지 — 읽고 그대로 둔 곳(새 tagline·역할과 맞음). 바뀌면 다시 읽도록 고정
SIT0 = {si: (sit(doc, si, TT[si])['sentences'][0]['en'], sit(doc, si, TT[si])['order']['lines'][0]['en']) for si in range(21)}
assert SIT0[2][0] == "Let's run these through the fluid warmer first." or SIT0[2][0].lower().find('warm') >= 0, SIT0[2]  # 2.0 데우자 — 새 tagline 2를 바로잡음
assert 'warm' in SIT0[7][0].lower() and 'irrigation' in SIT0[7][0].lower(), SIT0[7]                                      # 7.0 데우자 — 새 tagline 7을 바로잡음
sw = {si: nuance_of(si, 'swap') for si in (2, 7)}
for si in (2, 7):  # swap 2·7 오답(데우지 않고 쓰자)은 계속 오답
    wrong = [x for x in sw[si]['options'] if x != sw[si]['answer']]
    print(f'  swap {si} 오답:', wrong)
# 20 — 가온을 줄이거나 끄는 것이 바른 행동: 오답·빈칸·order가 가온 끄기·치우기를 틀렸다고 가르치지 않음
s20 = sit(doc, 20, TT[20])
for se in s20['sentences']:
    for x in se['distractorsKo']:
        assert not re.search('끄|끕|꺼|치우|치웁|줄이|줄입|줄여|낮추|낮춥', x) or x in ('가온을 줄인 뒤 다시 잽시다.',), x
    for op in se['blank']['options']:
        assert op['en'] == se['blank']['answer'] or op['en'] not in ('off', 'down', 'reduce', 'lower', 'stop', 'remove'), op
assert s20['order']['lines'][1]['en'] == "I'm letting anesthesia know right now."  # 20의 상대는 순회간호사 — anesthesia 3인칭 괜찮음
#  20.1 오답1 「가온을 줄인 뒤 다시 잽시다」는 줄이는 것 자체가 아니라 「줄인 뒤 다시 잰다」(지금 줄이자는 정답과 다른 때) — base(검토 B) 그대로

# 말로 하는 부분(문장 en·ko, 오답, order 줄, nuance 보기·정답)에 대화 상대를 그 앞에서 부르는 역할어가 없는지 — 사람이 본 결과를 고정
MA = '마취과|마취 쪽|마취팀|마취의'
ROLE_EN = {10: 'anesthesi', 12: 'anesthesi', 15: 'anesthesi', 16: 'anesthesi', 18: 'anesthesi', 19: 'anesthesi',
           4: 'scrub', 7: 'scrub', 17: 'pacu', 8: 'pediatric nurse|peds nurse'}
ROLE_KO = {10: MA, 12: MA, 15: MA, 16: MA, 18: MA, 19: MA, 4: '스크럽', 7: '스크럽', 17: '회복실 간호사|PACU', 8: '소아 간호사|소아간호사'}


def spoken(s):
    out = []
    for se in s['sentences']:
        out += [se['en'], se['ko']] + se['distractorsKo']
    for l in s['order']['lines']:
        out += [l['en'], l['ko']]
    for n in s['nuance']:
        if n['kind'] == 'context':
            out += [sc['en'] for sc in n['scenes'] if '기록' not in sc['who']]  # 기록 장면은 말이 아님
        elif n['kind'] == 'swap':
            out += list(n['options']) + [n['ko']]
        elif n['kind'] == 'slider':
            out += list(n['scale'])
    return out


for si in ROLE_EN:
    sp = spoken(sit(doc, si, TT[si]))
    hit = [x for x in sp if re.search(ROLE_EN[si], x.lower()) or re.search(ROLE_KO[si], x)]
    assert hit == [], (si, hit)

# ── 5. 남은 옛 문장·옛 주장 확인 ─────
check(doc, OLD)
raw = yaml.safe_dump(doc, allow_unicode=True, width=10000)
for bad in ['is impairing coagulation', '손상시키고 있어요', '다뤄주세요 — 차가운', '차가운 심장은 과민해요',
            "we'll keep you warm and comfortable", '수술 내내 따뜻하고 편안하게', '그걸 덮으면 수술 내내',
            '확인하면 걸어 둡시다', '수술 부위만 소독하면', '세척액 병을 꺼내 옵시다', 'before we uncover her',
            '수액 백이 이미 걸려 있고', '세척액 병을 들고 있다', '마취과 의사에게 와서 봐', '위급함을 알리고 바로 와 달라고 한다', '말투로']:
    assert bad not in raw, bad
for se_en in KPS:  # 바꾸지 않는 keyPhrase en 60문장이 모두 그대로 문장에 있다
    if se_en in KP:
        continue
    assert any(se['en'] == se_en for s in doc['situations'] for se in s['sentences']), se_en
for si in range(len(doc['situations'])):
    ws = {w for se in doc['situations'][si]['sentences'] for w in se['words']}
    assert len(ws) >= 8, (si, len(ws))  # V3
    for n in doc['situations'][si]['nuance']:
        assert set(n['words']) <= ws, (si, n['kind'], n['words'])  # V15
pos = collections.Counter(blank_pos(se) for s in doc['situations'] for se in s['sentences'])
assert pos == BASE_POS == collections.Counter({0: 28, 1: 28, 2: 28, 3: 28}), (pos, BASE_POS)  # 빈칸 정답 칸 분포 그대로
nu_pos = collections.Counter((n['kind'], nuance_pos(n)) for s in doc['situations'] for n in s['nuance'])
assert nu_pos == BASE_NU, (nu_pos, BASE_NU)  # slider·swap·context 정답 칸 분포 그대로
sl = collections.Counter(n['answerAt'] for s in doc['situations'] for n in s['nuance'] if n['kind'] == 'slider')
assert sl == BASE_SLIDER, (sl, BASE_SLIDER)
slider_longest = sum(1 for s in doc['situations'] for n in s['nuance'] if n['kind'] == 'slider'
                     and len(n['scale'][n['answerAt']]) >= max(len(x) for x in n['scale']) and len({len(x) for x in n['scale']}) > 1)
print('  slider 정답이 가장 긴 보기:', slider_longest, '/', sum(sl.values()))
assert slider_longest / sum(sl.values()) <= 0.7  # W20
# 메인 세션이 정한 두 칸이 그대로
assert doc['situations'][20]['sentences'][3]['distractorsKo'][0] == PIN_203
assert json.dumps(doc['situations'][9]['sentences'][2], ensure_ascii=False, sort_keys=True) == PIN_92


def no_bool_in_lists(x, path='doc'):
    """목록 필드에 불리언·문자열 'True'/'False'가 없는지(YAML on/off/yes/no가 불리언으로 읽힌 흔적)."""
    if isinstance(x, dict):
        for k, v in x.items():
            no_bool_in_lists(v, f'{path}.{k}')
    elif isinstance(x, list):
        for i, v in enumerate(x):
            assert not isinstance(v, bool) and v not in ('True', 'False'), (path, i, v)
            no_bool_in_lists(v, f'{path}[{i}]')


no_bool_in_lists(doc)


def ko_only_counts(d):
    c = collections.Counter()
    for s in d['situations']:
        for se in s['sentences']:
            mine = verify_lesson_content._ko_stems(se['ko'])
            for dk in se['distractorsKo']:
                for st in verify_lesson_content._ko_stems(dk) - mine:
                    c[st] += 1
    return c


ko_only = ko_only_counts(doc)
ko_base = ko_only_counts(BASE)
print('  오답 전용 어간 상위:', ko_only.most_common(12))
print('  오답 전용 어간 base 대비 늘어난 것:', {k: (ko_base.get(k, 0), v) for k, v in ko_only.items() if v > ko_base.get(k, 0)})
for st, c in ko_only.items():  # W19 — 오답에만 나오는 어간 주제당 5회(의문사·숫자 7회)
    assert c <= (7 if verify_lesson_content._KO_QUESTION_OR_NUMBER.match(st) else 5), (st, c)
decoys = collections.Counter(se['decoy'].strip().lower() for s in doc['situations'] for se in s['sentences'])
assert max(decoys.values()) <= 3, decoys.most_common(3)  # W18 decoy
bw = collections.Counter(o['en'].strip().lower() for s in doc['situations'] for se in s['sentences']
                         for o in se['blank']['options'] if o['en'] != se['blank']['answer'])
assert max(bw.values()) <= 3, bw.most_common(3)  # W18 빈칸 오답
assert not set(bw) & verify_lesson_content.NEGATING_BLANKS  # W21
print('  새·바꾼 빈칸 오답 횟수:', {w: bw[w] for w in ('confident', 'quiet', 'busy', 'digestion', 'vision', 'hearing',
                                                 'warm', 'young', 'strong', 'spin', 'reprint')})
print('  새·바꾼 decoy 횟수:', {d: decoys[d.lower()] for d in ('in the unit', 'the suction', 'with both hands', 'over time', 'on the board',
                                                          'at the bedside', 'infection for adults', 'any weekly trend',
                                                          'the previous temperature', "the staff's heat loss", 'we start your iv',
                                                          'our documentation', 'we start charting', 'an easy answer',
                                                          'extra supply carts', 'a minor rash', 'all the instruments', 'the risk')})
MARK_NOW = marker_counts(doc)
print('  모양 단서 표지(오답에만 있는 것) base → 지금:', {k: (BASE_MARK.get(k, 0), MARK_NOW.get(k, 0)) for k in sorted(set(BASE_MARK) | set(MARK_NOW))})
for k in set(BASE_MARK) | set(MARK_NOW):
    assert MARK_NOW.get(k, 0) <= BASE_MARK.get(k, 0), ('모양 단서 표지가 늘어남', k, BASE_MARK.get(k, 0), MARK_NOW.get(k, 0))
assert sum(MARK_NOW.values()) <= sum(BASE_MARK.values())
print('  빈칸 정답 칸 분포:', dict(sorted(pos.items())), '· slider 정답 칸:', dict(sorted(sl.items())), '· 은행 단어:', len(doc['words']))
assert len(doc['words']) == len(BASE['words'])
assert sum(1 for c in CH if c['kind'] == 'word') == 9 and len(CH) == 3 + 9 + 15, len(CH)
dump(doc, os.path.join(HERE, f'{T}.yaml'))
append_changes(os.path.join(HERE, f'changes-{T}.yaml'), CH)

# ── 6. seed 변경 목록(정본에서 읽은 old 대조) ─────
S91 = '§9-1'
PROP = '제안(§9-1에 없음)'
SEED = []


def seed(si, field, new, source=S91):
    cs = CANON[si]
    if field.startswith('persona.'):
        old = cs['persona'][field.split('.', 1)[1]]
    else:
        old = cs[field]
    assert old != new, (si, field, old)
    if source.startswith(S91):  # §9-1 값은 BRIEF·검토 A 문서에서 그대로 옮겼는지(문자열마다)
        for v in (new if isinstance(new, list) else [new]):
            if isinstance(old, list) and v in old:
                continue  # goals 목록에서 바꾸지 않는 줄은 정본 그대로
            assert v in SRC, (si, field, v)
    SEED.append({'situation': si, 'title': cs['title'], 'field': field, 'old': old, 'new': new, 'source': source})


TAGLINE = {
    0: "We're almost ready to start — anything you want set up before we prep?",
    1: "She's on the table and uncovered right now — what do you want on her?",
    2: "I've got her IV bags spiked and ready to hang.",
    3: "Room's set up — I'm heading out to bring her back now.",
    4: "My table's almost ready — are we close to prepping her?",
    6: 'Heads up — the surgeon says this one could go most of the day.',
    7: "I'm going to need irrigation soon — can you open some bottles for me?",
    8: "She's all settled with me — anything you need before we bring her in?",
    9: "Our next patient is on his way back now — he's elderly and pretty thin.",
    10: "We'll be giving a lot of blood, and fast — I've called for more units.",
    11: "I've been tied up with the count — how's her temp looking?",
    12: "We'll be inducing in a few minutes, once the surgeon's here.",
    13: "Sounds like they'll have the abdomen open for a while yet.",
    14: "Before we start — what's our temp target for her today?",
    15: "Her temp's down to 33 on my monitor — how's the field looking?",
    16: "I'm charting for a second — let me know if anything changes on your end.",
    17: 'He just came in from the OR — can you take a look at him with me?',
    18: "I just got back in the room — where are we with her temp?",
    19: "Her temp's reading 30 on my screen — what are you seeing down there?",
    20: 'Her temp just read 38.5 — can you take a look at her with me?',
}
STYLE = {0: '다음 할 일을 묻는다', 1: '도울 일을 묻는다', 2: '준비 상황을 알린다', 3: '진행 상황을 알린다', 4: '준비 상황을 묻는다',
         6: '일정을 알린다', 7: '필요한 물품을 요청한다', 8: '아이를 달래며 묻는다', 9: '환자 소식을 전한다', 11: '바쁜 중에 묻는다',
         12: '진행 일정을 알린다', 13: '진행 상황을 전한다', 14: '확인을 청한다', 16: '다른 일에 집중하다 확인을 부탁한다',
         17: '도움을 청한다', 20: '확인을 부탁한다'}
PERSONALITY = {0: '협조적', 3: '일정을 챙김', 6: '소식을 빨리 전함', 9: '협조적', 11: '다른 일에 바쁨', 12: '일정을 서두름',
               14: '꼼꼼히 확인함'}
MOOD = {11: 'neutral', 20: 'neutral'}
for si in range(21):
    if si == 5:
        continue  # 환자 — 아무것도 바꾸지 않음
    if si in PERSONALITY:
        seed(si, 'persona.personality', PERSONALITY[si])
    if si in STYLE:
        seed(si, 'persona.speakingStyle', STYLE[si])
    if si in MOOD:
        assert CANON[si]['persona']['mood'] == 'worried'
        seed(si, 'persona.mood', MOOD[si])
    if si == 2:
        # §9-1에 없던 제안 — personality '성실하고 세심함'은 데우지 않은 수액 백을 바로 걸려는 새 tagline 2의 상대와 어긋남
        #  (세심한 사람이면 가온을 먼저 챙김) → 손이 빠른 동료로
        seed(2, 'persona.personality', '성실하고 손이 빠름', PROP)
    if si == 16:
        # §9-1에 없던 제안 — mood 'worried'는 리듬 변화를 아직 모른 채 기록하는 새 tagline 16의 상대와 어긋남(11과 같은 꼴)
        assert CANON[16]['persona']['mood'] == 'worried'
        seed(16, 'persona.mood', 'neutral', PROP)
        #  personality '침착하지만 긴장'도 같은 까닭으로 어긋남(mood만 바꾸면 둘이 엇갈림) → 침착함
        assert CANON[16]['persona']['personality'] == '침착하지만 긴장'
        seed(16, 'persona.personality', '침착함', PROP)
    seed(si, 'tagline', TAGLINE[si])
    if si == 18:
        assert CANON[18]['goals'] == ['재가온 실패를 인지한다', '원인을 탐색하고 상급 재가온을 고려한다']
        seed(18, 'goals', [CANON[18]['goals'][0], '마취과에 알려 원인 탐색과 상급 재가온을 함께 정한다'])
    if si == 20:
        assert CANON[20]['brief'] == '과도한 가온으로 인한 고체온을 인지하고 조정하세요.'
        seed(20, 'brief', '가온 중 체온이 높이 오르는 것을 인지하고, 마취과에 알리며 가온을 조정하세요.')
        assert CANON[20]['goals'] == ['과가온으로 인한 고체온을 인지한다', '가온을 조정해 체온을 정상화한다']
        seed(20, 'goals', ['가온 중 체온 상승을 인지하고 마취과에 알린다', CANON[20]['goals'][1]])

assert sum(1 for x in SEED if x['field'] == 'tagline') == 20
assert sorted(x['situation'] for x in SEED if x['field'] == 'persona.speakingStyle') == [0, 1, 2, 3, 4, 6, 7, 8, 9, 11, 12, 13, 14, 16, 17, 20]
assert sorted((x['situation'], x['source']) for x in SEED if x['field'] == 'persona.personality') == \
    [(0, S91), (2, PROP), (3, S91), (6, S91), (9, S91), (11, S91), (12, S91), (14, S91), (16, PROP)]
assert sorted((x['situation'], x['source']) for x in SEED if x['field'] == 'persona.mood') == [(11, S91), (16, PROP), (20, S91)]
assert sorted(x['situation'] for x in SEED if x['field'] == 'goals') == [18, 20]
assert [x['situation'] for x in SEED if x['field'] == 'brief'] == [20]
assert [(x['situation'], x['field']) for x in SEED if x['source'] == PROP] == \
    [(2, 'persona.personality'), (16, 'persona.mood'), (16, 'persona.personality')]
assert len(SEED) == 20 + 16 + 9 + 3 + 2 + 1
assert not any(x['situation'] == 5 for x in SEED)  # 환자는 그대로
assert all(x['field'] != 'title' for x in SEED)  # 상황 제목은 하나도 바꾸지 않음
assert not any(x['field'] in ('persona.sub', 'persona.name', 'persona.ageRange', 'persona.gender', 'role') for x in SEED)
assert all(x['field'] in ('tagline', 'brief', 'goals', 'persona.personality', 'persona.speakingStyle', 'persona.mood') for x in SEED)
for x in SEED:  # goals는 목록 길이 그대로(_apply_canon.py)
    if x['field'] == 'goals':
        assert len(x['old']) == len(x['new']), x
assert [x for x in SEED if x['situation'] == 18 and x['field'] == 'goals'][0]['new'][0] == CANON[18]['goals'][0]   # 18은 [1]만
assert [x for x in SEED if x['situation'] == 20 and x['field'] == 'goals'][0]['new'][1] == CANON[20]['goals'][1]   # 20은 [0]만
# goals가 바뀌는 18·20 — 문장 goal 번호와 새 goals 대조(사람이 봄)
for si in (18, 20):
    print(f'  goals {si}:', [(i, se['goal'], se['en']) for i, se in enumerate(sit(doc, si, TT[si])['sentences'])])
# 새 tagline이 그 상황 학습자의 문장·order 줄을 되풀이하지 않는지(세 낱말 연속 겹침 출력 — 사람이 봄)
STOP = set("a an the to of and or for in on at with i i'm i've we we're we'll you your she she's he he's her his it it's is are be "
           "can do what how where anything me my this that our now just there here so".split())
for x in SEED:
    if x['field'] != 'tagline':
        continue
    s = doc['situations'][x['situation']]
    toks = re.findall(r"[a-z'-]+", x['new'].lower())
    tri = {' '.join(toks[i:i + 3]) for i in range(len(toks) - 2)}
    learner = ' '.join([se['en'] for se in s['sentences']] + [l['en'] for l in s['order']['lines']]).lower()
    lt = re.findall(r"[a-z'-]+", learner)
    ltri = {' '.join(lt[i:i + 3]) for i in range(len(lt) - 2)}
    if tri & ltri:
        print(f"  tagline 겹침 {x['situation']}: {sorted(tri & ltri)}")
    # 새 tagline의 내용어와 같은 상황의 빈칸 오답·decoy·swap 보기·slider 보기가 겹치는지(정답이 둘이 되는지 사람이 봄)
    content = {t for t in toks if t not in STOP and len(t) > 2}
    pool = []
    for se in s['sentences']:
        pool += [o['en'] for o in se['blank']['options'] if o['en'] != se['blank']['answer']] + [se['decoy']]
    for n in s['nuance']:
        if n['kind'] == 'swap':
            pool += [y for y in n['options'] if y != n['answer']]
        elif n['kind'] == 'slider':
            pool += [y for i, y in enumerate(n['scale']) if i != n['answerAt']]
    hits = sorted({p for p in pool for t in content if re.search(r'\b' + re.escape(t.rstrip('s')), p.lower())})
    if hits:
        print(f"  tagline 내용어 겹침 {x['situation']} {sorted(content)}: {hits}")
with io.open(os.path.join(HERE, f'seed-{T}.yaml'), 'w', encoding='utf-8') as f:
    f.write('# or-hypothermia seed 변경 목록 — 메인 세션이 정본 nurse/topics/or.yaml(theme: or-hypothermia)에 적용한다.\n'
            '# situation은 0부터(정본의 이 주제 항목 순서), old는 지금 정본 값 그대로(kp_or-hypothermia.py가 대조), goals는 목록 전체.\n'
            "# 항목의 title·source는 참고용(적용에는 situation·field·old·new만 씀). source: '§9-1' = fix-or-hypothermia-A.md §9-1 값(BRIEF 선택 B) ·\n"
            "#   '제안(§9-1에 없음)' = 지금 값이 새 tagline·말투와 어긋나 새로 제안한 값(돌려줄 말에 따로 적음).\n"
            '# persona.sub·name·ageRange·gender와 상황 제목·role은 21상황 모두 그대로. 5(환자)는 아무것도 바꾸지 않음.\n'
            '# keyPhrases 3줄(같은 상황의 keyPhrases 목록에서 옛 → 새, 순서 그대로 — in-json과 같음):\n')
    for si, cs in enumerate(CANON):
        for o in cs['keyPhrases']:
            if o in KP:
                f.write(f'#   {si}: {o}  →  {KP[o]}\n')
    yaml.safe_dump(SEED, f, allow_unicode=True, sort_keys=False, width=10000)
print(f'  seed 파일: {len(SEED)}항목(제안 {sum(1 for x in SEED if x["source"] == PROP)}) + keyPhrases {len(KP)}줄')

# ── 7. 저작 입력 in-json — keyPhrases 3줄과 tagline·brief·goals(persona는 in-json에 없음). 서식(indent 1)은 json.dumps와 같음(확인) ─────
jraw = io.open(JP, encoding='utf-8').read()
assert json.dumps(JD, ensure_ascii=False, indent=1) == jraw  # 다시 써도 서식이 같다
for si, js in enumerate(JD['situations']):
    assert js['title'] == CANON[si]['title']
    js['keyPhrases'] = [KP.get(k, k) for k in js['keyPhrases']]
    assert js['keyPhrases'] == [KP.get(k, k) for k in CANON[si]['keyPhrases']], si
for x in SEED:
    if x['field'] not in ('tagline', 'brief', 'goals'):
        continue
    js = JD['situations'][x['situation']]
    assert js[x['field']] in (x['old'], x['new']), (x['situation'], x['field'], js[x['field']])  # 처음엔 old, 다시 돌리면 new
    js[x['field']] = x['new']
for si, js in enumerate(JD['situations']):  # seed 목록 밖 필드는 정본 그대로
    for k in ('tagline', 'brief', 'goals', 'room', 'role', 'skills'):
        changed = any(x['situation'] == si and x['field'] == k for x in SEED)
        assert changed or js[k] == CANON[si][k], (si, k)
io.open(JP, 'w', encoding='utf-8').write(json.dumps(JD, ensure_ascii=False, indent=1))
kps = [k for s in JD['situations'] for k in s['keyPhrases']]
assert len(kps) == 63 and all(n in kps for n in KP.values()) and not any(o in kps for o in KP)
print(f'  in-json keyPhrases {len(kps)}개 — 바꾼 {len(KP)}줄 · tagline·brief·goals {sum(1 for x in SEED if x["field"] in ("tagline", "brief", "goals"))}항목 반영')

for n in NOTE:
    print('  note:', n)
print(f'  changes {len(CH)}건 · note {len(NOTE)}건')
print(f'{T}.yaml 저장')
