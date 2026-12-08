"""or-esu-grounding — keyPhrase 6문장 교체 + keyPhrase chunks 다시 자르기 13문장 + seed(tagline 21·상황 1 상대·말투 17·성격·brief·goals) 변경에 맞춘 정리
(2026-12-08 OR 묶음 13 결정 1~3, '권고대로').
base-or-esu-grounding.yaml → or-esu-grounding.yaml (+ in-or-esu-grounding.json keyPhrases 6줄·tagline 21·brief 1·goals 3, changes 이어 적기,
seed-or-esu-grounding.yaml — 메인 세션이 정본에 적용할 seed 변경 목록)
근거: wip/icu-or-rest/or/fix-or-esu-grounding-A.md §9-1(seed)·§9-2(K1~K6)·§9-3(KP chunks), kp-2026-12-08/BRIEF.md 「or-esu-grounding」.
수정 단계에서 바뀐 값(1.3·11.3·15.4·16.4·19.3, order 1·11·16 등)과 메인 세션이 정한 세 칸(1.3 오답2, 13.2 빈칸 보기 gloves,
20.2 빈칸 보기 reprint)을 기준으로 한다 — 검토 A의 옛 값이 아니라 지금 base.
seed: 상황 1만 persona.sub를 집도의로(선택 C). 나머지 20상황은 sub·name·ageRange·gender·mood 그대로. 상황 제목도 그대로. role은 바꾸지 않는다."""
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

T = 'or-esu-grounding'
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
NEW = []   # 새 6문장(위치, 문장)

# 메인 세션이 정한 세 칸 — 그대로 둔다(끝에서 다시 확인)
PIN_13 = '시작 전에 선생님 절개·응고 설정을 같이 바꾸시죠.'
PIN_132 = ['burns', 'gloves', 'leaks', 'noise']
PIN_202 = ['recount', 'refill', 'consult', 'reprint']


def pins_hold(d):
    ss = d['situations']
    return (ss[1]['sentences'][3]['distractorsKo'][1] == PIN_13
            and [o['en'] for o in ss[13]['sentences'][2]['blank']['options']] == PIN_132
            and [o['en'] for o in ss[20]['sentences'][2]['blank']['options']] == PIN_202)


assert pins_hold(doc)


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
assert BASE_POS == collections.Counter({0: 32, 1: 32, 2: 31, 3: 31}), BASE_POS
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


# 모양 단서 표지 — 검토 B 통계(_reviewB_or-esu-grounding_stats.py)와 같은 정규식. 오답 칸 수가 base보다 늘지 않게
MARKS = {
    '조건·때 절': r'((?<!려)(?<!고 나)면[ ,]|때)',
    '다음 단계': r'(고 나서|고 나면|뒤에|뒤엔|다음에)',
    '앞서': r'앞서',
    '부터': r'부터',
    '전에': r'전에',
    '도록': r'도록',
    '려고': r'려고',
}


def mark_counts(d):
    c = collections.Counter()
    for s in d['situations']:
        for se in s['sentences']:
            for dk in se['distractorsKo']:
                for m, r in MARKS.items():
                    if re.search(r, dk):
                        c[m] += 1
    return c


BASE_MARKS = mark_counts(doc)

# 조건·때 절 표지(본보기와 같은 좁은 셈) — 받침 ㅆ + '으면', 고 나면·고 나서, 뒤에·다음에·후에
COND = re.compile('고 나면|고 나서|뒤에|다음에|후에')


def past_if(x):
    return any(0xAC00 <= ord(ch) <= 0xD7A3 and (ord(ch) - 0xAC00) % 28 == 20 and x[i + 1:i + 3] == '으면'
               for i, ch in enumerate(x))


def cond_cell(x):
    return past_if(x) or bool(COND.search(x))


# 대화 상대를 그 사람 앞에서 부르는 역할어 — 새 오답(말로 하는 부분)에는 넣지 않는다
ROLE_WORDS = re.compile('마취|순회|스크럽|동료|간호사|집도의|외과|이송|테크|생체의공|의공')


def ko_ending(x):
    """격식 계열 — 검토 B 통계와 같은 나눔: 합쇼체(…니다·니까·시다), 해요체(…요)."""
    x = x.rstrip('.?!')
    return '합쇼' if re.search('(니다|니까|시다)$', x) else '해요' if x.endswith('요') else x[-2:]


def check_dko(s):
    """오답 ko 기준(BRIEF 「v46 필드 기준」·지시문 「오답과 안전」). 어미는 문장마다 정답에 맞춘다(이 주제는 해요체·합쇼체가 섞임)."""
    assert len(s['distractorsKo']) == 2 and s['ko'] not in s['distractorsKo']
    assert len(set(s['distractorsKo'])) == 2
    a = klen(s['ko'])
    ans_if = set(re.findall(r'\S+면(?=[\s,.?!]|$)', s['ko']))
    for x in s['distractorsKo']:
        b = klen(x)
        assert max(a, b) / min(a, b) <= 1.25 or abs(a - b) <= 3, (s['ko'], x, a, b)  # V20
        assert not verify_lesson_content.length_tell(s['ko'], x), (s['ko'], x)
        assert not re.search('답니다|랍니다', x), x
        assert '려고' not in x and '절반' not in x, x
        assert not re.search(r'만(?=[\s.?!,]|$)', x), x             # 오답 전용 표지 '~만'
        assert ko_ending(x) == ko_ending(s['ko']), (x, s['ko'])     # 정답과 같은 어미 계열(해요체·합쇼체)
        assert set(ROLE_WORDS.findall(x)) <= set(ROLE_WORDS.findall(s['ko'])), x  # 정답에 없는 역할어를 오답에 넣지 않음(상대 3인칭은 아래 spoken 확인)
        assert not cond_cell(x), ('조건·때 절 표지', x)              # 단계 표지를 늘리지 않음
        for m, r in MARKS.items():                                  # 정답에 없는 모양 단서 표지를 오답에 만들지 않음
            assert not re.search(r, x) or re.search(r, s['ko']), (m, x)
        assert '물어볼게요' not in x and '는지 물어' not in x, x
        assert set(re.findall(r'\S+면(?=[\s,.?!]|$)', x)) <= ans_if, ('정답에 없는 ~면 절', x)
    assert min(klen(x) for x in s['distractorsKo']) <= a, ('오답 하나는 정답 길이 이하', s['ko'])


def check_new(s, pos):
    assert len(re.findall(r'(?<![\w-])' + re.escape(s['blank']['answer']) + r'(?![\w-])', s['en'])) == 1, s['en']
    assert s['blank']['answer'] in [o['en'] for o in s['blank']['options']]
    assert blank_pos(s) == pos, (s['en'], blank_pos(s), pos)
    assert blank_in_one_chunk(s), (s['en'], s['blank']['answer'], s['chunks'])
    assert s['decoy'] not in s['chunks'] and s['decoy'] not in s['en'], s['decoy']
    check_dko(s)
    assert len(s['tag']) <= 10, s['tag']
    assert s['icon'] in verify_lesson_content.NB_ICONS, s['icon']
    assert '말투' not in s['why'], s['why']
    assert s['ko'] not in s['why'], s['why']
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
    decoy를 바꿀 때는 base에서 decoy가 만들던 틀린 조립문을 그대로 남긴다(재절단이 오답의 뜻을 바꾸지 않게).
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
            # base decoy가 어느 조각 자리에도 꼭 맞지 않던 경우 — 같은 낱말로 새 조각 자리 하나에 맞춘다
            assert not same and intended in after, (title, index, before, after)
            same = [intended + ' (base decoy는 맞는 자리가 없었음: ' + ' | '.join(sorted(before)) + ')']
        assert same, (title, index, '새 decoy가 base의 틀린 조립문을 남기지 않음', before, after)
        NOTE.append({'kind': 'sentence', 'situation': title, 'index': f'{si}.{index}', 'fields': ['decoy'],
                     'decoy': f'{old_decoy!r} → {s["decoy"]!r}', 'wrong': same,
                     'why': '새 조각에 맞는 자리가 없어진 decoy를 같은 자리·같은 모양으로'})
    else:
        assert slot in s['chunks'], (title, index, slot, s['chunks'])
        wrong = join_chunks([s['decoy'] if c == slot else c for c in s['chunks']])
        assert wrong != en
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


def order_why(si, old, new):
    od = sit(doc, si, TT[si])['order']
    assert od['why'] == old, (si, od['why'])
    od['why'] = new
    assert '말투' not in new
    NOTE.append({'kind': 'order why', 'situation': TT[si], 'why': new})


# 저작 입력 in-json(정본과 같은 keyPhrases 63문장) — 재절단 문장이 keyPhrase인지 대조
JP = os.path.join(HERE, f'in-{T}.json')
JD = json.loads(io.open(JP, encoding='utf-8').read())
KPS = [k for s in CANON for k in s['keyPhrases']]  # 정본 기준(in-json은 다시 돌리면 새 값이라 정본으로 본다)
assert len(KPS) == 63 and len(set(KPS)) == 63


def examples_of(o):
    return {w['id'] for w in doc['words'] if w.get('example') == o}


def used_in_sentences(wid):
    return [f'{si}.{i}' for si, s in enumerate(doc['situations']) for i, se in enumerate(s['sentences']) if wid in se['words']]


# 새로 붙는 단어 넷은 은행에 이미 있다(BRIEF) — 넣기 전에 확인
for wid in ('w-fit', 'w-anesthesia', 'w-grab', 'w-therapy'):
    assert wid in {w['id'] for w in doc['words']}, wid

# ── 1. keyPhrase 문장 교체 6 (검토 A §9-2 K1~K6, BRIEF 값) ─────────────────────────────

# 1-1. K1 8.1 — 흡입력은 학습자가 올린다(상대 스크럽테크는 비멸균 배출기 본체를 만지지 않음)
o = 'Bump up the suction so we capture the plume.'
OLD.append(o)
assert examples_of(o) == {'w-bump', 'w-suction', 'w-capture'}, examples_of(o)
s81 = replace(doc, CH, 8, TT[8], 1, o, {
    'en': "I'll bump up the suction so we capture the plume.",
    'ko': '연기를 잡도록 흡입력을 올릴게요.',
    'chunks': ["I'll bump up", 'the suction', 'so we capture', 'the plume', '.'],
    'words': ['w-bump', 'w-suction', 'w-capture', 'w-plume'],
    'tag': '흡입력 올리기',  # base 그대로
    'icon': 'gear',          # base 그대로
    'why': ("I'll bump up으로 흡입력을 한 단계 올리는 일을 내가 맡겠다고 말해요. "
            '흡입력은 필드 밖 배출기에서 맞추고, so we capture the plume이 올리는 이유예요.'),
    # base 그대로 — 'so we capture' 자리(so we + 동사): "…so we measure the plume."은 ko '잡도록'과 어긋남
    'decoy': 'so we measure',
    # 하나는 같은 틀·한 군데(흡입력을 올릴게요 → 필터를 새로 끼울게요 — 목적 「연기를 잡도록」은 그대로, 흡입력을 낮추거나
    # 흡인구를 멀리 두는 말이 아님), 하나는 참인 사실(흡입력을 맞추는 곳 — 스크럽테크에게 본체를 맡기는 말이 아님).
    # 8.0(흡인구 위치)과 겹치는 말은 쓰지 않음(호스·본체는 오답 전용 어간 상한에 닿아 피함)
    'distractorsKo': ['연기를 잡도록 필터를 새로 끼울게요.',
                      '흡입력은 배출기에서 직접 맞춰요.'],
    # base 정답·오답 그대로(정답 칸 1번) — "I'll bump up the ___"
    'blank': blank_at('suction', ['volume', 'light', 'heat'], 1),
}, ['en', 'ko', 'chunks'],
    "Bump up the suction so we capture the plume → I'll bump up the suction so we capture the plume."
    '(필드 밖 배출기 본체의 흡입력은 순회간호사가 올림 — 스크럽테크에게 시키지 않음; 검토 A K1); words 그대로')
check_new(s81, 1)
KP[o] = s81['en']
NEW.append(('8.1', s81))

# 1-2. K2 9.0 — 맞지 않는 성인 패드가 전류를 모을 수 있다(기전을 단정하지 않음)
o = 'An adult pad on a child concentrates the current.'
OLD.append(o)
assert examples_of(o) == {'w-adult', 'w-child'}, examples_of(o)
s90 = replace(doc, CH, 9, TT[9], 0, o, {
    'en': "An adult pad that doesn't fit a child can concentrate the current.",
    'ko': '아이에게 맞지 않는 성인용 패드는 전류를 한곳에 모을 수 있습니다.',
    'chunks': ['An adult pad', "that doesn't fit", 'a child', 'can concentrate', 'the current', '.'],
    'words': ['w-adult', 'w-pad', 'w-fit', 'w-child', 'w-concentrate', 'w-current'],
    'tag': '크기 위험',  # base 그대로
    'icon': 'baby',      # base 그대로
    'why': ("that doesn't fit a child가 아이 몸에 맞지 않는 성인용 패드로 범위를 좁히고, "
            'can은 늘 그렇다는 단정이 아니라 그럴 수 있다는 가능성이에요. 패드는 제조사가 정한 체중 범위에 맞춰 골라요.'),
    # 'a child' 자리(관사 + 명사): "An adult pad that doesn't fit a cart can concentrate the current."는 ko '아이에게'와 어긋남
    #  (base 'on a cart'의 낱말 그대로 — 'on a cart'는 새 조각 어느 자리에도 맞지 않음)
    'decoy': 'a cart',
    # 하나는 같은 틀·한 군데(전류를 한곳에 모을 → 피부에서 쉽게 떨어질 — 성인용 패드를 써도 된다는 말이 아님),
    # 하나는 참인 사실(소아용 패드 크기). 체중 기준을 바꾸는 말·9.1(체중 범위)과 겹치는 말은 쓰지 않음
    'distractorsKo': ['아이에게 맞지 않는 성인용 패드는 피부에서 쉽게 떨어질 수 있습니다.',
                      '소아용 접지 패드는 성인용 패드보다 크기가 작게 나옵니다.'],
    # 정답 칸 2번(base 자리). 동사가 can 뒤라 원형으로(base 정답·오답의 -s를 뗌)
    'blank': blank_at('concentrate', ['delay', 'eliminate', 'record'], 2),
}, ['en', 'ko', 'chunks', 'words'],
    "An adult pad on a child concentrates the current → An adult pad that doesn't fit a child can concentrate the current."
    '(맞지 않는 성인 패드로 범위를 좁히고 가능성으로 — 검토 A K2); +w-fit')
check_new(s90, 2)
KP[o] = s90['en']
NEW.append(('9.0', s90))

# 1-3. K3 16.1 — 마취과 의사에게 묻는다(간호사가 정하지 않음)
o = 'Switch to bipolar or use short bursts.'
OLD.append(o)
assert examples_of(o) == {'w-short', 'w-burst'}, examples_of(o)
s161 = replace(doc, CH, 16, TT[16], 1, o, {
    'en': 'Can we switch to bipolar or use short bursts?',
    'ko': '양극으로 바꾸거나 짧게 끊어 쓸 수 있을까요?',
    'chunks': ['Can we switch', 'to bipolar', 'or use', 'short bursts', '?'],
    'words': ['w-switch', 'w-bipolar', 'w-short', 'w-burst'],
    'tag': '양극 전환 묻기',  # 양극 전환 → 바꿔도 될지 묻기
    'icon': 'speech',         # gear → 묻는 말
    'why': ('Can we …?로 양극 전환이나 짧게 끊어 쓰기를 정하지 않고 제안하며 물어요. '
            '모드와 출력은 집도의와 장치 담당 팀이 정해요.'),
    # 'to bipolar' 자리(to + 모드): "Can we switch to standby or use short bursts?"는 ko '양극으로'와 어긋남.
    # base 'the lamp'는 새 조각 어느 자리에도 맞지 않음(blank 오답 manual·backup·battery와 겹치지 않게 standby)
    'decoy': 'to standby',
    # 하나는 같은 틀·질문 꼴(짧게 끊어 → 출력을 낮춰 — 여전히 묻는 말이고 출력을 올리거나 단극을 길게 쓰는 말이 아님),
    # 하나는 참인 사실(양극의 전류 경로). 간호사가 정하는 통보·알리기를 미루는 말·「~는지 물어볼게요」는 쓰지 않음
    'distractorsKo': ['양극으로 바꾸거나 출력을 낮춰 쓸 수 있을까요?',
                      '양극은 전류가 집게 끝 사이를 흘러요.'],
    # base 정답·오답 그대로(정답 칸 1번) — "Can we switch to ___"
    'blank': blank_at('bipolar', ['manual', 'backup', 'battery'], 1),
}, ['en', 'ko', 'chunks'],
    'Switch to bipolar or use short bursts → Can we switch to bipolar or use short bursts?'
    '(모드는 집도의·장치 팀이 정함 — 간호사는 묻는다; 검토 A K3); words 그대로')
check_new(s161, 1)
KP[o] = s161['en']
NEW.append(('16.1', s161))

# 1-4. K4 17.1 — 산소는 마취과에 요청하고, 인화물은 상대(스크럽테크)에게 치우게 한다
o = 'Turn down the oxygen and remove the fuel source.'
OLD.append(o)
assert examples_of(o) == {'w-oxygen', 'w-remove', 'w-fuel'}, examples_of(o)
s171 = replace(doc, CH, 17, TT[17], 1, o, {
    'en': "I'll ask anesthesia to turn down the oxygen — remove the fuel source.",
    'ko': '마취과에 산소를 줄여 달라고 할게요 — 인화물을 치워 주세요.',
    'chunks': ["I'll ask anesthesia", 'to turn down', 'the oxygen', '— remove', 'the fuel source', '.'],
    'words': ['w-anesthesia', 'w-turn', 'w-oxygen', 'w-remove', 'w-fuel', 'w-source'],
    'tag': '산소 요청·치우기',  # 산소·연료 → 산소는 요청, 인화물은 치우게
    'icon': 'fire',             # base 그대로
    'why': ("I'll ask anesthesia to…로 산소 조절은 마취과에 요청한다는 것을 밝히고, "
            '대시 뒤 remove the fuel source로 상대가 할 일을 바로 말해요. 위기에서는 역할을 나눠 한 번에 말해요.'),
    # base 그대로 — 'the fuel source' 자리(관사 + 명사구): "…— remove the fuel gauge."는 ko '인화물'과 어긋나고 처치를 대신하지 않음
    'decoy': 'the fuel gauge',
    # 위기 문장 — 안전하게 바꿀 수 있는 한 군데가 없어 둘 다 참인 사실(산소의 성질·인화물의 예):
    #  산소를 줄이는 쪽(꺼 달라·그대로)·요청 대상·인화물 치우기를 바꾸면 처치를 바꾸거나 늦추고, 치우는 사람을 바꾸면
    #  필드 안팎 역할을 맞바꿈(K1·K5가 막은 꼴). 산소를 그대로 두거나 늘리는 말·스크럽테크에게 산소를 맡기는 말·
    #  알리기를 미루는 말은 쓰지 않음. 17.0·17.3 오답(산소가 고인 곳)과 겹치지 않게
    'distractorsKo': ['산소는 스스로 타지 않고 다른 물질의 연소를 도와요.',
                      '인화물에는 수술포와 알코올 소독제도 들어가요.'],
    # 정답 칸 3번(base 자리) — 'turn down the ___'. base 오답 volume은 「경보 소리를 줄여 달라」로 읽혀(위기에 경보를 줄이는 지시)
    #  music으로. heat는 화재 삼요소(열·연료·산소)로 정답처럼 읽혀 쓰지 않음
    'blank': blank_at('oxygen', ['music', 'light', 'radio'], 3),
}, ['en', 'ko', 'chunks', 'words'],
    "Turn down the oxygen and remove the fuel source → I'll ask anesthesia to turn down the oxygen — remove the fuel source."
    '(산소 조절은 마취과 몫 — 간호사는 요청하고 상대에게 인화물을 치우게 함; 검토 A K4); +w-anesthesia')
check_new(s171, 3)
KP[o] = s171['en']
NEW.append(('17.1', s171))

# 1-5. K5 17.2 — 식염수는 상대가 필드 위에서, 소화기는 학습자가 필드 밖에서
o = 'Get the fire extinguisher and saline ready.'
OLD.append(o)
assert examples_of(o) == {'w-extinguisher', 'w-saline'}, examples_of(o)
s172 = replace(doc, CH, 17, TT[17], 2, o, {
    'en': "Have saline ready — I'll grab the fire extinguisher.",
    'ko': '식염수를 준비해 두세요 — 소화기는 제가 가져올게요.',
    'chunks': ['Have saline ready', '—', "I'll grab", 'the fire extinguisher', '.'],
    'words': ['w-saline', 'w-ready', 'w-grab', 'w-fire', 'w-extinguisher'],
    'tag': '소화 준비',  # base 그대로
    'icon': 'fire',      # base 그대로
    'why': ('Have saline ready로 필드 위의 식염수를 준비하게 하고, 대시 뒤 I\'ll grab으로 필드 밖 소화기는 '
            '내가 가져온다고 역할을 나눠요. grab은 얼른 집어 온다는 구어예요.'),
    # 'the fire extinguisher' 자리(관사 + 명사구): "Have saline ready — I'll grab the step stool."은 ko '소화기'와 어긋나고
    #  불을 끄는 처치가 아님(base 'and the stool'의 낱말 — 새 조각 어느 자리에도 맞지 않음)
    'decoy': 'the step stool',
    # 하나는 같은 틀·앞 절 그대로(소화기는 제가 가져올게요 → 소화기는 안전핀을 뽑고 써요 — 스크럽테크에게 소화기를 가지러
    # 가게 하는 말이 아님), 하나는 참인 사실(식염수의 쓰임). 준비를 늦추는 말·17.5(손 닿는 곳·가까이 둠)와 같은 뜻은 쓰지 않음
    # 메인 세션 판정(2026-12-08): 처음 값 「소화기는 대개 이산화탄소용이에요」는 확인하지 않은 일반화(병원 소화기는 분말형이
    #  흔함) → 소화기 사용법의 참인 사실로
    'distractorsKo': ['식염수를 준비해 두세요 — 소화기는 안전핀을 뽑고 써요.',
                      '멸균 식염수는 필드 위의 작은 불을 끄는 데 써요.'],
    # 정답 칸 0번(base 자리). base 오답 suppressor는 fire suppressor(소화 장비)로 읽혀 정답이 둘 — inspector로
    #  ('grab the fire ___' — 소화 장비가 아닌 말. blanket·alarm은 정답으로 읽혀 피함. 정답만 길어지지 않게(W17) 9자)
    'blank': blank_at('extinguisher', ['poster', 'inspector', 'drill'], 0),
}, ['en', 'ko', 'chunks', 'words'],
    "Get the fire extinguisher and saline ready → Have saline ready — I'll grab the fire extinguisher."
    '(스크럽테크는 필드를 떠나지 않음 — 필드 밖 소화기는 순회간호사가; 검토 A K5); +w-grab')
check_new(s172, 0)
KP[o] = s172['en']
NEW.append(('17.2', s172))

# 1-6. K6 19.1 — ICD 치료 기능 정지는 마취과 의사·장치 팀이 정함 → 묻는다
o = 'We should suspend the ICD with a magnet or programming.'
OLD.append(o)
assert examples_of(o) == {'w-suspend', 'w-programming'}, examples_of(o)
s191 = replace(doc, CH, 19, TT[19], 1, o, {
    'en': 'Should we suspend ICD therapy with a magnet or programming?',
    'ko': '자석이나 프로그래밍으로 ICD 치료 기능을 정지할까요?',
    'chunks': ['Should we suspend', 'ICD therapy', 'with a magnet', 'or programming', '?'],
    'words': ['w-suspend', 'w-icd', 'w-therapy', 'w-magnet', 'w-programming'],
    'tag': 'ICD 정지 묻기',  # ICD 정지 → 정지할지 묻기
    'icon': 'speech',        # gear → 묻는 말
    'why': ('Should we …?로 ICD 치료 기능을 정지할지 물어 결정은 상대에게 남기고, with a magnet or programming이 '
            '방법 두 가지를 or로 보여 줘요. 정지할지와 방법은 마취과와 장치 담당 팀이 정해요.'),
    # base 그대로 — 'or programming' 자리(or + 명사구): "…with a magnet or a battery?"는 ko '프로그래밍'과 어긋남
    'decoy': 'or a battery',
    # 하나는 같은 틀·질문 꼴(정지할까요 → 정지는 누가 할까요 — 여전히 묻는 말이라 결정은 상대에게 남음, 소작을 먼저 시작하는 말이 아님),
    # 하나는 참인 사실(ICD 치료 기능). 간호사가 정하는 통보·19.3(소작 전에 끌까요)과 같은 뜻은 쓰지 않음
    'distractorsKo': ['자석이나 프로그래밍으로 ICD 치료 기능 정지는 누가 할까요?',
                      'ICD 치료 기능은 빠른 리듬에 전기 충격을 줘요.'],
    # base 정답·오답 그대로(정답 칸 3번) — "with a ___ or programming"
    'blank': blank_at('magnet', ['battery', 'pager', 'cable'], 3),
}, ['en', 'ko', 'chunks', 'words'],
    'We should suspend the ICD with a magnet or programming → Should we suspend ICD therapy with a magnet or programming?'
    '(정지할지는 마취과·장치 팀이 정함 — 간호사는 묻는다, 정지 대상은 치료 기능; 검토 A K6); +w-therapy')
check_new(s191, 3)
KP[o] = s191['en']
NEW.append(('19.1', s191))

assert len(KP) == 6
# 새 6문장의 en·ko·chunks·words는 BRIEF 값 그대로(옮겨 적다 틀리지 않게)
for _, s in NEW:
    assert s['en'] in BRIEF and s['ko'] in BRIEF, s['en']
    assert json.dumps(s['chunks'], ensure_ascii=False) in BRIEF, s['chunks']
    assert '[' + ', '.join(s['words']) + ']' in BRIEF, s['words']
# 예문 연쇄 확인(BRIEF)
for wid, s in [('w-bump', s81), ('w-suction', s81), ('w-capture', s81), ('w-adult', s90), ('w-child', s90),
               ('w-short', s161), ('w-burst', s161), ('w-oxygen', s171), ('w-remove', s171), ('w-fuel', s171),
               ('w-extinguisher', s172), ('w-saline', s172), ('w-suspend', s191), ('w-programming', s191)]:
    assert word(doc, wid)['example'] == s['en'] and word(doc, wid)['exKo'] == s['ko'], wid
# 새로 태그한 단어 넷의 예문은 그대로(다른 문장)
for wid in ('w-fit', 'w-anesthesia', 'w-grab', 'w-therapy'):
    assert word(doc, wid) == [w for w in BASE['words'] if w['id'] == wid][0], wid

# 같은 상황 안에서 새 문장이 이웃 문장과 같은 연습으로 되풀이되지 않는지(blank 정답·decoy·오답)
for key, s in NEW:
    si = int(key.split('.')[0])
    ss = sit(doc, si, TT[si])['sentences']
    assert sum(1 for x in ss if x['blank']['answer'].lower() == s['blank']['answer'].lower()) == 1, key
    assert len({x['decoy'] for x in ss}) == 6, key
    assert len({d for x in ss for d in x['distractorsKo']}) == 12, key
    assert not set(s['distractorsKo']) & {x['ko'] for x in ss}, key  # 오답이 이웃 문장의 정답과 같지 않음
# K1 — 8.0(흡인구 위치)·8.5(흡인구를 가까이)와 정답이 둘로 읽히지 않음: 오답에 흡인구가 없음
assert not any('흡인구' in d for d in s81['distractorsKo'])
# K2 — 9.1(체중 범위)과 겹치지 않음: 오답에 체중이 없음
assert not any('체중' in d for d in s90['distractorsKo'])
# K5 — 17.5(식염수는 손 닿는 곳·소화기는 가까이)와 같은 뜻 아님
s175 = sit(doc, 17, TT[17])['sentences'][5]
assert s175['en'] == "Keep saline within reach; I'll keep the extinguisher close."
assert not any('가까이' in d or '손 닿는' in d for d in s172['distractorsKo'])
# K6 — 19.3(소작 전에 치료 기능을 꺼야 할까요?)과 같은 뜻 아님, 19.5(자석 대기)로 이어짐
s193 = sit(doc, 19, TT[19])['sentences'][3]
assert s193['en'] == 'She has an ICD — should we disable therapy before we use cautery?'  # en은 바꾸지 않는다(부르는 쪽 지시)
assert s193 == [x for x in BASE['situations'][19]['sentences']][3]  # 19.3은 오답·order 줄까지 그대로(분석 결과 고칠 곳 없음)
assert not any('전에' in d or '끌까요' in d or '꺼야' in d for d in s191['distractorsKo'])
assert sit(doc, 19, TT[19])['sentences'][5]['en'] == "I'll keep the magnet ready in case you need it."
# slider 19 [2]와 why는 keyPhrase와 맞으니 둔다(BRIEF)
sl19 = [n for n in sit(doc, 19, TT[19])['nuance'] if n['kind'] == 'slider'][0]
assert sl19['scale'][2] == 'She has an ICD, so therapy must be off before cautery.' and sl19['answerAt'] == 1
# slider 9 why·context 9에는 기전 문구가 이미 없음(수정 단계가 N7·C2 처리)
sl9 = [n for n in sit(doc, 9, TT[9])['nuance'] if n['kind'] == 'slider'][0]
assert sl9['why'].endswith('소아용 패드는 제조사가 정한 체중 범위에 맞춰 골라요.') and '밀도' not in sl9['why']
cx9 = [n for n in sit(doc, 9, TT[9])['nuance'] if n['kind'] == 'context'][0]
assert not any('density' in sc['en'] for sc in cx9['scenes']) and '밀도' not in cx9['why']

# ── 2. 바뀐 문장에 걸린 order 연쇄(BRIEF 값, 수정 단계 값 위에서) ─────────────────────────────
order_line(8, 3, 'With the nozzle there, bump up the suction so we capture the rest.',
           {'en': "With the nozzle there, I'll bump up the suction to capture the rest.",
            'ko': '흡인구가 거기 있으니 제가 흡입력을 올려 나머지도 잡을게요'})
assert "With the nozzle there, I'll bump up the suction to capture the rest." in BRIEF
order_why(8, '연기가 팀 쪽으로 간다고 먼저 알리고, 발생원 포집을 다잡자고 하고, 흡인구를 가까이 옮기고, 흡입력까지 올려 나머지를 잡아요.',
          '연기가 팀 쪽으로 간다고 먼저 알리고, 발생원 포집을 다잡자고 하고, 흡인구를 가까이 옮기게 한 뒤, 흡입력은 직접 올려 나머지를 잡아요.')
# order 16 줄 4 — BRIEF 값은 'Until then, …'이지만 수정 단계가 이 줄을 'Either way, …'로 이미 바꿈(줄 3 자석 질문 다음 —
#  'Until then'은 가리킬 때가 없음). 지시문대로 수정 단계 값 위에서 keyPhrase 부분만 새 질문 꼴로
order_line(16, 3, "Either way, let's suggest bipolar or short bursts to the surgeon.",
           {'en': 'Either way, can we switch to bipolar or use short bursts?',
            'ko': '어느 쪽이든 양극으로 바꾸거나 짧게 끊어 쓸 수 있을까요?'})
order_why(16, '심박동기가 있어 단극이 간섭할 수 있다고 말하고, 시작 전에 지금 집도의에게 알리고, 마취과 의사에게 자석이 필요한지 묻고, '
              '어느 쪽이든 집도의에게 양극이나 짧게 끊어 쓰기를 권해요.',
          '심박동기가 있어 단극이 간섭할 수 있다고 말하고, 시작 전에 지금 집도의에게 알리고, 마취과 의사에게 자석이 필요한지 묻고, '
          '어느 쪽이든 양극으로 바꾸거나 짧게 끊어 쓸 수 있는지 물어요.')
order_line(17, 1, 'Turn down the oxygen and remove the fuel source.',
           {'en': "I'll ask anesthesia to turn down the oxygen — remove the fuel source.",
            'ko': '마취과에 산소를 줄여 달라고 할게요 — 인화물을 치워 주세요'})
order_line(17, 2, 'In case it ignites anyway, get the fire extinguisher and saline ready.',
           {'en': "In case it ignites anyway, have saline ready — I'll grab the fire extinguisher.",
            'ko': '그래도 불붙을 때를 대비해 식염수를 준비해 두세요 — 소화기는 제가 가져올게요'})
assert "In case it ignites anyway, have saline ready — I'll grab the fire extinguisher." in BRIEF
order_why(17, '먼저 소작기를 끄고, 산소를 낮추고 연료를 치우고, 그래도 불이 붙을 때를 대비해 소화 물품을 준비하고, 소화기는 가까이 둬요.',
          '먼저 소작기를 끄게 하고, 마취과에 산소를 줄여 달라고 하며 인화물을 치우게 하고, 그래도 불이 붙을 때를 대비해 '
          '식염수를 준비시키고 소화기를 가져와, 끝날 때까지 가까이 둬요.')
assert sit(doc, 17, TT[17])['order']['lines'][3]['en'] == "I'll keep the extinguisher close until this is over."  # 가져온 뒤 가까이 — 이어짐
order_line(19, 1, 'We should suspend the ICD with a magnet or programming.',
           {'en': 'Should we suspend ICD therapy with a magnet or programming?',
            'ko': '자석이나 프로그래밍으로 ICD 치료 기능을 정지할까요?'})
order_why(19, 'ICD가 있으니 미리 계획하자고 하고, 자석이나 프로그래밍으로 정지하자고 하고, 외부 제세동 패드를 대기시키고, 자석도 함께 준비해 둬요.',
          'ICD가 있으니 미리 계획하자고 하고, 자석이나 프로그래밍으로 치료 기능을 정지할지 묻고, 외부 제세동 패드를 대기시키고, '
          '필요할 때를 대비해 자석도 함께 준비해 둬요.')
# order 16·19 — 새 질문 꼴 keyPhrase와 맞는 흐름(학습자가 묻고, 상대가 정하고, 학습자가 따름)인지 사람이 읽은 결과를 고정
assert [l['en'] for l in sit(doc, 16, TT[16])['order']['lines']] == [
    'He has a pacemaker, so monopolar could interfere.', "Let's alert the surgeon now, before we start.",
    'Anesthesia, do we need the magnet ready?', 'Either way, can we switch to bipolar or use short bursts?']
assert [l['en'] for l in sit(doc, 19, TT[19])['order']['lines']] == [
    "She has an ICD, so let's plan ahead before we use cautery.", 'Should we suspend ICD therapy with a magnet or programming?',
    'Keep external defib pads on and ready.', "Along with them, I'll keep the magnet ready in case you need it."]

# ── 3. keyPhrase chunks 다시 자르기 13문장 (en 그대로) — 검토 A §9-3, BRIEF 목록 ─────
# decoy를 그대로 두는 문장: 지금 decoy가 새 조각 하나(slot)와 같은 자리·모양으로 남는다
recut(9, 2, 'Confirm full skin contact on smaller anatomy.',
      ['Confirm full skin contact', 'on smaller', 'anatomy', '.'],
      ['Confirm', 'full skin contact', 'on smaller anatomy', '.'], slot='on smaller anatomy')
recut(19, 2, 'Keep external defib pads on and ready.',
      ['Keep external', 'defib pads', 'on and ready', '.'],
      ['Keep', 'external defib pads', 'on and ready', '.'], slot='on and ready')
#  3.2 base "we're good to wait"는 옛 조각 "we're good" 자리에서 "…we're good to wait to go."(비문)였음 — 새 조각
#  "we're good to go" 자리에서 "Everything reads normal, we're good to wait."(ko '진행해도 좋습니다'와 어긋남)로 같은 모양이 됨
recut(3, 2, "Everything reads normal, we're good to go.",
      ['Everything reads normal,', "we're good", 'to go', '.'],
      ['Everything', 'reads normal,', "we're good to go", '.'], slot="we're good to go")
recut(7, 0, 'Place the pad so current avoids the implant.',
      ['Place the pad', 'so current', 'avoids the implant', '.'],
      ['Place the pad', 'so', 'current avoids', 'the implant', '.'], slot='the implant')
recut(14, 2, 'If it shifted, we replace it, not press it back.',
      ['If it shifted,', 'we replace it,', 'not press it', 'back', '.'],
      ['If it shifted,', 'we replace it,', 'not', 'press it back', '.'], slot='If it shifted,')

# decoy를 새 조각 모양으로 맞추는 문장 — base의 틀린 조립문을 그대로 남긴다(낱말은 base 그대로, 장면 밖 말로 넓히지 않음)
recut(0, 0, 'Pick a spot with good muscle, like the thigh.',
      ['Pick a spot', 'with good muscle', ', like', 'the thigh', '.'],
      ['Pick a spot', 'with good muscle,', 'like', 'the thigh', '.'],
      {'decoy': 'with good circulation,'})  # "Pick a spot with good circulation, like the thigh." 그대로
recut(12, 1, 'Check for a lifted edge or a loose cable.',
      ['Check', 'for a lifted', 'edge', 'or a loose cable', '.'],
      ['Check', 'for a lifted edge', 'or', 'a loose cable', '.'],
      {'decoy': 'a spare cable'})  # "Check for a lifted edge or a spare cable." 그대로
recut(15, 2, 'We need photos, wound care, and an incident report.',
      ['We need photos,', 'wound care,', 'and an incident', 'report', '.'],
      ['We need', 'photos,', 'wound care,', 'and an incident report', '.'],
      {'decoy': 'and an incident invoice'})  # "…and an incident invoice." 그대로
recut(19, 0, 'Cautery could trigger an inappropriate ICD shock.',
      ['Cautery could trigger', 'an inappropriate', 'ICD shock', '.'],
      ['Cautery', 'could trigger', 'an inappropriate ICD shock', '.'],
      {'decoy': 'an inappropriate ICD alarm'})  # "Cautery could trigger an inappropriate ICD alarm." 그대로
recut(1, 1, "I'll set it and read it back to you.",
      ["I'll set it", 'and read it', 'back', 'to you', '.'],
      ["I'll set it", 'and', 'read it back', 'to you', '.'],
      {'decoy': 'show it back'})  # "I'll set it and show it back to you." 그대로
recut(7, 1, 'Metal can concentrate the current and burn tissue.',
      ['Metal can concentrate', 'the current', 'and burn', 'tissue', '.'],
      ['Metal', 'can concentrate', 'the current', 'and burn tissue', '.'],
      {'decoy': 'and cool tissue'})  # "Metal can concentrate the current and cool tissue." 그대로
recut(8, 0, 'The evacuator nozzle needs to be right at the tip.',
      ['The evacuator nozzle', 'needs to be', 'right at', 'the tip', '.'],
      ['The evacuator nozzle', 'needs', 'to be', 'right at the tip', '.'],
      {'decoy': 'right at the wall'})  # "The evacuator nozzle needs to be right at the wall." 그대로
# base decoy가 어느 옛 조각에도 꼭 맞지 않던 문장 — 같은 낱말로 새 조각 자리 하나에
#  5.2 'a real noise'는 옛 조각 'is a real' 자리에서 "Surgical smoke a real noise inhalation hazard."(비문) →
#  새 조각 'a real inhalation hazard' 자리에 같은 낱말로(소음 위험 — ko '흡입 위험'과 어긋남)
recut(5, 2, 'Surgical smoke is a real inhalation hazard.',
      ['Surgical smoke', 'is a real', 'inhalation hazard', '.'],
      ['Surgical smoke', 'is', 'a real inhalation hazard', '.'],
      {'decoy': 'a real noise hazard'}, intended='Surgical smoke is a real noise hazard.')
RECUT13 = [(0, 0), (9, 2), (12, 1), (15, 2), (19, 0), (19, 2), (1, 1), (3, 2), (5, 2), (7, 0), (7, 1), (8, 0), (14, 2)]
assert sum(1 for c in CH if c['kind'] == 'sentence' and c['fields'] == ['chunks']) == 13
assert len(set(RECUT13)) == 13
for si, i in RECUT13:
    c = doc['situations'][si]['sentences'][i]['chunks']
    assert json.dumps(c, ensure_ascii=False) in BRIEF, (si, i, c)  # 재절단 chunks도 BRIEF 값 그대로

# ── 4. seed가 바뀌는 21상황 — nuance·order·why·오답 전부 읽은 결과 ─────

# 상황 9 — 새 tagline(패드를 가지러 간다, get)과 9.5 빈칸 오답 order(before you order a pad — 가져오다로도 읽힘)가 겹쳐
#  정답이 둘 → 같은 분야(패드 다루기)의 틀린 동사로. 넣어 읽어도 위험한 지시가 되지 않음(cut·fold·peel은 피함)
s95 = sent(doc, 9, TT[9], 5, 'Check her weight range before you grab a pad.')
assert [o['en'] for o in s95['blank']['options']] in (['stack', 'hang', 'order', 'grab'], ['stack', 'hang', 'store', 'grab'])
s95['blank'] = blank_at('grab', ['stack', 'hang', 'store'], 3)
NOTE.append({'kind': 'blank', 'index': '9.5', 'options': 'order → store', 'why': '새 tagline 9(get a grounding pad)와 겹쳐 order도 정답으로 읽힘'})

# 상황 12 — 새 tagline(호출받은 생체의공 담당자가 패드 알람 때문에 와서 기기가 어떤지 물음) 뒤에 order 첫 줄이 같은 사실
#  (pad contact alarm을 울린다)을 처음 알리듯 되풀이 → 알람이 아직 울린다는 지금 상태로 답하게. 12.3(같은 앞부분)은
#  order와 따로 연습하는 낱장이라 en을 두고 보고한다
order_line(12, 0, "The unit's throwing a pad contact alarm.",
           {'en': "It's still throwing the pad contact alarm.", 'ko': '아직도 패드 접촉 알람이 울리고 있어요'})
order_why(12, '알람을 알리고, 결함을 풀기 전에는 다시 켜지 않기로 하고, 원인을 찾은 뒤, 고쳐야 안전하게 다시 켜요.',
          '알람이 아직 울린다고 알리고, 결함을 풀기 전에는 다시 켜지 않기로 하고, 원인을 찾은 뒤, 고쳐야 안전하게 다시 켜요.')
assert sit(doc, 12, TT[12])['sentences'][3]['en'] == "The unit's throwing a pad contact alarm, let's find the fault."
# 상황 14 — 새 tagline(돌려 눕히고 고정했다) 뒤에 order 첫 줄이 같은 사실(We repositioned him)을 되풀이 → 체위 변경을 전제로 받는 말로.
#  why(체위를 바꿨으니 다시 확인하자고 하고…)는 새 줄과 맞음 — 그대로. 14.3(같은 앞부분)은 en을 두고 보고한다
order_line(14, 0, "We repositioned him, so let's recheck the pad hasn't shifted.",
           {'en': "Now that he's turned, let's recheck the pad hasn't shifted.",
            'ko': '돌려 눕혔으니 패드가 밀리지 않았는지 다시 확인합시다'})
assert sit(doc, 14, TT[14])['order']['why'].startswith('체위를 바꿨으니 다시 확인하자고 하고')
assert sit(doc, 14, TT[14])['sentences'][3]['en'].startswith('We repositioned him, so ')
# 상황 15 — 새 tagline(새 패드를 붙이려고 옛 패드를 뗐다) 뒤에 15.3과 order 첫 줄 'under the grounding pad'는 패드가 아직
#  붙어 있는 꼴(오답 「접지 패드 위·아래」와 decoy 'on the drape,'도 같은 전제) → 패드 자리로.
#  메인 세션 판정(2026-12-08, 교체 담당 제안 값 채택): 15.3 en·ko·chunks·words와 오답·decoy·why를 새 문장에 맞추고,
#  order 첫 줄을 15.3과 같은 문구로. 15.0 'where the pad was seated'와 겹치지 않게 'at the pad site'. 15.3은 keyPhrase가 아님
o153 = "There's a burn under the grounding pad, let's stop right now."
OLD.append(o153)
assert o153 not in KPS and examples_of(o153) == set()  # 예문으로 쓰는 단어 없음(w-grounding 예문은 0.3)
s153 = replace(doc, CH, 15, TT[15], 3, o153, {
    'en': "There's a burn at the pad site, let's stop right now.",
    'ko': '패드 자리에 화상이 있으니 지금 바로 멈춥시다.',
    'chunks': ["There's a burn", 'at the pad site,', "let's stop", 'right now', '.'],
    'words': ['w-burn', 'w-pad', 'w-site', 'w-stop', 'w-right'],
    'tag': '즉시 중단',  # base 그대로 — 새 문장도 본 것을 말하고 곧바로 멈추는 말
    'icon': 'siren',     # base 그대로
    'why': ("There's a burn at the pad site로 패드를 뗀 자리에서 본 사실을 먼저 말하고 let's stop right now로 곧바로 "
            '멈추자고 해요. right now가 지연 없이 바로라는 뜻이에요.'),
    # 'at the pad site,' 자리(전치사구 + 쉼표): "There's a burn at the drape edge, let's stop right now."는 ko '패드 자리'와
    #  어긋남(base 'on the drape,'의 낱말 drape — 수술포 가장자리. 멈추는 처치를 바꾸지 않음)
    'decoy': 'at the drape edge,',
    # 하나는 같은 틀·한 군데(화상이 있으니 → 화상이 넓으니 — 검토 B의 「덜 안심되는 상태 보고」 꼴, 화상 위치와 멈추기는 그대로),
    # 하나는 참인 사실(전기 화상의 깊이). 화상 위치를 다른 확인 대상으로 옮기는 말·멈추기·알리기를 늦추는 말은 쓰지 않음.
    #  「접지 패드는 전류가 기계로 돌아가는 길」은 7.2·11.1 오답과 같은 사실이라 쓰지 않음, 「수술 뒤에야 발견」은 '뒤에' 표지가 늘어 쓰지 않음
    'distractorsKo': ['패드 자리에 화상이 넓으니 지금 바로 멈춥시다.',
                      '전기 화상은 겉보다 속이 깊을 수 있습니다.'],
    # base 정답·오답 그대로(정답 칸 1번) — "There's a ___" (정답 burn은 조각 "There's a burn" 안에 한 번)
    'blank': blank_at('burn', ['leak', 'spill', 'tear'], 1),
}, ['en', 'ko', 'chunks', 'words'],
    "keyPhrase 아닌 문장 — There's a burn under the grounding pad, let's stop right now → There's a burn at the pad site, let's stop right now."
    '(새 tagline 15 — 상대가 옛 패드를 뗀 장면이라 패드 아래가 아니라 패드 자리; 메인 세션 판정); −w-grounding 태그(0.3에 있음), +w-site')
check_new(s153, 1)
ss15 = sit(doc, 15, TT[15])['sentences']
assert sum(1 for x in ss15 if x['blank']['answer'].lower() == 'burn') == 2  # 15.0도 burn(base 그대로 — 두 문장 모두 base 정답)
assert len({x['decoy'] for x in ss15}) == 6 and len({d for x in ss15 for d in x['distractorsKo']}) == 12
assert not set(s153['distractorsKo']) & {x['ko'] for x in ss15}
assert s153['en'] != ss15[0]['en'] and 'where the pad was' not in s153['en']
order_line(15, 0, o153, {'en': s153['en'], 'ko': s153['ko'].rstrip('.')})
assert sit(doc, 15, TT[15])['order']['why'].startswith('화상을 보면 먼저 소작을 멈추고')  # why는 새 줄과 맞음 — 그대로

# 나머지 — 읽고 그대로 둔 곳(새 tagline·역할과 맞음). 바뀌면 다시 읽도록 고정
SIT0 = {si: (sit(doc, si, TT[si])['sentences'][0]['en'], sit(doc, si, TT[si])['order']['lines'][0]['en']) for si in range(21)}
assert SIT0[0][0] == 'Pick a spot with good muscle, like the thigh.'                     # 새 tagline 0(어디 붙일까요?)의 답
assert SIT0[1] == ('What settings do you want for cut and coag?',) * 2                     # 새 tagline 1(집도의, 준비됐나요?) — 값을 묻는 말
assert SIT0[2][0] == 'Check that all edges are flat with no lifting.'                     # 새 tagline 2(무엇을 확인할까요?)의 답
assert SIT0[3] == ('Power it on and confirm the tone works.',) * 2                        # 새 tagline 3(알림음 때문에 부르셨죠?) — 봐 달라는 요청
assert SIT0[4] == ("Always holster the pencil when it's idle.", 'A loose active pencil on the drapes can catch fire.')  # 새 tagline 4(수술포 위에 둘게요)를 바로잡음
assert SIT0[5] == ('Switch on the smoke evacuator before we cauterize.',) * 2             # 새 tagline 5(남은 것 있어요?)의 답
assert SIT0[6] == ('Muscle conducts better and spreads the current.', "Let's pick an area with good muscle for the pad.")  # 새 tagline 6(엉덩뼈 위)을 바로잡음
assert SIT0[7][0] == 'Place the pad so current avoids the implant.'                       # 새 tagline 7(어디에 붙일까요?)의 답
assert SIT0[8][0] == 'The evacuator nozzle needs to be right at the tip.'                 # 새 tagline 8(오래 소작한다)에 흡인구 위치
assert SIT0[10][1] == 'Wick away any pooled prep before we drape.'                        # 새 tagline 10(덮기 전 다음 순서?)의 답
assert SIT0[11][1] == "Let's ask the surgeon to choose the mode that fits this tissue."   # 새 tagline 11(평소처럼 단극) — 평소대로 두지 않고 집도의에게
assert sit(doc, 11, TT[11])['sentences'][3]['en'].startswith('For this delicate tissue, the surgeon wants bipolar')
assert SIT0[13] == ("Clip, don't shave, to avoid nicks.",) * 2                             # 새 tagline 13(털을 어떻게?)의 답
assert SIT0[16][0] == 'Monopolar EMI can disrupt his pacemaker.'                          # 새 tagline 16(필요한 것 있어요?)에 알림
assert SIT0[17] == ('Deactivate the ESU, we have an ignition risk.',
                    "I smell smoke and there's oxygen pooling, kill the ESU before this ignites.")  # 새 tagline 17(냄새 — 펜슬인가요?)
assert SIT0[18] == ("The return electrode isn't reading, hold cautery.", "The return pad failed mid-case, so let's hold cautery.")  # 새 tagline 18(출력 올릴까?)을 멈춤
assert SIT0[19][0] == 'Cautery could trigger an inappropriate ICD shock.'                 # 새 tagline 19(무엇이 필요해요?)에 알림
assert SIT0[20] == ('This burn extends beyond the pad site.',) * 2                        # 새 tagline 20(피부 봐 줄래요?)에 보고
# 상황 1 — order 1에서 1.2·1.4(가장 낮은 설정 원칙)는 집도의 값 복창(줄 2·3) 뒤의 줄 4에만 온다
assert [l['en'] for l in sit(doc, 1, TT[1])['order']['lines']] == [
    'What settings do you want for cut and coag?', "I'll set it and read the numbers back to you.",
    'Did I read that back correctly?', 'With that confirmed, the lowest setting that still works is the safest.']
# 상대가 틀린 쪽을 제안하는 4·6·18 — 같은 상황 swap 오답(상대 제안에 따르는 말)은 계속 오답
sw = {si: [n for n in sit(doc, si, TT[si])['nuance'] if n['kind'] == 'swap'][0] for si in (4, 6, 18)}
for si, wrong in [(4, "It's fine on the drapes if nobody is activating it."),
                  (6, "Bone, scar, or hair, it's all the same for the pad."),
                  (18, 'Just turn the output up so it works through the pad.')]:
    assert wrong in sw[si]['options'] and sw[si]['answer'] != wrong, si
# slider 6 cue(선임이 뼈 쪽으로 잡았다)는 새 tagline 6과 맞음
assert '뼈가 튀어나온 쪽' in [n for n in sit(doc, 6, TT[6])['nuance'] if n['kind'] == 'slider'][0]['cue']
# slider 15 cue(패드를 뗐더니)는 새 tagline 15와 맞음
assert '패드를 뗐더니' in [n for n in sit(doc, 15, TT[15])['nuance'] if n['kind'] == 'slider'][0]['cue']
# 뉘앙스 1의 청자 순회간호사는 오너 결정대로 그대로
assert all(n.get('who', n.get('cue', '')).startswith('순회간호사 → 순회간호사') for n in sit(doc, 1, TT[1])['nuance'] if n['kind'] != 'context')

# 말로 하는 부분(문장 en·ko, 오답, order 줄, nuance 보기·정답)에 대화 상대를 그 앞에서 부르는 역할어가 없는지 — 사람이 본 결과를 고정
#  1 집도의(뉘앙스 1은 청자 순회간호사라 뺌) · 3·12 생체의공 담당자 · 4·8·11·17 스크럽테크 · 16·19 마취과 의사(호격 'Anesthesia,'·'마취과,'는 둠)
ROLE_EN = {1: 'surgeon', 3: 'biomed', 12: 'biomed', 4: 'scrub', 8: 'scrub', 11: 'scrub', 17: 'scrub', 16: 'anesthesi', 19: 'anesthesi'}
ROLE_KO = {1: '집도의|외과', 3: '생체의공|의공', 12: '생체의공|의공', 4: '스크럽|테크', 8: '스크럽|테크', 11: '스크럽|테크', 17: '스크럽|테크',
           16: '마취과|마취 쪽|마취팀', 19: '마취과|마취 쪽|마취팀'}


def spoken(s, with_nuance=True):
    out = []
    for se in s['sentences']:
        out += [se['en'], se['ko']] + se['distractorsKo']
    for l in s['order']['lines']:
        out += [l['en'], l['ko']]
    if with_nuance:
        for n in s['nuance']:
            if n['kind'] == 'context':
                out += [sc['en'] for sc in n['scenes'] if sc['who'] != '수술 기록']  # 수술 기록 장면은 말이 아님
            elif n['kind'] == 'swap':
                out += list(n['options']) + [n['ko']]
            elif n['kind'] == 'slider':
                out += list(n['scale'])
    return out


for si in ROLE_EN:
    sp = spoken(sit(doc, si, TT[si]), with_nuance=si != 1)
    sp = [re.sub(r'^(Anesthesia,|마취과,) ', '', x) for x in sp]  # 위기·질문 앞의 호격은 둠
    hit = [x for x in sp if ROLE_EN[si] in x.lower() or re.search(ROLE_KO[si], x)]
    assert hit == [], (si, hit)

# goals가 바뀌는 11·15·17 — 문장 goal 번호가 새 goals와 맞는지(번호는 base 그대로, 사람이 대조)
GOAL_IDX = {si: [se['goal'] for se in sit(doc, si, TT[si])['sentences']] for si in (11, 15, 17)}
assert GOAL_IDX == {11: [2, 2, 1, 1, 2, 1], 15: [1, 1, 2, 1, 2, 2], 17: [1, 2, 2, 1, 1, 2]}, GOAL_IDX
assert GOAL_IDX == {si: [se['goal'] for se in BASE['situations'][si]['sentences']] for si in (11, 15, 17)}
#  11: goal 1(집도의가 고른 모드를 확인하고 준비) = 11.2 심박동기 근처 양극, 11.3 집도의가 양극을 원함, 11.5 집도의에게 모드를 골라 달라고
#  15: goal 2(상처 처치를 요청하고 사건을 보고) = 15.2 사진·상처 관리·보고서, 15.4 기록·상처 처치는 집도의에게, 15.5 보고서 제출
#  17: goal 2(마취과에 산소 조절을 요청하고 인화물을 치움) = 17.1(새 K4)은 맞음. 17.2·17.5(식염수·소화기)는 base에서도 같은 번호
#      (옛 goals[1] '산소와 인화물을 통제한다'와도 어긋났음) — 번호는 그대로 두고 보고

# ── 5. 남은 옛 문장·옛 주장 확인 ─────
check(doc, OLD)
raw = yaml.safe_dump(doc, allow_unicode=True, width=10000)
for bad in ['Bump up the suction', 'on a child concentrates', 'Switch to bipolar or use', 'Turn down the oxygen and',
            'Get the fire extinguisher', 'We should suspend the ICD', "let's suggest bipolar", 'get the fire extinguisher and saline',
            '포집하도록 흡입력을 높이세요', '성인용 패드를 쓰면', '짧게 끊어 쏘세요', '산소를 줄이고 인화물', '소화기와 생리식염수를 준비하세요',
            'ICD를 정지시켜야', '정지시킨 ICD', '치운 인화물', '준비한 생리식염수', "The unit's throwing a pad contact alarm.\n",
            'on a cart', 'and the stool', 'suppressor', "or a spare cable", 'decoy: invoice\n', 'a real noise\n', 'and show it\n',
            'and cool\n']:
    assert bad not in raw, bad
for se_en in KPS:  # 바꾸지 않는 keyPhrase en 57문장이 모두 그대로 문장에 있다
    if se_en in KP:
        continue
    assert any(se['en'] == se_en for s in doc['situations'] for se in s['sentences']), se_en
for si in range(len(doc['situations'])):
    ws = {w for se in doc['situations'][si]['sentences'] for w in se['words']}
    assert len(ws) >= 8, (si, len(ws))  # V3
    for n in doc['situations'][si]['nuance']:
        assert set(n['words']) <= ws, (si, n['kind'], n['words'])  # V15
pos = collections.Counter(blank_pos(se) for s in doc['situations'] for se in s['sentences'])
assert pos == BASE_POS == collections.Counter({0: 32, 1: 32, 2: 31, 3: 31}), (pos, BASE_POS)  # 빈칸 정답 칸 분포 그대로
nu_pos = collections.Counter((n['kind'], nuance_pos(n)) for s in doc['situations'] for n in s['nuance'])
assert nu_pos == BASE_NU, (nu_pos, BASE_NU)  # slider·swap·context 정답 칸 분포 그대로
sl = collections.Counter(n['answerAt'] for s in doc['situations'] for n in s['nuance'] if n['kind'] == 'slider')
assert sl == BASE_SLIDER, (sl, BASE_SLIDER)
slider_longest = sum(1 for s in doc['situations'] for n in s['nuance'] if n['kind'] == 'slider'
                     and len(n['scale'][n['answerAt']]) >= max(len(x) for x in n['scale']) and len({len(x) for x in n['scale']}) > 1)
print('  slider 정답이 가장 긴 보기:', slider_longest, '/', sum(sl.values()))
assert slider_longest / sum(sl.values()) <= 0.7  # W20
assert doc['situations'][1]['nuance'] == BASE['situations'][1]['nuance']  # 뉘앙스는 하나도 바꾸지 않음(21상황 모두)
assert all(a['nuance'] == b['nuance'] for a, b in zip(doc['situations'], BASE['situations']))
assert pins_hold(doc)  # 메인 세션이 정한 세 칸 그대로


def bad_list_values(x, path=''):
    """목록 필드 안의 불리언·문자열 'True'/'False'(YAML on·off·yes·no가 풀린 값)."""
    out = []
    if isinstance(x, dict):
        for k, v in x.items():
            out += bad_list_values(v, f'{path}.{k}')
    elif isinstance(x, list):
        for i, v in enumerate(x):
            if isinstance(v, bool) or (isinstance(v, str) and v in ('True', 'False')):
                out.append(f'{path}[{i}]={v!r}')
            out += bad_list_values(v, f'{path}[{i}]')
    return out


assert bad_list_values(doc) == [], bad_list_values(doc)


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
print('  새·바꾼 빈칸 오답 횟수:', {w: bw[w] for w in ('volume', 'light', 'heat', 'music', 'delay', 'eliminate', 'record', 'manual', 'backup',
                                                 'battery', 'radio', 'poster', 'inspector', 'drill', 'pager', 'cable', 'stack', 'hang', 'store')})
print('  새·바꾼 decoy 횟수:', {d: decoys[d.lower()] for d in ('so we measure', 'a cart', 'to standby', 'the fuel gauge', 'the step stool',
                                                           'or a battery', 'with good circulation,', 'a spare cable',
                                                           'and an incident invoice', 'an inappropriate ICD alarm', 'show it back',
                                                           'and cool tissue', 'right at the wall', 'a real noise hazard',
                                                           'on the label', 'on and clean', "we're good to wait", 'the table', 'at the drape edge,',
                                                           "if it's sealed,")})
MARKS_NOW = mark_counts(doc)
print('  모양 단서 표지 오답 칸 수(base → 지금):', {m: (BASE_MARKS[m], MARKS_NOW[m]) for m in MARKS})
for m in MARKS:
    assert MARKS_NOW[m] <= BASE_MARKS[m], (m, BASE_MARKS[m], MARKS_NOW[m])  # 오답의 모양 단서 표지가 base보다 늘지 않음
print('  빈칸 정답 칸 분포:', dict(sorted(pos.items())), '· slider 정답 칸:', dict(sorted(sl.items())), '· 은행 단어:', len(doc['words']))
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
    if source.startswith(S91):  # §9-1 값은 검토 A 문서·BRIEF에서 그대로 옮겼는지(문자열마다)
        for v in (new if isinstance(new, list) else [new]):
            if isinstance(old, list) and v in old:
                continue  # goals 목록에서 바꾸지 않는 줄은 정본 그대로
            assert v in REVIEW_A, (si, field, v)
    SEED.append({'situation': si, 'title': cs['title'], 'field': field, 'old': old, 'new': new, 'source': source})


TAGLINE = {
    0: "I've got the grounding pad — where should I put it?",
    1: "I'm ready to start — is the cautery set up?",
    2: "Pad's on — what should we check before we start?",
    3: 'You called about the ESU tone sounding off?',
    4: "He's done with the pencil for now — I'll just set it down on the drapes.",
    5: "The surgeon's about to start cauterizing — anything left before we go?",
    6: "Let's put the pad right over his hip bone — it's closest to the site.",
    7: "I've got the pad ready — where do you want it on her?",
    8: "The surgeon's going to be on the cautery for a while with this one.",
    9: "I'm about to get a grounding pad for her — anything I should know?",
    10: "Prep's on — what's next before we drape?",
    11: "I've got the monopolar pencil set up like usual — anything else?",
    12: "Got your page about a pad alarm — what's the unit doing?",
    13: "There's a lot of hair where the pad goes — how do you want to handle it?",
    14: "He's turned and secured — what do you want to do next?",
    15: 'I pulled the old pad off so we can put a new one on — can you take a look?',
    16: 'Induction went smoothly — anything you need before they start?',
    17: 'Something smells off over here — is that the pencil?',
    18: "The surgeon says the cautery isn't working — should I turn the power up?",
    19: "She's under and stable — what do you need from me before the surgeon starts?",
    20: "The pad's off — can you check her skin there before we move her?",
}
STYLE = {1: '값을 짧게 말한다', 2: '확인 방법을 묻는다', 3: '요청을 받아 함께 확인한다', 4: '일을 서둘러 처리한다', 5: '진행을 알린다',
         6: '빠르게 정한다', 7: '위치를 묻는다', 8: '짧게 답한다', 9: '필요한 것을 묻는다', 10: '다음 순서를 묻는다',
         11: '준비 상황을 알린다', 13: '방법을 묻는다', 14: '진행을 묻는다', 15: '확인을 부탁한다', 17: '놀라서 묻는다',
         18: '급하게 해결하려 한다', 20: '차분히 부탁한다'}
PERSONALITY = {1: '바쁨', 4: '손이 빠름', 8: '수술 보조에 집중함'}
# §9-1에 없던 제안 — 표가 적지 않은 personality가 학습자 쪽을 묘사해 새 tagline·말투와 어긋나는 상황(돌려줄 말에 따로 적음)
PROPOSE = {
    # '직원 안전을 챙김'은 배출기를 켜자고 챙기는 학습자 쪽 — 새 상대는 소작 시작을 알리며 남은 게 있는지 묻는다(진행을 알린다)
    5: '진행에 집중함',
    # '위험 요소를 미리 챙김'은 이식물을 짚는 학습자 쪽 — 새 상대는 패드를 들고 어디에 붙일지 묻는다(위치를 묻는다)
    7: '협조적',
    # '기술적 이해가 깊음'은 단극·양극 차이를 아는 쪽 — 새 상대는 조직을 보지 않고 평소처럼 단극을 준비했다(준비 상황을 알린다)
    11: '평소 방식대로 함',
    # '빠짐없이 확인함'은 체위 변경 뒤 패드를 다시 보자는 학습자 쪽 — 새 상대는 다음으로 넘어가려 한다(진행을 묻는다, slider 14 cue와 같음)
    14: '진행을 서두름',
}
for si in range(21):
    if si == 1:  # 선택 C — 상대를 집도의로
        assert CANON[1]['persona']['sub'] == '순회간호사'
        seed(1, 'persona.sub', '집도의', '§9-1 선택 C')
    if si in PERSONALITY:
        seed(si, 'persona.personality', PERSONALITY[si], '§9-1 선택 C' if si == 1 else S91)
    if si in PROPOSE:
        seed(si, 'persona.personality', PROPOSE[si], PROP)
    if si in STYLE:
        seed(si, 'persona.speakingStyle', STYLE[si], '§9-1 선택 C' if si == 1 else S91)
    seed(si, 'tagline', TAGLINE[si])
    if si == 11:  # [범위] 모드는 집도의가 정함
        assert CANON[11]['brief'] == '조직과 상황에 맞게 mono·bipolar를 선택하세요.'
        seed(11, 'brief', '집도의가 정한 mono·bipolar 모드를 확인하고 준비하세요.')
        assert CANON[11]['goals'] == ['조직과 위험도에 맞는 모드를 선택한다', '각 모드의 접지 요건을 이해한다']
        seed(11, 'goals', ['집도의가 고른 모드를 확인하고 준비한다', CANON[11]['goals'][1]])
    if si == 15:  # (약) 상처 처치는 의사 오더
        assert CANON[15]['goals'] == ['화상을 확인하고 소작을 중단한다', '상처를 관리하고 사건을 보고한다']
        seed(15, 'goals', [CANON[15]['goals'][0], '상처 처치를 요청하고 사건을 보고한다'], '§9-1(약)')
    if si == 17:  # (약)[범위] 산소 조절은 마취과 몫
        assert CANON[17]['goals'] == ['소작기를 즉시 차단해 발화를 막는다', '산소와 인화물을 통제한다']
        seed(17, 'goals', [CANON[17]['goals'][0], '마취과에 산소 조절을 요청하고 인화물을 치운다'], '§9-1(약)')

# §9-1 값은 BRIEF 「or-esu-grounding」 seed 목록과도 같음(상황 1·3·9·11·15·17의 값)
for v in ('집도의', '바쁨', '값을 짧게 말한다', TAGLINE[1], '요청을 받아 함께 확인한다', TAGLINE[9], '손이 빠름', '수술 보조에 집중함',
          '집도의가 정한 mono·bipolar 모드를 확인하고 준비하세요.', '집도의가 고른 모드를 확인하고 준비한다',
          '상처 처치를 요청하고 사건을 보고한다', '마취과에 산소 조절을 요청하고 인화물을 치운다'):
    assert v in BRIEF, v
# 표 밖 persona 필드는 21상황 모두 새 tagline과 대조해 읽음 — 5·7·11·14 personality 말고는 그대로(돌려줄 말에 관찰로 적음)
assert sum(1 for x in SEED if x['field'] == 'tagline') == 21
assert sorted(x['situation'] for x in SEED if x['field'] == 'persona.speakingStyle') == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 14, 15, 17, 18, 20]
assert sorted((x['situation'], x['source']) for x in SEED if x['field'] == 'persona.personality') == [
    (1, '§9-1 선택 C'), (4, S91), (5, PROP), (7, PROP), (8, S91), (11, PROP), (14, PROP)]
assert [(x['situation'], x['new']) for x in SEED if x['field'] == 'persona.sub'] == [(1, '집도의')]
assert sorted(x['situation'] for x in SEED if x['field'] == 'goals') == [11, 15, 17]
assert [x['situation'] for x in SEED if x['field'] == 'brief'] == [11]
assert len(SEED) == 21 + 17 + 7 + 1 + 3 + 1
assert all(x['field'] != 'title' for x in SEED)  # 상황 제목은 하나도 바꾸지 않음
assert not any(x['field'] in ('persona.name', 'persona.ageRange', 'persona.gender', 'persona.mood', 'role') for x in SEED)
assert all(x['field'] in ('tagline', 'brief', 'goals', 'persona.sub', 'persona.personality', 'persona.speakingStyle') for x in SEED)
for x in SEED:  # goals는 목록 길이 그대로(_apply_canon.py)
    if x['field'] == 'goals':
        assert len(x['old']) == len(x['new']), x
        assert sum(1 for a, b in zip(x['old'], x['new']) if a != b) == 1, x
# 새 tagline이 그 상황 학습자의 문장·order 줄을 되풀이하지 않는지(세 낱말 연속 겹침 출력 — 사람이 봄)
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
with io.open(os.path.join(HERE, f'seed-{T}.yaml'), 'w', encoding='utf-8') as f:
    f.write('# or-esu-grounding seed 변경 목록 — 메인 세션이 정본 nurse/topics/or.yaml(theme: or-esu-grounding)에 적용한다.\n'
            '# situation은 0부터(정본의 이 주제 항목 순서), old는 지금 정본 값 그대로(kp_or-esu-grounding.py가 대조), goals는 목록 전체.\n'
            "# 항목의 title·source는 참고용(적용에는 situation·field·old·new만 씀). source: '§9-1' = fix-or-esu-grounding-A.md §9-1 값 ·\n"
            "#   '§9-1 선택 C' = 상황 1 선택 C(상대를 집도의로) · '§9-1(약)' = 표가 (약)으로 적은 값 ·\n"
            "#   '제안(§9-1에 없음)' = 지금 값이 새 tagline·말투와 어긋나(학습자 쪽을 묘사) 새로 제안한 값(돌려줄 말에 따로 적음).\n"
            '# persona.name·ageRange·gender·mood와 상황 제목·role은 21상황 모두 그대로. persona.sub는 상황 1만 바꾼다.\n'
            '# keyPhrases 6줄(같은 상황의 keyPhrases 목록에서 옛 → 새, 순서 그대로 — in-json과 같음):\n')
    for si, cs in enumerate(CANON):
        for o in cs['keyPhrases']:
            if o in KP:
                f.write(f'#   {si}: {o}  →  {KP[o]}\n')
    yaml.safe_dump(SEED, f, allow_unicode=True, sort_keys=False, width=10000)
print(f'  seed 파일: {len(SEED)}항목(제안 {sum(1 for x in SEED if x["source"] == PROP)}) + keyPhrases {len(KP)}줄')

# ── 7. 저작 입력 in-json — keyPhrases 6줄과 tagline·brief·goals(persona는 in-json에 없음). 서식(indent 1)은 json.dumps와 같음(확인) ─────
jraw = io.open(JP, encoding='utf-8').read()
assert json.dumps(JD, ensure_ascii=False, indent=1) == jraw  # 다시 써도 서식이 같다
for si, js in enumerate(JD['situations']):
    assert js['title'] == CANON[si]['title']
    assert 'persona' not in js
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
