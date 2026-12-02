"""or-preop-meds — keyPhrase 4문장 교체 + keyPhrase chunks 다시 자르기 18문장(2026-12-01 OR 묶음 9 결정, '추천대로').
base-or-preop-meds.yaml → or-preop-meds.yaml (+ in-or-preop-meds.json keyPhrases 4줄, changes 이어 적기)
근거: wip/icu-or-rest/or/fix-or-preop-meds-A.md §9 (K1 19.2·K2 19.1·K3 14.0·K4 20.2, KP chunks 목록 19 중 20.2 제외 18),
      kp-2026-12-01/BRIEF.md. 유지(en): 2.2·5.2·15.1, 그 밖의 KP en 전부.
대화 상대(정본 persona): 상황 14는 마취과 의사(Dr. Alan Reyes), 19는 집도의(Dr. Kevin Ortiz), 20은 환자(Ashley Monroe).
seed tagline(상황 14 `Heads up — bed 4 took…`)은 상대의 말이라 그대로 둔다(정본은 메인 세션 몫)."""
import io, json, os, re, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools'
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, TOOLS)
import kp_common
from kp_common import *  # noqa
import verify_lesson_content
from verify_lesson_content import min_chunks_for, meaningful_chunks, dangling_chunks
assert verify_lesson_content.__file__.startswith(TOOLS + '/'), verify_lesson_content.__file__
assert kp_common.__file__.startswith(os.path.dirname(HERE) + '/'), kp_common.__file__
assert kp_common.MARK == 'keyPhrase 교체(2026-12-01 사용자 결정, 묶음 9)', kp_common.MARK

doc = load(os.path.join(HERE, 'base-or-preop-meds.yaml'))
CH = []
NOTE = []  # v45·v46 필드(order·nuance·decoy) 고침 — changes 목록 대상이 아님(V16은 v44만 봄)
OLD = []
KP = {}    # 옛 keyPhrase → 새 keyPhrase (in-json·_verify와 같은 값)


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
        assert '려고' not in x, x  # 주제 전체 정답·오답 0회 — 오답에만 넣으면 요령이 생김
        assert not re.search('답니다|랍니다', x), x  # 검토 B가 오답 어미를 해요체로 맞춤
        assert x.rstrip('.?').endswith('요'), x  # 정답과 같은 해요체 계열
    assert min(klen(x) for x in s['distractorsKo']) <= a, ('오답 하나는 정답 길이 이하', s['ko'])
    assert len(s['tag']) <= 10, s['tag']
    assert s['icon'] in verify_lesson_content.NB_ICONS, s['icon']
    assert meaningful_chunks(s['chunks']) >= min_chunks_for(s['en']), (s['en'], s['chunks'])
    assert not dangling_chunks(s['chunks']), s['chunks']
    for w in s['words']:
        assert w in {x['id'] for x in doc['words']}, w
        assert verify_lesson_content.word_appears(s['en'], word(doc, w)['en']), (w, s['en'])


def drop_word(wid, why):
    remove_word(doc, wid)
    CH.append({'kind': 'word-remove', 'id': wid, 'why': why})


def wrong_sentences(chunks, decoy):
    """decoy를 조각 자리 하나에 바꿔 넣어 만든 조립문들(구두점 자리는 빼고)."""
    return [join_chunks(chunks[:i] + [decoy] + chunks[i + 1:]) for i, c in enumerate(chunks) if c not in ('.', '?')]


def recut(si, title, index, en, old_chunks, chunks, extra=None, intended=None):
    """en은 그대로 두고 chunks만 구 경계로 다시 자른다(필요하면 decoy도 새 조각 자리에 맞춘다).
    old_chunks로 지금 base의 chunks와 같은지 먼저 확인한다.
    decoy를 바꿀 때는 base에서 decoy가 만들던 틀린 조립문을 그대로 남긴다(재절단이 오답의 뜻을 바꾸지 않게)."""
    s = sent(doc, si, title, index, en)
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


def order_line(si, title, li, old_en, new):
    od = sit(doc, si, title)['order']
    l = od['lines'][li]
    assert l['en'] == old_en, (title, li, l['en'])
    l.update(new)
    assert len(l['en'].split()) <= 15, l['en']
    assert l['icon'] in verify_lesson_content.NB_ICONS, l['icon']
    NOTE.append({'kind': 'order', 'situation': title, 'line': li, 'fields': sorted(new)})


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


# ── 1. keyPhrase 문장 교체 ─────────────────────────────────────────────

T14 = '약물 중단 지시 미이행'
T19 = '와파린 INR 위험 상승'
T20 = '인슐린 펌프 오작동 고혈당'

# 1-1. K1 19.2 — persona가 집도의라 상대 앞에서 the surgeon을 3인칭으로 부름 → 상대에게 말하고 마취과에도 알린다는 as well로
o = "I'm reporting this to anesthesia and the surgeon now."
OLD.append(o)
s192 = replace(doc, CH, 19, T19, 2, o, {
    'en': "I'm reporting this to anesthesia now as well.",
    'ko': '마취팀에도 지금 이걸 보고할게요.',
    'chunks': ["I'm reporting this", 'to anesthesia', 'now', 'as well', '.'],
    # as well의 well은 w-well(잘)과 뜻이 달라 태그하지 않음. w-surgeon은 상황 19에서 빠짐(은행에는 11.4·14.4로 남음)
    'words': ['w-report', 'w-anesthesia'],
    'tag': '즉시 보고',  # base 그대로 — now로 지금 올리는 보고
    'icon': 'bell',       # base 그대로
    'why': ('as well은 지금 말씀드리는 집도의께 더해 마취팀에도 알린다는 뜻이라, 상대를 3인칭으로 부르지 않고도 두 곳 모두에 보고한다는 걸 밝혀요. '
            "I'm reporting this…now로 지금 하고 있다고 말해 지체 없이 올라간다는 걸 보여 줘요."),
    # base 그대로 — now 또는 as well 자리(부사구)에 들어가고, ko '지금'·'에도'와 어긋나 맞는 다른 문장이 되지 않음.
    # 보고 대상을 바꾸는 조각(to pharmacy…)·늦추는 시각 조각(later on)은 피함
    'decoy': 'by phone',
    # 보고 대상·시점·행동은 바꿀 수 없는 보고 문장 → 하나는 정답 동사(보고)를 남긴 바로 뒤 단계(보고 시각 기록, 14.4와 같은 틀),
    # 하나는 참인 사실(base 둘째 오답 그대로). 옛 첫 오답(결과지를 차트에 붙여 둠)은 보고 대신 다른 일이고 새 ko보다 길어 바꿈.
    # '시각'은 오답 전용 어간이 이미 5회라 '시간'으로
    'distractorsKo': ['보고한 시간은 차트에 남길게요.',
                      'INR은 응고 인자가 줄면 올라가요.'],
    # base 그대로(정답 칸 0번) — 'I'm ___ this to anesthesia…'에 printing·posting·filing은 서류 일이라 보고가 아님
    'blank': blank_at('reporting', ['printing', 'posting', 'filing'], 0),
}, ['en', 'ko', 'chunks', 'words'],
    "I'm reporting this to anesthesia and the surgeon now → I'm reporting this to anesthesia now as well."
    '(persona가 집도의 — 상대 앞에서 the surgeon을 3인칭으로; 검토 A K1); −w-surgeon 태그(상황 19에서 빠짐, 은행에는 11.4·14.4로 남음)')
check_new(s192, 0)
KP[o] = s192['en']

# 1-2. K2 19.1 — 간호사가 집도의에게 진행 불가를 판정 → I'm worried로 우려를 전하고 결정은 집도의에게(CUS의 Concerned)
o = "That's too high to proceed safely today."
OLD.append(o)
s191 = replace(doc, CH, 19, T19, 1, o, {
    'en': "I'm worried that's too high to proceed safely today.",
    'ko': '오늘 안전하게 진행하기에는 너무 높은 것 같아 걱정돼요.',
    'chunks': ["I'm worried", "that's too high", 'to proceed safely', 'today', '.'],
    'words': ['w-worried', 'w-high', 'w-proceed', 'w-safely'],
    'tag': '우려 전달',     # 판단 전달 → 우려 전달(BRIEF)
    'icon': 'faceWorried',  # siren → 같은 주제의 다른 '우려 전달'(16.1·17.3)과 같게
    'why': ("I'm worried…로 진행 여부를 판정하지 않고 우려를 전해, 진행할지는 집도의가 정하도록 남겨요. "
            'too high to proceed safely로 무엇이 걱정인지 수치와 안전을 이어 분명히 말해요.'),
    # base 그대로 — today 자리(때·곳 부사구)에 들어가 'proceed safely in clinic'은 ko '오늘'과 어긋남
    'decoy': 'in clinic',
    # 하나는 같은 틀·한 군데(들리는 safely → 빠르게 — 그대로 말해도 우려를 전하는 말이라 해 없음, 빈칸 오답 swiftly와 같은 방향),
    # 하나는 참인 사실(base 둘째 오답을 새 ko 길이에 맞춤). 간호사가 진행 여부를 정하는 말·집도의 3인칭은 쓰지 않음
    'distractorsKo': ['오늘 빠르게 진행하기에는 너무 높은 것 같아 걱정돼요.',
                      'INR은 혈액이 굳는 데 걸리는 시간을 비율로 나타내요.'],
    # base 그대로(정답 칸 3번) — 'proceed ___ today'에 swiftly·quietly·lightly는 INR이 높아 막히는 이유가 아님
    'blank': blank_at('safely', ['swiftly', 'quietly', 'lightly'], 3),
}, ['en', 'ko', 'chunks', 'words'],
    "That's too high to proceed safely today → I'm worried that's too high to proceed safely today."
    '(간호사가 집도의에게 진행 불가를 판정 — 우려 전달로 바꾸고 결정은 집도의에게; 검토 A K2); +w-worried 태그')
check_new(s191, 3)
KP[o] = s191['en']

# 1-3. K3 14.0 — 침상 번호만으로 환자를 가리킨 보고 → 이름(오너 결정 「Mr. Hayes」)을 함께
o = "The patient in bed 4 didn't hold his blood thinner as ordered."
OLD.append(o)
s140 = replace(doc, CH, 14, T14, 0, o, {
    'en': "Mr. Hayes in bed 4 didn't hold his blood thinner as ordered.",
    'ko': '4번 침상 헤이스 씨가 지시대로 항응고제를 중단하지 않으셨어요.',
    'chunks': ['Mr. Hayes', 'in bed 4', "didn't hold", 'his blood thinner', 'as ordered', '.'],
    'words': ['w-bed', 'w-hold', 'w-bloodthinner', 'w-order'],  # 그대로
    'tag': '상황 보고',  # base 그대로
    'icon': 'siren',      # base 그대로
    'why': ('Mr. Hayes in bed 4처럼 이름으로 누구 이야기인지 먼저 밝히고 침상 번호로 위치를 더해요. '
            "didn't hold … as ordered로 무엇이 지시와 달랐는지 사실만 말해요."),
    # base 그대로 — as ordered 자리, 'as he planned'는 ko '지시대로'와 어긋남
    'decoy': 'as he planned',
    # base 두 오답(보고 문장 — 약·침상·중단 여부를 바꾸면 위험하거나 정답 둘이라 둘 다 사실문)을 새 ko에 맞춰 '그분' → '헤이스 씨'
    # (이름만 듣고 정답을 고르지 않게 — 세 보기 모두 같은 이름)
    'distractorsKo': ['헤이스 씨 차트에는 항응고제 중단 지시가 분명히 적혀 있었어요.',
                      '헤이스 씨는 지금 대기실 4번 침상에서 순서를 기다리고 계세요.'],
    # base 그대로(정답 칸 0번) — 'as ___'에 printed·labeled·wished는 중단을 정하는 근거가 아님
    'blank': blank_at('ordered', ['printed', 'labeled', 'wished'], 0),
}, ['en', 'ko', 'chunks'],
    "The patient in bed 4 didn't hold his blood thinner as ordered → Mr. Hayes in bed 4 didn't hold his blood thinner as ordered."
    "(침상 번호만으로 환자를 가리킨 보고 — 이름을 함께; 검토 A K3, 이름은 오너 결정); words 그대로")
check_new(s140, 0)
KP[o] = s140['en']

# 1-4. K4 20.2 — 같은 주제가 "Don't worry…"를 틀린 말로 가르치는데 KP가 '걱정하지 말라'로 끝남 → 걱정을 인정
o = "We'll manage this — try not to worry."
OLD.append(o)
drop_word('w-try', "20.2 문장(…— try not to worry)을 바꿔 어느 문장도 태그하지 않게 됨(상황 20 단어 19 → 18)")
s202 = replace(doc, CH, 20, T20, 2, o, {
    'en': "We'll manage this — I know it's worrying.",
    'ko': '저희가 처리할게요 — 걱정되시는 거 알아요.',
    'chunks': ["We'll manage this", '— I know', "it's worrying", '.'],
    'words': ['w-manage', 'w-worry'],
    'tag': '안심·공감',
    'icon': 'faceWorried',  # base 그대로
    'why': ("We'll manage this로 환자 혼자가 아니라는 점을 먼저 말하고, I know it's worrying으로 걱정하지 말라고 막는 대신 "
            '걱정되는 마음을 그대로 인정해요.'),
    # base 'to move'는 옛 조각 'to worry' 자리였음 → 새 조각 "it's worrying"과 같은 모양(it's + -ing)·같은 장면(펌프 경보).
    # 'alarming'은 worrying과 뜻이 겹쳐 정답 둘이라 피함
    'decoy': "it's beeping",
    # 하나는 같은 틀·한 군데(들리는 worrying → 답답하다), 하나는 참인 사실(base 둘째 오답 그대로).
    # 옛 첫 오답(…너무 서두르지 마세요)은 옛 틀이라 바꿈(검토 A K4)
    'distractorsKo': ['저희가 처리할게요 — 답답하신 거 알아요.',
                      '펌프 경보는 여러 이유로 울릴 수 있어요.'],
    # base 그대로(정답 칸 0번) — 'We'll ___ this'에 record·photograph·announce는 팀이 맡아 해결한다는 뜻이 아님
    'blank': blank_at('manage', ['record', 'photograph', 'announce'], 0),
}, ['en', 'ko', 'chunks', 'words'],
    "We'll manage this — try not to worry → We'll manage this — I know it's worrying."
    "(같은 주제가 Don't worry…를 틀린 말로 가르치는데 KP가 '걱정하지 말라'로 끝남; 검토 A K4); −w-try 태그(은행에서 지움)")
check_new(s202, 0)
KP[o] = s202['en']

assert word(doc, 'w-bed')['example'] == s140['en']
assert word(doc, 'w-high')['example'] == s191['en']
assert word(doc, 'w-manage')['example'] == s202['en']
assert word(doc, 'w-worried')['example'] == "I understand you're worried about stopping your heart medicine."  # 11.0 그대로
assert word(doc, 'w-surgeon')['example'] == "I'll check back with your surgeon before we change anything."  # 11.4 그대로

# ── 2. 바뀐 상황(14·19·20)의 nuance·order ─────

# 상황 14 — slider cue·context 장면[0]·order 줄 1이 옛 14.0(The patient in bed 4…)
nuance_set(14, T14, 0, 'slider', ['cue'],
           'Preop nurse: "The patient in bed 4 took his full dose of apixaban this morning; the hold order wasn\'t followed."',
           'Preop nurse: "Mr. Hayes in bed 4 took his full dose of apixaban this morning; the hold order wasn\'t followed."',
           '옛 14.0처럼 침상 번호로만 환자를 가리킴 → 새 14.0과 같이 이름을 함께')
nuance_set(14, T14, 1, 'context', ['scenes', 0, 'en'],
           "The patient in bed 4 didn't hold his blood thinner as ordered.", s140['en'],
           '장면[0]이 옛 14.0 그대로 → 새 14.0(word order는 as ordered로 그대로 들어 있음)')
order_line(14, T14, 0, "The patient in bed 4 didn't hold his blood thinner as ordered.",
           {'en': s140['en'], 'ko': '4번 침상 헤이스 씨가 지시대로 항응고제를 중단하지 않으셨어요'})
nu14 = sit(doc, 14, T14)['nuance']
# slider 14 보기(I'll tell the surgeon and anesthesia now)는 cue의 Preop nurse에게 하는 말 — 상대가 마취과가 아니라 3인칭 아님. why는 진행 판단을 팀에 남김 — 그대로
assert nu14[0]['scale'][nu14[0]['answerAt']] == "I'll tell the surgeon and anesthesia now."
assert '간호사가 정하지 않아요' in nu14[0]['why'] and nu14[0]['example'] == "I'll also report this to the surgeon right now."
# swap 14의 오답 'Bed 4 messed up…'은 환자를 탓하는 틀린 보기(노트가 그렇게 가르침) — 그대로
assert nu14[2]['answer'] == 'I wanted to flag this before the case moves forward.'
od14 = sit(doc, 14, T14)['order']
assert [l['en'] for l in od14['lines'][1:]] == [
    'He took a full dose about six hours ago.',
    'Because of that dose, I wanted to flag this before the case moves forward.',
    "Right after telling you, I'll let the surgeon know too."]  # 줄 4의 the surgeon은 상대(마취과)가 아님 — 그대로
assert od14['why'].startswith('누가 지시를 안 지켰는지 말하고')  # 이름으로 밝히는 새 줄 1과 맞음 — 그대로

# 상황 19 — slider: 문장에서 w-surgeon이 빠짐(V15) + example이 옛 19.2
nu19 = sit(doc, 19, T19)['nuance']
nuance_set(19, T19, 0, 'slider', ['words'],
           ['w-inr', 'w-result', 'w-report', 'w-anesthesia', 'w-surgeon'],
           ['w-inr', 'w-result', 'w-report', 'w-anesthesia'],
           '19.2에서 w-surgeon이 빠져 상황 19 문장이 쓰지 않음(V15)')
nuance_set(19, T19, 0, 'slider', ['example'],
           "I'm reporting this to anesthesia and the surgeon now.", s192['en'], 'example이 옛 19.2 → 새 19.2')
nuance_set(19, T19, 0, 'slider', ['exKo'],
           '지금 마취팀과 집도의께 이걸 보고할게요.', s192['ko'], 'exKo를 새 19.2 ko로')
# slider 19 보기 'I'm telling anesthesia and the surgeon now.'는 cue의 Lab에게 하는 말 — 상대가 집도의가 아니라 그대로.
# why는 '미루거나 취소할지는 마취과와 집도의가 정하고 간호사는 정하지 않아요' — 새 19.1과 같은 방향
assert nu19[0]['cue'] == 'Lab: "Her INR just resulted at 4.8."'
assert nu19[0]['scale'][nu19[0]['answerAt']] == "I'm telling anesthesia and the surgeon now."
assert '간호사는 정하지 않아요' in nu19[0]['why']
# swap 19 — 간호사가 취소를 정하는 말을 틀린 보기로 가르침(새 19.1과 같은 방향) — 그대로
assert nu19[2]['answer'] == "Let's talk about whether to delay the case today."
assert nu19[2]['notes']['The INR is high, so surgery is cancelled.'] == '간호사가 취소를 정하는 말이라 맞지 않다.'
# order 19 — 줄 2는 수정 단계에서 이미 판정 문장이 빠지고 목표 범위라는 사실로 바뀜(줄 3 'that far above target'이 가리킴),
#  줄 4 'calling anesthesia now too'는 새 19.2와 같은 말(상대에게 더해 마취팀에도) — 그대로
od19 = sit(doc, 19, T19)['order']
assert [l['en'] for l in od19['lines']] == [
    'Her INR just resulted at 4.8.',
    "That's well above her target range.",
    "Being that far above target, she's at risk of bleeding.",
    'Given that bleeding risk, I\'m calling anesthesia now too.']

# 상황 20 — order 줄 4는 옛 20.2를 쓰지 않음(혼자가 아니라는 안심), slider·swap은 "Don't worry…"를 틀린 보기로 가르침 — 그대로
od20 = sit(doc, 20, T20)['order']
assert od20['lines'][3]['en'] == "With the team told, you won't be handling this alone."
nu20 = sit(doc, 20, T20)['nuance']
assert nu20[0]['scale'][0] == "Don't worry, it's just the pump acting up again." and nu20[0]['answerAt'] == 1
assert nu20[2]['before'][1] == "Don't worry about the alarm, it's nothing."

# ── 3. keyPhrase chunks 다시 자르기 (en 그대로) — fix-or-preop-meds-A.md §9 끝 목록(20.2는 K4로 해소) ─────
recut(2, '경구 혈당약 중단 확인', 0, 'Did you take any of your diabetes pills this morning?',
      ['Did you take', 'any of your', 'diabetes pills', 'this morning', '?'],
      ['Did you take', 'any', 'of your diabetes pills', 'this morning', '?'])
recut(3, '수술일 인슐린 조정', 1, 'Did you take your usual dose, or a smaller one?',
      ['Did you', 'take your usual dose', ', or a smaller', 'one', '?'],
      ['Did you', 'take your usual dose', ', or', 'a smaller one', '?'], {'decoy': 'a late one'},
      intended='Did you take your usual dose, or a late one?')
recut(3, '수술일 인슐린 조정', 2, "Let's compare that with what your doctor asked you to do.",
      ["Let's compare that", 'with what', 'your doctor asked', 'you to do', '.'],
      ["Let's compare that", 'with what', 'your doctor', 'asked you to do', '.'], {'decoy': 'asked you to eat'})
recut(4, '항혈소판제 복용 확인', 0, 'Do you take aspirin or any other blood-thinning pill?',
      ['Do you take', 'aspirin', 'or any other', 'blood-thinning pill', '?'],
      ['Do you take', 'aspirin', 'or', 'any other blood-thinning pill', '?'], {'decoy': 'any other sleeping pill'})
recut(4, '항혈소판제 복용 확인', 1, 'Is that a daily baby aspirin for your heart?',
      ['Is that', 'a daily', 'baby aspirin', 'for your heart', '?'],
      ['Is', 'that', 'a daily baby aspirin', 'for your heart', '?'])
recut(5, '입실 전 혈당 측정', 0, "I'm going to check your blood sugar before we go in.",
      ["I'm going to check", 'your blood sugar', 'before we', 'go in', '.'],
      ["I'm going to check", 'your blood sugar', 'before', 'we go in', '.'])
recut(5, '입실 전 혈당 측정', 1, "You'll feel a quick little poke on your finger.",
      ["You'll feel", 'a quick little', 'poke', 'on your finger', '.'],
      ["You'll", 'feel', 'a quick little poke', 'on your finger', '.'])
recut(6, '와파린 중단 브릿징', 0, 'When did you take your last warfarin dose?',
      ['When did you', 'take', 'your last', 'warfarin dose', '?'],
      ['When did you', 'take', 'your last warfarin dose', '?'], {'decoy': 'your last vitamin dose'})
recut(6, '와파린 중단 브릿징', 2, 'When was your last injection?',
      ['When was', 'your last', 'injection', '?'],
      ['When', 'was', 'your last injection', '?'], {'decoy': 'your last flu shot'})
recut(8, '메트포르민 조영 병용', 2, "I'll flag this with the team before we proceed.",
      ["I'll flag this", 'with the team', 'before we', 'proceed', '.'],
      ["I'll flag this", 'with the team', 'before', 'we proceed', '.'], {'decoy': 'we start the dye'})
recut(9, '인슐린 펌프 착용', 1, "What's your current basal rate set to?",
      ["What's your current", 'basal rate', 'set to', '?'],
      ["What's", 'your current basal rate', 'set to', '?'])
recut(10, '상시 스테로이드 복용', 1, "What's your usual daily dose?",
      ["What's your usual", 'daily', 'dose', '?'],
      ["What's", 'your usual', 'daily dose', '?'], {'decoy': 'your lowest'})
recut(14, T14, 1, 'He took a full dose about six hours ago.',
      ['He took', 'a full dose', 'about six hours', 'ago', '.'],
      ['He took', 'a full dose', 'about', 'six hours ago', '.'])
recut(15, '항응고제 미중단 응급 출혈', 2, "I'll draw a stat coag panel and stay on it.",
      ["I'll draw", 'a stat coag panel', 'and stay', 'on it', '.'],
      ["I'll draw", 'a stat coag panel', 'and', 'stay on it', '.'])
recut(17, '저혈당 의식 저하', 0, "Her blood sugar is 38 and she's not responding well.",
      ['Her blood sugar is 38', "and she's not", 'responding', 'well', '.'],
      ['Her blood sugar', 'is 38', 'and', "she's not responding well", '.'], {'decoy': "she's not sleeping well"})
recut(17, '저혈당 의식 저하', 2, 'I need another set of hands right now.',
      ['I need', 'another set', 'of hands', 'right now', '.'],
      ['I need', 'another set of hands', 'right now', '.'])
recut(18, '이중 항혈소판 스텐트 응급', 1, 'Stopping both antiplatelets raises the risk of stent thrombosis.',
      ['Stopping both antiplatelets', 'raises the risk', 'of stent', 'thrombosis', '.'],
      ['Stopping both antiplatelets', 'raises', 'the risk', 'of stent thrombosis', '.'], {'decoy': 'of stent infection'})
recut(20, T20, 0, "Let's look at your pump and your last blood sugar together.",
      ["Let's look at", 'your pump', 'and your last', 'blood sugar', 'together', '.'],
      ["Let's look at", 'your pump', 'and your last blood sugar', 'together', '.'])
# decoy를 그대로 둔 재절단 문장 — 지금 decoy가 새 조각 하나와 같은 자리·모양인지(바뀌지 않은 자리)
for si, i, slot in [(2, 0, 'this morning'), (4, 1, 'for your heart'), (5, 0, 'your blood sugar'), (5, 1, 'on your finger'),
                    (9, 1, 'set to'), (14, 1, 'a full dose'), (15, 2, 'a stat coag panel'), (17, 2, 'right now'),
                    (20, 0, 'your pump')]:
    s = doc['situations'][si]['sentences'][i]
    assert slot in s['chunks'], (si, i, slot)
    NOTE.append({'kind': 'sentence', 'index': f'{si}.{i}', 'decoy 그대로': s['decoy'], 'slot': slot,
                 'wrong': join_chunks([s['decoy'] if c == slot else c for c in s['chunks']])})

# ── 4. 남은 옛 문장·옛 주장 확인 ─────
check(doc, OLD)
raw = yaml.safe_dump(doc, allow_unicode=True, width=10000)
for bad in ['The patient in bed 4', '4번 침상 환자분', 'try not to worry', '너무 걱정하지 마세요', 'try not', '판단 전달',
            '기준을 넘었다는 판단', 'w-try', '너무 서두르지', '결과지는 원본 그대로', '와파린 작용은 비타민 K로',
            '오늘 안전하게 진행하기에는 너무 높아요', '지금 마취팀과 집도의께']:
    assert bad not in raw, bad
assert {w['id'] for w in doc['words']} >= {'w-surgeon', 'w-worried', 'w-worry', 'w-high', 'w-bed', 'w-manage'}
for si in (14, 19, 20):
    ws = {w for se in doc['situations'][si]['sentences'] for w in se['words']}
    assert len(ws) >= 8, (si, len(ws))  # V3
    for n in doc['situations'][si]['nuance']:
        assert set(n['words']) <= ws, (si, n['kind'], n['words'])  # V15
assert 'w-surgeon' not in {w for se in doc['situations'][19]['sentences'] for w in se['words']}
# 정답 칸 분포(27·27·26·26) 그대로
pos = collections.Counter(blank_pos(se) for s in doc['situations'] for se in s['sentences'])
assert pos == collections.Counter({0: 27, 1: 27, 2: 26, 3: 26}), pos
# 오답 ko 전용 어간(W19 — 주제당 5회 이하, 의문사·숫자 7회) 상위
ko_only = collections.Counter()
for s in doc['situations']:
    for se in s['sentences']:
        mine = verify_lesson_content._ko_stems(se['ko'])
        for dk in se['distractorsKo']:
            for st in verify_lesson_content._ko_stems(dk) - mine:
                ko_only[st] += 1
print('  오답 전용 어간 상위:', ko_only.most_common(6))
print('  상황별 단어 수(V3):', {si: len({w for se in doc['situations'][si]['sentences'] for w in se['words']}) for si in (14, 19, 20)})
print('  은행 단어:', len(doc['words']))
dump(doc, os.path.join(HERE, 'or-preop-meds.yaml'))
append_changes(os.path.join(HERE, 'changes-or-preop-meds.yaml'), CH)

# ── 5. 저작 입력 in-json의 keyPhrases 4줄 — 서식(indent 1) 그대로 두려고 원문 문자열을 바꾼다(다시 돌려도 같음) ─────
jp = os.path.join(HERE, 'in-or-preop-meds.json')
jraw = io.open(jp, encoding='utf-8').read()
for old, new in KP.items():
    qo, qn = json.dumps(old, ensure_ascii=False), json.dumps(new, ensure_ascii=False)
    if qo in jraw:
        assert jraw.count(qo) == 1, old
        jraw = jraw.replace(qo, qn)
    assert jraw.count(qn) == 1 and qo not in jraw, new
io.open(jp, 'w', encoding='utf-8').write(jraw)
kps = [k for s in json.loads(jraw)['situations'] for k in s['keyPhrases']]
assert all(n in kps for n in KP.values()) and not any(o in kps for o in KP)
print(f'  in-json keyPhrases {len(kps)}개 — 바꾼 {len(KP)}줄 반영')

for n in NOTE:
    print('  note:', n)
print(f'  changes {len(CH)}건 · note {len(NOTE)}건')
print('or-preop-meds.yaml 저장')
