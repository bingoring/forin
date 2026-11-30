"""or-preop-anxiety — keyPhrase 3문장 교체 + keyPhrase chunks 다시 자르기 22문장(2026-11-30 OR 묶음 8 결정, '추천대로').
base-or-preop-anxiety.yaml → or-preop-anxiety.yaml (+ in-or-preop-anxiety.json keyPhrases 3줄, changes 이어 적기)
근거: wip/icu-or-rest/or/fix-or-preop-anxiety-A.md §9 (K1 7.1·K2 7.2·K3 4.2, KP chunks 목록 23 중 7.1 제외 22),
      kp-2026-11-30b/BRIEF.md. 유지(en): 19.1·9.0·1.1·12.0·15.0·15.2·19.0·6.1·14.0·4.0·4.1·7.0·8.2·17.2·20.2.
대화 상대(정본 persona): 21개 상황 모두 환자(상황 4는 Susan Bennett — 남편은 제3자, 상황 7은 Ellen Brooks,
상황 19는 Derek Hall). 새 seed(상황 7 brief·goals·skills, 상황 19 brief·goals[1])는 메인 세션이 정본에서 고친다."""
import io, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/charming-maxwell-cf577d/server/content/tools'
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, TOOLS)
import kp_common
from kp_common import *  # noqa
import verify_lesson_content
from verify_lesson_content import min_chunks_for, meaningful_chunks, dangling_chunks
assert verify_lesson_content.__file__.startswith(TOOLS + '/'), verify_lesson_content.__file__
assert kp_common.__file__.startswith(os.path.dirname(HERE) + '/'), kp_common.__file__
assert kp_common.MARK == 'keyPhrase 교체(2026-11-30 사용자 결정, 묶음 8)', kp_common.MARK

doc = load(os.path.join(HERE, 'base-or-preop-anxiety.yaml'))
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


def check_new(s):
    assert len(re.findall(r'(?<![\w-])' + re.escape(s['blank']['answer']) + r'(?![\w-])', s['en'])) == 1, s['en']
    assert s['blank']['answer'] in [o['en'] for o in s['blank']['options']]
    assert blank_in_one_chunk(s), (s['en'], s['blank']['answer'], s['chunks'])
    assert s['decoy'] not in s['chunks'] and s['decoy'] not in s['en'], s['decoy']
    assert len(s['distractorsKo']) == 2 and s['ko'] not in s['distractorsKo']
    assert len(set(s['distractorsKo'])) == 2
    a = klen(s['ko'])
    for x in s['distractorsKo']:
        b = klen(x)
        assert max(a, b) / min(a, b) <= 1.25 or abs(a - b) <= 3, (s['ko'], x, a, b)
        assert '려고' not in x, x  # 주제 전체 정답·오답 0회 — 오답에만 넣으면 요령이 생김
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


def set_goal(si, title, index, en, old, new, why):
    s = sent(doc, si, title, index, en)
    assert s['goal'] == old, (title, index, s['goal'])
    s['goal'] = new
    CH.append({'kind': 'sentence', 'situation': title, 'index': index, 'fields': ['goal'], 'why': why})


def recut(si, title, index, en, old_chunks, chunks, extra=None):
    """en은 그대로 두고 chunks만 구 경계로 다시 자른다(필요하면 decoy도 새 조각 자리에 맞춘다).
    old_chunks로 검토 A의 'before'와 지금 chunks가 같은지 먼저 확인한다.
    decoy를 바꿀 때는 base에서 decoy가 만들던 틀린 조립문을 그대로 남긴다(재절단이 오답의 뜻을 바꾸지 않게)."""
    s = sent(doc, si, title, index, en)
    assert s['chunks'] == old_chunks, (title, index, s['chunks'])
    assert join_chunks(chunks) == en, (join_chunks(chunks), en)
    assert verify_lesson_content.assembles_to(chunks, en), (chunks, en)
    s['chunks'] = chunks
    if extra:
        s.update(extra)
    assert s['decoy'] not in s['chunks'] and s['decoy'] not in s['en'], s['decoy']
    assert meaningful_chunks(s['chunks']) >= min_chunks_for(s['en']), (s['en'], s['chunks'])
    assert not dangling_chunks(s['chunks']), s['chunks']
    assert blank_in_one_chunk(s), (title, index, s['blank']['answer'], s['chunks'])
    CH.append({'kind': 'sentence', 'situation': title, 'index': index, 'fields': ['chunks'],
               'why': f"keyPhrase chunks가 구 경계를 끊음({' / '.join(old_chunks[:-1])}) → {' / '.join(chunks[:-1])} — 문장은 그대로"})
    if extra and 'decoy' in extra:
        NOTE.append({'kind': 'sentence', 'situation': title, 'index': index, 'fields': ['decoy'],
                     'why': f"새 조각에 맞는 자리가 없어진 decoy를 같은 자리·같은 모양으로({extra['decoy']}) — base와 같은 틀린 조립문"})


def order_line(si, title, li, old_en, new):
    od = sit(doc, si, title)['order']
    l = od['lines'][li]
    assert l['en'] == old_en, (title, li, l['en'])
    l.update(new)
    assert len(l['en'].split()) <= 15, l['en']
    assert l['icon'] in verify_lesson_content.NB_ICONS, l['icon']
    NOTE.append({'kind': 'order', 'situation': title, 'line': li, 'fields': sorted(new)})


def order_why(si, title, old, new):
    od = sit(doc, si, title)['order']
    assert od['why'] == old, (title, od['why'])
    od['why'] = new
    NOTE.append({'kind': 'order', 'situation': title, 'fields': ['why']})


# ── 1. keyPhrase 문장 교체 ─────────────────────────────────────────────

# 1-1. K1 7.1 마취 각성 못할까 두려움 — 마취 안전성(위험의 크기) 설명은 마취과 몫, 간호사가 '아주 안전하다'고 단정
#      → 마취팀이 설명하도록 잇기. 새 goals[1] '위험에 대한 질문은 마취팀에 연결한다'에 맞춰 goal 1 → 2
T7 = '마취 각성 못할까 두려움'
o = 'Modern anesthesia is very safe and carefully controlled.'
OLD.append(o)
drop_word('w-modern', '7.1 문장(Modern anesthesia is very safe…)을 마취팀 연결 문장으로 바꿔 어느 문장도 태그하지 않게 됨')
drop_word('w-carefully', '7.1 문장(…and carefully controlled)을 마취팀 연결 문장으로 바꿔 어느 문장도 태그하지 않게 됨')
s71 = replace(doc, CH, 7, T7, 1, o, {
    'en': 'Your anesthesia team can explain how they keep you safe.',
    'ko': '마취팀이 어떻게 안전하게 지켜 드리는지 직접 설명해 드릴 수 있어요.',
    'chunks': ['Your anesthesia team', 'can explain', 'how', 'they keep you safe', '.'],
    'words': ['w-anesthesia', 'w-team', 'w-explain', 'w-keep', 'w-safe'],
    'goal': 2,
    'tag': '설명 연결',
    'icon': 'speech',
    'why': ('can explain으로 안전에 대한 설명은 간호사가 대신 단정하지 않고 마취팀이 직접 하도록 이어 줘요. '
            "how they keep you safe는 '안전하다'고 못 박는 대신 그들이 무엇을 해서 지켜 주는지 들을 수 있다고 알려요."),
    # 같은 자리(how)의 다른 의문사 — 'explain why they keep you safe'는 장면에서 하지 않을 말이고 ko '어떻게'와 다름.
    # 설명하는 사람을 바꾸는 조각(your surgeon…)은 호출 대상 바꾸기, 'safely'는 ko '안전하게'와 맞게 읽혀 피함
    'decoy': 'why',
    # 둘 다 같은 틀·한 군데: 들리는 safe → 체온(해 없는 다른 돌봄), 들리는 explain → 보여 드리다.
    # 설명하는 사람 바꾸기·간호사가 직접 설명·결과 보장·환자 3인칭은 쓰지 않음
    'distractorsKo': ['마취팀이 어떻게 체온을 유지해 드리는지 직접 설명해 드릴 수 있어요.',
                      '마취팀이 어떻게 안전하게 지켜 드리는지 직접 보여 드릴 수 있어요.'],
    # 'keep you ___' — asleep·comfortable·warm·calm은 장면에서 맞게 읽혀 정답 둘 → 장면에서 틀린 말(awake는 같은 분야의 반대)
    'blank': blank_at('safe', ['busy', 'awake', 'moving'], 2),
}, ['en', 'ko', 'chunks', 'words', 'goal'],
    'Modern anesthesia is very safe and carefully controlled → Your anesthesia team can explain how they keep you safe.'
    "(마취 안전성 설명은 마취과 몫 — 간호사가 '아주 안전하다'고 단정; 검토 A K1); −w-modern·w-control·w-carefully, +w-team·w-explain·w-keep 태그; "
    "goal 1 → 2(새 goals[1] '위험에 대한 질문은 마취팀에 연결한다')")
check_new(s71)
KP[o] = s71['en']

# 1-2. K2 7.2 — ensure가 순조로운 각성이라는 결과를 보장 → as smoothly as possible로 돕는 일만 말함
o = "Waking up smoothly is exactly what they're trained to ensure."
OLD.append(o)
drop_word('w-exactly', '7.2 문장(…is exactly what they\'re trained to ensure)을 바꿔 어느 문장도 태그하지 않게 됨')
drop_word('w-ensure', '7.2 문장(…trained to ensure — 결과 보장)을 바꿔 어느 문장도 태그하지 않게 됨')
s72 = replace(doc, CH, 7, T7, 2, o, {
    'en': "They're trained to help you wake up as smoothly as possible.",
    'ko': '그분들은 최대한 순조롭게 깨어나시도록 돕는 훈련을 받았어요.',
    'chunks': ["They're trained", 'to help you', 'wake up', 'as smoothly as possible', '.'],
    'words': ['w-train', 'w-help', 'w-wake', 'w-smoothly'],
    'tag': '전문성',
    'icon': 'shield',
    'why': ('as smoothly as possible은 결과를 약속하지 않고 할 수 있는 만큼 순조롭게 돕는다는 뜻이에요. '
            "They're trained to help…로 깨어나는 일을 돕도록 훈련받은 사람들이 곁에 있다는 점을 말해요."),
    # 같은 자리(wake up)의 틀린 꼴 — help you 뒤에는 동사 원형. 'fall asleep'은 장면에서 맞는 다른 문장이라 피함
    'decoy': 'woke up',
    # 둘 다 같은 틀·한 군데: 들리는 wake up → 잠들다, 들리는 smoothly → 빠르게. 보장 표현 없음
    'distractorsKo': ['그분들은 최대한 순조롭게 잠드시도록 돕는 훈련을 받았어요.',
                      '그분들은 최대한 빠르게 깨어나시도록 돕는 훈련을 받았어요.'],
    # 메인 세션(2026-11-30): asked·told는 새 문장에 넣어도 말이 돼 정답 둘 — 넣으면 틀린 말이 되는 late·afraid로(정답 칸 0번)
    'blank': blank_at('trained', ['paid', 'late', 'afraid'], 0),
    # 메인 세션(2026-11-30): 마취팀의 전문성을 말하는 문장이라 새 goals[0](마취팀이 지켜본다는 사실)에 가까움 — goal 2 → 1
    'goal': 1,
}, ['en', 'ko', 'chunks', 'words', 'goal'],
    "Waking up smoothly is exactly what they're trained to ensure → They're trained to help you wake up as smoothly as possible."
    '(ensure가 순조로운 각성이라는 결과를 보장; 검토 A K2); −w-exactly·w-ensure, +w-help 태그. '
    "goal 2 → 1(마취팀 전문성 문장이라 새 goals[0] '마취팀이 계속 지켜본다는 사실을 쉬운 말로 알린다'에 가까움)")
check_new(s72)
KP[o] = s72['en']

# 1-3. K3 4.2 가족 면회 안내 — As soon as가 회복실 도착 즉시 면회를 약속(면회 시점·방식은 병원 방침과 환자 상태에 따름)
T4 = '가족 면회 안내'
o = "As soon as you're in recovery, we'll bring him to see you."
OLD.append(o)
s42 = replace(doc, CH, 4, T4, 2, o, {
    'en': "Once you're settled in recovery, we'll bring him to see you.",
    'ko': '회복실에서 안정되시면 남편분을 모셔 올게요.',
    'chunks': ["Once you're settled", 'in recovery', ", we'll bring him", 'to see you', '.'],
    'words': ['w-recovery', 'w-bring'],
    'tag': '재회 안내',
    'icon': 'hospital',
    'why': ("Once you're settled는 회복실에 오자마자가 아니라 자리를 잡고 안정된 뒤라는 조건이라, 지킬 수 있는 시점만 말해요. "
            'bring him to see you는 간호사가 남편을 데려온다는 말이라 가족이 길을 헤매지 않아요.'),
    # base 'to your room'은 'we'll bring him to your room'(병실로 모셔 올게요)으로 새 ko에 반쯤 맞게 읽힘
    # → 같은 자리(Once you're settled)의 다른 상태. 'awake'는 옛 즉시 약속에 가까운 맞는 문장이라 피함
    'decoy': "Once you're asleep",
    # base 두 오답(…옮기시면 바로…)은 옛 즉시 약속이고 '전화드릴게요'는 정답 행동 대신 다른 일 → 둘 다 새로.
    # 하나는 같은 틀·한 군데(들리는 recovery → 병실), 하나는 해 없는 참인 사실(면회 방식은 병원 방침 — slider 4와 같은 방향).
    # '깨어나시면'은 KP를 바꿔 없앤 이른 면회 약속을 되살리고, 5.2 정답이 '안정되고 깨어나시면'을 한 조건으로 묶어 뜻이 갈리지 않아 피함
    'distractorsKo': ['병실에서 안정되시면 남편분을 모셔 올게요.',
                      '회복실 면회 시간은 병원마다 달라요.'],
    # 'settled in ___' — base의 pain·line은 새 틀에서 말이 안 돼 읽기만으로 걸러짐. your room·the ICU·pre-op은
    # 장면에서 맞게 읽힐 수 있어 피하고, 이 환자가 지나지 않는 병원 안 자리로(정답 칸 0번 그대로)
    'blank': blank_at('recovery', ['surgery', 'triage', 'radiology'], 0),
}, ['en', 'ko', 'chunks', 'words'],
    "As soon as you're in recovery, we'll bring him to see you → Once you're settled in recovery, we'll bring him to see you."
    '(As soon as가 도착 즉시 면회를 약속 — 시점·방식은 병원 방침과 환자 상태에 따름; 검토 A K3); −w-soon 태그(1.5에 남음, example도 1.5)')
check_new(s42)
KP[o] = s42['en']
assert word(doc, 'w-soon')['example'] == "I'll check on you again soon."
assert word(doc, 'w-bring')['example'] == s42['en']

# ── 2. 바뀐 상황의 order·nuance ─────

# 상황 4 order 줄 4 = 옛 KP 그대로 → 새 KP로, why의 '회복실에 오면'도
order_line(4, T4, 3, "As soon as you're in recovery, we'll bring him to see you.",
           {'en': s42['en'], 'ko': '회복실에서 안정되시면 남편분을 모셔 올게요'})
order_why(4, T4,
          '수술실에 가기 직전까지 함께 있을 수 있다고 알리고, 그다음 가족 대기실에서 기다리며 수술 중 소식을 듣고, 회복실에 오면 만나게 된다고 시간 순서로 말해요.',
          '수술실에 가기 직전까지 함께 있을 수 있다고 알리고, 그다음 가족 대기실에서 기다리며 수술 중 소식을 듣고, '
          '회복실에서 안정되면 남편분을 모셔 온다고 시간 순서로 말해요.')
nu4 = sit(doc, 4, T4)['nuance']
# slider 4(병원 방침대로, 동반을 먼저 약속하지 않음)·swap 4는 새 KP와 같은 방향 — 그대로
assert nu4[0]['kind'] == 'slider' and '먼저 약속하지 않고 병원 방침대로' in nu4[0]['why']
assert nu4[2]['kind'] == 'swap' and nu4[2]['answer'] == "He'll wait in the lounge, and we'll update him."
# context 4 fix 'as soon as there's news'는 재회가 아니라 소식 알림 약속(상황 1 swap이 같은 말을 지킬 수 있는 약속으로 가르침) — 그대로
assert nu4[1]['scenes'][2]['fix'] == "Please have a seat in the lounge, and we'll come find you as soon as there's news."

# 상황 7 — order 줄 3·4는 수정 단계에서 이미 옛 문장(That's why modern anesthesia…·ensure)이 빠짐.
#  줄 3 'how they keep you safe'는 새 K1과 같은 말이고 감시 사실(새 goals[0])을, 줄 4는 마취과 연결(새 goals[1])을 말함 — 그대로
od7 = sit(doc, 7, T7)['order']
assert [l['en'] for l in od7['lines']] == [
    "The anesthesia team monitors you every second you're asleep.",
    "They're always watching your heart and your breathing.",
    'Watching that closely is how they keep you safe.',
    'Your anesthesiologist will talk with you about all of this before surgery.']
# why의 '매초'는 KO5로 바뀐 줄 1 ko(매 순간)와 어긋난 옛 번역 — 맞춤
order_why(7, T7,
          '마취팀이 잠든 동안 매초 지켜본다고 시작하고, 심장과 호흡을 본다고 구체화한 뒤, 그렇게 지켜보는 것이 안전을 지키는 방법이라고 잇고, '
          '자세한 이야기는 마취과 선생님이 직접 한다고 맺어요.',
          '마취팀이 잠든 동안 매 순간 지켜본다고 시작하고, 심장과 호흡을 본다고 구체화한 뒤, 그렇게 지켜보는 것이 안전을 지키는 방법이라고 잇고, '
          '자세한 이야기는 마취과 선생님이 직접 한다고 맺어요.')
nu7 = sit(doc, 7, T7)['nuance']
# slider·context·swap 7: 감시 사실만 말하고 보장하지 않음, 위험 설명은 마취과 — 새 seed와 같은 방향(그대로)
assert nu7[0]['kind'] == 'slider' and '위험에 대한 구체적인 설명은 마취과 의사가 해요' in nu7[0]['why']
assert nu7[2]['kind'] == 'swap' and nu7[2]['answer'] == 'The team will be monitoring you the whole time.'

# ── 3. 상황 19 — 새 seed(거부 의사를 마취팀에 알리고 곁에서 두려움을 듣는다)와 goal·order 맞추기 ─────
T19 = '유도 중 극도 저항'
# 새 goals[1]은 '거부 의사를 마취팀에 알리고 곁에서 두려움을 듣는다' — 두려움을 말하게 하는 19.3이 여기, 마스크 설명 19.1은 goals[0](안정)
set_goal(19, T19, 3, "It's okay to be scared — tell me what's scaring you.", 1, 2,
         "새 goals[1] '거부 의사를 마취팀에 알리고 곁에서 두려움을 듣는다'(seed 변경, 오너 결정) — 두려움을 말하게 하는 문장이라 goal 1 → 2")
set_goal(19, T19, 1, 'The mask is only oxygen to help you rest.', 2, 1,
         "새 goals[1]은 거부 의사 알리기·두려움 듣기(seed 변경, 오너 결정) — 마스크가 무엇인지 알려 안정시키는 문장이라 goals[0] '불안을 안정시킨다'로 goal 2 → 1")
# order 19 — 줄 2·3('That's it — this mask is giving you oxygen' · 'Take slow breaths through it')은 거부하는 환자를
#  마스크로 계속 숨 쉬게 이끄는 흐름(옛 seed '저항 속에서 안전을 확보')이고, 'That's it'은 순응을 전제함.
#  새 seed대로 두려움을 듣고 마취팀에 알리는 흐름으로. 마스크를 떼거나 멈춘다는 약속은 넣지 않음(마취팀 몫).
#  줄 1(KP 19.0)은 그대로, 줄끼리는 Keep looking ← look at me, telling me ← tell me, they ← the anesthesia team으로 묶음
od19 = sit(doc, 19, T19)['order']
assert od19['lines'][0]['en'] == "I've got you — you're safe, just look at me."
order_line(19, T19, 1, "That's it — this mask is giving you oxygen.",
           {'en': "Keep looking at me and tell me what's scaring you.", 'icon': 'faceWorried',
            'ko': '저를 계속 보시면서 뭐가 무서운지 말씀해 주세요', 'note': '듣기'})
order_line(19, T19, 2, 'Take slow breaths through it.',
           {'en': "Thank you for telling me — I'll let the anesthesia team know right now.", 'icon': 'speech',
            'ko': '말씀해 주셔서 고마워요 — 지금 바로 마취팀에 알릴게요', 'note': '알림'})
order_line(19, T19, 3, "With each of those breaths, we're staying right beside you.",
           {'en': "While they talk it over with you, we're staying right beside you.",
            'ko': '마취팀이 함께 이야기 나누는 동안 저희가 바로 곁에 있을게요', 'note': '곁에'})
order_why(19, T19,
          '붙잡아 주며 안전하다고 말하고 눈을 맞추게 한 뒤, 잘 따라 한다고 받으며 마스크로 산소가 나온다고 알리고, 그것으로 천천히 숨 쉬게 한 다음, '
          '그 숨마다 곁에 있겠다고 맺어요.',
          '붙잡아 주며 안전하다고 말하고 눈을 맞추게 한 뒤, 계속 눈을 맞춘 채 무엇이 무서운지 말하게 하고, 들은 두려움과 거부 의사를 마취팀에 알린 다음, '
          '마취팀이 함께 이야기하는 동안 곁에 있겠다고 맺어요. Keep looking, telling me, they가 앞 줄을 가리켜 순서가 하나로 정해져요.')
nu19 = sit(doc, 19, T19)['nuance']
# slider 19(곁에서 차분히, 마취 담당자가 이끔·상황을 알림)·context(차트 'anesthesia aware')·swap(곁에 있음) — 새 seed와 같은 방향(그대로)
assert nu19[0]['kind'] == 'slider' and nu19[0]['scale'][0] == 'Stay beside him, speak calmly, let anesthesia lead'
assert '상황을 마취 담당자에게 알려요' in nu19[0]['why']
assert nu19[1]['scenes'][1]['en'] == 'Pt pulled the mask off at induction; anesthesia aware.'

# ── 4. keyPhrase chunks 다시 자르기 (en 그대로) — fix-or-preop-anxiety-A.md §9 끝 목록(7.1은 K1으로 해소) ─────
recut(0, '수술 절차 간단 설명', 1, "First we'll take you back, then the anesthesia team will get you comfortable.",
      ["First we'll take you back", ', then the anesthesia team', 'will get you', 'comfortable', '.'],
      ['First', "we'll take you back", ', then the anesthesia team', 'will get you comfortable', '.'])
recut(0, '수술 절차 간단 설명', 2, "You'll wake up in the recovery room when it's all done.",
      ["You'll wake up", 'in the recovery room', "when it's all", 'done', '.'],
      ["You'll wake up", 'in the recovery room', 'when', "it's all done", '.'])
recut(2, '불안 감정 경청', 0, 'It sounds like a lot is on your mind right now.',
      ['It sounds like', 'a lot is', 'on your mind', 'right now', '.'],
      ['It sounds like', 'a lot', 'is on your mind', 'right now', '.'])
recut(2, '불안 감정 경청', 2, "I'm right here, and you can tell me whatever you're feeling.",
      ["I'm right here", ', and you', 'can tell me', "whatever you're feeling", '.'],
      ["I'm right here", ', and', 'you can tell me', "whatever you're feeling", '.'])
recut(3, '심호흡 이완 유도', 0, "Let's take a slow breath in together through your nose.",
      ["Let's take", 'a slow breath', 'in together', 'through your nose', '.'],
      ["Let's take", 'a slow breath in', 'together', 'through your nose', '.'])
recut(3, '심호흡 이완 유도', 1, "Now breathe out gently, like you're blowing out a candle.",
      ['Now breathe out gently', ", like you're", 'blowing out', 'a candle', '.'],
      ['Now breathe out gently', ', like', "you're blowing out", 'a candle', '.'])
recut(3, '심호흡 이완 유도', 2, "You're doing great — let's do that a few more times.",
      ["You're doing great", "— let's do that", 'a few more', 'times', '.'],
      ["You're doing great", "— let's", 'do that', 'a few more times', '.'], {'decoy': 'many more times'})
recut(5, '회복 과정 설명', 1, 'A nurse will be watching you closely as the anesthesia wears off.',
      ['A nurse will be watching you', 'closely', 'as the anesthesia', 'wears off', '.'],
      ['A nurse will be watching you', 'closely', 'as', 'the anesthesia wears off', '.'], {'decoy': 'the anesthesia kicks in'})
recut(8, '이전 나쁜 수술 경험', 0, 'That sounds like a really frightening experience last time.',
      ['That sounds', 'like a really frightening', 'experience', 'last time', '.'],
      ['That sounds', 'like', 'a really frightening experience', 'last time', '.'])
recut(8, '이전 나쁜 수술 경험', 2, "We'll listen to you closely and stay ahead of your pain this time.",
      ["We'll listen to you", 'closely', 'and stay ahead', 'of your pain this time', '.'],
      ["We'll listen to you", 'closely', 'and stay ahead of your pain', 'this time', '.'])
recut(10, '정보 과다 요구 환자', 1, 'Let me focus on what matters most for you today.',
      ['Let me focus', 'on what matters', 'most for you', 'today', '.'],
      ['Let me focus', 'on what matters most', 'for you', 'today', '.'])
recut(10, '정보 과다 요구 환자', 2, 'Your surgeon can answer the more detailed medical questions.',
      ['Your surgeon can answer', 'the more', 'detailed medical', 'questions', '.'],
      ['Your surgeon', 'can answer', 'the more detailed', 'medical questions', '.'], {'decoy': 'medical bills'})
recut(11, '침묵·회피 불안 환자', 2, "I'm here whenever you feel like talking.",
      ["I'm here", 'whenever you feel', 'like talking', '.'],
      ["I'm here", 'whenever', 'you feel like talking', '.'], {'decoy': 'you feel like resting'})
recut(12, '소아 놀이 통한 안심', 0, "The sleepy air smells a little funny, but it doesn't hurt at all.",
      ['The sleepy air smells', 'a little funny', ", but it doesn't", 'hurt at all', '.'],
      ['The sleepy air smells', 'a little funny', ', but', "it doesn't hurt at all", '.'])
recut(12, '소아 놀이 통한 안심', 1, 'You can hold your teddy bear the whole time.',
      ['You can hold', 'your teddy bear', 'the whole', 'time', '.'],
      ['You', 'can hold', 'your teddy bear', 'the whole time', '.'])
recut(13, '통역 통한 불안 완화', 0, "I'm going to bring an interpreter so we understand each other clearly.",
      ["I'm going to bring", 'an interpreter', 'so we understand', 'each other clearly', '.'],
      ["I'm going to bring", 'an interpreter', 'so we understand each other', 'clearly', '.'])
recut(13, '통역 통한 불안 완화', 1, "Please take your time — we're in no rush.",
      ['Please take', 'your time', "— we're in", 'no rush', '.'],
      ['Please take', 'your time', "— we're", 'in no rush', '.'], {'decoy': 'in the lobby'})
recut(13, '통역 통한 불안 완화', 2, 'I want to make sure you feel safe and informed.',
      ['I want to make', 'sure you feel', 'safe and', 'informed', '.'],
      ['I want to', 'make sure', 'you feel', 'safe and informed', '.'])
recut(16, '수술 직전 거부 의사', 0, "It's your right to change your mind, and I'll respect that.",
      ["It's your right", 'to change your mind', ", and I'll", 'respect that', '.'],
      ["It's your right", 'to change your mind', ', and', "I'll respect that", '.'], {'decoy': "I'll write that down"})
recut(16, '수술 직전 거부 의사', 2, "I'll let your surgeon know so we can talk it through together.",
      ["I'll let your surgeon know", 'so we can talk', 'it through', 'together', '.'],
      ["I'll let your surgeon know", 'so', 'we can talk it through', 'together', '.'], {'decoy': 'we can read it through'})
recut(17, '자해 위험 표현', 0, "I'm really glad you told me how you're feeling.",
      ["I'm really glad", 'you told me', "how you're", 'feeling', '.'],
      ["I'm really glad", 'you told me', 'how', "you're feeling", '.'])
recut(18, '과호흡 진정 요구', 2, 'The tingling will ease as your breathing settles.',
      ['The tingling will ease', 'as your', 'breathing settles', '.'],
      ['The tingling', 'will ease', 'as', 'your breathing settles', '.'], {'decoy': 'your pain settles'})

# ── 5. 남은 옛 문장·옛 주장 확인 ─────
check(doc, OLD)
raw = yaml.safe_dump(doc, allow_unicode=True, width=10000)
for bad in ['Modern anesthesia', 'modern anesthesia', 'very safe', 'carefully controlled', 'is exactly what', 'to ensure',
            "As soon as you're in recovery", 'as soon as you\'re in recovery', '옮기시면 바로', '아주 안전', '바로 그들이',
            '신중하게 조절', '회복실에 오면 만나게', '매초', "That's it — this mask", 'Take slow breaths through it',
            'With each of those breaths', '그것으로 천천히 숨 쉬게', '잘 따라 한다고', 'w-modern', 'w-carefully', 'w-exactly',
            'w-ensure', '회복실에서 깨어나시면 남편분']:
    assert bad not in raw, bad
used = {w for s in doc['situations'] for se in s['sentences'] for w in se['words']}
for si in (4, 7, 19):
    ws = {w for se in doc['situations'][si]['sentences'] for w in se['words']}
    assert len(ws) >= 8, (si, len(ws))  # V3
    for n in doc['situations'][si]['nuance']:
        assert set(n['words']) <= ws, (si, n['kind'], n['words'])  # V15
print('  상황별 단어 수(V3):', {si: len({w for se in doc['situations'][si]['sentences'] for w in se['words']}) for si in (4, 7, 19)})
print('  은행 단어:', len(doc['words']))
dump(doc, os.path.join(HERE, 'or-preop-anxiety.yaml'))
append_changes(os.path.join(HERE, 'changes-or-preop-anxiety.yaml'), CH)

# ── 6. 저작 입력 in-json의 keyPhrases 3줄 — 서식(indent 1) 그대로 두려고 원문 문자열을 바꾼다(다시 돌려도 같음) ─────
jp = os.path.join(HERE, 'in-or-preop-anxiety.json')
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
print('or-preop-anxiety.yaml 저장')
