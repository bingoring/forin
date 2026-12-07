"""or-positioning — keyPhrase 6문장 교체 + keyPhrase chunks 다시 자르기 14문장 + seed(tagline 21·말투·brief·goals) 변경에 맞춘 정리
(2026-12-07 OR 묶음 12 결정 4~6, '권고대로').
base-or-positioning.yaml → or-positioning.yaml (+ in-or-positioning.json keyPhrases 6줄·tagline 21·brief 1·goals 3, changes 이어 적기,
seed-or-positioning.yaml — 메인 세션이 정본에 적용할 seed 변경 목록)
근거: wip/icu-or-rest/or/fix-or-positioning-A.md §9-1(seed)·§9-2(K1~K6)·§9-3(KP chunks), kp-2026-12-07/BRIEF.md 「or-positioning」.
수정 단계에서 바뀐 값(9.4·15.4·16.5·17.5·20.3·20.5, slider·context·swap 9의 지지대 삭제 등)을 기준으로 한다 — 검토 A의 옛 값이 아니라 지금 base.
seed: persona.sub·name·ageRange·gender·mood는 21상황 모두 그대로. 상황 제목도 그대로. role은 바꾸지 않는다."""
import io, json, os, re, sys, collections
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch12-bf1f2b/server/content/tools'
assert HERE == os.path.join(TOOLS, 'wip', 'kp-2026-12-07', 'or'), HERE
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, TOOLS)
import kp_common
from kp_common import *  # noqa
import verify_lesson_content
from verify_lesson_content import min_chunks_for, meaningful_chunks, dangling_chunks
assert verify_lesson_content.__file__.startswith(TOOLS + '/'), verify_lesson_content.__file__
assert kp_common.__file__.startswith(os.path.dirname(HERE) + '/'), kp_common.__file__
assert kp_common.MARK == 'keyPhrase 교체(2026-12-07 사용자 결정, 묶음 12)', kp_common.MARK

T = 'or-positioning'
doc = load(os.path.join(HERE, f'base-{T}.yaml'))
BASE = load(os.path.join(HERE, f'base-{T}.yaml'))  # 비교용(고치지 않음)
CANON = [s for s in load(os.path.join(TOOLS, '..', 'nurse', 'topics', 'or.yaml')) if s.get('theme') == T]  # 정본 — 읽기만
REVIEW_A = io.open(os.path.join(TOOLS, 'wip', 'icu-or-rest', 'or', f'fix-{T}-A.md'), encoding='utf-8').read()
BRIEF = io.open(os.path.join(os.path.dirname(HERE), 'BRIEF.md'), encoding='utf-8').read()
SRC = BRIEF + REVIEW_A
assert len(CANON) == 21 and [s['title'] for s in CANON] == [s['title'] for s in doc['situations']]
TT = [s['title'] for s in CANON]
CH = []
NOTE = []  # v45·v46 필드(order·nuance·decoy·why) 고침과 확인 — changes 목록 대상이 아님(V16은 v44만 봄)
OLD = []
KP = {}    # 옛 keyPhrase → 새 keyPhrase (in-json·_verify와 같은 값)
NEW = []   # 새 6문장(위치, 문장)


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
assert BASE_POS == collections.Counter({0: 31, 1: 31, 2: 31, 3: 31}), BASE_POS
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


# 조건·때 절 표지(오답에만 몰린 단계 표지) — 받침 ㅆ + '으면'(했으면·낮췄으면), 고 나면·고 나서, 뒤에·다음에·후에
COND = re.compile('고 나면|고 나서|뒤에|다음에|후에')


def past_if(x):
    return any(0xAC00 <= ord(ch) <= 0xD7A3 and (ord(ch) - 0xAC00) % 28 == 20 and x[i + 1:i + 3] == '으면'
               for i, ch in enumerate(x))


def cond_cell(x):
    return past_if(x) or bool(COND.search(x))


def narrow_cell(x):  # 지시문이 든 세 꼴(았/었으면·고 나면·뒤에)만
    return past_if(x) or '고 나면' in x or '뒤에' in x


def cond_counts(d):
    wrong = [dk for s in d['situations'] for se in s['sentences'] for dk in se['distractorsKo']]
    right = [se['ko'] for s in d['situations'] for se in s['sentences']]
    return (sum(map(cond_cell, wrong)), sum(map(cond_cell, right)), sum(map(narrow_cell, wrong)), sum(map(narrow_cell, right)))


BASE_COND = cond_counts(doc)

# 대화 상대를 그 사람 앞에서 부르는 역할어 — 오답(말로 하는 부분)에는 넣지 않는다
ROLE_WORDS = re.compile('마취|순회|스크럽|동료|간호사|집도의|외과|이송|테크')


def ko_ending(x):
    x = x.rstrip('.?!')
    return '시다' if x.endswith('시다') else '요' if x.endswith('요') else x[-2:]


def check_dko(s):
    """오답 ko 기준(BRIEF 「v46 필드 기준」·지시문 「오답과 안전」)."""
    assert len(s['distractorsKo']) == 2 and s['ko'] not in s['distractorsKo']
    assert len(set(s['distractorsKo'])) == 2
    a = klen(s['ko'])
    ans_if = set(re.findall(r'\S+면(?=[\s,.?!]|$)', s['ko']))
    for x in s['distractorsKo']:
        b = klen(x)
        assert max(a, b) / min(a, b) <= 1.25 or abs(a - b) <= 3, (s['ko'], x, a, b)  # V20
        assert not re.search(r'니다[.?!]?$', x), x                 # 합쇼체 없음(정답은 해요체)
        assert not re.search('답니다|랍니다', x), x
        assert '려고' not in x and '절반' not in x, x
        assert not re.search(r'만(?=[\s.?!,]|$)', x), x             # 오답 전용 표지 '~만'
        assert ko_ending(x) == ko_ending(s['ko']), (x, s['ko'])     # 정답과 같은 어미 계열
        assert not ROLE_WORDS.search(x), x                          # 대화 상대를 3인칭으로 부르지 않음
        assert not cond_cell(x), ('조건·때 절 표지', x)              # 단계 표지를 늘리지 않음
        assert '전에' not in x and '물어볼게요' not in x and not re.search('부터 (모을|부를|챙길)', x), x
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
    assert meaningful_chunks(s['chunks']) >= min_chunks_for(s['en']), (s['en'], s['chunks'])
    assert not dangling_chunks(s['chunks']), s['chunks']
    assert verify_lesson_content.assembles_to(s['chunks'], s['en']), (s['chunks'], s['en'])
    for w in s['words']:
        assert w in {x['id'] for x in doc['words']}, w
        assert verify_lesson_content.word_appears(s['en'], word(doc, w)['en']), (w, s['en'])
    ws = wrong_sentences(s['chunks'], s['decoy'])
    assert s['en'] not in ws
    NOTE.append({'kind': 'new decoy', 'en': s['en'], 'decoy': s['decoy'], 'wrong': ws})


def drop_word(wid, why):
    remove_word(doc, wid)
    CH.append({'kind': 'word-remove', 'id': wid, 'why': why})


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
            # base decoy가 어느 조각 자리에도 꼭 맞지 않던 경우 — 장면 안의 같은 모양 낱말로 새 조각 자리 하나에 맞춘다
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


# 저작 입력 in-json(정본과 같은 keyPhrases 63문장) — 재절단 문장이 keyPhrase인지 대조
JP = os.path.join(HERE, f'in-{T}.json')
JD = json.loads(io.open(JP, encoding='utf-8').read())
KPS = [k for s in CANON for k in s['keyPhrases']]  # 정본 기준(in-json은 다시 돌리면 새 값이라 정본으로 본다)
assert len(KPS) == 63 and len(set(KPS)) == 63


def examples_of(o):
    return {w['id'] for w in doc['words'] if w.get('example') == o}


def used_in_sentences(wid):
    return [f'{si}.{i}' for si, s in enumerate(doc['situations']) for i, se in enumerate(s['sentences']) if wid in se['words']]


def used_in_nuance(wid):
    return [(si, n['kind']) for si, s in enumerate(doc['situations']) for n in s['nuance'] if wid in n['words']]


# ── 1. keyPhrase 문장 교체 6 (검토 A §9-2 K1~K6, BRIEF 값) ─────────────────────────────

# 1-1. K1 2.1 — 손바닥 위로, 팔은 중립 정렬로
o = 'Palm up, so the arm is in a neutral position.'
OLD.append(o)
assert examples_of(o) == {'w-palm'}
assert len(used_in_sentences('w-position')) > 1 and len(used_in_sentences('w-alignment')) >= 1  # 2.1에서 빠져도 다른 문장에 있음
s21 = replace(doc, CH, 2, TT[2], 1, o, {
    'en': 'Palm up, with the arm in neutral alignment.',
    'ko': '손바닥은 위로, 팔은 중립 정렬로 두세요.',
    'chunks': ['Palm up,', 'with the arm', 'in neutral alignment', '.'],
    'words': ['w-palm', 'w-arm', 'w-neutral', 'w-alignment'],
    'tag': '손바닥·정렬',  # 손바닥 방향 → 손바닥 방향과 팔 정렬 둘 다
    'icon': 'pushpin',     # base 그대로
    'why': ('Palm up처럼 동사 없이 방향부터 짧게 말하고, with the arm in neutral alignment로 팔의 상태를 덧붙여요. '
            '손바닥 방향과 팔의 중립 정렬을 함께 맞추라는 말이에요.'),
    # base 그대로 — 'in neutral alignment' 자리(전치사구): "Palm up, with the arm at his side."는 ko '중립 정렬'과 어긋남
    'decoy': 'at his side',
    # 하나는 같은 틀·한 군데(중립 정렬로 두세요 → 끈으로 고정하세요 — 손바닥 방향·외전 각도는 건드리지 않음),
    # 하나는 참인 사실(손바닥 방향은 자세마다 다름). 손바닥 아래·90도 넘게·2.0의 각도 규칙과 겹치는 말은 쓰지 않음
    # (신경·패드·줘요는 오답 전용 어간 상한 5에 이미 닿아 피함)
    'distractorsKo': ['손바닥은 위로, 팔은 끈으로 고정하세요.',
                      '손바닥 방향은 자세마다 달라져요.'],
    # base 정답·오답 그대로(정답 칸 0번) — 0.0 'in ___ alignment'(flexed·rotated·tilted)와 같은 틀, 팔 자세 낱말
    'blank': blank_at('neutral', ['folded', 'crossed', 'raised'], 0),
}, ['en', 'ko', 'chunks', 'words'],
    'Palm up, so the arm is in a neutral position → Palm up, with the arm in neutral alignment.'
    '(손바닥 방향과 팔 정렬을 함께 — 검토 A K1); −w-position 태그(다른 문장에 있음), +w-alignment')
check_new(s21, 0)
KP[o] = s21['en']
NEW.append(('2.1', s21))

# 1-2. K2 9.2 — 어깨를 살피고 머리 쪽으로 미끄러지지 않게(어깨 지지대를 전제하지 않음)
o = 'Watch his shoulders — no pressure on the braces.'
OLD.append(o)
assert examples_of(o) == {'w-brace'}
assert used_in_sentences('w-brace') == ['9.2'], used_in_sentences('w-brace')
assert used_in_nuance('w-brace') == []  # 수정 단계가 slider·context·swap 9에서 이미 뺌
s92 = sent(doc, 9, TT[9], 2, o)
s92['words'] = [w for w in s92['words'] if w != 'w-brace']  # 예문을 옮길 곳이 없으니 태그를 떼고 replace 전에 은행에서 지움
drop_word('w-brace', '9.2 문장(…no pressure on the braces)을 바꿔(K2) 어느 문장·order·nuance도 쓰지 않게 됨 — W19·W9(w-frame과 같은 ko) 해소')
s92 = replace(doc, CH, 9, TT[9], 2, o, {
    'en': "Watch his shoulders — he shouldn't slide toward the head.",
    'ko': '어깨를 살피세요 — 머리 쪽으로 미끄러지면 안 돼요.',
    'chunks': ['Watch his shoulders', '—', "he shouldn't slide", 'toward the head', '.'],
    'words': ['w-watch', 'w-shoulder', 'w-slide'],
    'tag': '어깨 관찰',  # 어깨 지지대 → 어깨를 살핌(지지대를 전제하지 않음)
    'icon': 'magnify',   # base 그대로
    'why': ('대시 뒤에 지켜보는 이유를 붙여요. '
            "he shouldn't slide toward the head는 가파르게 기울일 때 몸이 머리 쪽으로 밀리면 안 된다는 뜻이에요."),
    # base 그대로 — 'toward the head' 자리(전치사구): "…he shouldn't slide on the pad."는 ko '머리 쪽으로'와 어긋남
    #  (장면 안 낱말 pad — 9.0·9.5의 미끄럼 방지 패드. 처치를 대신하는 조립이 아님)
    'decoy': 'on the pad',
    # 하나는 같은 틀·한 군데(머리 쪽으로 미끄러지면 → 몸이 옆으로 미끄러지면 — 살피는 일과 「안 돼요」는 그대로, 방향만 다름),
    # 하나는 참인 사실(트렌델렌버그에서 머리 높이). 지지대를 쓰게 하는 말·미끄럼 확인을 빼거나 미루는 말·9.4(팔 고정)와 겹치는 말은 쓰지 않음
    # (신경·자세는 오답 전용 어간 상한 5에 닿아 피함)
    # 메인 세션 판정(2026-12-07): 교체 담당의 「…미끄러질 수 있어요」는 정답과 실제 뜻이 같아(어깨를 보라는 경고) 정답 둘 —
    #  발 쪽(방향 뒤집기)·무릎(확인 대상 바꾸기)은 안전 기준에 걸려 옆 방향으로 바꿈
    'distractorsKo': ['어깨를 살피세요 — 몸이 옆으로 미끄러지면 안 돼요.',
                      '트렌델렌버그에서는 머리가 발보다 낮아요.'],
    # 정답 칸 3번(base 자리). braces가 문장에서 빠져 shoulders로 — 'Watch his ___'에 heels·toes·ankles는
    # 머리 쪽 미끄럼을 볼 자리가 아님. slide(9.3)·secured(9.1·9.4)·secure(9.5)는 이웃 정답이라 피함
    'blank': blank_at('shoulders', ['heels', 'toes', 'ankles'], 3),
}, ['en', 'ko', 'chunks', 'words'],
    "Watch his shoulders — no pressure on the braces → Watch his shoulders — he shouldn't slide toward the head."
    '(어깨 지지대는 권장되지 않음 — 검토 A K2); −w-pressure 태그(다른 문장에 있음), −w-brace(은행에서 지움), +w-slide')
check_new(s92, 3)
KP[o] = s92['en']
NEW.append(('9.2', s92))

# 1-3. K3 15.2 — 수액을 쓸지는 마취과 의사가 정함 → 가져올지 묻는다
o = "I'll grab fluids and let anesthesia know."
OLD.append(o)
assert examples_of(o) == {'w-grab', 'w-fluid', 'w-anesthesia'}
assert used_in_sentences('w-anesthesia') == ['15.2'], used_in_sentences('w-anesthesia')
assert used_in_nuance('w-anesthesia') == []  # 수정 단계가 swap 15 words에서 이미 뺌
s152 = sent(doc, 15, TT[15], 2, o)
s152['words'] = [w for w in s152['words'] if w != 'w-anesthesia']
drop_word('w-anesthesia', '15.2 문장(…let anesthesia know)을 바꿔(K3) 어느 문장도 태그하지 않게 됨 — W19. '
                          '대화 상대(마취과 의사)를 그 앞에서 3인칭으로 부르던 말도 함께 빠짐')
s152 = replace(doc, CH, 15, TT[15], 2, o, {
    'en': 'Do you want me to grab some fluids?',
    'ko': '제가 수액을 가져올까요?',
    'chunks': ['Do you want me', 'to grab', 'some fluids', '?'],
    'words': ['w-grab', 'w-fluid'],
    'tag': '수액 묻기',  # 수액·알림 → 가져올지 묻기
    'icon': 'speech',    # pager → 묻는 말
    'why': ('Do you want me to…?로 할 일을 제안하면서 결정은 상대에게 남겨요. grab은 얼른 가져온다는 구어예요. '
            '수액을 쓸지는 마취과 의사가 정해요.'),
    # 'some fluids' 자리(some + 명사): "Do you want me to grab some gauze?"는 ko '수액'과 어긋나고 처치가 아님.
    # base 'and update the chart'는 새 조각 어느 자리에도 맞지 않음
    'decoy': 'some gauze',
    # 하나는 같은 틀·질문 꼴(가져올 것만 수액 → 담요 — 여전히 묻는 말이라 결정은 상대에게 남음),
    # 하나는 참인 사실(수액의 쓰임). 간호사가 수액을 정해 가져가는 통보·결정 대상 바꾸기·혈압을 지켜보자며 미루는 말은 쓰지 않음
    'distractorsKo': ['제가 담요를 가져올까요?',
                      '수액은 혈압을 올리는 데 써요.'],
    # base 정답·오답 그대로(정답 칸 1번) — 'grab some ___'에 gloves·tape·towels는 혈압 저하에 가져올 것이 아님
    'blank': blank_at('fluids', ['gloves', 'tape', 'towels'], 1),
}, ['en', 'ko', 'chunks', 'words'],
    "I'll grab fluids and let anesthesia know → Do you want me to grab some fluids?"
    '(수액을 쓸지는 마취과 의사가 정함 — 간호사는 묻는다, 상대를 3인칭으로 부르지 않음; 검토 A K3); −w-anesthesia(은행에서 지움)')
check_new(s152, 1)
KP[o] = s152['en']
NEW.append(('15.2', s152))

# 1-4. K4 16.2 — 다리를 내릴지는 집도의와 함께 정함 → 우려를 밝히고 낮춰도 되는지 묻는다
o = "I'm concerned about compartment syndrome — let's lower the legs."
OLD.append(o)
assert examples_of(o) == {'w-concern', 'w-compartment', 'w-syndrome', 'w-lower'}
s162 = replace(doc, CH, 16, TT[16], 2, o, {
    'en': "I'm concerned about compartment syndrome — can we lower the legs?",
    'ko': '구획증후군이 걱정돼요 — 다리를 낮춰도 될까요?',
    'chunks': ["I'm concerned", 'about compartment syndrome', '— can we lower', 'the legs', '?'],
    'words': ['w-concern', 'w-compartment', 'w-syndrome', 'w-lower', 'w-leg'],
    'tag': '우려 알리고 묻기',  # 위험 알림 → 우려를 밝히고 묻기
    'icon': 'siren',            # base 그대로
    'why': ("I'm concerned about으로 걱정을 먼저 밝히고, can we lower the legs?로 다리를 낮춰도 되는지 물어요. "
            '수술 중에 다리를 내릴지는 집도의와 함께 정해요.'),
    # base 그대로 — 'about compartment syndrome' 자리(about + 명사구): "I'm concerned about a pressure sore — …"는 ko '구획증후군'과 어긋남
    'decoy': 'about a pressure sore',
    # 하나는 같은 틀·질문 꼴(낮춰도 될까요 → 언제 낮출까요 — 여전히 묻는 말이라 결정은 집도의에게 남음),
    # 하나는 base 그대로인 사실(구획증후군의 원인). 혼자 낮추는 통보·우려를 말하지 않고 지켜보자는 말·끝날 때까지 미루는 말은 쓰지 않음(BRIEF)
    'distractorsKo': ['구획증후군이 걱정돼요 — 다리를 언제 낮출까요?',
                      '구획증후군은 근육 압력이 높아져 생겨요.'],
    # 정답 칸 2번(base 자리). base 정답 lower는 16.5(lower)와 같은 연습이 되풀이되어 concerned로 —
    # "I'm ___ about compartment syndrome"에 relieved·pleased·excited는 위험을 알리는 말이 아님(worried 같은 같은 뜻 말은 넣지 않음)
    'blank': blank_at('concerned', ['relieved', 'pleased', 'excited'], 2),
}, ['en', 'ko', 'chunks'],
    "I'm concerned about compartment syndrome — let's lower the legs → I'm concerned about compartment syndrome — can we lower the legs?"
    '(수술 중 다리를 내릴지는 집도의와 함께 정함 — 간호사는 묻는다; 검토 A K4); words 그대로')
check_new(s162, 2)
KP[o] = s162['en']
NEW.append(('16.2', s162))
assert sit(doc, 16, TT[16])['sentences'][5]['en'] == "Once you give the okay, we'll lower his legs together."  # 질문의 답을 받은 뒤의 말로 이어짐

# 1-5. K5 17.2 — 앙와위로 돌릴지는 마취과 의사가 정함 → 준비할지 묻는다
o = 'Be ready to turn him supine if we lose the airway.'
OLD.append(o)
assert examples_of(o) == {'w-lose'}
s172 = replace(doc, CH, 17, TT[17], 2, o, {
    'en': 'Should we get ready to turn him supine if we lose the airway?',
    'ko': '기도를 잃으면 앙와위로 돌릴 준비를 할까요?',
    'chunks': ['Should we get ready', 'to turn him supine', 'if we lose', 'the airway', '?'],
    'words': ['w-ready', 'w-turn', 'w-supine', 'w-lose', 'w-airway'],
    'tag': '대비 묻기',  # 대비 준비 → 준비할지 묻기
    'icon': 'siren',     # base 그대로(위기 장면)
    'why': ('Should we get ready…?로 준비를 해 둘지 물어 결정은 상대에게 남겨요. if we lose the airway가 그 조건이에요. '
            '앙와위로 돌릴지는 마취과 의사가 정해요.'),
    # 'the airway' 자리(관사 + 명사): base 'if we lose the monitor'가 만들던 틀린 조립문을 질문 꼴로 그대로 남김
    #  ("…if we lose the monitor?" — ko '기도'와 어긋나고 처치를 대신하지 않음)
    'decoy': 'the monitor',
    # 하나는 같은 틀·질문 꼴(준비를 할까요 → 준비는 누가 할까요 — 여전히 묻는 말, 준비를 늦추지 않음),
    # 하나는 참인 사실(복와위에서 기도 접근). 준비를 늦추는 말·간호사가 전환을 정하는 통보·17.5(on your call)와 겹치는 말은 쓰지 않음
    'distractorsKo': ['기도를 잃으면 앙와위로 돌릴 준비는 누가 할까요?',
                      '복와위에서는 기도에 손이 닿기 어려워요.'],
    # 정답 칸 0번(base 자리). base 정답 airway는 17.5(airway)와 같은 연습이 되풀이되어 lose로 —
    # 'if we ___ the airway'에 clear·suction·open은 앙와위로 돌릴 까닭이 아님(secure는 재삽관으로 읽혀 정답이 둘이 될 수 있어 뺌)
    'blank': blank_at('lose', ['clear', 'suction', 'open'], 0),
}, ['en', 'ko', 'chunks'],
    'Be ready to turn him supine if we lose the airway → Should we get ready to turn him supine if we lose the airway?'
    '(앙와위 전환은 마취과 의사가 정함 — 간호사는 묻는다; 검토 A K5); words 그대로')
check_new(s172, 0)
KP[o] = s172['en']
NEW.append(('17.2', s172))
s175 = sit(doc, 17, TT[17])['sentences'][5]
assert s175['en'] == "If we lose the airway, we'll turn him supine on your call."
assert not set(s172['distractorsKo']) & {s175['ko']} and '지시에 맞춰' not in ''.join(s172['distractorsKo'])

# 1-6. K6 20.2 — 구령은 상대(정형외과 의사)가 맡을 수 있음 → '제' 구령이 아니라 정해진 구령에만
o = 'Move only on my count.'
OLD.append(o)
assert examples_of(o) == set()
s202 = replace(doc, CH, 20, TT[20], 2, o, {
    'en': 'Move only on the count.',
    'ko': '구령에 맞춰서만 움직이세요.',
    'chunks': ['Move', 'only', 'on the count', '.'],
    'words': ['w-move', 'w-count'],
    'tag': '구령 지키기',  # base 그대로
    'icon': 'speaker',     # base 그대로
    'why': ('only가 구령이 떨어질 때만으로 범위를 한정해요. '
            'on the count는 정해진 구령에 맞춰 모두 같은 순간에 움직인다는 뜻이에요.'),
    # base 그대로 — 'only' 자리(부사): "Move loudly on the count."는 ko '맞춰서만'과 어긋남
    'decoy': 'loudly',
    # 하나는 같은 틀·한 군데(맞춰서만 → 맞춰서 천천히 — 구령은 그대로 한 사람),
    # 하나는 참인 사실(구령 붙이는 법). 구령을 두 사람이 맡게 하는 말·구령 없이 각자 움직이는 말은 쓰지 않음
    'distractorsKo': ['구령에 맞춰서 천천히 움직이세요.',
                      '구령은 짧고 크게 붙여요.'],
    # base 정답·오답 그대로(정답 칸 1번)
    'blank': blank_at('Move', ['Stop', 'Talk', 'Wait'], 1),
}, ['en', 'ko', 'chunks'],
    'Move only on my count → Move only on the count.(구령을 두 사람이 맡는 꼴을 없앰 — 검토 A K6); words 그대로')
check_new(s202, 1)
KP[o] = s202['en']
NEW.append(('20.2', s202))

assert len(KP) == 6
# 새 6문장의 en·ko·chunks·words는 BRIEF·검토 A §9-2 값 그대로(옮겨 적다 틀리지 않게)
for _, s in NEW:
    assert s['en'] in SRC and s['ko'] in SRC, s['en']
    assert json.dumps(s['chunks'], ensure_ascii=False) in SRC, s['chunks']
    assert ', '.join(s['words']) in SRC, s['words']
# 예문 연쇄 확인(BRIEF): w-palm → 새 2.1, w-grab·w-fluid → 새 15.2, w-concern·w-compartment·w-syndrome·w-lower → 새 16.2, w-lose → 새 17.2
for wid, s in [('w-palm', s21), ('w-grab', s152), ('w-fluid', s152), ('w-concern', s162), ('w-compartment', s162),
               ('w-syndrome', s162), ('w-lower', s162), ('w-lose', s172)]:
    assert word(doc, wid)['example'] == s['en'] and word(doc, wid)['exKo'] == s['ko'], wid
for wid in ('w-brace', 'w-anesthesia'):  # 은행에서 지운 단어가 어느 문장·뉘앙스 words에도 남지 않음
    assert wid not in {w['id'] for w in doc['words']}
    assert not used_in_sentences(wid) and not used_in_nuance(wid), wid

# 같은 상황 안에서 새 문장이 이웃 문장과 같은 연습으로 되풀이되지 않는지(blank 정답·decoy·오답)
for key, s in NEW:
    si = int(key.split('.')[0])
    ss = sit(doc, si, TT[si])['sentences']
    assert sum(1 for x in ss if x['blank']['answer'].lower() == s['blank']['answer'].lower()) == 1, key
    assert len({x['decoy'] for x in ss}) == 6, key
    assert len({d for x in ss for d in x['distractorsKo']}) == 12, key
# 9.1·9.4는 base에서 둘 다 secured(그대로) — 새 9.2는 shoulders로 겹치지 않음
assert [x['blank']['answer'] for x in sit(doc, 9, TT[9])['sentences']] == ['under', 'secured', 'shoulders', 'slide', 'secured', 'secure']

# ── 2. 바뀐 문장에 걸린 order 연쇄(BRIEF 값) ─────────────────────────────
order_line(2, 1, 'Keep it palm up, so the arm is in a neutral position.',
           {'en': 'Keep it palm up, with the arm in neutral alignment.', 'ko': '손바닥은 위로, 팔은 중립 정렬로 두세요'})
order_line(9, 2, 'As we tilt, watch his shoulders — no pressure on the braces.',
           {'en': "As we tilt, watch his shoulders — he shouldn't slide toward the head.",
            'ko': '기울이는 동안 어깨를 살피세요 — 머리 쪽으로 미끄러지면 안 돼요'})
order_line(20, 2, 'Everyone ready? Move only on my count.',
           {'en': 'Everyone ready? Move only on the count.', 'ko': '다들 준비됐나요? 구령에 맞춰서만 움직이세요'})
for si, li in [(2, 1), (9, 2), (20, 2)]:
    l = sit(doc, si, TT[si])['order']['lines'][li]
    assert l['en'] in BRIEF and l['ko'] in BRIEF, (si, li)
# order why — 새 줄과 어긋나지 않아 그대로(2: 그 팔을 손바닥 위로 두고 · 9: 기울이는 동안 어깨를 보고 · 20: 구령에만 움직이게)
assert sit(doc, 2, TT[2])['order']['why'].startswith('각도 기준을 먼저 말하고, 그 팔을 손바닥 위로 두고')
assert '기울이는 동안 어깨를 보고' in sit(doc, 9, TT[9])['order']['why']
assert '구령에만 움직이게 한 뒤' in sit(doc, 20, TT[20])['order']['why']
# slider 9 why 끝 문장(어깨 지지대는 권장되지 않는다)은 이제 keyPhrase와 맞으니 둔다
assert '지지대' in sit(doc, 9, TT[9])['nuance'][0]['why'] and sit(doc, 9, TT[9])['nuance'][0]['kind'] == 'slider'

# order 15·16·17 — 새 질문 꼴 keyPhrase와 맞음(학습자가 알리고/묻고, 상대가 정하고, 학습자가 따름). 그대로
od15, od16, od17 = (sit(doc, si, TT[si])['order'] for si in (15, 16, 17))
assert [l['en'] for l in od15['lines']] == [
    'His pressure just dropped hard after we repositioned.', "Let's level the table right away — tell me what else you need.",
    "I'll bring whatever fluids you ask for.", "While those go in, we'll recheck his pressure and tell you about any change."]
assert [l['en'] for l in od16['lines']] == [
    "His legs have been up in stirrups for hours — I'm worried about compartment syndrome.",
    "I'm letting the team know now, so please tell us what you want done.",
    "Let's check the calves for tightness and swelling while we wait for your call.",
    "I'll document what we found and what was done."]
assert [l['en'] for l in od17['lines']] == [
    "The tube shifted while he's prone — his sats are dropping, I need help now.", 'Everyone, help stabilize the head.',
    "Please look at the airway — we're holding his head steady.", "Tell us if you want him turned supine, and we'll be ready."]

# ── 3. keyPhrase chunks 다시 자르기 14문장 (en 그대로) — 검토 A §9-3, BRIEF 목록 ─────
# decoy를 그대로 두는 문장: 지금 decoy가 새 조각 하나(slot)와 같은 자리·모양으로 남는다
recut(0, 0, "Let's make sure his spine is in neutral alignment.",
      ["Let's make sure", 'his spine', 'is in neutral', 'alignment', '.'],
      ["Let's make sure", 'his spine', 'is in', 'neutral alignment', '.'], slot='his spine')
recut(1, 0, 'The safety strap goes about two inches above the knees.',
      ['The safety strap', 'goes about', 'two inches', 'above the knees', '.'],
      ['The safety strap', 'goes', 'about two inches', 'above the knees', '.'], slot='The safety strap')
#  12.0 base 'every pillow'는 옛 조각 'every bony' 자리에서 "Let's pad every pillow prominence."(비문)였음 — 새 조각
#  'every bony prominence' 자리에서 "Let's pad every pillow."(ko '뼈가 튀어나온 곳'과 어긋남)로 같은 모양이 됨
recut(12, 0, "Let's pad every bony prominence.",
      ["Let's pad", 'every bony', 'prominence', '.'],
      ["Let's", 'pad', 'every bony prominence', '.'], slot='every bony prominence')
recut(17, 0, 'The airway looks displaced and his sats are falling.',
      ['The airway looks', 'displaced', 'and his sats', 'are falling', '.'],
      ['The airway', 'looks displaced', 'and his sats', 'are falling', '.'], slot='and his sats')

# decoy를 새 조각 모양으로 맞추는 문장 — base의 틀린 조립문을 그대로 남긴다(낱말은 base 그대로, 장면 밖 말로 넓히지 않음)
recut(4, 2, 'Everyone ready before we roll?',
      ['Everyone ready', 'before we', 'roll', '?'],
      ['Everyone ready', 'before', 'we roll', '?'],
      {'decoy': 'we scrub'})  # "Everyone ready before we scrub?" 그대로
recut(6, 1, 'We need enough hands before we flip him prone.',
      ['We need', 'enough hands', 'before we flip', 'him prone', '.'],
      ['We need', 'enough hands', 'before', 'we flip him prone', '.'],
      {'decoy': 'we flip him supine'})  # "…before we flip him supine." 그대로
recut(9, 1, "Confirm he's secured before we tilt the table down.",
      ['Confirm', "he's secured", 'before we tilt', 'the table down', '.'],
      ['Confirm', "he's secured", 'before', 'we tilt the table down', '.'],
      {'decoy': 'we tilt the lights down'})  # "…before we tilt the lights down." 그대로
recut(13, 0, 'Keep the joints in a natural, neutral range.',
      ['Keep the joints', 'in a natural,', 'neutral range', '.'],
      ['Keep', 'the joints', 'in a natural, neutral range', '.'],
      {'decoy': 'in a natural, fixed angle'})  # "Keep the joints in a natural, fixed angle." 그대로
recut(13, 2, "Support the limb so it doesn't hang.",
      ['Support the limb', "so it doesn't", 'hang', '.'],
      ['Support', 'the limb', "so it doesn't hang", '.'],
      {'decoy': "so it doesn't beep"})  # "Support the limb so it doesn't beep." 그대로
recut(14, 2, "I'll document the position check.",
      ["I'll document", 'the position', 'check', '.'],
      ["I'll", 'document', 'the position check', '.'],
      {'decoy': 'the supply check'})  # "I'll document the supply check." 그대로
recut(18, 2, 'Lock the bed and the table before we transfer.',
      ['Lock the bed', 'and the table', 'before we', 'transfer', '.'],
      ['Lock the bed', 'and the table', 'before', 'we transfer', '.'],
      {'decoy': 'we scrub in'})  # "…before we scrub in." 그대로
# base decoy가 어느 옛 조각에도 꼭 맞지 않던 문장 — 장면 안의 같은 모양 낱말로 새 조각 자리 하나에
#  14.0 'for a short while'은 "It's for a short while — …"처럼 끊김 → 새 조각 "It's been a while" 자리에 같은 낱말로 반대 뜻의 절
recut(14, 0, "It's been a while — let's reassess the pressure points.",
      ["It's", 'been a while', "— let's reassess", 'the pressure points', '.'],
      ["It's been a while", '—', "let's reassess", 'the pressure points', '.'],
      {'decoy': "It's only been a short while"}, intended="It's only been a short while — let's reassess the pressure points.")
#  18.1 'until the lights are on'은 어느 자리에도 맞지 않음 → 'a firm hold' 자리(관사 + 명사구)에 base 낱말 lights로
recut(18, 1, "Don't move until we all have a firm hold.",
      ["Don't move", 'until we all', 'have a firm', 'hold', '.'],
      ["Don't move", 'until', 'we all have', 'a firm hold', '.'],
      {'decoy': 'the lights on'}, intended="Don't move until we all have the lights on.")
#  6.2 'are padded'는 어느 자리에도 맞지 않음(…the face are padded…) → 'the face and eyes' 자리에 복와위 장면의 다른 부위
recut(6, 2, 'Protect the face and eyes with proper padding.',
      ['Protect the face', 'and eyes', 'with proper padding', '.'],
      ['Protect', 'the face and eyes', 'with proper padding', '.'],
      {'decoy': 'the knees and feet'}, intended='Protect the knees and feet with proper padding.')
RECUT14 = [(0, 0), (1, 0), (4, 2), (6, 1), (9, 1), (12, 0), (13, 0), (13, 2), (14, 0), (14, 2), (18, 1), (18, 2), (6, 2), (17, 0)]
assert sum(1 for c in CH if c['kind'] == 'sentence' and c['fields'] == ['chunks']) == 14
assert len(set(RECUT14)) == 14
for si, i in RECUT14:
    c = doc['situations'][si]['sentences'][i]['chunks']
    assert json.dumps(c, ensure_ascii=False) in BRIEF, (si, i, c)  # 재절단 chunks도 BRIEF 값 그대로

# ── 4. seed가 바뀌는 21상황 — nuance·order·why·오답 전부 읽은 결과 ─────

# 상황 10 — 새 tagline(상대가 다음 환자가 평균보다 훨씬 무겁다고 먼저 말함) 뒤에 order 첫 줄이 같은 사실(He's a larger patient)을
#  되풀이함 → 체구를 전제로 받는 말로. 10.3(같은 앞부분)은 order와 따로 연습하는 낱장이라 그대로 두고 보고한다
order_line(10, 0, "He's a larger patient — let's get extra hands before we position him.",
           {'en': "Given his size, let's get extra hands before we position him.",
            'ko': '체구를 생각해서 자세 잡기 전에 인력부터 더 확보할게요'})
assert sit(doc, 10, TT[10])['order']['why'].startswith('체구를 이유로 인력을 먼저 모으고')  # why는 새 줄과 맞음 — 그대로
assert sit(doc, 10, TT[10])['sentences'][3]['en'].startswith("He's a larger patient — ")

# 나머지 — 읽고 그대로 둔 곳(새 tagline·역할과 맞음). 바뀌면 다시 읽도록 고정
SIT0 = {si: (sit(doc, si, TT[si])['sentences'][0]['en'], sit(doc, si, TT[si])['order']['lines'][0]['en']) for si in range(21)}
assert SIT0[1] == ('The safety strap goes about two inches above the knees.',
                   "I'll place the strap above the knees — can you hold his leg?")       # 새 tagline 1(어디에 채울지 물음)의 답
assert SIT0[3][1] == "Let's float the heels off the mattress."                            # 새 tagline 3(베개를 어디에 둘지)의 답
assert SIT0[4][1] == "Who's got the airway, and who's got the lines?"                     # 새 tagline 4(준비됐다)의 답 — 4.0 구령은 유지
assert SIT0[5][0] == "Now that he's asleep, let's recheck his positioning."               # 새 tagline 5(바로 프렙?)를 재확인으로 바로잡음
assert SIT0[7][0] == SIT0[7][1] == 'Raise both legs into the stirrups together.'          # 새 tagline 7(왼다리부터?)를 바로잡음
assert SIT0[18][0] == SIT0[18][1] == "Watch that side — he's sliding toward the edge."    # 새 tagline 18(그냥 옮길까?)을 멈춤
assert SIT0[15][1] == 'His pressure just dropped hard after we repositioned.'             # 새 tagline 15(어때 보여요?)에 보고
assert SIT0[17][0] == 'The airway looks displaced and his sats are falling.'              # 새 tagline 17(얼굴 좀 봐 줘요)에 보고
assert SIT0[20][0] == 'We\'ll log-roll him as one unit to protect the spine.'             # 새 tagline 20(옆으로 돌려 등 보고 싶다)의 답
sw = {si: [n for n in sit(doc, si, TT[si])['nuance'] if n['kind'] == 'swap'][0] for si in (5, 7, 18)}
assert 'We checked before induction, so we can skip it.' in sw[5]['options'] and sw[5]['answer'] != 'We checked before induction, so we can skip it.'
assert 'Just lift one leg, then the other.' in sw[7]['options'] and sw[7]['answer'] != 'Just lift one leg, then the other.'
assert "He'll be fine, so just slide him over." in sw[18]['options'] and sw[18]['answer'] != "He'll be fine, so just slide him over."
# 상황 9 — 학습자 문장의 the surgeon은 3인칭이어도 됨(상대는 집도의 요청을 전하는 순회간호사)
assert [n for n in sit(doc, 9, TT[9])['nuance'] if n['kind'] == 'swap'][0]['answer'].endswith('then tilt as the surgeon asks.')
# 15.4 Let's tell the surgeon…은 상대가 마취과 의사라 맞음(수정 단계)
assert sit(doc, 15, TT[15])['sentences'][4]['en'] == "Let's tell the surgeon his pressure is dropping."

# 말로 하는 부분(문장 en·ko, 오답, order 줄, nuance 보기·정답)에 대화 상대를 그 앞에서 부르는 역할어가 없는지 — 사람이 본 결과를 고정
ROLE_EN = {6: 'anesthesi', 13: 'anesthesi', 15: 'anesthesi', 17: 'anesthesi', 19: 'anesthesi', 16: 'surgeon', 20: 'orthop', 18: 'transport'}
MA = '마취과|마취 쪽|마취팀'  # '마취 중'(15.0 오답 — 환자 상태)은 사람을 부르는 말이 아님
ROLE_KO = {6: MA, 13: MA, 15: MA, 17: MA, 19: MA, 16: '집도의|외과', 20: '정형외과', 18: '이송'}


def spoken(s):
    out = []
    for se in s['sentences']:
        out += [se['en'], se['ko']] + se['distractorsKo']
    for l in s['order']['lines']:
        out += [l['en'], l['ko']]
    for n in s['nuance']:
        if n['kind'] == 'context':
            out += [sc['en'] for sc in n['scenes'] if sc['who'] != '수술 기록']  # 수술 기록 장면은 말이 아님
        elif n['kind'] == 'swap':
            out += list(n['options']) + [n['ko']]
        elif n['kind'] == 'slider':
            out += list(n['scale'])
    return out


for si in ROLE_EN:
    sp = spoken(sit(doc, si, TT[si]))
    hit = [x for x in sp if ROLE_EN[si] in x.lower() or re.search(ROLE_KO[si], x)]
    assert hit == [], (si, hit)

# ── 5. 남은 옛 문장·옛 주장 확인 ─────
check(doc, OLD)
raw = yaml.safe_dump(doc, allow_unicode=True, width=10000)
for bad in ['no pressure on the braces', 'let anesthesia know', "let's lower the legs", 'Be ready to turn', 'neutral position',
            'He\'s a larger patient — let\'s get extra hands before', '지지대에 압박', '마취과에 알릴게요', '다리를 낮출게요.',
            '앙와위로 돌릴 준비를 하세요', '중립 자세가 되게', '말투로', 'and update the chart',
            'for a short while', 'until the lights are on', 'are padded']:
    assert bad not in raw, bad
assert 'brace' not in raw, '은행에서 지운 w-brace의 en이 어디에 남음'
# anesthesia는 수술 기록 장면(context 15·17) 둘에만 남는다(말이 아니라 기록)
assert raw.count('anesthesia') == 2, raw.count('anesthesia')
for si in (15, 17):
    assert any('anesthesia' in sc['en'] and sc['who'] == '수술 기록' for n in sit(doc, si, TT[si])['nuance'] if n['kind'] == 'context'
               for sc in n['scenes']), si
# my count는 상황 4(학습자가 구령 — 4.0 유지)와 18(order 줄 4)에만, 20에는 없음
_s20 = yaml.safe_dump(sit(doc, 20, TT[20]), allow_unicode=True, width=10000)
assert 'my count' not in _s20.lower() and '제 구령' not in _s20  # 18 order 줄 4(잠겼으면 제 구령에…)는 학습자가 구령 — 그대로
for si in range(21):
    if si not in (4, 18):
        assert 'my count' not in yaml.safe_dump(sit(doc, si, TT[si]), allow_unicode=True, width=10000).lower(), si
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
assert pos == BASE_POS == collections.Counter({0: 31, 1: 31, 2: 31, 3: 31}), (pos, BASE_POS)  # 빈칸 정답 칸 분포 그대로
nu_pos = collections.Counter((n['kind'], nuance_pos(n)) for s in doc['situations'] for n in s['nuance'])
assert nu_pos == BASE_NU, (nu_pos, BASE_NU)  # slider·swap·context 정답 칸 분포 그대로
sl = collections.Counter(n['answerAt'] for s in doc['situations'] for n in s['nuance'] if n['kind'] == 'slider')
assert sl == BASE_SLIDER, (sl, BASE_SLIDER)
slider_longest = sum(1 for s in doc['situations'] for n in s['nuance'] if n['kind'] == 'slider'
                     and len(n['scale'][n['answerAt']]) >= max(len(x) for x in n['scale']) and len({len(x) for x in n['scale']}) > 1)
print('  slider 정답이 가장 긴 보기:', slider_longest, '/', sum(sl.values()))
assert slider_longest / sum(sl.values()) <= 0.7  # W20
# goals가 바뀌는 2·9·16 — 문장 goal 번호가 새 goals와 맞는지(번호는 base 그대로, 새 goals 둘째 줄과 사람이 대조)
GOAL_IDX = {si: [se['goal'] for se in sit(doc, si, TT[si])['sentences']] for si in (2, 9, 16)}
assert GOAL_IDX == {2: [1, 2, 2, 1, 1, 1], 9: [1, 1, 2, 1, 2, 1], 16: [1, 1, 2, 1, 1, 2]}, GOAL_IDX
#  2: goal 2(손바닥 위·팔과 손목을 곧게 맞춰 신경 보호) = 2.1 손바닥·정렬, 2.2 신경총 보호
#  9: goal 2(팔을 몸 옆에 고정·머리 쪽으로 밀리지 않는지) = 9.2 어깨·머리 쪽 미끄럼, 9.4 팔을 몸 옆에 고정
#  16: goal 2(다리를 낮출지 집도의와 정하고 팀에 알림) = 16.2 우려·낮춰도 될지 묻기, 16.5 허락을 받으면 함께 낮춤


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
print('  오답 전용 어간 상위:', ko_only.most_common(10))
print('  오답 전용 어간 base 대비 늘어난 것:', {k: (ko_base.get(k, 0), v) for k, v in ko_only.items() if v > ko_base.get(k, 0)})
for st, c in ko_only.items():  # W19 — 오답에만 나오는 어간 주제당 5회(의문사·숫자 7회)
    assert c <= (7 if verify_lesson_content._KO_QUESTION_OR_NUMBER.match(st) else 5), (st, c)
decoys = collections.Counter(se['decoy'].strip().lower() for s in doc['situations'] for se in s['sentences'])
assert max(decoys.values()) <= 3, decoys.most_common(3)  # W18 decoy
bw = collections.Counter(o['en'].strip().lower() for s in doc['situations'] for se in s['sentences']
                         for o in se['blank']['options'] if o['en'] != se['blank']['answer'])
assert max(bw.values()) <= 3, bw.most_common(3)  # W18 빈칸 오답
assert not set(bw) & verify_lesson_content.NEGATING_BLANKS  # W21
print('  새 빈칸 오답 횟수:', {w: bw[w] for w in ('folded', 'crossed', 'raised', 'heels', 'toes', 'ankles', 'gloves', 'tape', 'towels',
                                            'relieved', 'pleased', 'excited', 'clear', 'suction', 'open', 'stop', 'talk', 'wait')})
print('  새·바꾼 decoy 횟수:', {d: decoys[d.lower()] for d in ('at his side', 'on the pad', 'some gauze', 'about a pressure sore', 'the monitor',
                                                           'loudly', 'we scrub', 'we flip him supine', 'we tilt the lights down',
                                                           'in a natural, fixed angle', "so it doesn't beep", 'the supply check',
                                                           'we scrub in', "it's only been a short while", 'the lights on',
                                                           'the knees and feet')})
COND_NOW = cond_counts(doc)
print(f'  조건·때 절 표지 칸(넓게 — ~ㅆ으면·고 나면·고 나서·뒤에·다음에·후에): 오답 {BASE_COND[0]} → {COND_NOW[0]}, 정답 {BASE_COND[1]} → {COND_NOW[1]}'
      f' · (좁게 — ~ㅆ으면·고 나면·뒤에): 오답 {BASE_COND[2]} → {COND_NOW[2]}, 정답 {BASE_COND[3]} → {COND_NOW[3]}')
assert COND_NOW[0] <= BASE_COND[0] and COND_NOW[2] <= BASE_COND[2]  # 오답의 조건·때 절 표지가 base보다 늘지 않음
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
    if source.startswith(S91):  # §9-1 값은 검토 A 문서에서 그대로 옮겼는지(문자열마다)
        for v in (new if isinstance(new, list) else [new]):
            if isinstance(old, list) and v in old:
                continue  # goals 목록에서 바꾸지 않는 줄은 정본 그대로
            assert v in REVIEW_A, (si, field, v)
    SEED.append({'situation': si, 'title': cs['title'], 'field': field, 'old': old, 'new': new, 'source': source})


TAGLINE = {
    0: "He's on the table and anesthesia's all set — where do you want to start?",
    1: "Safety strap's here — where do you want it?",
    2: "I've put his arms out on the boards — how do they look to you?",
    3: "I've got a pillow here for his legs — where do you want it?",
    4: "He's all set to turn whenever you're ready.",
    5: "Induction's done and anesthesia's happy — okay to start prepping?",
    6: "We're about to go prone — what do you need set up on your end?",
    7: "Stirrups are up and locked — want me to start with his left leg?",
    8: "He's over on his side now — what do you need from me?",
    9: "The surgeon wants him steep head-down as soon as we're ready.",
    10: 'Our next patient is much heavier than average — how do you want to set up?',
    11: "We're about ready to turn him — anything you need first?",
    12: "He's positioned — should I start draping?",
    13: "I'm adjusting his arm and neck — how do you want them?",
    14: "This one's turning into a long case — they're only about halfway done.",
    15: "He's turned — I'm just re-securing the tube. How's he looking?",
    16: "We've still got a couple of hours to go on this one.",
    17: "Something's off — can you get down and look at his face for me?",
    18: "I've got the foot end — ready to slide him over?",
    19: "Can you check his arms from your side? I can't see them under the drapes.",
    20: 'I need him on his side so I can check his back.',
}
STYLE = {4: '지시를 받아 손을 맞춘다', 5: '진행을 서두르는 편이다', 8: '차분히 손을 보탠다', 9: '집도의 요청을 전한다',
         10: '필요한 것을 묻는다', 11: '준비 상황을 묻는다', 12: '다음 단계를 묻는다', 13: '손을 보태며 묻는다',
         14: '진행 상황을 전한다', 16: '수술에 집중한다', 18: '서두르는 편이다', 19: '확인을 부탁한다', 20: '필요한 것을 짧게 말한다'}
PERSONALITY = {4: '협조적', 16: '수술에 몰두함'}
for si in range(21):
    if si in PERSONALITY:
        seed(si, 'persona.personality', PERSONALITY[si])
    if si in STYLE:
        seed(si, 'persona.speakingStyle', STYLE[si])
    if si == 5:
        # §9-1에 없던 제안 — personality '꼼꼼함'은 새 말투(진행을 서두르는 편이다)·새 tagline(재확인 없이 바로 프렙하자는 상대)과
        # 어긋나고, 항목별로 다시 점검하는 학습자 쪽을 묘사함 → 새 역할(진행을 서두르는 동료)에 맞는 짧은 값
        seed(5, 'persona.personality', '효율을 중시함', PROP)
    seed(si, 'tagline', TAGLINE[si])
    if si == 2:  # K1 연쇄
        assert CANON[2]['goals'][1] == '손바닥을 위로 한 중립 자세로 신경을 보호한다'
        seed(2, 'goals', [CANON[2]['goals'][0], '손바닥을 위로 두고 팔과 손목을 곧게 맞춰 신경을 보호한다'])
    if si == 3:  # (약)
        assert CANON[3]['brief'] == '발꿈치의 압력을 완화하도록 패딩하세요.'
        seed(3, 'brief', '발꿈치를 띄워 압력을 없애세요.', '§9-1(약)')
    if si == 9:
        assert CANON[9]['goals'][1] == '어깨 지지대의 과압박을 방지한다'
        seed(9, 'goals', [CANON[9]['goals'][0], '팔을 몸 옆에 고정하고 머리 쪽으로 밀리지 않는지 살핀다'])
    if si == 16:
        assert CANON[16]['goals'][1] == '다리를 낮추고 팀에 보고한다'
        seed(16, 'goals', [CANON[16]['goals'][0], '다리를 낮출지 집도의와 정하고 팀에 알린다'])

# 표 밖 persona 필드는 21상황 모두 새 tagline과 대조해 읽음 — 5 personality 말고는 그대로(돌려줄 말에 관찰로 적음)
assert sum(1 for x in SEED if x['field'] == 'tagline') == 21
assert sorted(x['situation'] for x in SEED if x['field'] == 'persona.speakingStyle') == [4, 5, 8, 9, 10, 11, 12, 13, 14, 16, 18, 19, 20]
assert sorted((x['situation'], x['source']) for x in SEED if x['field'] == 'persona.personality') == [(4, S91), (5, PROP), (16, S91)]
assert sorted(x['situation'] for x in SEED if x['field'] == 'goals') == [2, 9, 16]
assert [x['situation'] for x in SEED if x['field'] == 'brief'] == [3]
assert [(x['situation'], x['field']) for x in SEED if x['source'] == PROP] == [(5, 'persona.personality')]
assert len(SEED) == 21 + 13 + 3 + 3 + 1
assert all(x['field'] != 'title' for x in SEED)  # 상황 제목은 하나도 바꾸지 않음
assert not any(x['field'] in ('persona.sub', 'persona.name', 'persona.ageRange', 'persona.gender', 'persona.mood', 'role') for x in SEED)
assert all(x['field'] in ('tagline', 'brief', 'goals', 'persona.personality', 'persona.speakingStyle') for x in SEED)
for x in SEED:  # goals는 목록 길이 그대로(_apply_canon.py)
    if x['field'] == 'goals':
        assert len(x['old']) == len(x['new']) and x['old'][0] == x['new'][0], x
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
    f.write('# or-positioning seed 변경 목록 — 메인 세션이 정본 nurse/topics/or.yaml(theme: or-positioning)에 적용한다.\n'
            '# situation은 0부터(정본의 이 주제 항목 순서), old는 지금 정본 값 그대로(kp_or-positioning.py가 대조), goals는 목록 전체.\n'
            "# 항목의 title·source는 참고용(적용에는 situation·field·old·new만 씀). source: '§9-1' = fix-or-positioning-A.md §9-1 값 ·\n"
            "#   '제안(§9-1에 없음)' = 지금 값이 새 tagline·말투와 어긋나 새로 제안한 값(돌려줄 말에 따로 적음).\n"
            '# persona.sub·name·ageRange·gender·mood와 상황 제목·role은 21상황 모두 그대로.\n'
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
