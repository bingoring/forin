"""or-scrub-gowning — keyPhrase 7문장 교체 + keyPhrase chunks 다시 자르기 12문장 + seed(persona·tagline·brief·goals) 변경에 맞춘 정리
(2026-12-03 OR 묶음 10 결정, '추천대로').
base-or-scrub-gowning.yaml → or-scrub-gowning.yaml (+ in-or-scrub-gowning.json keyPhrases 7줄·tagline·brief·goals, changes 이어 적기,
seed-or-scrub-gowning.yaml — 메인 세션이 정본에 적용할 seed 변경 목록)
근거: wip/icu-or-rest/or/fix-or-scrub-gowning-A.md §9-1(seed)·§9-2(K1~K7)·§9-3(KP chunks)·§10, kp-2026-12-03/BRIEF.md 「or-scrub-gowning」.
수정 단계에서 바뀐 값(17.4·6.0·14.0·15.0·order 6·13·17 줄 1 등)을 기준으로 한다 — 검토 A의 옛 값이 아니라 지금 base.
새 seed(정본은 메인 세션 몫): (가) 1·2·3·5·12 학습자 역할을 뒤집음, (나) 0·4·6·7·11·15·16·17·19·20 tagline을 상대의 말로
(6·7·15·16·17·19는 persona도), 9 brief·goals(이중 장갑 기본), 17 goals 2(K5), 14 tagline(새 14.0과 같은 문자열). 상황 제목은 그대로."""
import io, json, os, re, sys, collections
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch10-ff4f44/server/content/tools'
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, TOOLS)
import kp_common
from kp_common import *  # noqa
import verify_lesson_content
from verify_lesson_content import min_chunks_for, meaningful_chunks, dangling_chunks
assert verify_lesson_content.__file__.startswith(TOOLS + '/'), verify_lesson_content.__file__
assert kp_common.__file__.startswith(os.path.dirname(HERE) + '/'), kp_common.__file__
assert kp_common.MARK == 'keyPhrase 교체(2026-12-03 사용자 결정, 묶음 10)', kp_common.MARK

T = 'or-scrub-gowning'
doc = load(os.path.join(HERE, f'base-{T}.yaml'))
CANON = [s for s in load(os.path.join(TOOLS, '..', 'nurse', 'topics', 'or.yaml')) if s.get('theme') == T]  # 정본 — 읽기만
REVIEW_A = io.open(os.path.join(TOOLS, 'wip', 'icu-or-rest', 'or', f'fix-{T}-A.md'), encoding='utf-8').read()
assert len(CANON) == 21 and [s['title'] for s in CANON] == [s['title'] for s in doc['situations']]
CH = []
NOTE = []  # v45·v46 필드(order·nuance·decoy) 고침과 확인 — changes 목록 대상이 아님(V16은 v44만 봄)
OLD = []
KP = {}    # 옛 keyPhrase → 새 keyPhrase (in-json·_verify와 같은 값)
# seed 변경으로 상대(persona)가 장면 속 '문제가 생긴 동료'가 아니게 된 상황(6·7)의 slider·swap 고침.
# 메인 세션이 '그대로 두기'를 고르면 False로 — _diff의 같은 이름도 함께 바꾼다
FIX_67 = True
BASE_POS = collections.Counter([o['en'] for o in se['blank']['options']].index(se['blank']['answer'])
                               for s in doc['situations'] for se in s['sentences'])
assert BASE_POS == collections.Counter({0: 26, 1: 27, 2: 26, 3: 26}), BASE_POS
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


def blank_pos(s):
    return [o['en'] for o in s['blank']['options']].index(s['blank']['answer'])


def blank_in_one_chunk(s):
    """빈칸 정답이 조각 하나 안에 낱말 경계로 들어 있는지(조각 경계를 가로지르지 않는지)."""
    a = s['blank']['answer']
    return any(verify_lesson_content.count_word_occurrences(c, a) == 1 for c in s['chunks'])


def check_new(s, pos):
    assert len(re.findall(r'(?<![\w-])' + re.escape(s['blank']['answer']) + r'(?![\w-])', s['en'])) == 1, s['en']
    assert s['blank']['answer'] in [o['en'] for o in s['blank']['options']]
    assert blank_pos(s) == pos, (s['en'], blank_pos(s), pos)
    assert blank_in_one_chunk(s), (s['en'], s['blank']['answer'], s['chunks'])
    assert s['decoy'] not in s['chunks'] and s['decoy'] not in s['en'], s['decoy']
    assert len(s['distractorsKo']) == 2 and s['ko'] not in s['distractorsKo']
    assert len(set(s['distractorsKo'])) == 2
    a = klen(s['ko'])
    for x in s['distractorsKo']:
        b = klen(x)
        assert max(a, b) / min(a, b) <= 1.25 or abs(a - b) <= 3, (s['ko'], x, a, b)  # V20
        assert '려고' not in x, x                       # 오답에만 나오는 표지 금지(BRIEF)
        assert not re.search('답니다|랍니다', x), x      # 오답 어미는 해요체
        assert ' 뒤' not in x and ' 후' not in x, x     # '~한 뒤'도 오답 전용 표지 금지(BRIEF)
        assert '먼저' not in x, x                        # 오답 전용 표지 금지(BRIEF)
        assert x.rstrip('.?').endswith('요'), x          # 정답과 같은 해요체 계열
        assert not re.search('순회간호사|스크럽테크', x), x  # 대화 상대를 3인칭으로 부르지 않음
    assert min(klen(x) for x in s['distractorsKo']) <= a, ('오답 하나는 정답 길이 이하', s['ko'])
    assert len(s['tag']) <= 10, s['tag']
    assert s['icon'] in verify_lesson_content.NB_ICONS, s['icon']
    assert meaningful_chunks(s['chunks']) >= min_chunks_for(s['en']), (s['en'], s['chunks'])
    assert not dangling_chunks(s['chunks']), s['chunks']
    for w in s['words']:
        assert w in {x['id'] for x in doc['words']}, w
        assert verify_lesson_content.word_appears(s['en'], word(doc, w)['en']), (w, s['en'])
    # decoy를 조각 자리마다 끼운 조립문이 새 문장 자신이 되지 않는지(모양 확인은 아래 note로 사람이 본다)
    assert s['en'] not in wrong_sentences(s['chunks'], s['decoy'])


def drop_word(wid, why):
    remove_word(doc, wid)
    CH.append({'kind': 'word-remove', 'id': wid, 'why': why})


def wrong_sentences(chunks, decoy):
    """decoy를 조각 자리 하나에 바꿔 넣어 만든 조립문들(구두점 자리는 빼고)."""
    return [join_chunks(chunks[:i] + [decoy] + chunks[i + 1:]) for i, c in enumerate(chunks) if c not in ('.', '?')]


def recut(si, title, index, en, old_chunks, chunks, extra=None, intended=None, slot=None):
    """en은 그대로 두고 chunks만 구 경계로 다시 자른다(필요하면 decoy도 새 조각 자리에 맞춘다).
    old_chunks로 지금 base의 chunks와 같은지 먼저 확인한다.
    decoy를 바꿀 때는 base에서 decoy가 만들던 틀린 조립문을 그대로 남긴다(재절단이 오답의 뜻을 바꾸지 않게).
    decoy를 그대로 둘 때는 slot(새 조각 하나)에 끼운 틀린 조립문을 note로 남긴다."""
    s = sent(doc, si, title, index, en)
    assert en in KPS, ('keyPhrase가 아님', en)
    assert s['chunks'] == old_chunks, (title, index, s['chunks'])
    assert join_chunks(old_chunks) == en, (join_chunks(old_chunks), en)  # 지금 base의 en과 join_chunks가 같은지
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
    CH.append({'kind': 'sentence', 'situation': title, 'index': index, 'fields': ['chunks'],
               'why': f"keyPhrase chunks가 구 경계를 끊음({' / '.join(old_chunks[:-1])}) → {' / '.join(chunks[:-1])} — 문장은 그대로"})
    if extra and 'decoy' in extra:
        before = set(wrong_sentences(old_chunks, old_decoy))
        after = wrong_sentences(chunks, s['decoy'])
        same = [x for x in after if x in before]
        if intended:
            # base decoy가 어느 조각 자리에도 꼭 맞지 않던 경우 — base decoy 낱말로 읽히던 틀린 조립문을 새 조각 자리에서 그대로 만든다
            assert not same and intended in after, (title, index, before, after)
            same = [intended + ' (base decoy는 맞는 자리가 없었음)']
        assert same, (title, index, '새 decoy가 base의 틀린 조립문을 남기지 않음', before, after)
        NOTE.append({'kind': 'sentence', 'situation': title, 'index': f'{si}.{index}', 'fields': ['decoy'],
                     'decoy': f'{old_decoy!r} → {s["decoy"]!r}', 'wrong': same,
                     'why': '새 조각에 맞는 자리가 없어진 decoy를 같은 자리·같은 모양으로 — base와 같은 틀린 조립문'})
    else:
        # decoy 그대로 — 새 조각 하나(slot)와 같은 자리·모양인지
        assert slot in s['chunks'], (title, index, slot, s['chunks'])
        wrong = join_chunks([s['decoy'] if c == slot else c for c in s['chunks']])
        NOTE.append({'kind': 'sentence', 'index': f'{si}.{index}', 'decoy 그대로': s['decoy'], 'slot': slot, 'wrong': wrong})
    return s


def order_line(si, title, li, old_en, new):
    od = sit(doc, si, title)['order']
    l = od['lines'][li]
    assert l['en'] == old_en, (title, li, l['en'])
    l.update(new)
    assert len(l['en'].split()) <= 15, l['en']
    assert l['icon'] in verify_lesson_content.NB_ICONS, l['icon']
    NOTE.append({'kind': 'order', 'situation': title, 'line': li, 'fields': sorted(new)})


def order_why(si, title, old, new, why):
    od = sit(doc, si, title)['order']
    assert od['why'] == old, (title, od['why'])
    od['why'] = new
    NOTE.append({'kind': 'order', 'situation': title, 'fields': ['why'], 'why': why})


def nuance_set(si, title, ni, kind, path, old, new, why):
    """뉘앙스 한 필드(path: 키 목록)를 옛 값 확인 뒤 바꾼다."""
    n = sit(doc, si, title)['nuance'][ni]
    assert n['kind'] == kind, (title, ni, n['kind'])
    obj = n
    for k in path[:-1]:
        obj = obj[k]
    assert obj[path[-1]] == old, (title, ni, path, obj[path[-1]])
    obj[path[-1]] = new
    NOTE.append({'kind': f'nuance {kind}', 'situation': title, 'field': '.'.join(map(str, path)), 'why': why})


T0 = '외과적 손씻기 절차'
T1 = '무균 가운 착용'
T2 = '폐쇄식 장갑 착용'
T3 = '손 무균 건조'
T4 = '손톱·장신구 제거'
T5 = '두 번째 착용자 보조'
T6 = '장갑 천공 발견'
T7 = '손씻기 중 오염 재시작'
T8 = '가운 소매 오염'
T9 = '이중 장갑 착용 판단'
T11 = '착용 중 필드 접촉'
T12 = '손 상처·피부염 상태'
T13 = '장시간 수술 장갑 교체'
T14 = '가운 사이즈 부적합'
T15 = '수술 중 장갑 관통'
T16 = '혈액 노출 사고'
T17 = '바늘 자상 동시 오염'
T19 = '응급 신속 무균 착용'
T20 = '미착용자 필드 진입'

# 저작 입력 in-json(정본과 같은 keyPhrases 63문장) — 재절단 문장이 keyPhrase인지 대조
JP = os.path.join(HERE, f'in-{T}.json')
JD = json.loads(io.open(JP, encoding='utf-8').read())
KPS = [k for s in CANON for k in s['keyPhrases']]  # 정본 기준(in-json은 다시 돌리면 새 값이라 정본으로 본다)
assert len(KPS) == 63 and len(set(KPS)) == 63

# ── 1. keyPhrase 문장 교체 7 (검토 A §9-2 K1~K7, BRIEF 값) ─────────────────────────────

# 1-1. K2 6.2 — 가운을 입은 채 수술 중 장갑을 바꿀 때는 소맷부리가 멸균이 아니라 폐쇄식이 아니고 멸균 동료가 끼워 줌(F7·F8)
o = "Open me a new glove and I'll reglove closed."
OLD.append(o)
s62 = replace(doc, CH, 6, T6, 2, o, {
    'en': 'Open me a new glove so someone sterile can glove me.',
    'ko': '새 장갑을 열어 주세요, 멸균 상태인 사람이 끼워 줄 수 있게요.',
    'chunks': ['Open me', 'a new glove', 'so someone sterile', 'can glove me', '.'],
    'words': ['w-open', 'w-glove', 'w-someone', 'w-sterile'],  # 넷 다 은행에 있음
    'tag': '보조 재착용',  # 폐쇄식 재착용 → 멸균 동료가 끼워 주는 재착용
    'icon': 'handshake2',  # redo → 도움을 받아 끼움
    'why': ('Open me A so…로 부탁할 일과 그 이유를 한 문장에 묶어요. 수술 중에는 가운 소맷부리가 멸균이 아니라서 '
            '폐쇄식으로 다시 끼지 않고, 멸균 상태인 사람이 끼워 줘요.'),
    # base 그대로 — 'Open me' 자리(동사 + me), "Show me a new glove…"는 ko '열어 주세요'와 어긋남
    'decoy': 'Show me',
    # 하나는 같은 틀·한 군데(들리는 can glove me → 곧 올 거예요 — 끼워 줄 사람은 멸균 상태 그대로, 교체를 늦추지 않음),
    # 하나는 참인 이유(소맷부리는 멸균이 아님). 멸균 아닌 사람이 끼워 주는 말·크기·두께·미루기는 쓰지 않음
    'distractorsKo': ['새 장갑을 열어 주세요, 멸균 상태인 사람이 곧 올 거예요.',
                      '수술 중 장갑을 바꿀 때 가운 소맷부리는 멸균이 아니에요.'],
    # 정답 칸 2번(base 자리). glove는 문장에 두 번 나와 쓸 수 없고, sterile 자리는 어느 오답을 넣어도 비멸균인 사람이 끼워 주는 지시가 됨
    # → 'a ___ glove'에 손상된 장갑 상태(stained·punctured·damp) — 넣어 읽으면 틀린 말이지만 사람을 바꾸지 않음
    'blank': blank_at('new', ['stained', 'punctured', 'damp'], 2),
    '_moved': {'w-reglove': ("Don't touch the field until I'm regloved.", '제가 장갑을 다시 낄 때까지 필드를 만지지 마세요.')},
}, ['en', 'ko', 'chunks', 'words'],
    "Open me a new glove and I'll reglove closed → Open me a new glove so someone sterile can glove me."
    '(수술 중 재착용은 소맷부리가 멸균이 아니라 폐쇄식이 아니고 멸균 동료가 끼워 줌; 검토 A K2); −w-reglove·w-closed 태그, +w-someone·w-sterile')
check_new(s62, 2)
KP[o] = s62['en']
assert word(doc, 'w-reglove')['example'] == "Don't touch the field until I'm regloved."  # 6.3으로 옮김

# 1-2. K3 13.2 — K2와 같음
o = "I'll open a fresh pair and you reglove closed."
OLD.append(o)
s132 = replace(doc, CH, 13, T13, 2, o, {
    'en': "I'll open a fresh pair, and someone sterile can glove you.",
    'ko': '새 장갑을 열어 드릴 테니 멸균 상태인 사람이 끼워 줄 거예요.',
    'chunks': ["I'll open", 'a fresh pair,', 'and someone sterile', 'can glove you', '.'],
    'words': ['w-open', 'w-fresh', 'w-pair', 'w-someone', 'w-sterile', 'w-glove'],
    'tag': '역할 분담',     # base 그대로 — 내가 열고 멸균 상태인 사람이 끼워 줌
    'icon': 'handshake2',  # base 그대로
    'why': ("I'll open…, and someone sterile can…로 내가 할 일과 장갑을 끼워 줄 사람을 나눠 말해요. "
            '가운을 입은 채 장갑만 바꿀 때는 멸균 상태인 사람의 도움을 받아 껴요.'),
    # base 낱말 그대로 — 새 조각 'a fresh pair,'와 같은 모양(관사 + 명사구 + 쉼표), "I'll open a spare cap, …"은 ko '새 장갑'과 어긋남
    'decoy': 'a spare cap,',
    # base 두 오답을 새 ko 길이에 맞춤: 하나는 같은 틀(앞 절 '새 장갑을 열어 드릴 테니' 그대로, 뒤 절만 손 위치 — 해 없는 옆 일),
    # 하나는 함께 하는 옆 일(벗은 장갑 버리기). 교체를 미루거나 멸균 아닌 사람이 끼워 주는 말은 쓰지 않음
    'distractorsKo': ['새 장갑을 열어 드릴 테니 두 손은 몸 앞에 모으고 계세요.',
                      '벗으신 장갑은 제가 오염물 통에 따로 모아 버릴게요.'],
    # base 정답 그대로(정답 칸 2번). check는 '새 장갑을 확인한다'로 읽혀 정답 둘이 될 수 있어 label로
    'blank': blank_at('open', ['close', 'count', 'label'], 2),
}, ['en', 'ko', 'chunks', 'words'],
    "I'll open a fresh pair and you reglove closed → I'll open a fresh pair, and someone sterile can glove you."
    '(K2와 같음; 검토 A K3); −w-reglove·w-closed 태그, +w-someone·w-sterile·w-glove')
check_new(s132, 2)
KP[o] = s132['en']

# 1-3. K4 12.2 — 덮으면 스크럽해도 되는 것처럼 들림 → 손 상처는 활동 제한, 판단은 규정·담당자(F12·F13)
o = 'Cover it, or you may need to sit this case out.'
OLD.append(o)
s122 = replace(doc, CH, 12, T12, 2, o, {
    'en': 'With an open cut, you may need to sit this case out.',
    'ko': '손에 열린 상처가 있으면 이번 케이스는 빠지셔야 할 수도 있어요.',
    'chunks': ['With an open cut,', 'you may need', 'to sit', 'this case out', '.'],
    'words': ['w-cut', 'w-may', 'w-need', 'w-sit', 'w-case', 'w-out'],
    'tag': '참여 제한',  # 선택지 제시 → 덮기라는 선택지가 없어짐
    'icon': 'shield',    # base 그대로
    'why': ('With an open cut,으로 무엇 때문인지 먼저 밝히고, may need to로 빠질 수도 있다고만 말해 최종 판단은 규정과 담당자에게 남겨요. '
            'sit…out은 이번 일에서 빠진다는 표현이에요.'),
    # 'With an open cut,' 자리(조건 전치사구 + 쉼표) — 멍은 열린 상처가 아니라 ko '열린 상처'와 어긋남. base 'to scrub'은 끼우면 문장이 깨짐
    'decoy': 'With a small bruise,',
    # 하나는 같은 틀·한 군데(들리는 this case → 오늘 하루 — 더 넓게 빠지는 말이라 해 없음), 하나는 참인 사실(판단은 규정과 담당자).
    # '덮으면 들어가도 된다'·간호사가 정하는 말은 쓰지 않음. 손/팔은 영어에 없어 들리지 않는 자리라 바꾸지 않음
    'distractorsKo': ['손에 열린 상처가 있으면 오늘 하루는 빠지셔야 할 수도 있어요.',
                      '스크럽에 들어갈 수 있는지는 규정과 담당자가 정해요.'],
    # base 그대로(정답 칸 0번) — 'sit this ___ out'에 room·team·floor는 빠지는 단위가 아님. 12.0(cut)·12.1(open)·12.4(sit) 빈칸과 겹치지 않음
    'blank': blank_at('case', ['room', 'team', 'floor'], 0),
}, ['en', 'ko', 'chunks', 'words'],
    'Cover it, or you may need to sit this case out → With an open cut, you may need to sit this case out.'
    '(덮으면 스크럽해도 되는 것처럼 들림 — 손 상처는 규정·담당자 판단; 검토 A K4); −w-cover 태그(8.4·18.0에 남음), +w-cut·w-out')
check_new(s122, 0)
KP[o] = s122['en']

# 1-4. K1 17.1 — 짜내기를 처치로 가르침 → CDC는 비누와 물로 씻기(F1~F3)
o = "Sharps injury, I'm bleeding it out under water now."
OLD.append(o)
assert {w['id'] for w in doc['words'] if w.get('example') == o} == {'w-bleed'}
used_bleed = [f'{si}.{i}' for si, s in enumerate(doc['situations']) for i, se in enumerate(s['sentences']) if 'w-bleed' in se['words']]
assert used_bleed == ['17.1'], used_bleed
drop_word('w-bleed', "17.1 문장(…bleeding it out under water…)을 바꿔(K1) 어느 문장도 태그하지 않게 됨 — 17.4는 수정 단계에서 이미 wash it with soap and water")
s171 = replace(doc, CH, 17, T17, 1, o, {
    'en': "Sharps injury, I'm washing it with soap and water now.",
    'ko': '날카로운 물품에 다쳤어요, 지금 비누와 물로 씻고 있어요.',
    'chunks': ['Sharps injury,', "I'm washing it", 'with soap and water', 'now', '.'],
    'words': ['w-injury'],  # w-wash·w-soap·w-water는 은행에 없음(w-water는 수정 단계에서 지움)
    'tag': '사고와 세척',
    'icon': 'siren',  # base 그대로
    'why': ("Sharps injury로 무슨 사고인지 먼저 짧게 알리고, I'm washing it…now처럼 진행형으로 지금 씻는 중이라고 전해요. "
            '찔리거나 베인 곳은 비누와 물로 씻는 것이 첫 처치예요.'),
    # base 그대로 — 새 조각 'with soap and water'와 같은 모양(전치사구), "…washing it under the light now."는 ko '비누와 물로'와 어긋남.
    # 다른 세정제(소독제 등)·늦은 시각 조각은 피함
    'decoy': 'under the light',
    # 하나는 같은 틀·한 군데(들리는 Sharps injury → 피부에 피가 튐 — 씻기는 그대로라 해 없음), 하나는 참인 사실(작은 상처도 넘기지 않음).
    # 씻기를 늦추거나 다른 처치로 바꾸는 말, 짜내기는 쓰지 않음(옛 오답 '아직 씻지 못했어요'·'자리를 넘기고 있어요'는 지움)
    'distractorsKo': ['피부에 피가 튀었어요, 지금 비누와 물로 씻고 있어요.',
                      '날카로운 물품 부상은 작은 상처라도 그냥 넘기지 않아요.'],
    # base 그대로(정답 칸 2번) — 'Sharps ___,'에 drill·alarm·alert는 다친 일이 아님. soap·water 자리로 옮기면 오답이 다른 세정제가 됨.
    # 17.0(needlestick)·17.3(testing)·17.4(page) 빈칸과 겹치지 않음
    'blank': blank_at('injury', ['drill', 'alarm', 'alert'], 2),
}, ['en', 'ko', 'chunks', 'words'],
    "Sharps injury, I'm bleeding it out under water now → Sharps injury, I'm washing it with soap and water now."
    '(짜내기를 처치로 가르침 — CDC는 비누와 물로 씻기; 검토 A K1); −w-bleed(은행에서 지움)·w-under 태그(5.1에 남음)')
check_new(s171, 2)
KP[o] = s171['en']

# 1-5. K5 17.3 — 노출원 검사는 산업보건팀이 동의를 받아 진행(F5·F6) — 간호사가 결과를 꺼내지 않음
o = 'Page occupational health and pull the source labs.'
OLD.append(o)
s173 = replace(doc, CH, 17, T17, 3, o, {
    'en': 'Page occupational health about testing the source patient.',
    'ko': '노출원 환자 검사 건으로 산업보건팀을 호출해 주세요.',
    'chunks': ['Page occupational health', 'about testing', 'the source patient', '.'],
    'words': ['w-page', 'w-occupational', 'w-health', 'w-source'],
    'tag': '검사 연결',  # 호출과 준비 → 결과를 준비하지 않고 산업보건팀에 연결
    'icon': 'pager',     # base 그대로
    'why': ('Page A about B로 부를 곳과 용건을 한 문장에 담아요. 노출원 환자 검사는 산업보건팀이 동의를 받아 진행해서, '
            '간호사는 그쪽에 연결해요.'),
    # 'the source patient' 자리(관사 + 명사구) — 바늘 검사는 권하지 않는 일이고 ko '노출원 환자'와 어긋남. base 'the source gown'은 없는 말
    'decoy': 'the used needle',
    # 하나는 같은 틀·한 군데(들리는 testing the source patient → 부상 보고서 — 호출 대상 산업보건팀 그대로),
    # 하나는 참인 사실(산업보건팀이 노출된 직원의 검사·처치를 안내). 간호사가 검사를 정하거나 결과를 꺼내는 말, 호출 대상 바꾸기는 쓰지 않음
    'distractorsKo': ['부상 보고서 건으로 산업보건팀을 호출해 주세요.',
                      '산업보건팀이 노출된 직원의 검사와 처치를 안내해요.'],
    # 정답 칸 0번(base 자리). labs가 문장에서 빠져 testing으로 — page는 17.4 빈칸과 겹치고, occupational·health 자리는 오답이 곧 호출 대상 바꾸기.
    # 'about ___ the source patient'에 treating·moving·discharging은 산업보건팀 용건이 아님
    'blank': blank_at('testing', ['treating', 'moving', 'discharging'], 0),
}, ['en', 'ko', 'chunks', 'words'],
    'Page occupational health and pull the source labs → Page occupational health about testing the source patient.'
    "(노출원 검사는 산업보건팀이 동의를 받아 진행 — 간호사가 결과를 꺼내지 않음, ko '공여'도 틀림; 검토 A K5); −w-pull(10.0에 남음)·w-lab(16.2에 남음) 태그")
check_new(s173, 0)
KP[o] = s173['en']

# 1-6. K6 15.2 — 장갑이 찢어진 사람이 상대에게 물러서라고 함 → 물러나는 사람은 갈아 끼는 본인
o = 'Step back from the wound while I change.'
OLD.append(o)
s152 = replace(doc, CH, 15, T15, 2, o, {
    'en': "I'll step back from the wound while I change.",
    'ko': '교체하는 동안 저는 상처에서 물러서 있을게요.',
    'chunks': ["I'll", 'step back', 'from the wound', 'while I change', '.'],
    'words': ['w-step', 'w-back', 'w-wound', 'w-change'],
    'tag': '물러서기',  # base 그대로
    'icon': 'shield',   # base 그대로
    'why': ("I'll step back으로 물러나는 사람이 장갑을 바꾸는 나 자신이라고 밝혀요. "
            'while I change는 교체하는 동안만이라는 뜻이라 다시 끼면 돌아온다는 게 들려요.'),
    # base 그대로 — 'from the wound' 자리, "…step back from the monitor…"는 ko '상처에서'와 어긋남
    'decoy': 'from the monitor',
    # 하나는 같은 틀·한 군데(들리는 I'll → 저희 모두 — 옛 15.2처럼 다른 사람까지 물러서게 하는 말, 물러서기는 남아 해 없음),
    # 하나는 참인 사실(찢어지면 손도 노출될 수 있음). 물러서기를 빼거나 교체를 미루는 말은 쓰지 않음.
    # 옛 오답 '필드 전체에서 물러서'는 물러서는 범위가 넓어 정답으로도 읽혀 바꿈
    'distractorsKo': ['교체하는 동안 저희 모두 상처에서 물러서 있을게요.',
                      '장갑이 찢어지면 그 안의 손도 노출될 수 있어요.'],
    # base 정답 그대로(정답 칸 3번) — 'while I ___'에 chart·rest·suture는 장갑이 찢어진 장면에서 할 일이 아님(base eat·talk는 장면과 동떨어짐)
    'blank': blank_at('change', ['chart', 'rest', 'suture'], 3),
}, ['en', 'ko', 'chunks'],
    "Step back from the wound while I change → I'll step back from the wound while I change."
    '(장갑이 찢어진 사람이 상대에게 물러서라고 함 — 물러나는 사람은 갈아 끼는 본인; 검토 A K6); words 그대로')
check_new(s152, 3)
KP[o] = s152['en']

# 1-7. K7 19.3 — 메스를 받아 쓰는 사람은 집도의, 스크럽은 건네는 쪽
o = "I'm gloved, hand me the blade."
OLD.append(o)
s193 = replace(doc, CH, 19, T19, 3, o, {
    'en': "I'm gloved, ready to pass the blade.",
    'ko': '장갑 다 꼈어요, 메스를 건넬 준비 됐어요.',
    'chunks': ["I'm gloved,", 'ready to pass', 'the blade', '.'],
    'words': ['w-glove', 'w-blade'],
    'tag': '준비 완료',  # base 그대로
    'icon': 'check',     # base 그대로
    'why': ("I'm gloved로 상태를 짧게 알리고 ready to pass로 메스를 건넬 준비가 됐다고 이어요. "
            '스크럽은 메스를 받는 쪽이 아니라 집도의에게 건네는 쪽이에요.'),
    # base 그대로 — 'the blade' 자리, "…ready to pass the clamp."는 ko '메스'와 어긋남
    'decoy': 'the clamp',
    # 둘 다 같은 틀·한 군데(상태 보고 — 들리는 the blade → 겸자, pass the blade → 카운트 시작). 장갑 전에 건네는 말은 쓰지 않음.
    # '포장'은 오답 전용 어간이 이미 5회라 '메스 포장을 열어 주세요' 꼴은 피함
    'distractorsKo': ['장갑 다 꼈어요, 겸자를 건넬 준비 됐어요.',
                      '장갑 다 꼈어요, 카운트를 시작할 준비 됐어요.'],
    # 정답 칸 0번(base 자리). base gloved·late·sorry·clear는 clear가 '준비됐다'로 읽혀 정답 둘 — 새 문장이 가르치는 pass로.
    # 'ready to ___ the blade'에 sharpen·clean·bend는 새 메스날에 하는 일이 아님
    'blank': blank_at('pass', ['sharpen', 'clean', 'bend'], 0),
}, ['en', 'ko', 'chunks'],
    "I'm gloved, hand me the blade → I'm gloved, ready to pass the blade."
    '(메스를 받아 쓰는 사람은 집도의 — 스크럽은 건네는 쪽; 검토 A K7); words 그대로')
check_new(s193, 0)
KP[o] = s193['en']

assert len(KP) == 7
# 새 7문장의 en·ko·chunks·words는 BRIEF·검토 A §9-2 값 그대로(옮겨 적다 틀리지 않게)
BRIEF = io.open(os.path.join(os.path.dirname(HERE), 'BRIEF.md'), encoding='utf-8').read()
SRC = BRIEF + REVIEW_A
for s in (s62, s132, s122, s171, s173, s152, s193):
    assert s['en'] in SRC and s['ko'] in SRC, s['en']
    assert json.dumps(s['chunks'], ensure_ascii=False) in SRC, s['chunks']
    assert ', '.join(s['words']) in SRC, s['words']
# 예문 연쇄 확인(BRIEF): w-may·w-sit → 새 12.2, w-page·w-occupational·w-health → 새 17.3, w-wound → 새 15.2, w-blade → 새 19.3, w-reglove → 6.3
for wid, s in [('w-may', s122), ('w-sit', s122), ('w-page', s173), ('w-occupational', s173), ('w-health', s173),
               ('w-wound', s152), ('w-blade', s193)]:
    assert word(doc, wid)['example'] == s['en'] and word(doc, wid)['exKo'] == s['ko'], wid
assert word(doc, 'w-reglove')['exKo'] == '제가 장갑을 다시 낄 때까지 필드를 만지지 마세요.'
# 은행에서 빠지지 않는 단어 — 다른 문장에 남는지 직접 셈(검토 A는 남는다고 적었지만 수정 단계 뒤 다시 셈)
USE = collections.defaultdict(list)
for si, s in enumerate(doc['situations']):
    for i, se in enumerate(s['sentences']):
        for w in se['words']:
            USE[w].append(f'{si}.{i}')
REMAIN = {w: USE[w] for w in ('w-under', 'w-closed', 'w-cover', 'w-pull', 'w-lab', 'w-reglove')}
assert REMAIN == {'w-under': ['5.1'], 'w-closed': ['2.0'], 'w-cover': ['8.4', '18.0'], 'w-pull': ['10.0'],
                  'w-lab': ['16.2'], 'w-reglove': ['6.0', '6.3', '15.1']}, REMAIN
for wid in REMAIN:
    assert doc['words'][[w['id'] for w in doc['words']].index(wid)]['example'] in {
        se['en'] for s in doc['situations'] for se in s['sentences'] if wid in se['words']}, wid
assert 'w-bleed' not in {w['id'] for w in doc['words']}

# ── 2. 바뀐 문장에 걸린 order 연쇄 ─────────────────────────────

# order 6 — 수정 단계에서 이미 옛 6.2(…reglove closed) 줄이 없음. 줄 3 '새 장갑을 열어 달라'는 새 6.2와 맞음 — 그대로
od6 = sit(doc, 6, T6)['order']
assert [l['en'] for l in od6['lines']] == [
    'I think my glove is compromised, I need a fresh pair.', "So I'm stepping back from the field until I'm regloved.",
    'While I stay back, please open a fresh pair for me.', "Okay, I'm regloved, so we can go back to the field."]
# order 13 — 수정 단계에서 이미 줄 3이 'For the swap, I'll open a fresh pair for you.'(reglove closed 없음) — 새 13.2와 맞음, 그대로
assert sit(doc, 13, T13)['order']['lines'][2]['en'] == "For the swap, I'll open a fresh pair for you."
# order 17 줄 1 — 수정 단계에서 이미 soap and water 문장 — 새 17.1과 맞음, 그대로
assert sit(doc, 17, T17)['order']['lines'][0]['en'] == \
    "I got a needlestick and it's contaminated, so I'm washing it with soap and water now."

# order 15 — K6: 줄 2는 새 15.2, 줄 3은 내가 다시 들어감, 줄 4는 줄 3을 가리킴('you're back in' → 'I'm back in'), why
order_line(15, T15, 1, 'Step back from the wound while I change.',
           {'en': s152['en'], 'ko': '교체하는 동안 저는 상처에서 물러서 있을게요'})
order_line(15, T15, 2, "Okay, I'm regloved, so you can come back in.",
           {'en': "Okay, I'm regloved, so I'm coming back in.", 'ko': '다시 꼈으니 다시 들어갈게요'})
order_line(15, T15, 3, "Now that you're back in, we need to document this glove breach.",
           {'en': "Now that I'm back in, we need to document this glove breach.", 'ko': '다시 들어왔으니 이 장갑 파손을 기록해야 해요'})
order_why(15, T15,
          '찢어졌다고 알리며 물러나고, 교체하는 동안 물러서게 하고, 다시 낀 뒤 복귀하게 하고, 복귀한 뒤 파손을 기록해요.',
          '찢어졌다고 알리며 물러나고, 교체하는 동안 상처에서 물러나 있고, 다시 낀 뒤 복귀하고, 복귀한 뒤 파손을 기록해요.',
          "K6 — 물러나는 사람은 갈아 끼는 본인(BRIEF 「물러서게 하고」 → 「물러나 있고」), 줄 3·4가 '내가 다시 들어감'으로 바뀌어 「복귀하게 하고」 → 「복귀하고」")

# order 17 — K5: 줄 3은 산업보건팀이 검사를 진행, 줄 4는 줄 3을 가리킴('those labs' → 'that testing'), why
order_line(17, T17, 2, "Pull the source patient's labs for them.",
           {'en': "They'll arrange testing for the source patient.", 'ko': '노출원 환자 검사는 그쪽에서 진행할 거예요'})
order_line(17, T17, 3, "Along with those labs, they'll need my sharps injury report.",
           {'en': "Along with that testing, they'll need my sharps injury report.",
            'ko': '그 검사와 함께 제 날카로운 물품 부상 보고서도 필요해요'})
order_why(17, T17,
          '찔렸다고 알리며 비누와 물로 씻고, 자리를 맡길 사람과 산업보건팀을 부르고, 그쪽에 줄 공여 환자 검사 결과를 꺼내게 한 뒤, 그 결과와 함께 낼 부상 보고서를 말해요.',
          '찔렸다고 알리며 비누와 물로 씻고, 자리를 맡길 사람과 산업보건팀을 부르고, 노출원 환자 검사는 산업보건팀에 맡긴 뒤, 그 검사와 함께 낼 부상 보고서를 말해요.',
          "K5 — 노출원 환자 검사는 산업보건팀에 맡김(BRIEF), 줄 4가 '그 검사'를 가리키게 됨")

# order 19 — K7: 줄 3은 메스를 건넬 준비, 줄 4는 '메스날을 받았으니' → 메스가 준비됐으니, why
order_line(19, T19, 2, "I'm gloved, so hand me the blade.",
           {'en': "I'm gloved, so I'm ready to pass the blade.", 'ko': '장갑을 다 꼈으니 메스를 건넬 준비가 됐어요'})
order_line(19, T19, 3, 'With the blade in hand, call out any break from here on.',
           {'en': 'With the blade ready, call out any break from here on.', 'ko': '메스가 준비됐으니 이제부터 위반이 있으면 지적해 주세요'})
order_why(19, T19,
          '응급이라 빨리 하되 멸균은 지키자고 하고, 가운과 장갑을 열어 달라고 하고, 다 끼면 메스날을 달라고 하고, 이후에도 위반을 지적하자고 해요.',
          '응급이라 빨리 하되 멸균은 지키자고 하고, 가운과 장갑을 열어 달라고 하고, 다 끼면 메스를 건넬 준비가 됐다고 하고, 이후에도 위반을 지적하자고 해요.',
          'K7 — 메스는 받는 것이 아니라 건넬 준비(BRIEF)')

# order 12 — 줄은 새 12.2와 어긋나지 않음(줄 4 'If that policy says no, you should sit this case out.'은 규정을 본 뒤의 결론).
#  새 seed에서 상처는 상대가 먼저 말하므로(tagline) why의 「손의 상처를 알리고」 → 「짚고」
od12 = sit(doc, 12, T12)['order']
assert [l['en'] for l in od12['lines']] == [
    "You've got an open cut on your hand.", 'An open lesion is a route for contamination.',
    "Let's check policy before you scrub in.", 'If that policy says no, you should sit this case out.']
order_why(12, T12,
          '손의 상처를 알리고, 병변이 오염의 길이라고 설명하고, 규정을 확인하자고 한 뒤, 그 규정이 안 된다고 하면 빠지라고 해요.',
          '손의 상처를 짚고, 병변이 오염의 길이라고 설명하고, 규정을 확인하자고 한 뒤, 그 규정이 안 된다고 하면 빠지라고 해요.',
          '새 persona는 손에 상처가 있는 스크럽테크 — 상처는 상대가 먼저 말하므로 학습자가 「알리는」 것이 아니라 짚음')

# ── 3. keyPhrase chunks 다시 자르기 12문장 (en 그대로) — 검토 A §9-3, BRIEF 목록 ─────
# decoy를 그대로 두는 문장: 지금 decoy가 새 조각 하나(slot)와 같은 자리·모양으로 남는다
recut(15, T15, 3, 'We need to document this glove breach.',
      ['We need', 'to document', 'this glove', 'breach', '.'],
      ['We need', 'to document', 'this glove breach', '.'],
      slot='to document')
# 17.2 — base 'in the waste'는 옛 조각 'in the surgical' 자리에서 "…in the waste field."로 끊겼고, 새 조각 'in the surgical field'와 같은 모양.
#  "That needle was in the waste."는 ko '수술 필드 안'과 어긋남 — 그대로(메인 세션 판정 대상)
recut(17, T17, 2, 'That needle was in the surgical field.',
      ['That needle was', 'in the surgical', 'field', '.'],
      ['That needle', 'was', 'in the surgical field', '.'],
      slot='in the surgical field')

# decoy를 새 조각 모양으로 맞추는 문장 — base의 틀린 조립문을 그대로 남긴다(낱말은 base 그대로, 장면 밖 말로 넓히지 않음)
recut(5, T5, 3, 'Now stretch the cuff over my gown sleeve.',
      ['Now stretch', 'the cuff', 'over my gown', 'sleeve', '.'],
      ['Now stretch', 'the cuff', 'over my gown sleeve', '.'],
      {'decoy': 'under my gown sleeve'})  # "Now stretch the cuff under my gown sleeve." 그대로
recut(8, T8, 1, 'My cuff touched a non-sterile edge.',
      ['My cuff touched', 'a non-sterile', 'edge', '.'],
      ['My cuff', 'touched', 'a non-sterile edge', '.'],
      {'decoy': 'a wet edge'})  # "My cuff touched a wet edge." 그대로
recut(8, T8, 3, "I'll need a sterile sleeve cover or a regown.",
      ["I'll need", 'a sterile sleeve', 'cover', 'or a regown', '.'],
      ["I'll need", 'a sterile sleeve cover', 'or', 'a regown', '.'],
      {'decoy': 'a towel pack'})  # "I'll need a sterile sleeve cover or a towel pack." 그대로
recut(13, T13, 3, "Let's set a reminder for the next glove change.",
      ["Let's set", 'a reminder', 'for the next', 'glove change', '.'],
      ["Let's set", 'a reminder', 'for', 'the next glove change', '.'],
      {'decoy': 'the last glove change'})  # "Let's set a reminder for the last glove change." 그대로
recut(16, T16, 2, 'We need source patient labs and the exposure form.',
      ['We need', 'source', 'patient labs', 'and the exposure form', '.'],
      ['We need', 'source patient labs', 'and', 'the exposure form', '.'],
      {'decoy': 'the case schedule'})  # "We need source patient labs and the case schedule." 그대로
recut(7, T7, 2, "There's no shortcut, I have to restart the scrub.",
      ["There's no shortcut,", 'I have', 'to restart', 'the scrub', '.'],
      ["There's no shortcut,", 'I have to', 'restart', 'the scrub', '.'],
      {'decoy': 'count'})  # "There's no shortcut, I have to count the scrub." 그대로
# base decoy가 어느 옛 조각에도 꼭 맞지 않던 문장 — base 낱말로 읽히던 틀린 조립문을 새 조각 자리에서 만든다
#  1.1 'by the sleeve'는 'by the inside' 자리에서 "…by the sleeve shoulder seams only."로 끊김
recut(1, T1, 1, 'Hold the gown by the inside shoulder seams only.',
      ['Hold the gown', 'by the inside', 'shoulder seams', 'only', '.'],
      ['Hold the gown', 'by', 'the inside shoulder seams', 'only', '.'],
      {'decoy': 'the sleeve'}, intended='Hold the gown by the sleeve only.')
#  2.2 'through the drape'는 'through the gown' 자리에서 "…through the drape sleeve."로 끊김
recut(2, T2, 2, 'Grab the glove through the gown sleeve.',
      ['Grab the glove', 'through the gown', 'sleeve', '.'],
      ['Grab the glove', 'through', 'the gown sleeve', '.'],
      {'decoy': 'the drape'}, intended='Grab the glove through the drape.')
#  6.3 'for the count'는 어느 자리에도 맞지 않음(…for the count regloved.) — 'count'를 남긴 같은 모양의 절로
recut(6, T6, 3, "Don't touch the field until I'm regloved.",
      ["Don't touch", 'the field', "until I'm", 'regloved', '.'],
      ["Don't touch", 'the field', 'until', "I'm regloved", '.'],
      {'decoy': 'the count is done'}, intended="Don't touch the field until the count is done.")
#  12.3 'your schedule'은 어느 자리에도 맞지 않음(…policy your schedule scrub in.) — 'Let's check policy'와 같은 모양으로
recut(12, T12, 3, "Let's check policy before you scrub in.",
      ["Let's check policy", 'before you', 'scrub in', '.'],
      ["Let's check policy", 'before', 'you scrub in', '.'],
      {'decoy': "Let's check your schedule"}, intended="Let's check your schedule before you scrub in.")
assert sum(1 for c in CH if c['kind'] == 'sentence' and c['fields'] == ['chunks']) == 12
for si, i in [(1, 1), (2, 2), (5, 3), (8, 1), (8, 3), (13, 3), (15, 3), (16, 2), (17, 2), (6, 3), (7, 2), (12, 3)]:
    c = doc['situations'][si]['sentences'][i]['chunks']
    assert json.dumps(c, ensure_ascii=False) in SRC, (si, i, c)  # 재절단 chunks도 BRIEF·검토 A §9-3 값 그대로

# ── 4. seed가 바뀌는 상황(0·1·2·3·4·5·6·7·11·12·15·16·17·19·20)과 9·14 — nuance·order·why·오답 전부 읽은 결과 ─────

# 상황 5 — 새 seed에서 학습자는 장갑을 받는 쪽(착용자), 상대는 이미 가운·장갑을 낀 스크럽테크.
#  문장 5.0~5.4·context·swap·order는 모두 착용자의 말인데 slider만 학습자를 장갑을 들어 주는 쪽에 세움(cue가 받는 쪽의 말) → 뒤집음.
#  정답 칸 1번·words·example(착용자의 말)은 그대로
nu5 = sit(doc, 5, T5)['nuance']
nuance_set(5, T5, 0, 'slider', ['cue'],
           "Second person, gowned but not gloved: 'I'm about to put my hand in, should I steady myself on your fingers?'",
           'Your colleague, already gloved, holds the glove open for your bare hand.',
           '새 seed에서 학습자가 받는 쪽 — cue가 받는 쪽의 말이라 학습자를 장갑을 들어 주는 쪽에 세움; 상대가 장갑을 벌려 잡은 장면으로')
nuance_set(5, T5, 0, 'slider', ['scale'],
           ["Sure, steady yourself on my fingers if needed.", "Stay clear of my fingers and go straight in.",
            "Don't put your hand near the glove at all."],
           ["Let me steady my hand on your fingers first.", "I'll go straight in, clear of your fingers.",
            "I won't put my hand near the glove at all."],
           '보기를 받는 쪽(학습자)의 말로 — 같은 세 단계(기대기 · 닿지 않게 곧바로 · 아예 다가가지 않기), 정답 칸 1번 그대로')
nuance_set(5, T5, 0, 'slider', ['why'],
           '장갑을 들어 주는 사람은 이미 멸균이고 받는 사람의 맨손은 아니라서, 서로 닿으면 안 돼요. 손가락에 기대도 된다고 하면 오염되고, 아예 가까이 오지 말라고 하면 장갑을 낄 수 없어요. 닿지 않게 곧바로 넣으라고 말해요.',
           '장갑을 들어 주는 동료는 이미 멸균이고 내 손은 맨손이라서, 서로 닿으면 안 돼요. 손가락에 기대면 오염되고, 아예 다가가지 않으면 장갑을 낄 수 없어요. 닿지 않게 곧바로 넣겠다고 말해요.',
           '받는 쪽의 자리에서 — 말하는 사람이 바뀐 것만')
assert nu5[0]['example'] == "Hold it open and I'll slide my hand straight in without touching you." and nu5[0]['answerAt'] == 1
assert nu5[2]['who'] == '간호사 → 장갑을 끼워 주는 동료 · 소맷부리를 올릴 때'  # swap은 이미 받는 쪽의 말 — 그대로
assert [sc['who'] for sc in nu5[1]['scenes']] == ['신규 간호사에게', '이미 멸균인 동료에게', '수술 기록']  # 착용자의 말 — 그대로
assert sit(doc, 5, T5)['order']['lines'][0]['en'] == "You're already sterile, so please open-glove me."  # 착용자 — 그대로

if FIX_67:
    # 상황 6 — 새 persona는 순회간호사(장갑에 문제가 생겼는지 묻는 쪽). slider cue만 장갑이 손상된 사람을 '동료'로 둬 옛 persona(스크럽테크) 구도
    #  → 학습자 자신의 장갑으로(보기 It's a small nick.과 example '…change my glove'도 내 장갑의 말). 보기·정답·why 그대로
    nuance_set(6, T6, 0, 'slider', ['cue'],
               "Colleague, before the first cut: 'I felt a tiny scratch on my fingertip glove, you can barely see it.'",
               'Before the first cut, you feel a tiny scratch on your glove fingertip; you can barely see it.',
               '새 seed에서 장갑이 손상된 사람은 학습자, 상대는 순회간호사 — cue의 당사자를 학습자로(example과도 맞춤)')
    # 상황 7 — 새 persona는 서두르는 동료(지름길을 권함), 수도꼭지에 닿은 사람은 학습자.
    #  slider: cue가 동료의 팔꿈치인데 정답은 'I'll restart'(내가 다시 함) — base에서도 어긋남 → 서두르는 동료가 학습자에게 계속하라고 하는 장면으로
    nuance_set(7, T7, 0, 'slider', ['cue'],
               "Colleague: 'My elbow bumped the edge of the sink, but only for a second.'",
               "Hurrying colleague: 'Your elbow only bumped the sink edge for a second, just keep going.'",
               '새 persona(서두르는 동료)가 학습자에게 지름길을 권하는 장면 — 정답 보기 It counts, so I\'ll restart와 맞춤')
    nuance_set(7, T7, 0, 'slider', ['scale'],
               ["It was only a second, so it's no big deal.", 'Rinse that spot off and just keep going.', "It counts, so I'll restart the scrub."],
               ["You're right, it was only a second.", "I'll rinse that spot off and keep going.", "It counts, so I'll restart the scrub."],
               '보기를 닿은 사람(학습자)의 말로 — 같은 세 단계, 정답 칸 2번 그대로')
    #  swap: who '간호사 → 서두르는 동료'는 새 persona와 같은 이름인데, 장면에서는 그 동료의 손이 닿아 학습자가 다시 하라고 함 → 역할이 거꾸로.
    #  보기를 학습자 자신의 손으로(1인칭) — 정답·오답의 뜻과 노트는 그대로
    nu7 = sit(doc, 7, T7)['nuance']
    sw = nu7[2]
    assert sw['kind'] == 'swap' and sw['who'] == '간호사 → 서두르는 동료 · 수도꼭지에 손이 닿은 뒤'
    old_opts = ['Rinse that hand off again, then carry on from where you were.',
                "Please start the scrub over, that hand isn't clean anymore.",
                'Just dry that hand off and go straight to gowning.']
    new_opts = ["I'll rinse this hand off again, then carry on from where I was.",
                "I'll start the scrub over, this hand isn't clean anymore.",
                "I'll just dry this hand off and go straight to gowning."]
    assert sw['options'] == old_opts and sw['answer'] == old_opts[1] and sw['before'] == ['', old_opts[0], '']
    sw['options'] = new_opts
    sw['answer'] = new_opts[1]
    sw['before'] = ['', new_opts[0], '']
    sw['notes'] = {n: sw['notes'][o] for o, n in zip(old_opts, new_opts)}
    assert sw['ko'] == '처음부터 다시 씻어요, 그 손은 더 이상 깨끗하지 않아요'
    sw['ko'] = '처음부터 다시 씻을게요, 이 손은 더 이상 깨끗하지 않아요'
    assert sw['why'] == '오염이 생기면 지름길 없이 처음부터 다시 시작해요. 기관 정책을 따르되, 서두르는 동료에게도 같은 기준으로 말해요.'
    sw['why'] = '오염이 생기면 지름길 없이 처음부터 다시 시작해요. 서두르는 동료가 그냥 하라고 해도 기관 정책대로 같은 기준을 지켜요.'
    NOTE.append({'kind': 'nuance swap', 'situation': T7, 'field': 'options·answer·before·notes(키)·ko·why',
                 'why': '새 persona(서두르는 동료)와 같은 이름의 swap 상대가 장면에서는 오염된 쪽 — 보기를 학습자 자신의 손(1인칭)으로, 노트 뜻은 그대로'})

# 나머지 — 읽고 그대로 둔 곳(새 역할과 맞음). 바뀌면 다시 읽도록 고정
nu = {si: sit(doc, si, t)['nuance'] for si, t in [(0, T0), (1, T1), (2, T2), (3, T3), (4, T4), (9, T9), (11, T11), (12, T12),
                                                    (14, T14), (15, T15), (16, T16), (17, T17), (19, T19), (20, T20)]}
assert nu[0][0]['cue'].startswith("New nurse:") and nu[0][2]['who'] == '간호사 → 신규 간호사 · 손씻기 순서를 물을 때'
assert nu[1][0]['cue'].startswith("Colleague: 'Oops, I grabbed the outer front") and nu[1][2]['who'].startswith('간호사 → 신규 간호사')
assert nu[2][0]['cue'].startswith('Colleague, fingers still inside the cuff') and nu[2][2]['who'] == '간호사 → 신규 간호사 · 첫 장갑을 끼운 뒤'
assert nu[3][0]['cue'].startswith("Colleague: 'My hands are still wet") and nu[3][2]['who'] == '간호사 → 신규 간호사 · 손을 말리는 방향'
assert nu[4][0]['cue'].startswith('Colleague at the locker:') and nu[4][2]['who'] == '간호사 → 동료 · 탈의실에서 스크럽 전'
assert '이중 장갑은 수술 종류와 관계없이 권장되고' in nu[9][0]['why']  # 9 — 새 goals(이중 장갑 기본)와 이미 맞음
assert nu[11][0]['cue'].startswith('Colleague, not yet gowned:') and nu[11][2]['who'].startswith('간호사 → 동료')
assert nu[12][0]['cue'] == "Colleague at the locker: 'I've got a small cut on my hand, what should I do?'"  # 새 persona와 같은 구도
assert nu[12][0]['scale'][1] == 'You can probably scrub in with it covered.'  # 덮으면 된다는 말을 틀린 보기로 가르침 — 새 12.2와 같은 방향
assert nu[15][0]['cue'] == 'Mid-case, you feel your glove tear against the retractor.' and nu[15][2]['who'] == '간호사 → 순회간호사 · 장갑이 찢어진 직후'
assert nu[16][0]['cue'] == 'Blood just splashed into your eye mid-case.' and nu[16][2]['who'] == '간호사 → 순회간호사 · 눈에 혈액이 튄 직후'
assert nu[17][0]['cue'] == 'At the field, a contaminated needle pricks your finger.' and nu[17][2]['who'] == '간호사 → 순회간호사 · 바늘에 찔린 직후'
assert nu[19][2]['who'] == '간호사 → 순회간호사 · 응급 개복'
assert nu[20][2]['who'] == '간호사 → 가운을 입지 않은 이송 직원 · 테이블에 다가올 때'

# ── 5. 남은 옛 문장·옛 주장 확인 ─────
check(doc, OLD)
raw = yaml.safe_dump(doc, allow_unicode=True, width=10000)
for bad in ['bleeding it out', 'reglove closed', 'hand me the blade', 'pull the source', 'source labs', 'Cover it,', '공여', '짜내',
            'you can come back in', "you're back in", 'blade in hand', '덮으시거나', '피를 짜', '선택지 제시',
            '폐쇄식 재착용', '호출과 준비', '메스날을 달라', '메스날을 받', '메스날을 건네']:
    assert bad not in raw, bad
# '폐쇄식으로 다시'는 새 6.2 why의 「폐쇄식으로 다시 끼지 않고」(부정) 한 곳에만 — 옛 6.2·13.2 ko·why와 w-reglove exKo는 없어짐
assert raw.count('폐쇄식으로 다시') == 1 and '폐쇄식으로 다시 끼지 않고' in s62['why'], raw.count('폐쇄식으로 다시')
assert '폐쇄식' not in s132['why'] + s132['ko'] + ''.join(s132['distractorsKo'])
for si in range(len(doc['situations'])):  # 메스날은 w-blade의 ko에만 남는다(문장·order에는 없음)
    assert '메스날' not in yaml.safe_dump(doc['situations'][si], allow_unicode=True, width=10000), si
assert 'those labs' not in yaml.safe_dump(sit(doc, 17, T17), allow_unicode=True, width=10000)  # 16의 those labs는 정당
for se_en in KPS:  # 바꾸지 않는 keyPhrase en 56문장이 모두 그대로 문장에 있다
    if se_en in KP:
        continue
    assert any(se['en'] == se_en for s in doc['situations'] for se in s['sentences']), se_en
for si in range(len(doc['situations'])):
    ws = {w for se in doc['situations'][si]['sentences'] for w in se['words']}
    assert len(ws) >= 8, (si, len(ws))  # V3
    for n in doc['situations'][si]['nuance']:
        assert set(n['words']) <= ws, (si, n['kind'], n['words'])  # V15
pos = collections.Counter(blank_pos(se) for s in doc['situations'] for se in s['sentences'])
assert pos == BASE_POS == collections.Counter({0: 26, 1: 27, 2: 26, 3: 26}), (pos, BASE_POS)  # 빈칸 정답 칸 분포 그대로
sl = collections.Counter(n['answerAt'] for s in doc['situations'] for n in s['nuance'] if n['kind'] == 'slider')
assert sl == BASE_SLIDER, (sl, BASE_SLIDER)  # slider 정답 칸 분포 그대로
slider_longest = sum(1 for s in doc['situations'] for n in s['nuance'] if n['kind'] == 'slider'
                     and len(n['scale'][n['answerAt']]) >= max(len(x) for x in n['scale']) and len({len(x) for x in n['scale']}) > 1)
print('  slider 정답이 가장 긴 보기:', slider_longest, '/', sum(sl.values()))
assert slider_longest / sum(sl.values()) <= 0.7  # W20
ko_only = collections.Counter()
for s in doc['situations']:
    for se in s['sentences']:
        mine = verify_lesson_content._ko_stems(se['ko'])
        for dk in se['distractorsKo']:
            for st in verify_lesson_content._ko_stems(dk) - mine:
                ko_only[st] += 1
print('  오답 전용 어간 상위:', ko_only.most_common(8))
for st, c in ko_only.items():  # W19 — 오답에만 나오는 어간 주제당 5회(의문사·숫자 7회)
    assert c <= (7 if verify_lesson_content._KO_QUESTION_OR_NUMBER.match(st) else 5), (st, c)
decoys = collections.Counter(se['decoy'].strip().lower() for s in doc['situations'] for se in s['sentences'])
assert max(decoys.values()) <= 3, decoys.most_common(3)  # W18 decoy
bw = collections.Counter(o['en'].strip().lower() for s in doc['situations'] for se in s['sentences']
                         for o in se['blank']['options'] if o['en'] != se['blank']['answer'])
assert max(bw.values()) <= 3, bw.most_common(3)  # W18 빈칸 오답
assert not set(bw) & verify_lesson_content.NEGATING_BLANKS  # W21

# 상황 17 — 새 17.1·17.3과 기존 17.4가 같은 연습으로 되풀이되지 않는지(blank 정답·decoy·오답)
s17 = sit(doc, 17, T17)['sentences']
assert len({s17[i]['blank']['answer'] for i in (1, 3, 4)}) == 3
assert len({s17[i]['decoy'] for i in (1, 3, 4)}) == 3
for i in (1, 3):
    assert not set(s17[i]['distractorsKo']) & set(s17[4]['distractorsKo'])
    assert not {o['en'] for o in s17[i]['blank']['options']} & {o['en'] for o in s17[4]['blank']['options']}
print('  17.1·17.3·17.4 blank:', [(s17[i]['blank']['answer'], [o['en'] for o in s17[i]['blank']['options']]) for i in (1, 3, 4)])
print('  17.1·17.3·17.4 decoy:', [s17[i]['decoy'] for i in (1, 3, 4)])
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
    if source == S91:  # §9-1 값은 검토 A 문서에서 그대로 옮겼는지(문자열마다)
        for v in (new if isinstance(new, list) else [new]):
            if isinstance(old, list) and v in old:
                continue  # goals 목록에서 바꾸지 않는 줄은 정본 그대로
            assert v in REVIEW_A, (si, field, v)
    SEED.append({'situation': si, 'title': cs['title'], 'field': field, 'old': old, 'new': new, 'source': source})


# (나) tagline만 — persona 그대로
seed(0, 'tagline', "I've never seen a full surgical scrub—can you walk me through it?")
seed(4, 'tagline', 'Do I really have to take my ring off before I scrub?')
seed(11, 'tagline', 'Oh no, I think I reached over the field before I was gloved—what do I do?')
seed(20, 'tagline', 'Sorry, I just need to drop this off by the table—is that okay?')
# (가) 1 — 상대는 가운을 입는 스크럽테크, 학습자는 순회간호사로 돕는 쪽. personality '침착하고 협조적'은 입는 쪽에도 맞아 그대로
seed(1, 'persona.sub', '스크럽테크')
seed(1, 'persona.speakingStyle', '동작을 하나씩 확인받는다')
seed(1, 'tagline', "I'm scrubbed and dry—can you help me into my gown?")
seed(1, 'brief', '순회간호사로서 스크럽 동료가 가운을 무균으로 입도록 도우세요.')
seed(1, 'goals', ['가운의 안쪽만 잡도록 안내한다', '뒤를 묶어 앞쪽 무균을 지킨다'])
# (가) 2 — 상대는 신규 스크럽테크, 학습자가 안내. personality '꼼꼼하고 차분함' 그대로
seed(2, 'persona.sub', '신규 스크럽테크')
seed(2, 'persona.speakingStyle', '단계마다 묻는다')
seed(2, 'tagline', 'This is my first time closed gloving—can you talk me through it?')
seed(2, 'brief', '신규 동료가 closed gloving으로 장갑을 끼도록 단계마다 안내하세요.')
seed(2, 'goals', ['손이 소매 밖으로 나오지 않게 안내한다', 'closed gloving 순서를 정확히 짚어 준다'])
# (가) 3 — 상대는 신규 스크럽테크. speakingStyle '방향을 강조한다'는 가르치는 쪽(옛 역할) 묘사 → 제안. personality '원칙에 충실함'은 그대로
seed(3, 'persona.sub', '신규 스크럽테크')
seed(3, 'persona.speakingStyle', '방법을 하나씩 묻는다', PROP)
seed(3, 'tagline', 'How do I dry off without contaminating my hands?')
seed(3, 'brief', '동료가 무균 수건으로 손끝에서 팔꿈치 방향으로 말리도록 안내하세요.')
seed(3, 'goals', ['손끝에서 팔꿈치 방향으로만 말리게 한다', '수건 한 면당 한 손만 쓰게 한다'])
# (가) 5 — 상대는 이미 가운·장갑을 낀 스크럽테크(sub는 지금도 '스크럽테크' — 같은 값이라 뺌), 학습자는 장갑을 받는 쪽.
#  personality '손발이 잘 맞음' 그대로
assert CANON[5]['persona']['sub'] == '스크럽테크'
seed(5, 'persona.speakingStyle', '장갑을 벌려 잡고 기다린다')
seed(5, 'tagline', "I'm already gowned and gloved—hold your hand out and I'll glove you.")
seed(5, 'brief', '이미 무균인 동료에게 개방식으로 장갑을 끼워 달라고 하고 무균을 지키며 받으세요.')
seed(5, 'goals', ['장갑을 끼워 주는 동료에게 순서를 짚어 준다', '맨손이 동료의 멸균 장갑에 닿지 않게 한다'])
# (나) 6 — 상대 순회간호사
seed(6, 'persona.sub', '순회간호사')
seed(6, 'persona.personality', '침착하게 돕는다')
seed(6, 'persona.speakingStyle', '필요한 것을 묻는다')
seed(6, 'tagline', 'You stopped—is something wrong with your glove?')
# (나) 7 — 서두르는 동료. §9-1은 sub를 적지 않음('서두르는 동료'는 personality·speakingStyle로 그림) — sub '동료 간호사' 그대로
seed(7, 'persona.personality', '서두름')
seed(7, 'persona.speakingStyle', '지름길을 권한다')
seed(7, 'tagline', "You barely touched the faucet—can't you just keep going?")
# 9 — 이중 장갑 기본(F10, N7)
seed(9, 'brief', '손상 위험이 높은 수술에서 double gloving을 챙기세요.', '§9-1(약) — 「…double gloving 적용을 판단하세요」 → 「…double gloving을 챙기세요」')
assert '`…double gloving 적용을 판단하세요` → `…double gloving을 챙기세요`' in REVIEW_A
seed(9, 'goals', ['이중 장갑을 기본으로 하고, 위험이 큰 수술에서 빠뜨리지 않는다', CANON[9]['goals'][1]])
# (가) 12 — 상대는 손에 상처가 있는 스크럽테크. personality '신중하고 배려심 있음'은 들어가도 되는지 먼저 묻는 쪽에도 맞아 그대로
seed(12, 'persona.sub', '스크럽테크')
seed(12, 'persona.mood', 'worried')
seed(12, 'persona.speakingStyle', '들어가도 되는지 묻는다')
seed(12, 'tagline', "I've got a small cut on my hand—can I still scrub in?")
seed(12, 'brief', '손에 상처가 있는 동료가 스크럽에 들어갈지 규정과 담당자 판단으로 정하도록 도우세요.')
seed(12, 'goals', ['손 상처가 무균에 미치는 위험을 설명한다', '규정을 확인하고 담당자 판단으로 연결한다'])
# 14 — 새 14.0과 같은 문자열(수정 단계 S2 — 「가운 등이 멸균」 사실 오류 고침, 결정 2와 별개)
s140 = sit(doc, 14, T14)['sentences'][0]
assert s140['en'] == "This gown's too small to wrap fully, so let's regown before we go any further."
seed(14, 'tagline', s140['en'], 'BRIEF — 새 14.0과 같은 문자열(검토 A §5 S2 사실 고침)')
# (나) 15 — 상대 순회간호사. speakingStyle '지시를 명확히 내린다'는 지시하는 쪽(학습자) 묘사 → 제안
seed(15, 'persona.sub', '순회간호사')
seed(15, 'persona.personality', '침착하게 돕는다')
seed(15, 'persona.speakingStyle', '필요한 것을 짧게 묻는다', PROP)
seed(15, 'tagline', "Your glove's torn—what do you need from me?")
# (나) 16
seed(16, 'persona.sub', '순회간호사')
seed(16, 'persona.mood', 'neutral')
seed(16, 'persona.personality', '침착함')
seed(16, 'persona.speakingStyle', '다음 할 일을 묻는다')
seed(16, 'tagline', 'Did something just splash in your eye? What do you need?')
# (나) 17 — personality '통증에도 절차를 챙김'·speakingStyle '짧게 끊어 말한다'는 찔린 사람(옛 역할) 묘사 → 제안
seed(17, 'persona.sub', '순회간호사')
seed(17, 'persona.mood', 'neutral')
seed(17, 'persona.personality', '침착하게 돕는다', PROP)
seed(17, 'persona.speakingStyle', '할 일을 짧게 묻는다', PROP)
seed(17, 'tagline', 'Did you just get stuck? Tell me what you need.')
assert '오염 경위를 보고하고 후속 검사는 산업보건팀에 연결한다' in REVIEW_A
seed(17, 'goals', [CANON[17]['goals'][0], '오염 경위를 보고하고 후속 검사는 산업보건팀에 연결한다'], 'K5(§9-2)')
# (나) 19 — personality '압박에도 정확함'은 §9-1 값과 지금 값이 같아 뺌
assert CANON[19]['persona']['personality'] == '압박에도 정확함'
seed(19, 'persona.sub', '순회간호사')
seed(19, 'persona.speakingStyle', '짧게 묻는다')
seed(19, 'tagline', 'Crash open in two minutes—what do you need opened first?')

assert sorted({x['situation'] for x in SEED}) == [0, 1, 2, 3, 4, 5, 6, 7, 9, 11, 12, 14, 15, 16, 17, 19, 20]
assert all(x['field'] != 'title' for x in SEED)  # 상황 제목은 하나도 바꾸지 않음
assert all('—' not in x['new'] or ' — ' not in x['new'] for x in SEED if isinstance(x['new'], str))  # §9-1의 붙은 em dash 그대로
# persona.name·ageRange·gender는 건드리지 않음
assert not any(x['field'] in ('persona.name', 'persona.ageRange', 'persona.gender') for x in SEED)
with io.open(os.path.join(HERE, f'seed-{T}.yaml'), 'w', encoding='utf-8') as f:
    f.write('# or-scrub-gowning seed 변경 목록 — 메인 세션이 정본 nurse/topics/or.yaml(theme: or-scrub-gowning)에 적용한다.\n'
            '# situation은 0부터(정본의 이 주제 항목 순서), old는 지금 정본 값 그대로(kp_or-scrub-gowning.py가 대조), goals는 목록 전체.\n'
            "# 항목의 title·source는 참고용(적용에는 situation·field·old·new만 씀). source: '§9-1' = fix-or-scrub-gowning-A.md §9-1 값 ·\n"
            "#   '제안(§9-1에 없음)' = 지금 값이 옛 역할을 묘사해 새로 제안한 값 · 그 밖은 적힌 근거.\n"
            '# keyPhrases 7줄(같은 상황의 keyPhrases 목록에서 옛 → 새, 순서 그대로 — in-json과 같음):\n')
    for si, cs in enumerate(CANON):
        for o in cs['keyPhrases']:
            if o in KP:
                f.write(f'#   {si}: {o}  →  {KP[o]}\n')
    yaml.safe_dump(SEED, f, allow_unicode=True, sort_keys=False, width=10000)
print(f'  seed 파일: {len(SEED)}항목(제안 {sum(1 for x in SEED if x["source"] == PROP)}) + keyPhrases {len(KP)}줄')

# ── 7. 저작 입력 in-json — keyPhrases 7줄과 tagline·brief·goals(persona는 in-json에 없음). 서식(indent 1)은 json.dumps와 같음(확인) ─────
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
