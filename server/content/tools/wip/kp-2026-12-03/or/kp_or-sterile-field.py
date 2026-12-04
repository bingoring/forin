"""or-sterile-field — keyPhrase chunks 다시 자르기 11문장 + seed(persona·tagline) 변경에 맞춘 정리(2026-12-03 OR 묶음 10 결정, '추천대로').
base-or-sterile-field.yaml → or-sterile-field.yaml (+ in-or-sterile-field.json 상황 17 tagline, changes 이어 적기)
근거: wip/icu-or-rest/or/fix-or-sterile-field-A.md §9 (KP chunks 목록·U1·U2), kp-2026-12-03/BRIEF.md 「or-sterile-field」.
keyPhrase en은 하나도 바꾸지 않는다(63문장 유지).
새 seed(정본은 메인 세션 몫): 0 Rachel Kim·4 Thomas Reyes → 순회간호사, 2 Diane Foster·11 Sandra Ruiz·12 Derek Hansen → 소독간호사,
10 Brian Walsh → 견학자(평상복 차림 방문자), 17 tagline flash-sterilize → immediate-use steam sterilization."""
import io, json, os, re, sys, collections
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

doc = load(os.path.join(HERE, 'base-or-sterile-field.yaml'))
CH = []
NOTE = []  # v45·v46 필드(order·nuance·decoy) 고침과 확인 — changes 목록 대상이 아님(V16은 v44만 봄)
OLD = []
# 상황 2의 비KP 문장 2.4 고침(상대가 소독간호사로 바뀜). 메인 세션이 '그대로 두기'를 고르면 False로 — _diff의 같은 이름도 함께 바꾼다
FIX_24 = True

# 저작 입력 in-json의 keyPhrases(정본과 같은 63문장) — en을 하나도 바꾸지 않는지 끝에서 다시 본다
JP = os.path.join(HERE, 'in-or-sterile-field.json')
KPS = [k for s in json.load(io.open(JP, encoding='utf-8'))['situations'] for k in s['keyPhrases']]
assert len(KPS) == 63 and len(set(KPS)) == 63
BASE_POS = collections.Counter([o['en'] for o in se['blank']['options']].index(se['blank']['answer'])
                               for s in doc['situations'] for se in s['sentences'])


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
        assert ' 뒤' not in x, x                         # '~한 뒤'도 오답 전용 표지 금지(BRIEF)
        assert x.rstrip('.?').endswith('요'), x          # 정답과 같은 해요체 계열
    assert min(klen(x) for x in s['distractorsKo']) <= a, ('오답 하나는 정답 길이 이하', s['ko'])
    assert len(s['tag']) <= 10, s['tag']
    assert s['icon'] in verify_lesson_content.NB_ICONS, s['icon']
    assert meaningful_chunks(s['chunks']) >= min_chunks_for(s['en']), (s['en'], s['chunks'])
    assert not dangling_chunks(s['chunks']), s['chunks']
    for w in s['words']:
        assert w in {x['id'] for x in doc['words']}, w
        assert verify_lesson_content.word_appears(s['en'], word(doc, w)['en']), (w, s['en'])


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
    assert blank_in_one_chunk(s), (title, index, s['blank']['answer'], s['chunks'])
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


T0 = '멸균 필드 설정'
T2 = '무균 물품 개봉'
T4 = '멸균 테이블 정돈'
T5 = '최대멸균장벽 착용'
T6 = '멸균 포장 물기 오염'
T10 = '비멸균자 필드 접근'
T11 = '멸균 가운 앞면 오염'
T12 = '기기 이동 시 오염'
T13 = '필드 위 물품 낙하'
T15 = '수술 중 대규모 필드 오염'
T17 = '오염 후 긴급 재멸균'
T18 = '참관자 필드 오염'
T19 = '응급 중 무균 유지 압박'

# ── 1. keyPhrase chunks 다시 자르기 11문장 (en 그대로) — fix-or-sterile-field-A.md §9 끝 목록 ─────
# decoy를 그대로 두는 문장: 지금 decoy가 새 조각 하나(slot)와 같은 자리·모양으로 남는다
recut(6, T6, 0, "There's a wet spot — that's strike-through contamination.",
      ["There's a wet spot", "— that's strike-through", 'contamination', '.'],
      ["There's a wet spot", "— that's", 'strike-through contamination', '.'],
      slot="There's a wet spot")
recut(15, T15, 0, 'We have a major break in the sterile field.',
      ['We have', 'a major break', 'in the sterile', 'field', '.'],
      ['We have', 'a major break', 'in', 'the sterile field', '.'],
      slot='a major break')
recut(19, T19, 2, 'Rushing now risks a serious infection later.',
      ['Rushing now', 'risks a serious', 'infection later', '.'],
      ['Rushing now', 'risks', 'a serious infection', 'later', '.'],
      slot='Rushing now')
recut(5, T5, 0, 'We need maximal sterile barrier precautions for this line.',
      ['We need', 'maximal sterile barrier', 'precautions', 'for this line', '.'],
      ['We need', 'maximal', 'sterile barrier precautions', 'for this line', '.'],
      slot='for this line')
# 2.0 — base decoy 'the lid'는 옛 조각 'the pack open' 자리에서 "I'll peel the lid away from the field."를 만들었고, 새 조각에서도 같은 자리가 남음
recut(2, T2, 0, "I'll peel the pack open away from the field.",
      ["I'll peel", 'the pack open', 'away from', 'the field', '.'],
      ["I'll peel", 'the pack open', 'away', 'from the field', '.'],
      slot='the pack open')
# 17.0 — base decoy 'the tray'는 옛 조각 어느 자리에도 꼭 맞지 않았고, 새 조각 'this one' 자리에 맞음.
#  "Can we immediate-use steam sterilize the tray?"는 ko '이걸'(지금 든 기구 하나)과 대상이 달라 맞는 다른 문장이 아님 — 그대로(메인 세션 판정 대상)
recut(17, T17, 0, 'Can we immediate-use steam sterilize this one?',
      ['Can we', 'immediate-use steam', 'sterilize this one', '?'],
      ['Can we', 'immediate-use steam sterilize', 'this one', '?'],
      slot='this one')

# decoy를 새 조각 모양으로 맞추는 문장 — base의 틀린 조립문을 그대로 남긴다(낱말은 base 그대로, 장면 밖 말로 넓히지 않음)
recut(19, T19, 1, 'Give me a second to keep this field sterile.',
      ['Give me', 'a second', 'to keep this', 'field sterile', '.'],
      ['Give me', 'a second', 'to keep', 'this field sterile', '.'],
      {'decoy': 'to count'})  # "Give me a second to count this field sterile." 그대로
recut(5, T5, 1, 'Cap, mask, sterile gown, gloves, and a full-body drape.',
      ['Cap, mask,', 'sterile gown,', 'gloves, and', 'a full-body drape', '.'],
      ['Cap, mask,', 'sterile gown,', 'gloves,', 'and a full-body drape', '.'],
      {'decoy': 'and the wall clock'})  # "Cap, mask, sterile gown, gloves, and the wall clock." 그대로
recut(18, T18, 1, 'I need you to step back out of the sterile zone.',
      ['I need you', 'to step back', 'out of the sterile', 'zone', '.'],
      ['I', 'need you', 'to step back', 'out of the sterile zone', '.'],
      {'decoy': 'out of the sterile hallway'})  # "I need you to step back out of the sterile hallway." 그대로
# base decoy가 어느 옛 조각에도 꼭 맞지 않던 문장(from the doorway·onto the cart는 'from the sterile'·'onto the sterile' 자리에서
#  "…from the doorway field." "…onto the cart area."로 끊김) — base 낱말로 읽히던 틀린 조립문을 새 조각 자리에서 만든다
recut(10, T10, 0, 'Please step back from the sterile field.',
      ['Please step back', 'from the sterile', 'field', '.'],
      ['Please step back', 'from', 'the sterile field', '.'],
      {'decoy': 'the doorway'}, intended='Please step back from the doorway.')
recut(13, T13, 1, "Don't pick it back up onto the sterile area.",
      ["Don't pick it", 'back up', 'onto the sterile', 'area', '.'],
      ["Don't pick it", 'back up', 'onto', 'the sterile area', '.'],
      {'decoy': 'the cart'}, intended="Don't pick it back up onto the cart.")
assert sum(1 for c in CH if c['fields'] == ['chunks']) == 11

# ── 2. seed가 바뀌는 상황(0·2·4·10·11·12·17) — nuance·order·why·오답 전부 읽은 결과 ─────

# 상황 2 — 상대가 순회간호사 → 소독간호사(Diane Foster). 학습자는 여는 사람(순회간호사).
#  2.4 "Hold the wrapper steady while I drop the contents."는 멸균 장갑을 낀 상대에게 비멸균인 포장지 바깥을 잡아 달라는 말이 되어
#  새 역할과 거꾸로 — 포장지는 여는 사람(학습자)이 잡는다고 1인칭으로 바꾼다(KP 아님, words·blank·decoy 그대로).
if FIX_24:
    o = 'Hold the wrapper steady while I drop the contents.'
    OLD.append(o)
    s24 = replace(doc, CH, 2, T2, 4, o, {
        'en': "I'll hold the wrapper steady while I drop the contents.",
        'ko': '제가 내용물을 떨어뜨리는 동안 포장지를 안정되게 잡고 있을게요.',
        'chunks': ["I'll hold the wrapper", 'steady', 'while I drop', 'the contents', '.'],
        'words': ['w-wrapper', 'w-steady', 'w-drop', 'w-content'],  # 그대로
        'tag': '투입 방식',  # 협조 요청 → 상대에게 부탁하지 않고 내가 하는 방식을 알림
        'icon': 'play',       # handshake2 → 2.1(투입 지시)과 같은 계열
        'why': ("I'll hold로 포장지를 잡는 일도 여는 사람이 맡는다고 알려, 멸균 장갑을 낀 상대가 비멸균인 포장지 바깥 면에 손대지 않게 해요. "
                'while 절은 두 동작이 한꺼번에 일어난다는 뜻이에요.'),
        # base 그대로 — 'while I drop' 자리, "…while I count the contents."는 ko '떨어뜨리는'과 어긋남
        'decoy': 'while I count',
        # 같은 틀·한 군데: 들리는 wrapper → 상자(base 첫 오답과 같은 자리), 들리는 drop → 세는(decoy와 같은 자리). 둘 다 해 없는 세부.
        #  base 둘째 오답(…다 떨어뜨린 뒤에 포장지를 치워 주세요)은 '~한 뒤' 표지라 쓰지 않음
        'distractorsKo': ['제가 내용물을 떨어뜨리는 동안 상자를 안정되게 잡고 있을게요.',
                          '제가 내용물을 세는 동안 포장지를 안정되게 잡고 있을게요.'],
        # base 그대로(정답 칸 2번) — "I'll hold the ___ steady"에 lid·gown·stand는 떨어뜨리는 포장 물품이 아님
        'blank': blank_at('wrapper', ['lid', 'gown', 'stand'], 2),
    }, ['en', 'ko', 'chunks'],
        "Hold the wrapper steady while I drop the contents → I'll hold the wrapper steady while I drop the contents."
        '(상대 persona가 소독간호사로 바뀜 — 멸균 장갑을 낀 상대에게 비멸균 포장지를 잡아 달라는 말이 됨; 포장지는 여는 사람이 잡음); words 그대로')
    check_new(s24, 2)
    for wid in ('w-wrapper', 'w-steady', 'w-content'):
        assert word(doc, wid)['example'] == s24['en'] and word(doc, wid)['exKo'] == s24['ko'], wid
    assert word(doc, 'w-drop')['example'] == 'Drop it onto the sterile field without touching the edge.'  # 2.1 그대로
    order_line(2, T2, 2, o, {'en': "Once it's open, I'll hold the wrapper steady and drop the contents.",
                             'icon': 'play', 'ko': '열리면 포장지를 잡은 채 내용물을 떨어뜨릴게요', 'note': '투입'})
    order_why(2, T2,
              '밀봉을 먼저 확인하고, 필드에서 떨어져 벗겨 열고, 포장지를 잡아 달라고 한 뒤, 내용물이 필드에 놓였다고 알려요.',
              '밀봉을 먼저 확인하고, 필드에서 떨어져 벗겨 연 다음, 포장지를 직접 잡은 채 내용물을 떨어뜨리고, 내용물이 필드에 놓였다고 알려요.',
              '줄 3이 상대(소독간호사)에게 포장지를 잡아 달라는 요청이었음 → 여는 사람이 직접 잡음; Once it\'s open으로 줄 2 뒤에 묶음')
# 2.1(KP) — 여는 사람에게 하는 지시라 새 역할과도 어긋나지만 오너 결정(유지). 유지 조건: why 끝 문장
s21 = sit(doc, 2, T2)['sentences'][1]
assert s21['en'] == 'Drop it onto the sterile field without touching the edge.'
assert s21['why'].endswith('무겁거나 날카로운 것은 떨어뜨리지 말고 소독간호사에게 직접 건네요.'), s21['why']
nu2 = sit(doc, 2, T2)['nuance']
assert [sc['who'] for sc in nu2[1]['scenes']] == ['순회간호사 → 처음 온 학생', '순회간호사 → 스크럽', '수술 기록']
assert nu2[2]['who'] == '순회간호사 → 스크럽 · 열기 전에'
assert nu2[0]['pairs'] == [['peel', 'the pack open'], ['drop', 'the contents onto the field']]  # 여는 사람의 동작 — 그대로

# 상황 0 — 상대가 소독간호사 → 순회간호사(Rachel Kim). 학습자는 스크럽. 장면·cue·swap·order 모두 스크럽 → 순회간호사 — 그대로
nu0 = sit(doc, 0, T0)['nuance']
assert nu0[0]['cue'].startswith('스크럽 → 순회간호사:')
assert [sc['who'] for sc in nu0[1]['scenes']] == ['스크럽 → 순회간호사', '스크럽 → 처음 온 학생', '수술 기록']
assert nu0[2]['who'] == '스크럽 → 순회간호사 · 멸균 쪽에서 떨어져 달라고'
assert [l['en'] for l in sit(doc, 0, T0)['order']['lines']] == [
    'Can you confirm the case cart is complete first?', "Okay, I'm opening the sterile drapes now.",
    'Please keep clear of the sterile side while I do it.', 'The field is set up and ready for the count.']

# 상황 4 — 상대가 소독간호사 → 순회간호사(Thomas Reyes, 배치를 묻고 확인). 학습자는 배치하는 스크럽 — 그대로
nu4 = sit(doc, 4, T4)['nuance']
assert nu4[0]['cue'].startswith('스크럽 → 순회간호사:')
assert [sc['who'] for sc in nu4[1]['scenes']] == ['스크럽 → 순회간호사', '수술 기록', '스크럽 → 순회간호사']
assert nu4[2]['who'] == '스크럽 → 순회간호사 · 시작 전 확인'
assert sit(doc, 4, T4)['order']['lines'][3]['en'] == "Then I'll share the layout with the team before we start."

# 상황 10 — 상대가 순회간호사 → 견학자(Brian Walsh). 문장·cue·장면·order가 모두 일상복 차림 방문자에게 하는 말 — 그대로
nu10 = sit(doc, 10, T10)['nuance']
assert nu10[0]['cue'] == '일상복 차림의 사람이 멸균 필드 쪽으로 다가와요.'
assert [sc['who'] for sc in nu10[1]['scenes']] == ['스크럽 → 일상복 차림 방문자', '수술 기록', '순회간호사 → 견학 온 학생']
assert nu10[2]['who'] == '스크럽 → 물러서 준 사람 · 거리를 지켜 준 뒤'

# 상황 11 — 상대가 순회간호사 → 소독간호사(Sandra Ruiz). 학습자는 순회간호사, 문장·order는 가운이 오염된 스크럽에게 — 그대로
nu11 = sit(doc, 11, T11)['nuance']
assert nu11[0]['cue'].startswith('동료의 가운 앞면이')
assert [sc['who'] for sc in nu11[1]['scenes']] == ['순회간호사 → 스크럽', '수술 기록', '스크럽 → 순회간호사']
assert nu11[2]['who'] == '순회간호사 → 스크럽 · 새 가운을 준비하며'

# 상황 12 — 상대가 순회간호사 → 소독간호사(Derek Hansen). 학습자는 C-arm을 미는 순회간호사 — 그대로
nu12 = sit(doc, 12, T12)['nuance']
assert nu12[0]['cue'].startswith('순회간호사가 C-arm을') and '스크럽에게' in nu12[0]['cue']
assert [sc['who'] for sc in nu12[1]['scenes']] == ['순회간호사 → 스크럽', '순회간호사 → 스크럽', '수술 기록']
assert nu12[2]['who'] == '순회간호사 → 팀 · C-arm을 밀어 넣으며'

# 상황 17 — tagline만 바뀜. flash는 옛 말로만 남음(17.3 why 'flash 대신', swap 오답 보기·노트) — 그대로
s17 = sit(doc, 17, T17)
flash = [p for p, x in [('17.3 why', s17['sentences'][3]['why']), ('swap before', s17['nuance'][2]['before'][1]),
                        ('swap options', ' '.join(s17['nuance'][2]['options'])), ('swap notes', json.dumps(s17['nuance'][2]['notes'], ensure_ascii=False)),
                        ('swap why', s17['nuance'][2]['why']), ('slider', json.dumps(s17['nuance'][0], ensure_ascii=False)),
                        ('order', json.dumps(s17['order'], ensure_ascii=False))] if 'flash' in x.lower()]
assert flash == ['17.3 why', 'swap before', 'swap options', 'swap notes'], flash
assert 'flash 대신' in s17['sentences'][3]['why']
assert s17['nuance'][2]['answer'] == 'Can we immediate-use steam sterilize this one?'
assert s17['nuance'][2]['notes']['Can we flash-sterilize this one?'].startswith('flash sterilization은 예전에 쓰던 말')

# ── 3. 남은 옛 문장 확인 ─────
check(doc, OLD)
raw = yaml.safe_dump(doc, allow_unicode=True, width=10000)
for bad in (['포장지를 잡아 달라고', '포장지를 치워 주세요', '포장지를 잡아 주세요'] if FIX_24 else []):
    assert bad not in raw, bad
for se_en in KPS:  # keyPhrase en 63문장이 모두 그대로 문장에 있다
    assert any(se['en'] == se_en for s in doc['situations'] for se in s['sentences']), se_en
for si in range(len(doc['situations'])):
    ws = {w for se in doc['situations'][si]['sentences'] for w in se['words']}
    assert len(ws) >= 8, (si, len(ws))  # V3
    for n in doc['situations'][si]['nuance']:
        assert set(n['words']) <= ws, (si, n['kind'], n['words'])  # V15
pos = collections.Counter(blank_pos(se) for s in doc['situations'] for se in s['sentences'])
assert pos == BASE_POS, (pos, BASE_POS)  # 빈칸 정답 칸 분포 그대로
ko_only = collections.Counter()
for s in doc['situations']:
    for se in s['sentences']:
        mine = verify_lesson_content._ko_stems(se['ko'])
        for dk in se['distractorsKo']:
            for st in verify_lesson_content._ko_stems(dk) - mine:
                ko_only[st] += 1
print('  오답 전용 어간 상위:', ko_only.most_common(6))
assert max(ko_only.values()) <= 5, ko_only.most_common(3)
decoys = collections.Counter(se['decoy'] for s in doc['situations'] for se in s['sentences'])
assert max(decoys.values()) <= 3, decoys.most_common(3)  # W18
print('  빈칸 정답 칸 분포:', dict(sorted(pos.items())), '· 은행 단어:', len(doc['words']))
dump(doc, os.path.join(HERE, 'or-sterile-field.yaml'))
append_changes(os.path.join(HERE, 'changes-or-sterile-field.yaml'), CH)

# ── 4. 저작 입력 in-json의 상황 17 tagline — 서식(indent 1) 그대로 두려고 원문 문자열을 바꾼다(다시 돌려도 같음) ─────
TAG17 = ('We need this instrument back fast — can we flash-sterilize it, or do we open a new set?',
         'We need this instrument back fast — can we use immediate-use steam sterilization, or do we open a new set?')
jraw = io.open(JP, encoding='utf-8').read()
for old, new in [TAG17]:
    qo, qn = json.dumps(old, ensure_ascii=False), json.dumps(new, ensure_ascii=False)
    if qo in jraw:
        assert jraw.count(qo) == 1, old
        jraw = jraw.replace(qo, qn)
    assert jraw.count(qn) == 1 and qo not in jraw, new
io.open(JP, 'w', encoding='utf-8').write(jraw)
jd = json.loads(jraw)
assert jd['situations'][17]['title'] == T17 and jd['situations'][17]['tagline'] == TAG17[1]
assert [k for s in jd['situations'] for k in s['keyPhrases']] == KPS  # keyPhrases 그대로
print('  in-json 상황 17 tagline 반영(keyPhrases 63개 그대로)')

for n in NOTE:
    print('  note:', n)
print(f'  changes {len(CH)}건 · note {len(NOTE)}건')
print('or-sterile-field.yaml 저장')
