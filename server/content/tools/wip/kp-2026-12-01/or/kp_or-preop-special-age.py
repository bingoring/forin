"""or-preop-special-age — keyPhrase 2문장 교체 + keyPhrase chunks 다시 자르기 19문장(2026-12-01 OR 묶음 9 결정, '추천대로').
base-or-preop-special-age.yaml → or-preop-special-age.yaml (+ in-or-preop-special-age.json keyPhrases 2줄, changes 이어 적기)
근거: wip/icu-or-rest/or/fix-or-preop-special-age-A.md §9 (K1 16.0·K2 17.2, KP chunks 목록 20 중 17.2 제외 19),
      kp-2026-12-01/BRIEF.md. 유지(en): 16.1(or-induction-airway도 같음)·1.0·7.1·13.0·15.0, 그 밖의 KP 전부.
대화 상대(정본 persona): 상황 16·17은 마취과 의사(16 David Cho — tagline이 succinylcholine을 요청, 기도는 그가 잡음,
17 Karen Willis — 그가 먼저 위험 재논의를 꺼냄). seed(brief·goals·tagline)는 바꾸지 않는다."""
import io, json, os, re, sys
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

doc = load(os.path.join(HERE, 'base-or-preop-special-age.yaml'))
CH = []
NOTE = []  # v45·v46 필드(order·nuance·decoy·단어 distractorsKo) 고침 — changes 목록 대상이 아님(V16은 v44만 봄)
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
        assert '려고' not in x, x  # 정답 ko에 0회 — 오답에만 넣으면 요령이 생김
        # 상대(마취과 의사)를 3인칭으로 부르지 않음
        assert '마취과' not in x and '마취팀' not in x, x
    assert min(klen(x) for x in s['distractorsKo']) <= a, ('오답 하나는 정답 길이 이하', s['ko'])
    assert len(s['tag']) <= 10, s['tag']
    assert s['icon'] in verify_lesson_content.NB_ICONS, s['icon']
    assert meaningful_chunks(s['chunks']) >= min_chunks_for(s['en']), (s['en'], s['chunks'])
    assert not dangling_chunks(s['chunks']), s['chunks']
    for w in s['words']:
        assert w in {x['id'] for x in doc['words']}, w
        assert verify_lesson_content.word_appears(s['en'], word(doc, w)['en']), (w, s['en'])


def recut(si, title, index, en, old_chunks, chunks, extra=None, old_decoy=None, decoy_why='새 조각에 맞는 자리가 없어짐(base의 틀린 조립문 그대로)'):
    """en은 그대로 두고 chunks만 구 경계로 다시 자른다(필요하면 decoy도 새 조각 자리에 맞춘다).
    old_chunks로 검토 A의 'before'와 지금 chunks가 같은지 먼저 확인한다.
    decoy를 바꿀 때는 base에서 decoy가 만들던 틀린 조립문을 그대로 남긴다(재절단이 오답의 뜻을 바꾸지 않게)."""
    s = sent(doc, si, title, index, en)
    assert join_chunks(s['chunks']) == en, (title, index)  # 수정 단계에서 en이 바뀐 KP 없음
    assert s['chunks'] == old_chunks, (title, index, s['chunks'])
    assert join_chunks(chunks) == en, (join_chunks(chunks), en)
    assert verify_lesson_content.assembles_to(chunks, en), (chunks, en)
    if old_decoy is not None:
        assert s['decoy'] == old_decoy, (title, index, s['decoy'])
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
                     'why': f"{decoy_why} — decoy {old_decoy} → 같은 자리·같은 모양으로 {extra['decoy']}"})


# ── 1. keyPhrase 문장 교체 ─────────────────────────────────────────────

T16 = '소아 유도 중 후두경련 위험'
T17 = '노쇠 환자 수술 위험 재논의'

# 1-1. K1 16.0 — 상대 마취과 의사가 마스크로 기도를 잡고 있는 장면에서 간호사가 양압 환기·턱 밀어올리기를 '하겠다'고 함
#      (tagline은 "deepen him and get me succinylcholine" — 기도 처치를 요청하지 않음) → 돕는 꼴로. goal 1 그대로
#      (goals[0] '소아 후두경련을 즉시 인지하고 지원한다').
o = "I'll apply positive pressure and jaw thrust now."
OLD.append(o)
s160 = replace(doc, CH, 16, T16, 0, o, {
    'en': "I'm ready to help with positive pressure and jaw thrust.",
    'ko': '양압 환기와 턱 밀어올리기를 도울 준비가 됐어요.',
    'chunks': ["I'm ready", 'to help', 'with positive pressure', 'and jaw thrust', '.'],
    # w-positive 헤드워드가 'positive pressure'라 w-pressure는 따로 태그하지 않음(2.1·19.0에 남음)
    'words': ['w-ready', 'w-help', 'w-positive', 'w-jaw', 'w-thrust'],
    'tag': '처치 지원',
    'icon': 'handshake2',
    'why': ('ready to help with는 처치를 맡겠다는 말이 아니라 돕는 쪽에 선다는 말이라, 마스크를 잡은 마취과 의사가 처치를 이끌어요. '
            'positive pressure와 jaw thrust를 함께 짚어 무엇을 거들지 바로 알게 해요.'),
    # 같은 자리(with positive pressure)의 같은 분야 틀린 말 — 음압은 이 장면의 처치가 아니고 ko '양압'과 어긋남.
    # w-positive 카드 오답(negative pressure)과 같은 대비. base 'and a lullaby'는 장면과 동떨어져 버림
    'decoy': 'with negative pressure',
    # 위기 문장 — 안전 우선, 하나는 같은 모양: 정답 동사(돕다)를 '-러' 목적절에 남긴 바로 앞 단계(들리는 I'm ready ↔ 곁으로 갈게요).
    #  다른 처치로 바꾸기·간호사가 직접 하기(할 준비)·지원 호출(16.2)·약 준비(16.1)·포화도(16.3)는 쓰지 않음.
    # 다른 하나는 들리는 jaw thrust의 참인 효과(base 오답 그대로 — 처치 하나의 참인 이유, 그대로 해도 해 없음).
    # base 첫 오답 '양압 환기를 하기 전에 마스크를 꽉 밀착할게요'는 간호사가 양압 환기를 한다는 뜻이라 버림
    'distractorsKo': ['양압 환기와 턱 밀어올리기를 도우러 곁으로 갈게요.',
                      '턱 밀어올리기는 혀를 들어 기도를 열어 줘요.'],
    # 'positive ___' — 다시 판정해 base 그대로 유지: positive pressure만 쓰는 말이라 ko 없이도 정답 하나,
    # volume·suction·rhythm은 같은 분야(환기·기도·심장)의 틀린 말이고 넣어 읽어도 위험한 지시가 되지 않음. 정답 칸 2번 그대로
    'blank': blank_at('pressure', ['volume', 'suction', 'rhythm'], 2),
}, ['en', 'ko', 'chunks', 'words'],
    "I'll apply positive pressure and jaw thrust now → I'm ready to help with positive pressure and jaw thrust."
    '(상대 마취과 의사가 기도를 잡고 있는데 간호사가 양압 환기·턱 밀어올리기를 하겠다고 함 — 마취과 몫의 처치는 돕는 꼴로; 검토 A K1); '
    '−w-apply 태그(14.2에 남음), +w-ready·w-help 태그')
check_new(s160)
assert s160['goal'] == 1
KP[o] = s160['en']
for wid in ('w-positive', 'w-jaw', 'w-thrust'):
    assert word(doc, wid)['example'] == s160['en'] and word(doc, wid)['exKo'] == s160['ko'], wid
assert word(doc, 'w-ready')['example'] == 'Succinylcholine is drawn up and ready.'
assert word(doc, 'w-help')['example'] == "We'll help him feel safe the whole time."

# 1-2. K2 17.2 — 상대 마취과 의사 앞에서 '마취과'를 3인칭으로 부름 → 팀 전체에 의견을 청하는 꼴로. goal 2 그대로
o17 = 'I want anesthesia to weigh in on this plan.'
OLD.append(o17)
s172 = replace(doc, CH, 17, T17, 2, o17, {
    'en': 'I want the whole team to weigh in on this plan.',
    'ko': '이 계획에 팀 전체의 의견을 듣고 싶어요.',
    'chunks': ['I want', 'the whole team', 'to weigh in', 'on this plan', '.'],
    'words': ['w-team', 'w-plan'],
    'tag': '팀 의견',
    'icon': 'speech',
    'why': ('weigh in on은 결정에 의견을 보태 달라는 관용구예요. '
            'the whole team으로 외과의·마취과·간호를 모두 논의에 불러, 한 사람의 판단으로 정하지 않게 해요.'),
    # 같은 자리(to weigh in)의 틀린 꼴 — weigh out은 '달아서 덜다'라 이 틀에서 말이 안 되고 ko와도 어긋남.
    # sign off(승인)·the whole family·his labs는 장면에서 맞는 다른 문장이 되어 피함. base 'in the hall'은 자리가 없어 버림
    'decoy': 'to weigh out',
    # 같은 틀·한 군데, 바꾼 자리는 들리는 weigh in: 의견 듣기 → 동의 받기 / 의견 듣기 → 알리기(base 두 오답과 같은 대비,
    # '마취과'를 빼고 팀으로). 의견을 듣는 대상(팀)은 바꾸지 않음
    'distractorsKo': ['이 계획에 팀 전체의 동의를 받고 싶어요.',
                      '이 계획을 팀 전체에 알리고 싶어요.'],
    # 'on this ___' — 다시 판정해 base 그대로 유지: bill·form·shift는 병원 일의 말이지만 이 장면에서 의견을 청할 대상이 아님,
    # case·decision·risk처럼 맞게 읽히는 말은 없음. 정답 칸 3번 그대로
    'blank': blank_at('plan', ['bill', 'form', 'shift'], 3),
}, ['en', 'ko', 'chunks', 'words'],
    'I want anesthesia to weigh in on this plan → I want the whole team to weigh in on this plan.'
    "(상대 마취과 의사 앞에서 '마취과'를 3인칭으로 부름; 검토 A K2); −w-anesthesia 태그(5.2·6.2·11.4·19.2에 남음), +w-team 태그")
check_new(s172)
assert s172['goal'] == 2
KP[o17] = s172['en']
assert word(doc, 'w-plan')['example'] == s172['en'] and word(doc, 'w-plan')['exKo'] == s172['ko']
assert word(doc, 'w-team')['example'] == "You'll wear a gown and mask like the rest of the team."
assert word(doc, 'w-anesthesia')['example'] == 'This keeps her safe during anesthesia.'

# 1-3. w-apply — 16.0에서 빠져 14.2 'how this applies'(적용되다)에만 남음 → ko를 정본 값 '적용되다'로(검토 A W18).
#      카드 오답(제외하다·거절하다)은 어미가 어긋나 정답이 드러나므로 같은 꼴(~되다)로 맞춤(v45 필드)
used_apply = [(si, i) for si, s in enumerate(doc['situations']) for i, se in enumerate(s['sentences']) if 'w-apply' in se['words']]
assert used_apply == [(14, 2)], used_apply
wa = word(doc, 'w-apply')
assert wa['ko'] == '적용하다' and wa['example'] == 'The team will discuss how this applies during surgery.', wa
assert wa['distractorsKo'] == ['제외하다', '거절하다'], wa['distractorsKo']
wa['ko'] = '적용되다'
wa['distractorsKo'] = ['제외되다', '거절되다']
CH.append({'kind': 'word', 'id': 'w-apply', 'fields': ['ko'],
           'why': "16.0을 돕는 꼴로 바꿔 apply는 14.2 'how this applies'(적용되다)에만 남음 — ko를 정본 값 '적용되다'로 되돌림(검토 A W18)"})
NOTE.append({'kind': 'word', 'id': 'w-apply', 'fields': ['distractorsKo'],
             'why': '제외하다·거절하다 → 제외되다·거절되다 — ko를 적용되다로 되돌려 어미를 맞춤(어미로 정답이 드러나지 않게)'})

# ── 2. 바뀐 상황(16·17)의 nuance·order — 전부 읽고 지금 값을 확인 ─────

nu16 = sit(doc, 16, T16)['nuance']
# slider 16: why가 이미 '양압 환기나 약 같은 처치는 마취과가 판단하고 시행하며, 간호사는 곁에서 돕는 역할' — 새 16.0과 같은 방향.
#  example은 16.2(지원 호출) — 그대로
assert nu16[0]['kind'] == 'slider' and nu16[0]['example'] == "I'm calling for backup and the difficult airway cart."
assert '간호사는 곁에서 돕는 역할' in nu16[0]['why']
assert nu16[0]['scale'][nu16[0]['answerAt']] == 'Call out the drop and get airway help in now'
# context 16(saturation 장면 셋)·swap 16(포화도 하락 → 도움 요청)은 16.0과 무관 — 그대로
assert nu16[1]['kind'] == 'context' and nu16[1]['word'] == 'saturation'
assert nu16[2]['kind'] == 'swap' and nu16[2]['answer'] == "His saturation is dropping, so I'm calling for help now."
# order 16: 검토 B가 이미 다시 씀 — 옛 16.0 줄 없음. 마스크는 상대가 잡고(줄 3), 간호사는 약 준비·전달만(줄 3·4) — 새 16.0과 같은 방향
od16 = sit(doc, 16, T16)['order']
assert [l['en'] for l in od16['lines']] == [
    'His oxygen saturation is dropping fast — we need to act.',
    "Because of that drop, I'm calling for backup and the difficult airway cart.",
    'While you hold the mask, succinylcholine is drawn up and ready.',
    "Say the dose, and I'll hand it to you right away."]
assert '투여 결정은 마취과 몫' in od16['why']

nu17 = sit(doc, 17, T17)['nuance']
# slider 17 example·exKo = 옛 17.2 → 새 17.2(정답 보기 'Share the concern with the surgeon and anesthesia'와 같은 방향 — 팀 전체)
assert nu17[0]['kind'] == 'slider' and nu17[0]['example'] == o17, nu17[0]['example']
assert nu17[0]['exKo'] == '이 계획에 마취과 의견도 듣고 싶어요.'
assert nu17[0]['scale'][nu17[0]['answerAt']] == 'Share the concern with the surgeon and anesthesia'
nu17[0]['example'], nu17[0]['exKo'] = s172['en'], s172['ko']
NOTE.append({'kind': 'nuance', 'situation': T17, 'index': 0, 'fields': ['example', 'exKo'], 'why': '옛 17.2 → 새 17.2'})
assert set(nu17[0]['words']) == {'w-frailty', 'w-score', 'w-reassess'}
# context 17(risk)·swap 17(I'm worried about his risk. Can you reassess?) — 17.2와 무관, 그대로
assert nu17[1]['kind'] == 'context' and nu17[1]['word'] == 'risk'
assert nu17[2]['kind'] == 'swap' and nu17[2]['answer'] == "I'm worried about his risk. Can you reassess?"
# order 17: 줄 4는 검토 B가 이미 'What's your view on that plan?'(상대에게 2인칭으로)으로 바꿈 — 새 17.2와 어긋나지 않음, 그대로
od17 = sit(doc, 17, T17)['order']
assert [l['en'] for l in od17['lines']] == [
    'His frailty markers put him at high risk today.',
    "That shows in his labs and function scores — worse than the chart summary suggests.",
    "Given that, let's page the surgeon to reassess before induction.",
    "What's your view on that plan?"]
assert od17['why'].endswith('그 계획에 대한 선생님 의견을 물어요.')

# ── 3. keyPhrase chunks 다시 자르기 (en 그대로) — fix-or-preop-special-age-A.md §9 끝 목록(17.2는 K2로 해소) ─────
#  decoy는 새 조각 하나와 같은 자리·같은 모양이어야 함. 자리가 없어진 것만 base의 틀린 조립문을 그대로 남겨 고침

recut(1, '소아 보호자 동반 안내', 1, "I'll walk you through what to expect in the room.",
      ["I'll walk you", 'through what', 'to expect', 'in the room', '.'],
      ["I'll", 'walk you through', 'what to expect', 'in the room', '.'], old_decoy='at the desk')
recut(2, '노인 피부 상태 사정', 0, "I'm checking your skin for any fragile or bruised areas.",
      ["I'm checking", 'your skin', 'for any fragile', 'or bruised areas', '.'],
      ["I'm checking", 'your skin', 'for', 'any fragile or bruised areas', '.'],
      {'decoy': 'any dry or bruised areas'}, old_decoy='for any dry')
recut(5, '소아 금식 시간 안내', 1, 'Clear liquids and solids have different cutoff times.',
      ['Clear liquids', 'and solids have', 'different cutoff times', '.'],
      ['Clear liquids and solids', 'have', 'different cutoff times', '.'],
      {'decoy': 'different meal times'}, old_decoy='for each meal',
      decoy_why="옛·새 조각 어디에도 같은 모양의 자리가 없음(문장 끝에 덧붙는 구) — 같은 'meal' 대비를 목적어 자리로")
recut(6, '노인 다약제 정리', 0, "Let's go through each medication one at a time.",
      ["Let's go", 'through each', 'medication', 'one at a time', '.'],
      ["Let's", 'go through', 'each medication', 'one at a time', '.'], old_decoy='in a bag')
recut(6, '노인 다약제 정리', 2, "I'll flag any that could interact with anesthesia.",
      ["I'll flag", 'any that could', 'interact with anesthesia', '.'],
      ["I'll flag", 'any', 'that could interact', 'with anesthesia', '.'], old_decoy='for the pharmacy')
recut(7, '소아 분리 불안 완화', 0, 'We can bring his favorite toy into the room.',
      ['We can bring', 'his favorite', 'toy', 'into the room', '.'],
      ['We', 'can bring', 'his favorite toy', 'into the room', '.'], old_decoy='his favorite book')
recut(7, '소아 분리 불안 완화', 1, "You'll stay right beside him until he's asleep.",
      ["You'll stay right", 'beside him', "until he's asleep", '.'],
      ["You'll stay", 'right beside him', "until he's asleep", '.'], old_decoy="until he's calm")
recut(7, '소아 분리 불안 완화', 2, "Let's make this feel like a calm, safe game for him.",
      ["Let's make this", 'feel like', 'a calm', ',', 'safe game', 'for him', '.'],
      ["Let's make this", 'feel like', 'a calm, safe game', 'for him', '.'],
      {'decoy': 'a loud, rough game'}, old_decoy='a loud game',
      decoy_why="자리는 남지만 새 조각 'a calm, safe game'(형용사 둘·쉼표)과 모양이 다름 — 같은 'loud' 대비에 같은 장면의 틀린 형용사 하나를 더함")
recut(10, '노인 섬망 위험 선별', 1, "We'll take steps to lower the risk of delirium.",
      ["We'll take steps", 'to lower', 'the risk', 'of delirium', '.'],
      ["We'll", 'take steps', 'to lower', 'the risk of delirium', '.'],
      {'decoy': 'the cost of delirium'}, old_decoy='to lower the cost')
recut(10, '노인 섬망 위험 선별', 2, 'Keeping your glasses and hearing aids nearby helps.',
      ['Keeping your glasses', 'and hearing aids', 'nearby helps', '.'],
      ['Keeping', 'your glasses and hearing aids', 'nearby', 'helps', '.'],
      {'decoy': 'your glasses and your phone'}, old_decoy='and your phone')
recut(13, '소아 연령별 설명법', 1, "You'll take a nap and wake up when it's all done.",
      ["You'll take a nap", 'and wake up', "when it's", 'all done', '.'],
      ["You'll take a nap", 'and wake up', 'when', "it's all done", '.'], old_decoy='and have a snack')
recut(14, '노인 사전연명의향 확인', 0, 'Thank you for telling me about your living will.',
      ['Thank you', 'for telling me', 'about your', 'living will', '.'],
      ['Thank you', 'for telling me', 'about', 'your living will', '.'], old_decoy='for showing me')
recut(14, '노인 사전연명의향 확인', 1, "Let's make sure your wishes are on the record for today.",
      ["Let's make sure", 'your wishes', 'are on', 'the record', 'for today', '.'],
      ["Let's make sure", 'your wishes', 'are', 'on the record', 'for today', '.'], old_decoy='for next year')
recut(16, T16, 1, 'Succinylcholine is drawn up and ready.',
      ['Succinylcholine is', 'drawn up', 'and ready', '.'],
      ['Succinylcholine', 'is drawn up', 'and ready', '.'], old_decoy='and labeled')
recut(16, T16, 2, "I'm calling for backup and the difficult airway cart.",
      ["I'm calling", 'for backup', 'and the difficult airway', 'cart', '.'],
      ["I'm calling", 'for backup', 'and', 'the difficult airway cart', '.'], old_decoy='for a recipe')
recut(18, '소아 급성 탈수·저혈량', 2, "Let's hold induction until his volume improves.",
      ["Let's hold", 'induction', 'until his volume', 'improves', '.'],
      ["Let's hold", 'induction', 'until', 'his volume improves', '.'],
      {'decoy': 'his hair improves'}, old_decoy='until his hair')
recut(19, '노인 심혈관 불안정 도착', 1, "I'm getting a fresh set of vitals and an EKG.",
      ["I'm getting", 'a fresh set', 'of vitals', 'and an EKG', '.'],
      ["I'm getting", 'a fresh set of vitals', 'and', 'an EKG', '.'],
      {'decoy': 'a spare set of vitals'}, old_decoy='a spare set')
recut(20, '미숙아 체온 위기', 0, "I'm raising the room and warmer temperature now.",
      ["I'm raising", 'the room and warmer', 'temperature now', '.'],
      ["I'm raising", 'the room and warmer temperature', 'now', '.'],
      {'decoy': 'the room and warmer humidity'}, old_decoy='and humidity',
      decoy_why="옛 조각에서도 깔끔히 끼울 자리가 없던 'and humidity' — 같은 'humidity' 대비를 새 명사구 자리로")
recut(20, '미숙아 체온 위기', 1, "Let's wrap her and use warmed fluids and gases.",
      ["Let's wrap her", 'and use', 'warmed fluids', 'and gases', '.'],
      ["Let's", 'wrap her', 'and use', 'warmed fluids and gases', '.'], old_decoy='and sing')
assert sum(1 for c in CH if c['kind'] == 'sentence' and c['fields'] == ['chunks']) == 19

# ── 4. 남은 옛 문장·옛 주장 확인 ─────
check(doc, OLD)
raw = yaml.safe_dump(doc, allow_unicode=True, width=10000)
for bad in ["I'll apply", 'apply positive pressure', '적용할게요', '적용하다', '마취과 의견', '마취과 동의',
            'anesthesia to weigh in', '마스크를 꽉 밀착', '마취과를 계획 논의에 초대', '제외하다', '거절하다',
            'and a lullaby']:
    assert bad not in raw, bad
assert s172['decoy'] == 'to weigh out'  # base 'in the hall'(다른 상황의 'in the hallway'는 그대로)
for si in (14, 16, 17):
    ws = {w for se in doc['situations'][si]['sentences'] for w in se['words']}
    assert len(ws) >= 8, (si, len(ws))  # V3
    for n in doc['situations'][si]['nuance']:
        assert set(n['words']) <= ws, (si, n['kind'], n['words'])  # V15
# 정답 칸 분포는 base 그대로(27·27·26·26)
import collections
pos = collections.Counter(blank_pos(se) for s in doc['situations'] for se in s['sentences'])
assert pos == collections.Counter({0: 27, 1: 27, 2: 26, 3: 26}), pos
print('  상황별 단어 수(V3):', {si: len({w for se in doc['situations'][si]['sentences'] for w in se['words']}) for si in (14, 16, 17)})
print('  은행 단어:', len(doc['words']), '· 정답 칸 분포:', dict(sorted(pos.items())))
for s in (s160, s172):
    print(f"  {s['en']} | {s['ko']}({klen(s['ko'])}) | {s['distractorsKo'][0]}({klen(s['distractorsKo'][0])}) | "
          f"{s['distractorsKo'][1]}({klen(s['distractorsKo'][1])}) | decoy {s['decoy']} | blank {s['blank']['answer']} "
          f"{[x['en'] for x in s['blank']['options']]}")
dump(doc, os.path.join(HERE, 'or-preop-special-age.yaml'))
append_changes(os.path.join(HERE, 'changes-or-preop-special-age.yaml'), CH)

# ── 5. 저작 입력 in-json의 keyPhrases 2줄 — 서식(indent 1) 그대로 두려고 원문 문자열을 바꾼다(다시 돌려도 같음) ─────
jp = os.path.join(HERE, 'in-or-preop-special-age.json')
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
print('or-preop-special-age.yaml 저장')
