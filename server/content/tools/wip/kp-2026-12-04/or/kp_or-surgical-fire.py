"""or-surgical-fire — keyPhrase 5문장 교체 + keyPhrase chunks 다시 자르기 9문장 + seed(persona·tagline·brief·goals) 변경에 맞춘 정리
(2026-12-04 OR 묶음 11 결정, '권고대로').
base-or-surgical-fire.yaml → or-surgical-fire.yaml (+ in-or-surgical-fire.json keyPhrases 5줄·tagline 20·brief·goals 16·18, changes 이어 적기,
seed-or-surgical-fire.yaml — 메인 세션이 정본에 적용할 seed 변경 목록)
근거: wip/icu-or-rest/or/fix-or-surgical-fire-A.md §9-1(seed)·§9-2(K1~K5)·§9-3(KP chunks)·§10, kp-2026-12-04/BRIEF.md 「or-surgical-fire」.
수정 단계에서 바뀐 값(16.3·16.4·12.3·order 16 줄 2·3·context 18 등)을 기준으로 한다 — 검토 A의 옛 값이 아니라 지금 base.
새 seed(정본은 메인 세션 몫, 선택 A): persona.sub를 뉘앙스 카드의 청자로 — 집도의 2·3·12·14, 스크럽테크 0·4·5·8·11·13·17·19,
순회간호사 7·9·15. tagline 0~9·11~20(10은 그대로), 16·18 brief·goals, 16 mood. 상황 제목은 그대로.
메인 세션 덧붙임(검토 B를 거치지 않은 수정 단계 값): 3.3·18.1·18.3 오답 하나씩."""
import io, json, os, re, sys, collections
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch11-506e72/server/content/tools'
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, TOOLS)
import kp_common
from kp_common import *  # noqa
import verify_lesson_content
from verify_lesson_content import min_chunks_for, meaningful_chunks, dangling_chunks
assert verify_lesson_content.__file__.startswith(TOOLS + '/'), verify_lesson_content.__file__
assert kp_common.__file__.startswith(os.path.dirname(HERE) + '/'), kp_common.__file__
assert kp_common.MARK == 'keyPhrase 교체(2026-12-04 사용자 결정, 묶음 11)', kp_common.MARK

T = 'or-surgical-fire'
doc = load(os.path.join(HERE, f'base-{T}.yaml'))
CANON = [s for s in load(os.path.join(TOOLS, '..', 'nurse', 'topics', 'or.yaml')) if s.get('theme') == T]  # 정본 — 읽기만
REVIEW_A = io.open(os.path.join(TOOLS, 'wip', 'icu-or-rest', 'or', f'fix-{T}-A.md'), encoding='utf-8').read()
BRIEF = io.open(os.path.join(os.path.dirname(HERE), 'BRIEF.md'), encoding='utf-8').read()
SRC = BRIEF + REVIEW_A
assert len(CANON) == 21 and [s['title'] for s in CANON] == [s['title'] for s in doc['situations']]
CH = []
NOTE = []  # v45·v46 필드(order·nuance·decoy·blank·distractorsKo) 고침과 확인 — changes 목록 대상이 아님(V16은 v44만 봄)
OLD = []
KP = {}    # 옛 keyPhrase → 새 keyPhrase (in-json·_verify와 같은 값)

# seed가 바뀌어 새로 생긴 어긋남을 고치는 것 — 메인 세션이 '그대로 두기'를 고르면 해당 값을 False로(_diff의 같은 이름도 함께)
FIX = {
    'goal16': True,     # 상황 16 문장 goal 1↔2 — 새 goals(1 알린다 · 2 식염수 준비·처치 돕기)에 맞춤(안내 대화가 goal 순서로 걸음)
    'order2_l2': True,  # order 2 줄 2 'Blot any of that up…' — 집도의에게 명령형 → 청유(ko는 이미 「기다립시다」)
    'order8_l4': True,  # order 8 줄 4 '…before I start' — 소작을 시작하는 사람은 집도의(새 tagline)
    'order19_l1': True,  # order 19 줄 1 — 새 tagline을 되풀이만 함 → 팀 전체에 알리는 응답으로
    'swap14': True,     # swap 14 오답 '…with the surgeon later' — 상대(집도의)를 그 앞에서 3인칭으로
    'blank2_1': True,   # 2.1 빈칸 오답 'surgeon' — '…the surgeon recommends'가 상대(집도의)를 3인칭으로
}

BLANK_POS = lambda se: [o['en'] for o in se['blank']['options']].index(se['blank']['answer'])  # noqa: E731
BASE_POS = collections.Counter(BLANK_POS(se) for s in doc['situations'] for se in s['sentences'])
BASE_SLIDER = collections.Counter(n['answerAt'] for s in doc['situations'] for n in s['nuance'] if n['kind'] == 'slider')
BASE_SWAP = collections.Counter(n['options'].index(n['answer']) for s in doc['situations'] for n in s['nuance'] if n['kind'] == 'swap')
BASE_CTX = collections.Counter(tuple(sc['ok'] for sc in n['scenes']) for s in doc['situations'] for n in s['nuance'] if n['kind'] == 'context')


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
    return BLANK_POS(s)


def blank_in_one_chunk(s):
    """빈칸 정답이 조각 하나 안에 낱말 경계로 들어 있는지(조각 경계를 가로지르지 않는지)."""
    a = s['blank']['answer']
    return any(verify_lesson_content.count_word_occurrences(c, a) == 1 for c in s['chunks'])


def register(ko):
    """정답 ko의 격식 — 합쇼체(…니다/…니까, 청유 …ㅂ시다)면 'hapsyo', 아니면 해요체."""
    return 'hapsyo' if re.search(r'(니다|니까|시다)[.?!]*$', ko.strip()) else 'haeyo'


def check_dko(ko, dks, persona_words=()):
    """오답 뜻 둘 — V20 길이, 같은 격식, 오답 전용 표지 금지, 상대를 3인칭으로 부르지 않기."""
    assert len(dks) == 2 and len(set(dks)) == 2 and ko not in dks, dks
    a = klen(ko)
    for x in dks:
        b = klen(x)
        assert max(a, b) / min(a, b) <= 1.25 or abs(a - b) <= 3, (ko, x, a, b)  # V20
        assert '려고' not in x, x                              # 오답에만 나오는 표지 금지(BRIEF)
        assert not re.search('답니다|랍니다', x), x
        assert '절반' not in x and not re.search(r'[가-힣]만[ .?!,]', x), x  # ~만·절반
        assert ' 뒤' not in x and ' 후' not in x and '먼저' not in x, x       # 앞 단계 표지(본보기와 같음)
        assert register(x) == register(ko), ('격식이 다름', ko, x)              # 해요체·합쇼체를 정답과 같게
        if register(ko) == 'haeyo':
            assert x.rstrip('.?!').endswith('요'), x
        for p in persona_words:
            assert p not in x, ('상대를 3인칭으로', x)
    assert min(klen(x) for x in dks) <= a, ('오답 하나는 정답 길이 이하', ko)


def wrong_sentences(chunks, decoy):
    """decoy를 조각 자리 하나에 바꿔 넣어 만든 조립문들(구두점 자리는 빼고)."""
    return [join_chunks(chunks[:i] + [decoy] + chunks[i + 1:]) for i, c in enumerate(chunks) if c not in ('.', '?', '!')]


def check_new(s, pos, slot, persona_words):
    assert len(re.findall(r'(?<![\w-])' + re.escape(s['blank']['answer']) + r'(?![\w-])', s['en'])) == 1, s['en']
    assert s['blank']['answer'] in [o['en'] for o in s['blank']['options']]
    assert blank_pos(s) == pos, (s['en'], blank_pos(s), pos)
    assert blank_in_one_chunk(s), (s['en'], s['blank']['answer'], s['chunks'])
    assert s['decoy'] not in s['chunks'] and s['decoy'] not in s['en'], s['decoy']
    check_dko(s['ko'], s['distractorsKo'], persona_words)
    assert len(s['tag']) <= 10, s['tag']
    assert s['icon'] in verify_lesson_content.NB_ICONS, s['icon']
    assert meaningful_chunks(s['chunks']) >= min_chunks_for(s['en']), (s['en'], s['chunks'])
    assert not dangling_chunks(s['chunks']), s['chunks']
    for w in s['words']:
        assert w in {x['id'] for x in doc['words']}, w
        assert verify_lesson_content.word_appears(s['en'], word(doc, w)['en']), (w, s['en'])
    assert s['en'] not in wrong_sentences(s['chunks'], s['decoy'])
    # decoy가 새 조각 하나(slot)와 같은 자리·같은 모양 — 그 자리에 끼운 틀린 조립문을 note로 남긴다(메인 세션 판정 대상)
    assert slot in s['chunks'], (slot, s['chunks'])
    wrong = join_chunks([s['decoy'] if c == slot else c for c in s['chunks']])
    NOTE.append({'kind': 'sentence(new)', 'en': s['en'], 'decoy': s['decoy'], 'slot': slot, 'wrong': wrong,
                 'blank': f"{s['blank']['answer']} @{pos} {[o['en'] for o in s['blank']['options']]}"})


def drop_word(wid, why):
    remove_word(doc, wid)
    CH.append({'kind': 'word-remove', 'id': wid, 'why': why})


def recut(si, title, index, en, old_chunks, chunks, extra=None, intended=None, slot=None):
    """en은 그대로 두고 chunks만 구 경계로 다시 자른다(필요하면 decoy도 새 조각 자리에 맞춘다).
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
            # base decoy가 새 조각 어느 자리에도 같은 모양으로 맞지 않는 경우 — base decoy 낱말로 읽히던 틀린 조립문에 가장 가깝게
            want, base_wrong = intended
            assert not same and want in after and base_wrong in before, (title, index, before, after)
            same = [want + f' (base 조립문 {base_wrong!r}에 가장 가까움 — 새 조각에 주어+동사 조각이 없음)']
        assert same, (title, index, '새 decoy가 base의 틀린 조립문을 남기지 않음', before, after)
        NOTE.append({'kind': 'recut', 'index': f'{si}.{index}', 'decoy': f'{old_decoy!r} → {s["decoy"]!r}', 'wrong': same,
                     'blank': f"{s['blank']['answer']} @{pos}"})
    else:
        assert slot in s['chunks'], (title, index, slot, s['chunks'])
        wrong = join_chunks([s['decoy'] if c == slot else c for c in s['chunks']])
        NOTE.append({'kind': 'recut', 'index': f'{si}.{index}', 'decoy 그대로': s['decoy'], 'slot': slot, 'wrong': wrong,
                     'blank': f"{s['blank']['answer']} @{pos}"})
    return s


def order_line(si, title, li, old_en, new, why):
    od = sit(doc, si, title)['order']
    l = od['lines'][li]
    assert l['en'] == old_en, (title, li, l['en'])
    l.update(new)
    assert len(l['en'].split()) <= 15, l['en']
    assert l['icon'] in verify_lesson_content.NB_ICONS, l['icon']
    NOTE.append({'kind': 'order', 'situation': f'{si} {title}', 'line': li + 1, 'en': l['en'], 'ko': l['ko'], 'why': why})


def order_why(si, title, old, new, why):
    od = sit(doc, si, title)['order']
    assert od['why'] == old, (title, od['why'])
    od['why'] = new
    NOTE.append({'kind': 'order why', 'situation': f'{si} {title}', 'new': new, 'why': why})


def dko_set(si, title, index, en, j, old, new, why):
    """keyPhrase가 아닌(또는 en을 두는) 문장의 오답 뜻 하나를 옛 값 확인 뒤 바꾼다(메인 세션 덧붙임)."""
    s = sent(doc, si, title, index, en)
    assert s['distractorsKo'][j] == old, (title, index, s['distractorsKo'])
    s['distractorsKo'][j] = new
    check_dko(s['ko'], s['distractorsKo'])
    NOTE.append({'kind': 'distractorsKo', 'index': f'{si}.{index}', 'old': old, 'new': new, 'why': why})


TITLES = [s['title'] for s in doc['situations']]
T2, T3, T5, T6, T8, T9, T12, T13, T14 = (TITLES[i] for i in (2, 3, 5, 6, 8, 9, 12, 13, 14))
T16, T17, T18, T19, T20 = (TITLES[i] for i in (16, 17, 18, 19, 20))
assert (T16, T18, T20) == ('기도 화재 발생', '산소 공급 즉시 차단', '화재 후 기도 손상 평가')

# 저작 입력 in-json(정본과 같은 keyPhrases 63문장) — 재절단 문장이 keyPhrase인지 대조
JP = os.path.join(HERE, f'in-{T}.json')
JD = json.loads(io.open(JP, encoding='utf-8').read())
KPS = [k for s in CANON for k in s['keyPhrases']]  # 정본 기준(in-json은 다시 돌리면 새 값이라 정본으로 본다)
assert len(KPS) == 63 and len(set(KPS)) == 63
ANES = ('마취과',)  # 상대가 마취과 의사인 상황(16·18·20)의 오답에 넣지 않는 역할어

# ── 1. keyPhrase 문장 교체 5 (검토 A §9-2 K1~K5, BRIEF 값) ─────────────────────────────

# 1-1. K1 16.0 — 상대(마취과 의사) 앞에서 그 사람의 처치를 명령 → 무엇이 어디서 났는지 알리기
o = 'Airway fire — stop the gas and disconnect the circuit!'
OLD.append(o)
s160 = replace(doc, CH, 16, T16, 0, o, {
    'en': 'Airway fire — there are flames in the tube!',
    'ko': '기도 화재예요 — 튜브 안에 불꽃이 있어요!',
    'chunks': ['Airway fire', '— there are flames', 'in the tube', '!'],
    'words': ['w-airway', 'w-fire', 'w-flame', 'w-tube'],  # 넷 다 은행에 있음
    'tag': '화재 알림',  # 기도 화재(가스·회로 명령) → 알림
    'icon': 'fire',      # base 그대로
    'why': ('Airway fire로 무슨 일인지 먼저 외치고, there are flames in the tube로 불이 어디에 있는지 덧붙여요. '
            '무엇이 어디서 났는지 들으면 마취과 의사가 바로 처치로 넘어가요.'),
    # 'in the tube' 자리(전치사구) — "…flames in the circuit!"은 ko '튜브 안에'와 어긋남. 처치를 대신하는 조립이 아님
    'decoy': 'in the circuit',
    # 하나는 같은 모양·한 군데(들리는 flames → 연기 — 기도 화재를 알리는 말은 그대로라 알리기를 늦추지 않음),
    # 하나는 참인 사실(타는 튜브의 열이 기도까지 — 흡입 손상의 이유). 간호사가 환기·튜브를 정하는 말, 확인 없는 안심은 쓰지 않음
    'distractorsKo': ['기도 화재예요 — 튜브 안에 연기가 있어요!',
                      '튜브가 타면 열이 기도 안쪽까지 닿아요.'],
    # base 정답·자리 그대로(정답 칸 0번) — '___ fire — there are flames in the tube!'에 Drape·Gown·Hair는 튜브 안 불이 아님
    'blank': blank_at('Airway', ['Drape', 'Gown', 'Hair'], 0),
    '_moved': {wid: ("I'll call for help while you stop ventilation and disconnect the circuit!",
                     '선생님이 환기를 멈추고 회로를 분리하시는 동안 제가 도움을 부를게요!')
               for wid in ('w-stop', 'w-disconnect', 'w-circuit')},
}, ['en', 'ko', 'chunks', 'words'],
    'Airway fire — stop the gas and disconnect the circuit → Airway fire — there are flames in the tube!'
    '(상대가 마취과 의사 — 그 사람 앞에서 그 사람의 처치를 명령하지 않고 무엇이 어디서 났는지 알림; 검토 A K1); '
    '−w-stop·w-gas·w-disconnect·w-circuit 태그(16.3·18.x에 남음), +w-flame·w-tube')
check_new(s160, 0, 'in the tube', ANES)
KP[o] = s160['en']
s163 = sit(doc, 16, T16)['sentences'][3]
assert s163['en'] == "I'll call for help while you stop ventilation and disconnect the circuit!"
assert {'w-stop', 'w-disconnect', 'w-circuit'} <= set(s163['words'])  # 세 단어를 모두 씀(BRIEF)
for wid in ('w-stop', 'w-disconnect', 'w-circuit'):
    assert word(doc, wid)['example'] == s163['en'] and word(doc, wid)['exKo'] == s163['ko'], wid

# 1-2. K2 16.1 — [사실] 식염수는 수술 필드가 아니라 기도에(F3) + 튜브 제거는 마취과 몫 → 준비됐다고 알림
o = 'Remove the tube and flood the field with saline.'
OLD.append(o)
USE0 = collections.defaultdict(list)
for si, s in enumerate(doc['situations']):
    for i, se in enumerate(s['sentences']):
        for w in se['words']:
            USE0[w].append(f'{si}.{i}')
assert USE0['w-flood'] == ['16.1'], USE0['w-flood']  # 수정 단계에서 16.4도 바뀌어 16.1에만 남아 있었음
assert word(doc, 'w-flood')['example'] == o
drop_word('w-flood', '16.1 문장(…flood the field with saline)을 바꿔(K2) 어느 문장도 태그하지 않게 됨 — 16.4는 수정 단계에서 이미 바뀜'
                     "(swap 16 오답 보기 'Please remove the tube and flood the airway with saline.'에 낱말만 남음, 태그 아님)")
s161 = replace(doc, CH, 16, T16, 1, o, {
    'en': "Saline's ready for the airway once you remove the tube.",
    'ko': '튜브를 빼시면 바로 기도에 부을 생리식염수 준비됐어요.',
    'chunks': ["Saline's ready", 'for the airway', 'once', 'you remove the tube', '.'],
    'words': ['w-saline', 'w-airway', 'w-remove', 'w-tube'],
    'tag': '식염수 준비',     # 관 제거·세척 → 준비 알림
    'icon': 'handshake2',     # siren → 돕는 쪽(새 goals 2 「준비하고 돕는다」)
    'why': ("Saline's ready로 준비가 끝났다는 사실을 먼저 알리고, once you remove the tube로 튜브를 빼는 일은 마취과 의사의 몫으로 남겨요. "
            '기도 화재에서 생리식염수는 수술 필드가 아니라 기도에 부어요.'),
    # "Saline's ready" 자리를 살짝 바꾼 조각 — "Saline's warm for the airway…"는 ko '준비됐어요'와 어긋남.
    # 식염수를 기도 아닌 곳에 붓는 조립(for the field)·다른 처치 조립(Suction's ready)·튜브를 두는 조립은 피함
    'decoy': "Saline's warm",
    # 같은 틀에서 한 군데를 바꾸면 모두 처치 바꾸기(물·거즈·흡인), 시점 바꾸기(가스를 끄시면), 준비 늦추기(가져올게요)라
    # 안전하게 바꿀 세부가 없음 → 둘 다 참인 사실(식염수의 목적 · 튜브를 빼는 이유). 필드에 붓기·간호사가 튜브를 정하기는 쓰지 않음
    'distractorsKo': ['생리식염수는 기도에 남은 불씨를 끄고 열을 식혀요.',
                      '불붙은 튜브를 빼면 기도 안의 불길도 약해져요.'],
    # 정답 칸 1번(base 자리). base 정답 saline은 새 문장에서 Saline's(대문자·축약)라 낱말 경계로 맞지 않고, airway 자리는 오답이 곧
    # 식염수를 기도 아닌 곳에 붓는 말, once 자리는 before·after가 정답 둘 → 가르치는 말 remove로.
    # 'once you ___ the tube'에 label·trim·mark는 불붙은 튜브에 지금 할 일이 아님(튜브를 그대로 두는 tape·secure는 피함)
    'blank': blank_at('remove', ['label', 'trim', 'mark'], 1),
}, ['en', 'ko', 'chunks', 'words'],
    "Remove the tube and flood the field with saline → Saline's ready for the airway once you remove the tube."
    '(식염수는 필드가 아니라 기도에, 튜브 제거는 마취과 몫; 검토 A K2); −w-flood(은행에서 지움)·w-field 태그(3.2 등에 남음), +w-airway')
check_new(s161, 1, "Saline's ready", ANES)
KP[o] = s161['en']

# 1-3. K3 16.2 — 기도 재확보는 마취과 몫, 'it'이 흐림 → 무엇이 필요한지 묻기
o = "Re-establish the airway once it's out."
OLD.append(o)
s162 = replace(doc, CH, 16, T16, 2, o, {
    'en': 'What do you need to re-establish the airway?',
    'ko': '기도를 다시 확보하는 데 무엇이 필요하세요?',
    'chunks': ['What', 'do you need', 'to re-establish the airway', '?'],
    'words': ['w-reestablish', 'w-airway'],
    'tag': '필요 묻기',  # 기도 재확보 → 돕기 위해 묻기
    'icon': 'speech',    # gear → 묻는 말
    'why': ('What do you need…?로 열린 질문을 해서 무엇이 필요한지는 마취과 의사가 말하게 해요. '
            '기도를 어떻게 다시 확보할지는 마취과 의사가 정하고, 간호사는 필요한 것을 묻고 도와요.'),
    # 'do you need' 자리(조동사 + you + 동사) — "What did you use to re-establish the airway?"는 ko '필요하세요'와 어긋나고 지금 할 일이 아님
    'decoy': 'did you use',
    # 하나는 같은 모양·한 군데(들리는 What → 누가 — 묻는 질문 그대로, 기도 처치는 상대에게 남음),
    # 하나는 참인 사실(재확보 다음에 흡입 손상을 봄 — base 오답의 뜻을 해요체로). 간호사가 기도 방법을 정하는 말은 쓰지 않음
    'distractorsKo': ['기도를 다시 확보하는 데 누가 필요하세요?',
                      '기도를 다시 확보하면 흡입 손상도 살펴봐요.'],
    # base 정답·자리 그대로(정답 칸 2번). 'to re-establish the ___'에 valve·kit·incision은 다시 확보할 것이 아님
    # (base circuit·field는 'reconnect the circuit'·'re-establish the sterile field'로 읽힐 수 있어 바꿈, tray는 주제에서 이미 3번이라 W18)
    'blank': blank_at('airway', ['valve', 'kit', 'incision'], 2),
}, ['en', 'ko', 'chunks'],
    "Re-establish the airway once it's out → What do you need to re-establish the airway?"
    "(기도 재확보는 마취과 몫이라 명령 대신 필요한 것을 물음, 'it'이 흐림; 검토 A K3); words 그대로")
check_new(s162, 2, 'do you need', ANES)
KP[o] = s162['en']

# 1-4. K4 18.0 — swap 18 note와 정면으로 어긋남, 산소 차단은 마취과 몫, 'at the source'가 벽 밸브로 읽힘 → 환자 쪽 산소를 확인받기
o = 'Shut off the oxygen at the source immediately.'
OLD18 = o  # swap 18 오답 보기에 그대로 남는다(BRIEF: 이제 keyPhrase가 아니라 오답으로 둬도 됨) — check()의 olds에서 뺀다
s180 = replace(doc, CH, 18, T18, 0, o, {
    'en': 'Is the oxygen to the patient shut off?',
    'ko': '환자에게 가는 산소가 차단됐나요?',
    'chunks': ['Is the oxygen', 'to the patient', 'shut off', '?'],
    'words': ['w-oxygen', 'w-shut', 'w-off'],
    'tag': '산소 차단 확인',  # 산소 차단(명령) → 확인받기
    'icon': 'siren',          # base 그대로
    'why': ('Is … shut off?로 상태를 묻는 질문이라, 산소를 끊는 일은 마취과 의사가 하고 간호사는 확인받는 쪽이 돼요. '
            'to the patient로 먼저 끊을 것이 방의 가스 공급이 아니라 환자에게 가는 흐름임을 짚어요.'),
    # 'to the patient' 자리(전치사구) — 기구대로 가는 산소는 없어 ko와 어긋남. 'to the room'·'to the hallway'(방·구역 밸브)는
    # 벽 밸브를 먼저 잠그는 조립이 되어 피함
    'decoy': 'to the back table',
    # 하나는 같은 모양(들리는 Is … shut off? → 차단해 주실래요? — 묻는 꼴이고 차단은 상대가 함), 하나는 참인 사실(끊어도 산소가 잠시 남음 —
    # 안심이 아니라 주의). 벽 밸브(방 가스 공급), 확인 없는 안심, 간호사가 산소를 끄는 말, 다른 가스로 확인 대상 바꾸기는 쓰지 않음
    'distractorsKo': ['환자에게 가는 산소를 차단해 주실래요?',
                      '산소는 끊어도 잠시 남아 있어요.'],
    # 정답 칸 2번(base 자리). base 정답 source는 새 문장에 없음 → oxygen. 'Is the ___ to the patient shut off?'에
    # monitor·pager·phone은 환자에게 흘러가는 것이 아니라 정답이 하나로 남음(gas·air·nitrous는 정답으로도 맞고,
    # fluid·suction·warmer는 'IV fluid·suction to the patient'처럼 자연스러운 문장이 되어 피함)
    'blank': blank_at('oxygen', ['monitor', 'pager', 'phone'], 2),
}, ['en', 'ko', 'chunks', 'words'],
    'Shut off the oxygen at the source immediately → Is the oxygen to the patient shut off?'
    "(swap 18 note와 어긋남·산소 차단은 마취과 몫·at the source가 벽 밸브로 읽힘; 검토 A K4); −w-source(0.0·0.4·10.3·12.1·14.1에 남음)·"
    'w-immediately(17.0에 남음) 태그')
check_new(s180, 2, 'to the patient', ANES)
KP[o] = s180['en']

# 1-5. K5 20.2 — 삽관·이송은 마취과·의사가 판단 → 질문 꼴
o = 'We may need early intubation and ICU transfer.'
OLD.append(o)
s202 = replace(doc, CH, 20, T20, 2, o, {
    'en': 'Do we need early intubation and ICU transfer?',
    'ko': '조기 삽관과 중환자실 이송이 필요할까요?',
    'chunks': ['Do we need', 'early intubation', 'and ICU transfer', '?'],
    'words': ['w-early', 'w-intubation', 'w-icu', 'w-transfer'],
    'tag': '조치 질문',  # 조치 전망 → 묻기
    'icon': 'hospital',  # base 그대로
    'why': ('Do we need…?로 묻는 꼴이라 조기 삽관과 중환자실 이송은 평가를 본 마취과 의사가 정하게 남겨요. '
            'early는 기도가 붓기 전에 판단해야 한다는 시점을 짚어요.'),
    # base 그대로 — 'and ICU transfer' 자리(and + 명사구), "…early intubation and clinic visit?"은 ko '중환자실 이송'과 어긋남
    'decoy': 'and clinic visit',
    # 하나는 같은 모양·한 군데(들리는 transfer → 협진 — 묻는 질문 그대로, 결정은 상대에게), 하나는 참인 사실(base 오답의 뜻을 해요체로).
    # 간호사가 삽관·이송을 정하는 말, 필요 없다는 안심, 시점을 늦추는 말은 쓰지 않음
    'distractorsKo': ['조기 삽관과 중환자실 협진이 필요할까요?',
                      '삽관 여부는 기도 상태를 보고 정해요.'],
    # base 정답·선택지·자리 그대로(정답 칸 2번, lab·clinic·lobby) — 문장이 질문 꼴로만 바뀌어 base 선택지가 그대로 맞음
    # (ward·rehab은 'ward transfer'처럼 실제로 쓰는 말이라 정답이 둘이 될 수 있어 쓰지 않음)
    'blank': blank_at('ICU', ['lab', 'clinic', 'lobby'], 2),
}, ['en', 'ko', 'chunks'],
    'We may need early intubation and ICU transfer → Do we need early intubation and ICU transfer?'
    '(삽관·이송은 마취과·의사가 판단 — 질문 꼴로; 검토 A K5); words 그대로')
check_new(s202, 2, 'and ICU transfer', ANES)
KP[o] = s202['en']

assert len(KP) == 5
# 새 5문장의 en·ko·chunks·words는 BRIEF·검토 A §9-2 값 그대로(옮겨 적다 틀리지 않게)
for s in (s160, s161, s162, s180, s202):
    assert s['en'] in BRIEF and s['ko'] in BRIEF, s['en']
    assert json.dumps(s['chunks'], ensure_ascii=False) in BRIEF, s['chunks']
    assert ', '.join(s['words']) in BRIEF, s['words']
# 예문 연쇄(BRIEF): w-remove → 새 16.1, w-reestablish → 새 16.2, w-shut·w-off → 새 18.0, 네 단어 → 새 20.2, w-stop·w-disconnect·w-circuit → 16.3
for wid, s in [('w-remove', s161), ('w-reestablish', s162), ('w-shut', s180), ('w-off', s180),
               ('w-early', s202), ('w-intubation', s202), ('w-icu', s202), ('w-transfer', s202)]:
    assert word(doc, wid)['example'] == s['en'] and word(doc, wid)['exKo'] == s['ko'], wid
# 은행에서 빠지지 않는 단어 — 옛 문장에서 태그가 빠진 단어가 다른 문장에 남는지 직접 셈(수정 단계 뒤)
USE = collections.defaultdict(list)
for si, s in enumerate(doc['situations']):
    for i, se in enumerate(s['sentences']):
        for w in se['words']:
            USE[w].append(f'{si}.{i}')
REMAIN = {w: USE[w] for w in ('w-source', 'w-immediately', 'w-stop', 'w-gas', 'w-disconnect', 'w-circuit', 'w-field', 'w-flame', 'w-tube')}
assert REMAIN == {'w-source': ['0.0', '0.4', '10.3', '12.1', '14.1'], 'w-immediately': ['17.0'], 'w-stop': ['16.3'],
                  'w-gas': ['18.2', '18.3', '18.4'], 'w-disconnect': ['16.3'], 'w-circuit': ['16.3'],
                  'w-field': ['3.2', '10.4', '12.4', '15.4', '19.3'], 'w-flame': ['16.0', '17.0', '17.3'],
                  'w-tube': ['9.0', '16.0', '16.1', '16.4']}, REMAIN
for wid in REMAIN:  # 예문이 그 단어를 태그한 문장 가운데 하나
    assert word(doc, wid)['example'] in {se['en'] for s in doc['situations'] for se in s['sentences'] if wid in se['words']}, wid
assert 'w-flood' not in {w['id'] for w in doc['words']}

# ── 2. 상황 16 문장 goal — 새 goals(1 「기도 화재를 즉시 알린다」 · 2 「생리식염수를 준비하고 마취과 의사의 기도 처치를 돕는다」)에 맞춤 ─────
# 옛 goals(1 대응 · 2 환기 중단·회로 분리 수행)로 매긴 태그가 새 goals와 거꾸로다(16.0 알림이 2, 16.1 식염수 준비가 1).
# 앱의 안내 대화(guidedTarget)는 goal 순서로 문장을 걸으므로 그대로 두면 「식염수 준비 → … → 알림」 순서가 된다.
# 고친 뒤: goal 1 = 16.0 알림·16.3 도움 요청, goal 2 = 16.1 식염수 준비·16.2 필요 묻기·16.4 조각 점검.
s16 = sit(doc, 16, T16)['sentences']
assert [x['goal'] for x in s16] == [2, 1, 1, 2, 1], [x['goal'] for x in s16]
if FIX['goal16']:
    for i, g in enumerate([1, 2, 2, 1, 2]):
        s16[i]['goal'] = g
        CH.append({'kind': 'sentence', 'situation': T16, 'index': i, 'fields': ['goal'],
                   'why': 'seed goals 16을 「알린다 · 식염수 준비·처치 돕기」로 바꿈(검토 A §9-1) — 문장 goal을 새 목표에 맞춤(알림·도움 요청 1, 준비·묻기·점검 2)'})
# 상황 18 — 새 goals(1 산소 차단 여부를 확인받는다 · 2 타는 드레이프를 치워 확산을 막는다)와 이미 맞음: 18.0·18.2·18.4 확인 1, 18.1 원리·18.3 드레이프 2
assert [x['goal'] for x in sit(doc, 18, T18)['sentences']] == [1, 2, 1, 2, 1]

# ── 3. 바뀐 문장에 걸린 order 연쇄 ─────────────────────────────

# order 16 — 줄 1은 새 16.0(알림), 줄 2는 새 16.1(줄 1의 튜브를 that tube로 가리킴 — 'Meanwhile'은 줄 1이 처치가 아닌 알림이 되어 가리킬 것이 없음)
od16 = sit(doc, 16, T16)['order']
order_line(16, T16, 0, 'Airway fire! Anesthesia, stop the gas and disconnect the circuit!',
           {'en': s160['en'], 'ko': '기도 화재예요 — 튜브 안에 불꽃이 있어요'},
           'K1 — 마취과 의사에게 처치를 명령하던 줄을 새 16.0(알림)으로')
order_line(16, T16, 1, "Meanwhile, I'll have saline ready for the airway as the tube comes out.",
           {'en': "Saline's ready for the airway once you remove that tube.", 'ko': '그 튜브를 빼시면 바로 기도에 부을 생리식염수 준비됐어요'},
           "K2 — 수정 단계에서 이미 기도 쪽 식염수. 새 16.1과 같은 말로, 줄 1의 튜브를 that tube로 이음(Meanwhile은 가리킬 처치가 없어짐)")
# 줄 3은 비인칭 서술(수정 단계에서 it → the fire) — 새 16.2(필요한 것을 묻기)와 어긋나지 않음, 그대로
assert od16['lines'][2]['en'] == 'Once the fire is out, the airway has to be re-established.'
assert od16['lines'][3]['en'] == 'With the airway secured, we assess for inhalation injury.'
order_why(16, T16,
          '불을 알리고 가스를 멈추는 일이 먼저고, 회로를 분리하고 관을 빼는 동안 기도에 쓸 식염수를 준비해 두며, 불이 꺼진 뒤 기도 재확보, 그다음 흡입 손상 평가로 닫아요.',
          '튜브 안의 불을 먼저 알리고, 그 튜브를 빼시면 바로 기도에 부을 식염수가 준비됐다고 말하며, 불이 꺼진 뒤 기도 재확보, 그다음 흡입 손상 평가로 닫아요.',
          'K1·K2 — 간호사가 가스·회로를 다루는 흐름이 아니라 알리고 준비를 말하는 흐름으로')

# order 18 — 줄 1은 새 18.0(새 tagline 'Flames under the drapes near the patient's face!'에 대한 응답), 줄 2 'Once it's shut, …'는 그대로 이어짐
od18 = sit(doc, 18, T18)['order']
order_line(18, T18, 0, 'Anesthesia, cut the oxygen — shut off the source now!',
           {'en': s180['en'], 'ko': '환자에게 가는 산소가 차단됐나요?'},
           'K4 — 명령이고 the source가 벽 밸브로 읽히던 줄을 새 18.0(확인 질문)으로')
assert [l['en'] for l in od18['lines'][1:]] == ["Once it's shut, confirm the gas is off out loud.",
                                                 'Once we hear that, we know the fire has lost its extra oxygen.',
                                                 "Let's make sure it stays off before we go further."]
order_why(18, T18,
          '산소를 끊는 일이 먼저고, 끊었으면 소리 내어 확인하고, 확인된 뒤에야 화재가 산화제를 잃었다고 보고, 그 상태가 유지되는지 보며 다음 단계로 가요.',
          '환자에게 가는 산소가 차단됐는지 먼저 묻고, 닫혔으면 가스가 꺼졌다고 소리 내어 확인받고, 그 말을 들은 뒤에야 화재가 산화제를 잃었다고 보고, 그 상태가 유지되는지 보며 다음 단계로 가요.',
          'K4 — 끊는 사람은 마취과 의사, 간호사는 묻고 확인받는 쪽')

# order 20 — 줄 3을 질문 꼴로(새 20.2), 줄 4 'Either way, …'는 질문 뒤에도 이어짐
od20 = sit(doc, 20, T20)['order']
order_line(20, T20, 2, 'If you see those, we may need early intubation and ICU transfer.',
           {'en': 'If you see those, do we need early intubation and ICU transfer?', 'ko': '그런 게 보이면 조기 삽관과 중환자실 이송이 필요할까요?',
            'note': '질문'},
           'K5 — 삽관·이송 전망을 말하던 줄을 묻는 꼴로(줄 이름 전망 → 질문)')
assert od20['lines'][3]['en'] == 'Either way, let\'s watch closely for any signs of swelling.'
order_why(20, T20,
          '평가를 시작하고, 볼 징후를 정하고, 징후가 있으면 삽관과 이송 가능성을 짚고, 어느 경우든 부종을 계속 지켜봐요.',
          '평가를 시작하고, 볼 징후를 정하고, 징후가 있으면 삽관과 이송이 필요한지 묻고, 어느 경우든 부종을 계속 지켜봐요.',
          'K5 — 가능성을 짚는 말에서 묻는 말로')

# ── 4. keyPhrase chunks 다시 자르기 9문장 (en 그대로) — 검토 A §9-3, BRIEF 목록 ─────
# decoy를 그대로 두는 문장: 지금 decoy가 새 조각 하나(slot)와 같은 자리·모양으로 남는다
recut(2, T2, 1, "Let's wait the full dry time the manufacturer recommends.",
      ["Let's wait", 'the full dry time', 'the manufacturer', 'recommends', '.'],
      ["Let's", 'wait', 'the full dry time', 'the manufacturer recommends', '.'],
      slot='the full dry time')
recut(9, T9, 1, 'Can we lower the oxygen before the laser fires?',
      ['Can we lower', 'the oxygen', 'before the laser', 'fires', '?'],
      ['Can we lower', 'the oxygen', 'before', 'the laser fires', '?'],
      slot='the oxygen')
#  13.0 'above the door'는 옛 조각 어디에도 꼭 맞지 않았는데(…'Surgery above the chest' 자리), 새 조각 'above the chest'와 같은 모양이 됨
recut(13, T13, 0, 'Surgery above the chest is higher fire risk.',
      ['Surgery above the chest', 'is higher', 'fire risk', '.'],
      ['Surgery', 'above the chest', 'is higher fire risk', '.'],
      slot='above the chest')
recut(17, T17, 2, "Cool the area with saline once the fire's out.",
      ['Cool the area', 'with saline', "once the fire's", 'out', '.'],
      ['Cool the area', 'with saline', 'once', "the fire's out", '.'],
      slot='with saline')
# decoy를 새 조각 모양으로 맞추는 문장 — base의 틀린 조립문을 그대로 남긴다(낱말은 base 그대로, 장면 밖 말로 넓히지 않음)
recut(5, T5, 0, "Let's confirm where the saline and extinguisher are.",
      ["Let's confirm", 'where the saline', 'and extinguisher are', '.'],
      ["Let's confirm", 'where the saline and extinguisher', 'are', '.'],
      {'decoy': 'where the stairs and extinguisher'})  # "Let's confirm where the stairs and extinguisher are." 그대로
recut(6, T6, 0, 'Airway cases carry a high fire risk with oxygen.',
      ['Airway cases', 'carry a high', 'fire risk', 'with oxygen', '.'],
      ['Airway cases', 'carry', 'a high fire risk', 'with oxygen', '.'],
      {'decoy': 'a long fire risk'})  # "Airway cases carry a long fire risk with oxygen." 그대로
recut(9, T9, 2, 'Everyone should wear the right eye protection.',
      ['Everyone should wear', 'the right', 'eye protection', '.'],
      ['Everyone', 'should wear', 'the right eye protection', '.'],
      {'decoy': 'the right room number'})  # "Everyone should wear the right room number." 그대로
recut(12, T12, 0, 'Announcing: cautery is going active now.',
      ['Announcing:', 'cautery is going', 'active now', '.'],
      ['Announcing:', 'cautery', 'is going active now', '.'],
      {'decoy': 'is going to the lobby'})  # "Announcing: cautery is going to the lobby." 그대로
#  5.1 'The wall clock knows'는 옛 조각 'Everyone should know' 자리(주어+동사)였는데 새 조각에는 주어+동사 조각이 없음 →
#  주어 자리 'Everyone'과 같은 모양으로(base 낱말 그대로, 장면 밖 말로 넓히지 않음)
recut(5, T5, 1, 'Everyone should know our fire response plan.',
      ['Everyone should know', 'our fire response', 'plan', '.'],
      ['Everyone', 'should know', 'our fire response plan', '.'],
      {'decoy': 'The wall clock'}, intended=('The wall clock should know our fire response plan.',
                                             'The wall clock knows our fire response plan.'))
assert sum(1 for c in CH if c['kind'] == 'sentence' and c['fields'] == ['chunks']) == 9
RECUT9 = [(2, 1), (5, 0), (5, 1), (6, 0), (9, 1), (9, 2), (12, 0), (13, 0), (17, 2)]
for si, i in RECUT9:
    c = doc['situations'][si]['sentences'][i]['chunks']
    assert json.dumps(c, ensure_ascii=False) in BRIEF, (si, i, c)  # 재절단 chunks도 BRIEF 값 그대로

# ── 5. 메인 세션 덧붙임 — 수정 단계(검토 B 밖)의 오답 셋 ─────
dko_set(3, T3, 3, "I'll holster the Bovie every time I set it down.", 1,
        '보비 출력은 집도의가 말하는 대로 맞출게요.', '보비 출력은 말씀하시는 대로 맞출게요.',
        '상황 3의 상대가 집도의가 되어 그 사람 앞에서 3인칭이 됨 — 역할어를 빼고 「말씀하시는 대로」(정답 「홀스터에 넣을게요」와 뜻이 다름)')
dko_set(18, T18, 1, 'Cutting the oxidizer starves the fire.', 0,
        '산화제는 불이 타는 데 꼭 필요한 공기 속 성분입니다.', '산화제는 불이 붙는 데 필요한 세 요소 가운데 하나입니다.',
        '같은 문장의 다른 오답(아산화질소)과 맞지 않던 「공기 속 성분」을 사실인 화재 삼각 문장으로 — 정답과 같은 합쇼체')
dko_set(18, T18, 3, "While you shut off the gas, I'll pull the burning drapes away!", 0,
        '가스를 차단하면 튜브 안으로 들어가던 가스 흐름이 끊겨요.', '가스를 차단하면 환자 쪽으로 가던 가스 흐름이 끊겨요.',
        '상황 18은 드레이프 아래 얼굴 가까이의 불이라 삽관 여부가 분명하지 않음 — 새 18.0(환자에게 가는 산소)과 맞춤')

# ── 6. seed가 바뀌는 20상황(10을 뺀 전부) — nuance·order·why·오답을 전부 읽은 결과 ─────
# 6-1. 고친 곳(FIX 깃발)
if FIX['order2_l2']:
    # 상황 2 — 새 persona는 드레이프를 서두르는 집도의. 줄 2 'Blot any of that up'은 스크럽이 집도의에게 명령하는 꼴인데 ko는 이미 청유
    order_line(2, T2, 1, 'Blot any of that up, then wait the full dry time.',
               {'en': "Let's blot any of that up, then wait the full dry time."},
               "새 상대(집도의)에게 명령형 — ko 「고인 건 닦아 내고, …기다립시다」와 같은 청유로(Let's)")
    assert sit(doc, 2, T2)['order']['lines'][1]['ko'] == '고인 건 닦아 내고, 건조 시간을 온전히 기다립시다'
if FIX['order8_l4']:
    # 상황 8 — 새 tagline 'Surgeon's ready to start cautery — are we good to go?'에서 소작을 시작하는 사람은 집도의.
    #  줄 4 'I'll wait to hear that before I start.'는 학습자(순회)가 시작하는 말 — 역할이 거꾸로
    order_line(8, T8, 3, "I'll wait to hear that before I start.",
               {'en': "We'll wait to hear that before cautery starts.", 'ko': '소작을 시작하기 전에 그 말을 들을 때까지 기다릴게요'},
               '새 tagline에서 소작을 시작하는 사람은 집도의 — 학습자가 시작한다는 말을 팀이 기다린다는 말로(that = 줄 3의 알림)')
if FIX['order19_l1']:
    # 상황 19 — 새 tagline 'It's spreading past the field — what do we do?!' 뒤에 줄 1 'This is spreading past the field!'는 되풀이만 함
    order_line(19, T19, 0, 'This is spreading past the field!',
               {'en': 'Everyone, this is spreading past the field!', 'ko': '모두 들으세요, 이건 수술 부위를 넘어 번지고 있어요'},
               '새 tagline을 되풀이만 하던 줄 — 지휘하는 쪽이 팀 전체에 알리는 응답으로(줄 2 So pull the alarm…로 이어짐)')
if FIX['swap14']:
    # 상황 14 — 새 persona는 타임아웃을 서둘러 넘기려는 집도의. 오답 보기 '…with the surgeon later'는 상대를 그 앞에서 3인칭으로.
    #  뜻(한 사람과 나중에 확인하겠다고 미룸)은 그대로 두고 사람만 마취과로 — note·정답·before·ko 그대로
    sw = [n for n in sit(doc, 14, T14)['nuance'] if n['kind'] == 'swap'][0]
    o14, n14 = "I'll confirm the precautions with the surgeon later.", "I'll confirm the precautions with anesthesia later."
    assert sw['options'][2] == o14 and o14 not in sw['before'] and sw['answer'] != o14
    sw['options'][2] = n14
    sw['notes'] = {(n14 if k == o14 else k): v for k, v in sw['notes'].items()}
    assert sw['notes'][n14] == '한 사람과 나중에 확인하겠다고 미룬다. 팀 전체가 시작 전에 정하지 못한다.'
    NOTE.append({'kind': 'nuance swap', 'situation': f'14 {T14}', 'field': 'options[2]·notes(키)', 'new': n14,
                 'why': '새 상대(집도의)를 그 앞에서 3인칭으로 부르던 오답 보기 — 한 사람과 나중에 미루는 뜻은 그대로'})
if FIX['blank2_1']:
    # 상황 2 — 2.1 빈칸 오답 surgeon을 넣으면 '…the full dry time the surgeon recommends'(상대를 그 앞에서 3인칭) → supervisor
    s21 = sent(doc, 2, T2, 1, "Let's wait the full dry time the manufacturer recommends.")
    assert [o['en'] for o in s21['blank']['options']] == ['surgeon', 'pharmacist', 'resident', 'manufacturer']
    s21['blank'] = blank_at('manufacturer', ['supervisor', 'pharmacist', 'resident'], 3)
    NOTE.append({'kind': 'blank', 'index': '2.1', 'options': [o['en'] for o in s21['blank']['options']],
                 'why': "빈칸 오답 surgeon → supervisor(새 상대 집도의를 3인칭으로 부르는 조립을 없앰, 정답 칸 3번 그대로)"})

# 6-2. 읽고 그대로 둔 곳(새 역할과 맞음) — base가 바뀌면 다시 읽도록 고정
nu = {si: {n['kind']: n for n in doc['situations'][si]['nuance']} for si in range(21)}
od = {si: [l['en'] for l in doc['situations'][si]['order']['lines']] for si in range(21)}
# 0 스크럽테크(시작 전 묻기) ← 학습자 순회: 뉘앙스 셋 모두 '순회간호사 → 수술팀', order 줄 1이 세 요소 짚기로 응답
assert nu[0]['slider']['cue'].startswith('순회간호사 → 수술팀') and nu[0]['swap']['who'].startswith('순회간호사 → 수술팀')
assert od[0][0] == "Let's identify our oxidizer, ignition source, and fuel."
# 1 마취과(필요한 것 묻기): order 줄 1 질문으로 응답, 1.4의 the surgeon은 상대가 아님
assert nu[1]['slider']['cue'].startswith('순회간호사 → 마취과 의사') and od[1][0] == "What's the current oxygen concentration?"
# 2 집도의: cue·who는 '스크럽 → 집도의'(설명이라 3인칭 괜찮음), 말하는 부분에 집도의·surgeon 없음(2.1 빈칸은 위에서 고침)
assert nu[2]['slider']['cue'].startswith('스크럽 → 집도의') and nu[2]['swap']['who'].startswith('스크럽 → 집도의')
# 3 집도의(보비를 드레이프에): order 줄 1 'An active tip on the drapes…'가 응답, 3.3 오답은 위에서 고침
assert nu[3]['swap']['who'] == '스크럽 → 집도의 · 소작기를 드레이프에 놓았을 때' and od[3][0] == 'An active tip on the drapes is a fire risk.'
# 4·11 스크럽테크 ← 순회: '순회간호사 → 스크럽'
assert nu[4]['swap']['who'].startswith('순회간호사 → 스크럽') and nu[11]['swap']['who'].startswith('순회간호사 → 스크럽')
# 5 스크럽테크 ← 책임: '책임 간호사 → 수술팀', order 줄 1 원칙으로 응답
assert nu[5]['swap']['who'].startswith('책임 간호사 → 수술팀') and od[5][0] == 'Everyone should know our fire response plan.'
# 6·10은 마취과 그대로(10은 seed 그대로), 6.2·order 6 줄 3의 the surgeon은 상대가 아님
assert od[6][2] == "I'll tell the surgeon whatever level you set before they start."
# 7·9 순회간호사 ← 스크럽: cue·who '스크럽 → 순회간호사'(뉘앙스 청자가 새 persona와 같음)
assert nu[7]['slider']['cue'].startswith('스크럽 → 순회간호사') and nu[7]['swap']['who'].startswith('스크럽 → 순회간호사')
assert nu[9]['slider']['cue'].startswith('스크럽 → 순회간호사') and nu[9]['swap']['who'].startswith('스크럽 → 순회간호사')
# 8 스크럽테크 ← 순회: 8.1 'Can anesthesia adjust…'는 상대가 마취과가 아니라 3인칭 괜찮음
assert sit(doc, 8, T8)['sentences'][1]['en'] == 'Can anesthesia adjust the FiO2 now?'
# 12 집도의(보비 달라며 시작): 12.3 'I'll call it out every time before you activate it.'의 you = 켜는 집도의 — 새 persona와 맞음
assert sit(doc, 12, T12)['sentences'][3]['en'] == "I'll call it out every time before you activate it."
assert nu[12]['swap']['who'].startswith('스크럽 → 수술팀') and od[12][0] == "Let's keep oxygen and fuel clear of the tip."
# 13 스크럽테크(무엇을 볼지 묻기) ← 순회: order 줄 1 판정으로 응답
assert od[13][0] == "This incision's above the xiphoid, so we're in a high-risk zone."
# 14 집도의(타임아웃 서두름): order 줄 1 평가하자고 응답, swap은 위에서 고침
assert od[14][0] == "Let's run our fire risk assessment now."
# 15 순회간호사(연기를 보고 머뭇거림) ← 스크럽: 알리고 붓게 함. slider·swap의 머뭇거리는 오답 보기는 새 persona의 성격과 같은 쪽
assert nu[15]['swap']['who'].startswith('스크럽 → 팀') and od[15][0] == 'Fire on the drapes — call it out so the whole team responds!'
assert sit(doc, 15, '드레이프 발화 초기 대응')['sentences'][3]['ko'].startswith('드레이프에 방금 불이 붙었어요 — 생리식염수 주세요')
# 16 마취과: slider·context·swap 모두 '순회간호사 → 마취과 의사', swap 정답 'Airway fire — I need you right now!'과 새 16.0이 같은 축
assert nu[16]['swap']['answer'] == 'Airway fire — I need you right now!'
assert nu[16]['swap']['options'][1] == 'Please remove the tube and flood the airway with saline.'  # 오답으로 둠(옛 16.1과 비슷, 이제 KP 아님)
# 17 스크럽테크(놀라 외침) ← 순회: '순회간호사 → 스크럽'
assert nu[17]['swap']['who'].startswith('순회간호사 → 스크럽') and od[17][0] == 'Smother the flames on the patient immediately.'
# 18 마취과: context 장면 1은 새 18.0과 같은 문자열, swap 오답 보기는 옛 18.0 그대로(note '명령하는 모양'과 새 18.0이 같은 방향)
assert nu[18]['context']['scenes'][0]['en'] == s180['en']
assert nu[18]['swap']['options'][1] == OLD18 and nu[18]['swap']['answer'] == 'Is the gas off? Say it out loud.'
# 19 스크럽테크(무엇을 할지 묻기) ← 책임: '책임 간호사 → 팀'
assert nu[19]['swap']['who'].startswith('책임 간호사 → 팀')
# 20 마취과(불 꺼짐을 알림): order 줄 1 'The fire's out — now let's assess…'는 받아 이은 응답(되풀이만은 아님), 그대로
assert od[20][0] == "The fire's out — now let's assess for airway burns and inhalation injury."
assert nu[20]['swap']['options'][0] == "We're intubating her now and sending her to the ICU."  # 새 20.2(질문)와 반대쪽 오답 — 그대로

# ── 7. 남은 옛 문장·옛 주장 확인 ─────
check(doc, OLD)  # 옛 16.0·16.1·16.2·20.2 — 어디에도 없음(옛 18.0은 swap 18 오답으로 남아 따로 봄)
raw = yaml.safe_dump(doc, allow_unicode=True, width=10000)
sit_raw = {si: yaml.safe_dump(doc['situations'][si], allow_unicode=True, width=10000) for si in range(21)}
assert sum(OLD18 in sit_raw[si] for si in range(21)) == 1 and OLD18 in yaml.safe_dump(nu[18]['swap'], allow_unicode=True, width=10000)
assert OLD18 not in yaml.safe_dump([n for n in doc['situations'][18]['nuance'] if n['kind'] != 'swap'], allow_unicode=True, width=10000)
for si in range(21):
    for bad in ['근원', '흘려', 'stop the gas', 'may need', 'Anesthesia,', '마취과 선생님', 'flood the field']:
        assert bad not in sit_raw[si], (si, bad)
    if si != 16:
        assert 'flood' not in sit_raw[si] and '관을 빼고' not in sit_raw[si], si
assert sit_raw[16].count('flood') == yaml.safe_dump(nu[16]['swap'], allow_unicode=True, width=10000).count('flood') >= 2  # swap 16 오답 보기에만
assert sit_raw[16].count('관을 빼고') == 1 and '관을 빼고' in nu[16]['swap']['notes']['Please remove the tube and flood the airway with saline.']  # 그 보기의 note에만
assert '가능성' not in sit_raw[20]
assert '흘려' not in raw and 'w-flood' not in raw
for se_en in KPS:  # 바꾸지 않는 keyPhrase en 58문장이 모두 그대로 문장에 있다
    if se_en in KP:
        continue
    assert any(se['en'] == se_en for s in doc['situations'] for se in s['sentences']), se_en
for si in range(len(doc['situations'])):
    ws = {w for se in doc['situations'][si]['sentences'] for w in se['words']}
    assert len(ws) >= 8, (si, len(ws))  # V3
    for n in doc['situations'][si]['nuance']:
        assert set(n['words']) <= ws, (si, n['kind'], n['words'])  # V15
pos = collections.Counter(blank_pos(se) for s in doc['situations'] for se in s['sentences'])
assert pos == BASE_POS, (pos, BASE_POS)  # 빈칸 정답 칸 분포 그대로
sl = collections.Counter(n['answerAt'] for s in doc['situations'] for n in s['nuance'] if n['kind'] == 'slider')
assert sl == BASE_SLIDER, (sl, BASE_SLIDER)  # slider 정답 칸 분포 그대로
swp = collections.Counter(n['options'].index(n['answer']) for s in doc['situations'] for n in s['nuance'] if n['kind'] == 'swap')
assert swp == BASE_SWAP, (swp, BASE_SWAP)  # swap 정답 칸 분포 그대로
ctx = collections.Counter(tuple(sc['ok'] for sc in n['scenes']) for s in doc['situations'] for n in s['nuance'] if n['kind'] == 'context')
assert ctx == BASE_CTX, (ctx, BASE_CTX)  # context 어색한 장면 자리 분포 그대로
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
hap = sum(1 for s in doc['situations'] for se in s['sentences'] for x in se['distractorsKo']
          if register(x) == 'hapsyo' and not re.search('니다|니까|시다', se['ko']))  # 정답 안 어디에도 합쇼체가 없는데 오답만 합쇼체
assert hap == 0, hap  # 오답에만 나오는 합쇼체 0(검토 B 기준)
# 상황 16 — 새 16.0·16.1·16.2와 기존 16.3·16.4가 같은 연습으로 되풀이되지 않는지(blank 정답·decoy·오답)
s16 = sit(doc, 16, T16)['sentences']
assert [x['blank']['answer'].lower() for x in s16] == ['airway', 'remove', 'airway', 'circuit', 'pieces']  # airway 둘은 base와 같음(16.0·16.2)
assert len({x['decoy'] for x in s16}) == 5
assert len({d for x in s16 for d in x['distractorsKo']}) == 10
print('  빈칸 정답 칸 분포:', dict(sorted(pos.items())), '· slider:', dict(sorted(sl.items())), '· swap:', dict(sorted(swp.items())),
      '· 은행 단어:', len(doc['words']))
dump(doc, os.path.join(HERE, f'{T}.yaml'))
append_changes(os.path.join(HERE, f'changes-{T}.yaml'), CH)

# ── 8. seed 변경 목록(정본에서 읽은 old 대조) ─────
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
            assert f'`{v}`' in REVIEW_A or f"'{v}'" in REVIEW_A, (si, field, v)
    SEED.append({'situation': si, 'title': cs['title'], 'field': field, 'old': old, 'new': new, 'source': source})


def sub_of(si, role):
    g = CANON[si]['persona']['gender']
    assert g in ('female', 'male'), g
    return f"{role} / {g.capitalize()}"


# 집도의 4상황 — 학습자(스크럽·순회)가 집도의에게 말하는 장면
seed(2, 'persona.sub', '집도의')
seed(2, 'persona.personality', '일을 빨리 진행하려 함')
seed(2, 'persona.speakingStyle', '바로 다음 단계로 넘어간다')
seed(2, 'tagline', "Prep's on — let's get the drapes up.")  # 수치(three minutes) 없음
seed(3, 'persona.sub', '집도의')
seed(3, 'persona.personality', '손이 빠름')
seed(3, 'persona.speakingStyle', '편한 대로 한다')
seed(3, 'tagline', "I'll just set the Bovie down on the drape for a sec.")
seed(12, 'persona.sub', '집도의')
seed(12, 'persona.personality', '집중하면 말이 짧음')
seed(12, 'persona.speakingStyle', '필요한 것만 말한다')
seed(12, 'tagline', "Bovie, please — I'm ready to start.")
seed(14, 'persona.sub', '집도의')
seed(14, 'persona.personality', '빨리 시작하고 싶어 함')
seed(14, 'persona.speakingStyle', '서둘러 넘어가려 한다')
seed(14, 'tagline', 'Patient, site, and procedure are confirmed — anything else before we begin?')
# 스크럽테크 8상황 — 학습자는 순회·책임 간호사로 브리핑·확인·지시하는 쪽
seed(0, 'persona.sub', sub_of(0, 'Scrub Tech'))
seed(0, 'persona.speakingStyle', '시작 전에 묻는다')
seed(0, 'tagline', "Before we start, anything we should cover on fire safety for this case?")
#  0 personality '꼼꼼하고 안전 지향적'은 화재 안전을 먼저 묻는 새 역할에도 맞아 그대로
seed(4, 'persona.sub', sub_of(4, 'Scrub Tech'))
seed(4, 'persona.personality', '협조적이고 세심함', PROP)  # '예방 지향적'은 텐트를 먼저 제안하던 옛 역할(학습자)
seed(4, 'persona.speakingStyle', '배치를 묻는다')
seed(4, 'tagline', "How do you want the drapes set up around the patient's face?")
seed(5, 'persona.sub', sub_of(5, 'Scrub Tech'))
seed(5, 'persona.personality', '준비성이 좋음')
seed(5, 'persona.speakingStyle', '시작 전에 확인을 구한다')
seed(5, 'tagline', "We're all set up in here — anything to check before the patient comes in?")
seed(8, 'persona.sub', sub_of(8, 'Scrub Tech'))
seed(8, 'persona.speakingStyle', '준비됐다고 알린다')
seed(8, 'tagline', "Surgeon's ready to start cautery — are we good to go?")
#  8 personality '적극적이고 소통 지향적'은 준비됐다고 알리고 묻는 새 역할에도 맞아 그대로
seed(11, 'persona.sub', sub_of(11, 'Scrub Tech'))
seed(11, 'persona.personality', '침착하고 협조적', PROP)  # '예방 지향적이고 침착'의 '예방 지향적'은 환기를 먼저 제안하던 옛 역할
seed(11, 'persona.speakingStyle', '진행 상황을 알린다')
seed(11, 'tagline', "Drapes are all up — the surgeon's reaching for the Bovie.")
seed(13, 'persona.sub', sub_of(13, 'Scrub Tech'))
seed(13, 'persona.personality', '배우려는 자세가 있음', PROP)  # '위험 감지에 민감'은 고위험 구역을 짚어 알리던 옛 역할
seed(13, 'persona.speakingStyle', '궁금한 것을 묻는다')
seed(13, 'tagline', "This one's a neck incision — anything special we should watch for?")
seed(17, 'persona.sub', sub_of(17, 'Scrub Tech'))
seed(17, 'persona.personality', '당황하면 지시를 구함', PROP)  # '급박한 상황에 단호'는 큰 소리로 지시하던 옛 역할
seed(17, 'persona.speakingStyle', '놀라 외친다')
seed(17, 'tagline', "Wait — her gown's smoking!")
assert CANON[17]['persona']['mood'] == 'panic'  # §9-1의 mood 'panic'은 지금 값과 같아 뺌
seed(19, 'persona.sub', sub_of(19, 'Scrub Tech'))
seed(19, 'persona.personality', '당황했지만 지시를 따름')
seed(19, 'persona.speakingStyle', '다급하게 묻는다')
seed(19, 'tagline', "It's spreading past the field — what do we do?!")
# 순회간호사 3상황 — 학습자는 스크럽으로 보고·요청하는 쪽
seed(7, 'persona.sub', sub_of(7, 'Circulating RN'))
seed(7, 'persona.personality', '진행을 챙김')
seed(7, 'persona.speakingStyle', '다음 단계를 묻는다')
seed(7, 'tagline', "Prep's done on my end — are you set to drape?")
#  7 mood 'neutral'은 드레이프 준비를 묻는 평상시 장면에 맞아 그대로
seed(9, 'persona.sub', sub_of(9, 'Circulating RN'))
seed(9, 'persona.speakingStyle', '필요한 것을 묻는다')
seed(9, 'tagline', 'Surgeon wants the laser next — what do you need me to bring in?')
#  9 personality '전문적이고 절차에 철저'는 필요한 것을 묻는 새 역할에도 맞아 그대로
seed(15, 'persona.sub', sub_of(15, 'Circulating RN'))
seed(15, 'persona.mood', 'worried')
seed(15, 'persona.personality', '확신이 없으면 머뭇거림', PROP)  # '위기에 빠르게 반응'은 불을 먼저 알리고 끄던 옛 역할(학습자)
seed(15, 'persona.speakingStyle', '머뭇거리며 묻는다')
seed(15, 'tagline', 'Is that smoke coming off the drape?!')
# 마취과 의사 그대로(1·6·16·18·20) — tagline, 16은 mood·brief·goals, 18은 brief·goals
seed(1, 'tagline', "We're almost ready to start — anything you need from me before the surgeon cuts?")
seed(6, 'tagline', "It's an airway case today, and he'll need some oxygen — anything on your mind before we start?")
seed(16, 'persona.mood', 'worried')
seed(16, 'tagline', 'Did you hear that pop near the airway?!')
seed(16, 'brief', '기도 화재를 보면 즉시 알리고, 마취과 의사가 처치하는 동안 생리식염수를 준비해 도우세요.')
seed(16, 'goals', ['기도 화재를 즉시 알린다', '생리식염수를 준비하고 마취과 의사의 기도 처치를 돕는다'])
seed(18, 'tagline', "Flames under the drapes near the patient's face!")
seed(18, 'brief', '화재 때 환자에게 가는 산소가 차단됐는지 즉시 확인하고, 타는 드레이프를 치워 확산을 막으세요.')
seed(18, 'goals', ['산소 차단 여부를 즉시 확인받는다', '타는 드레이프를 치워 확산을 막는다'])
seed(20, 'tagline', "Okay, it's out — the drapes are off now.")

SUB15 = {2, 3, 12, 14, 0, 4, 5, 8, 11, 13, 17, 19, 7, 9, 15}
assert {x['situation'] for x in SEED if x['field'] == 'persona.sub'} == SUB15
assert sorted(x['situation'] for x in SEED if x['field'] == 'tagline') == [i for i in range(21) if i != 10]  # 10은 그대로
assert 'three minutes' not in [x for x in SEED if x['situation'] == 2 and x['field'] == 'tagline'][0]['new']
assert {(x['situation'], x['field']) for x in SEED if x['field'] in ('brief', 'goals')} == {(16, 'brief'), (16, 'goals'), (18, 'brief'), (18, 'goals')}
assert all(x['field'] in ('tagline', 'brief', 'goals', 'persona.sub', 'persona.mood', 'persona.personality', 'persona.speakingStyle')
           for x in SEED)  # 상황 제목·name·ageRange·gender는 건드리지 않음
for x in SEED:  # persona.sub의 성별은 지금 gender 그대로
    if x['field'] == 'persona.sub' and '/' in x['new']:
        assert x['new'].endswith(CANON[x['situation']]['persona']['gender'].capitalize()), x
# 새 tagline 뒤 첫 keyPhrase·order 첫 줄(응답으로 이어지는지 사람이 읽도록 찍음)
with io.open(os.path.join(HERE, f'seed-{T}.yaml'), 'w', encoding='utf-8') as f:
    f.write('# or-surgical-fire seed 변경 목록 — 메인 세션이 정본 nurse/topics/or.yaml(theme: or-surgical-fire)에 적용한다.\n'
            '# situation은 0부터(정본의 이 주제 항목 순서), old는 지금 정본 값 그대로(kp_or-surgical-fire.py가 대조), goals는 목록 전체.\n'
            "# 항목의 title·source는 참고용(적용에는 situation·field·old·new만 씀). source: '§9-1' = fix-or-surgical-fire-A.md §9-1 값 ·\n"
            "#   '제안(§9-1에 없음)' = 지금 값이 옛 역할(학습자 쪽)을 묘사해 새로 제안한 값.\n"
            '# 선택 A: persona.sub를 뉘앙스 카드의 청자로(name·ageRange·gender 그대로). 10은 바꾸지 않음. 17 mood는 이미 panic이라 뺌.\n'
            '# keyPhrases 5줄(같은 상황의 keyPhrases 목록에서 옛 → 새, 순서 그대로 — in-json과 같음):\n')
    for si, cs in enumerate(CANON):
        for o in cs['keyPhrases']:
            if o in KP:
                f.write(f'#   {si}: {o}  →  {KP[o]}\n')
    yaml.safe_dump(SEED, f, allow_unicode=True, sort_keys=False, width=10000)
print(f'  seed 파일: {len(SEED)}항목(제안 {sum(1 for x in SEED if x["source"] == PROP)}) + keyPhrases {len(KP)}줄')
for si in range(21):
    tg = [x['new'] for x in SEED if x['situation'] == si and x['field'] == 'tagline']
    print(f'  {si:2d} tagline: {tg[0] if tg else "(그대로) " + CANON[si]["tagline"]}\n      → KP0: {doc["situations"][si]["sentences"][0]["en"]}'
          f'\n      → order1: {doc["situations"][si]["order"]["lines"][0]["en"]}')

# ── 9. 저작 입력 in-json — keyPhrases 5줄과 tagline·brief·goals(persona는 in-json에 없음). 서식(indent 1)은 json.dumps와 같음(확인) ─────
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
print(f'  changes {len(CH)}건 · note {len(NOTE)}건 · FIX {FIX}')
print(f'{T}.yaml 저장')
