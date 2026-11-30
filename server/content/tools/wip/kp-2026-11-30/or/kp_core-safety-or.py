"""core-safety-or — keyPhrase 4문장 교체 + keyPhrase chunks 다시 자르기(2026-11-30 OR 묶음 7 결정, '추천대로').
base-core-safety-or.yaml → core-safety-or.yaml (+ in-core-safety-or.json의 keyPhrases 4줄, changes 이어 적기)
근거: wip/icu-or-rest/or/fix-core-safety-or-A.md §9 (K1 16.2·K2 16.1·K3 10.1·K6 20.2, KP chunks 목록 13문장),
      kp-2026-11-30/BRIEF.md. 유지: K4 17.0(en — 재절단만)·K5 7.2·K7 4.1, 15.3·15.2·9.2·17.1·17.2·18.2·14.0, 15.0(엠대시).
대화 상대(정본 persona): 1·9·14 외과의, 3·7·12·16 소독간호사, 나머지 순회간호사."""
import io, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, '/Users/ywyeom/private/forin-2-9/server/content/tools')
from kp_common import *  # noqa
from verify_lesson_content import min_chunks_for, meaningful_chunks, dangling_chunks

doc = load(os.path.join(HERE, 'base-core-safety-or.yaml'))
CH = []
NOTE = []  # v45·v46 필드(order·nuance·cue·distractorsKo) 고침 — changes 목록 대상이 아님(V16은 v44만 봄)
OLD = []


def klen(s):
    return len(re.sub(r'\s', '', s))


def len_ok(ko, dks):
    a = klen(ko)
    for x in dks:
        b = klen(x)
        assert max(a, b) / min(a, b) <= 1.25 or abs(a - b) <= 3, (ko, x, a, b)
    assert min(klen(x) for x in dks) <= a, ('오답 하나는 정답 길이 이하', ko, dks)


def blank_at(answer, others, pos):
    """정답 칸을 base 자리 그대로(blank()는 정답을 맨 앞에 둔다)."""
    b = blank(answer, others)
    o = b['options'][1:]
    o.insert(pos, {'en': answer})
    b['options'] = o
    return b


def check_new(s):
    assert len(re.findall(r'(?<![\w-])' + re.escape(s['blank']['answer']) + r'(?![\w-])', s['en'])) == 1, s['en']
    assert s['blank']['answer'] in [o['en'] for o in s['blank']['options']]
    assert s['decoy'] not in s['chunks'] and s['decoy'] not in s['en'], s['decoy']
    assert len(s['distractorsKo']) == 2 and s['ko'] not in s['distractorsKo']
    assert len(set(s['distractorsKo'])) == 2
    len_ok(s['ko'], s['distractorsKo'])
    assert len(s['tag']) <= 10, s['tag']
    assert meaningful_chunks(s['chunks']) >= min_chunks_for(s['en']), (s['en'], s['chunks'])
    assert not dangling_chunks(s['chunks']), s['chunks']
    for w in s['words']:
        assert w in {x['id'] for x in doc['words']}, w


def recut(si, title, index, en, chunks, extra=None):
    """en은 그대로 두고 chunks만 구 경계로 다시 자른다(필요하면 decoy도 새 조각 자리에 맞춘다)."""
    s = sent(doc, si, title, index, en)
    assert join_chunks(chunks) == en, (join_chunks(chunks), en)
    old = s['chunks']
    s['chunks'] = chunks
    if extra:
        s.update(extra)
    assert s['decoy'] not in s['chunks'] and s['decoy'] not in s['en'], s['decoy']
    assert meaningful_chunks(s['chunks']) >= min_chunks_for(s['en']), (s['en'], s['chunks'])
    assert not dangling_chunks(s['chunks']), s['chunks']
    CH.append({'kind': 'sentence', 'situation': title, 'index': index, 'fields': ['chunks'],
               'why': f"keyPhrase chunks가 구 경계를 끊음({' / '.join(old[:-1])}) → {' / '.join(chunks[:-1])} — 문장은 그대로"
                      + (f"; decoy를 새 조각 자리 모양으로({extra['decoy']})" if extra and 'decoy' in extra else '')})


def order_line(si, title, li, old_en, new):
    od = sit(doc, si, title)['order']
    l = od['lines'][li]
    assert l['en'] == old_en, (title, li, l['en'])
    l.update(new)
    assert len(l['en'].split()) <= 15, l['en']
    NOTE.append({'kind': 'order', 'situation': title, 'line': li, 'fields': sorted(new)})


def order_why(si, title, old, new):
    od = sit(doc, si, title)['order']
    assert od['why'] == old, (title, od['why'])
    od['why'] = new
    NOTE.append({'kind': 'order', 'situation': title, 'fields': ['why']})


def word_cue(wid, old, new, why):
    w = word(doc, wid)
    assert w['cue'] == old, (wid, w['cue'])
    assert w['en'].lower() not in new.lower(), (wid, new)
    w['cue'] = new
    NOTE.append({'kind': 'word', 'id': wid, 'fields': ['cue'], 'why': why})


def dk_fix(si, title, index, en, old, new, why):
    s = sent(doc, si, title, index, en)
    assert s['distractorsKo'] == old, (title, index, s['distractorsKo'])
    s['distractorsKo'] = new
    assert len(set(new)) == 2 and s['ko'] not in new
    len_ok(s['ko'], new)
    NOTE.append({'kind': 'sentence', 'situation': title, 'index': index, 'fields': ['distractorsKo'], 'why': why})


# ── 1. keyPhrase 문장 교체 ─────────────────────────────────────────────

# 1-1. K1 16.2 이물 잔류 위기 대응 — 수술 중 영상은 집도의 오더 → 간호사는 요청(상대는 소독간호사, 요청 대상은 상대가 아님)
T16 = '이물 잔류 위기 대응'
o = "Let's search the field and get an X-ray."
OLD.append(o)
s162 = replace(doc, CH, 16, T16, 2, o, {
    'en': "Let's search the field and ask for an X-ray.",
    'ko': '수술 필드를 샅샅이 찾아보고 엑스레이를 요청해요.',
    'chunks': ["Let's search", 'the field', 'and ask for', 'an X-ray', '.'],
    # (독립 리뷰 7) w-ask 카드는 ko '묻다'·cue '물어 답을 구하는' — ask for(요청)와 뜻이 달라 태그 안 함
    'words': ['w-search', 'w-field', 'w-xray'],
    'tag': '수색·요청',
    'icon': 'magnify',
    'why': ("search the field는 팀이 함께 하는 일이라 Let's로 묶고, 엑스레이는 집도의가 오더하는 일이라 ask for로 요청해요. "
            '엑스레이는 눈으로 안 보이는 몸속까지 확인해요.'),
    # (독립 리뷰 4) 'a bandage'는 ask for 뒤에서 '…ask for a bandage.'로 말이 되고 요청 대상이 바뀜 → 시제가 틀린 같은 자리 모양
    'decoy': 'and asked for',
    # base 두 오답이 새 ko에도 맞음(바뀐 곳은 끝 '찍어요→요청해요'뿐): 참인 사실 하나 + 수색 동사를 종속절에 남긴 앞 단계 하나
    'distractorsKo': ['거즈에는 엑스레이에 비치는 선이 들어가요.',
                      '샅샅이 찾기 전에 머리 위 조명을 더 밝혀요.'],
    'blank': blank_at('search', ['trim', 'rinse', 'dress'], 2),
}, ['en', 'ko', 'chunks', 'words'],
    "Let's search the field and get an X-ray → Let's search the field and ask for an X-ray."
    '(수술 중 영상은 집도의 오더 — 간호사가 찍자고 정하는 말로 읽힘, 요청으로; 검토 A K1); w-ask는 카드 뜻(묻다)과 달라 태그 안 함(독립 리뷰)')
check_new(s162)

# 1-2. K2 16.1 — '찾을 때까지 못 닫는다'는 절대 규칙이 아님(못 찾아도 수술 중 영상이 음성이면 집도의가 봉합, 사건은 보고)
o = "We can't close until it's found."
OLD.append(o)
s161 = replace(doc, CH, 16, T16, 1, o, {
    'en': "We shouldn't close until it's found or the X-ray is clear.",
    'ko': '찾거나 엑스레이에서 이상이 없을 때까지는 닫으면 안 돼요.',
    'chunks': ["We shouldn't close", "until it's found", 'or the X-ray', 'is clear', '.'],
    'words': ['w-find', 'w-xray'],
    'tag': '봉합 보류',
    'icon': 'lock',
    'why': ("We shouldn't로 can't처럼 못 박지 않고 판단을 말해요. 못 찾아도 엑스레이에서 이상이 없으면 집도의가 닫을 수 있어서, "
            'until … or …로 풀리는 조건 둘을 함께 말해요. 엑스레이가 깨끗해서 닫더라도 계수가 맞지 않은 일은 기록하고 보고해요.'),
    # (메인 세션 손질) 'or the CT scan'은 끼우면 '…or the CT scan is clear.'로 말이 됨 → 말이 안 되는 같은 모양
    'decoy': 'or the drape',
    # 금지 문장 — 안전하게 바꿀 세부가 없어 참인 사실 둘(B 검토가 16.1을 '사실문 둘이 맞는' 금지 문장으로 판정)
    'distractorsKo': ['작은 물품은 상처 깊숙이 숨으면 눈으로 잘 안 보여요.',
                      '엑스레이는 이동식 장비로 그 자리에서 바로 찍어요.'],
    'blank': blank_at('close', ['wrap', 'tape', 'lock'], 2),
}, ['en', 'ko', 'chunks', 'words'],
    "We can't close until it's found → We shouldn't close until it's found or the X-ray is clear."
    '(못 찾아도 수술 중 영상이 음성이면 집도의가 봉합할 수 있음 — 절대 규칙이 아님; 검토 A K2); +w-xray 태그(16.2에 있음)')
check_new(s161)
# w-find example은 replace가 새 16.1로 옮김. cue가 옛 절대 규칙('찾을 때까지 닫지 않는다')을 가르침 → 새 KP에 맞춤
word_cue('w-find',
         '없어진 것을 찾아내어 발견한다는 동사 — 잔류 의심 거즈를 이렇게 할 때까지 닫지 않는다',
         '없어진 것을 찾아내어 발견한다는 동사 — 잔류 의심 거즈를 이렇게 하거나 엑스레이에서 이상이 없을 때까지 닫지 않는다',
         'cue가 옛 16.1의 절대 규칙(찾을 때까지 못 닫음)을 가르침 — 새 KP(찾거나 영상이 깨끗할 때까지)에 맞춤')

# slider 16 — 정답(We shouldn't close yet — can we get an X-ray first?)은 요청 꼴이고, 넘치는 보기
# 'We stay here until we find it, however long it takes.'는 이제 KP와 부딪히지 않음(KP가 영상 음성이면 닫을 수 있다고 함).
sl = sit(doc, 16, T16)['nuance'][0]
assert sl['kind'] == 'slider' and sl['answerAt'] == 0
assert sl['scale'][1] == 'We stay here until we find it, however long it takes.'
assert '무한정 붙잡겠다' in sl['why']

# order 16 — 줄 2가 다시 센 결과와 상관없이 엑스레이를 찍자고 함 → 재계수 결과에 조건, K1(요청)에 맞춤
order_line(16, T16, 2, 'Whatever the recount shows, let\'s search the field and get an X-ray.',
           # (메인 세션 손질) 필드(상처) 수색을 재계수 실패 뒤로 미루면 B 검토 S7과 같은 임상 순서 오류(AORN: 재계수와 함께 바로 탐색)
           #  → 재계수 뒤로 미루는 것은 KP 16.4와 같은 '모든 곳' 수색과 영상 요청만
           {'en': "If the recount is still short, let's search everywhere and ask for an X-ray.",
            'ko': '다시 세어도 여전히 모자라면 모든 곳을 샅샅이 찾고 엑스레이를 요청해요'})
order_why(16, T16,
          '하나가 안 보인다고 알리고, 샅샅이 찾기 전에 먼저 다시 세자고 하고, 다시 센 결과와 상관없이 필드를 샅샅이 찾고 엑스레이를 하고, '
          '그 결과로 찾기 전엔 괜찮다고 안 하겠다고 해요.',
          '하나가 안 보인다고 알리고, 모든 곳을 찾기 전에 먼저 다시 세자고 하고, 다시 세어도 모자라면 모든 곳을 샅샅이 찾고 엑스레이를 요청하고, '
          '그것으로 찾기 전엔 괜찮다고 안 하겠다고 해요.')
assert sit(doc, 16, T16)['order']['lines'][3]['en'] == "Until the X-ray or search finds it, I won't say it's fine."

# 1-3. K3 10.1 화재 위험 사전 소통 — 산소 조절은 마취과 몫(상대는 순회간호사라 anesthesia는 3인칭이어도 됨), let prep dry 관사
T10 = '화재 위험 사전 소통'
o = "Let's lower the oxygen and let prep dry."
OLD.append(o)
s101 = replace(doc, CH, 10, T10, 1, o, {
    'en': "Let's ask anesthesia to lower the oxygen and let the prep dry.",
    'ko': '마취과에 산소를 낮춰 달라고 하고 소독액을 말려요.',
    'chunks': ["Let's ask", 'anesthesia', 'to lower the oxygen', 'and let the prep dry', '.'],
    # (독립 리뷰 7) w-ask는 카드 뜻(묻다)과 달라 태그 안 함 — 16.2와 같음
    'words': ['w-lower', 'w-oxygen', 'w-prep', 'w-dry'],
    'tag': '예방 요청',
    'icon': 'fire',
    'why': ("산소 조절은 마취과 몫이라 Let's ask anesthesia to …로 그쪽에 요청해요. "
            'lower the oxygen과 let the prep dry는 화재 삼각형 가운데 산소와 연료를 줄이는 두 가지예요.'),
    # (독립 리뷰 14) 'and let it cool'은 조립하면 소독액 건조(연료 줄이기)가 빠진 그럴듯한 문장 → 같은 자리의 틀린 꼴
    'decoy': 'and let the prep dried',
    # 옛 오답 '산소를 낮추기 전에 마취과와 맞춰요'는 새 문장에서 거의 정답 → 뺌.
    # 뒤 단계 하나(두 조치가 끝나면 덮기 — 요청 대상은 그대로, 정답 행동을 대신하지 않음) + 참인 이유 하나
    'distractorsKo': ['소독액이 마르고 산소가 낮아지면 수술포를 덮어요.',
                      '산소를 얼마나 쓸지는 마취과가 그때그때 정해요.'],
    'blank': blank_at('lower', ['humidify', 'filter', 'warm'], 3),
}, ['en', 'ko', 'chunks', 'words'],
    "Let's lower the oxygen and let prep dry → Let's ask anesthesia to lower the oxygen and let the prep dry."
    '(산소 조절은 마취과 몫 — 상대가 마취과가 아닌데 Let\'s로 정함, prep 관사; 검토 A K3); w-ask는 카드 뜻(묻다)과 달라 태그 안 함(독립 리뷰)')
check_new(s101)
word_cue('w-lower',
         '수치나 정도를 아래로 내린다는 동사 — 화재 위험이 높을 때 산소 쪽에 대해 하는 일',
         '수치나 정도를 아래로 내린다는 동사 — 화재 위험이 높을 때 마취과에 산소를 이렇게 해 달라고 한다',
         '예문이 새 10.1로 바뀜 — 누가 낮추는지 흐린 cue를 새 KP(마취과에 요청)에 맞춤')
order_line(10, T10, 1, "So let's lower the oxygen and let the prep dry.",
           {'en': "So let's ask anesthesia to lower the oxygen and let the prep dry.",
            'ko': '그래서 마취과에 산소를 낮춰 달라고 하고 소독액을 말려요'})
order_why(10, T10,
          '위험이 높다고 알리고, 그래서 산소와 소독액을 줄이자고 한 뒤, 그래도 불이 나면 쓸 물건의 위치를 묻고, 위치를 안 다음 덮기 전에 모두 합의해요.',
          '위험이 높다고 알리고, 그래서 마취과에 산소를 낮춰 달라고 하고 소독액을 말리자고 한 뒤, 그래도 불이 나면 쓸 물건의 위치를 묻고, '
          '위치를 안 다음 덮기 전에 모두 합의해요.')
# context 10 — 마취과에 요청 꼴·'낮출지는 마취과가 정해요' → 새 KP와 같은 방향(고칠 것 없음)
cx = sit(doc, 10, T10)['nuance'][1]
assert cx['kind'] == 'context' and '낮출지는 마취과가 정해요' in cx['why']

# 1-4. K6 20.2 안전 위반 압력 저항 — 30초 안에 끝난다는 보장이 없는 시간 약속 → take a moment
T20 = '안전 위반 압력 저항'
o = "Let's take thirty seconds to do it right."
OLD.append(o)
s202 = replace(doc, CH, 20, T20, 2, o, {
    'en': "Let's take a moment to do it right.",
    'ko': '제대로 하게 잠깐만 시간을 들여요.',
    'chunks': ["Let's take", 'a moment', 'to do it', 'right', '.'],
    # w-moment 카드는 ko '순간'(cue '아주 짧은 한 시점', 오답 '기간') — 'take a moment'(잠깐 동안)와 뜻이 다름 → 태그 안 함.
    # 문장에 남는 은행 단어가 없음(right·take·do는 은행에 없음) → words 비움(정본 er·icu에 선례)
    'words': [],
    'tag': '대안 제안',
    'icon': 'check',
    'why': ("Let's take a moment는 단계를 빼자는 압박에 짧은 대안으로 답해서 거절보다 협조로 들려요. "
            '몇 초라고 못 박지 않아 확인이 길어져도 지킬 수 있는 말이에요.'),
    # 옛 decoy slowly는 'take a moment to do it slowly'가 말이 됨 → a moment 자리의 다른 take 구
    # (독립 리뷰 13) 'a seat'는 'Let's take a seat to do it right.'로 말이 됨 → to do it 자리의 틀린 꼴
    'decoy': 'to doing it',
    # (메인 세션 손질) '빨리 하게'는 압박에 밀려 서두르는 말이라 압박 저항 문장 오답으로 안전하지 않음 → 참인 사실 하나
    'distractorsKo': ['안전 단계는 일정보다 먼저예요.',
                      # (독립 리뷰 3) '다 같이'는 Let's와 같은 뜻이라 정답 둘(MI B 기준) → right 자리를 해 없는 방식어로
                      '천천히 하게 잠깐만 시간을 들여요.'],
    'blank': blank_at('right', ['fast', 'later', 'alone'], 1),
}, ['en', 'ko', 'chunks', 'words'],
    "Let's take thirty seconds to do it right → Let's take a moment to do it right."
    '(계수·확인이 30초 안에 끝난다는 보장이 없는 시간 약속; 검토 A K6); -w-second 태그(15.3에 남음, example도 15.3), w-moment는 뜻이 달라 태그 안 함')
check_new(s202)
assert word(doc, 'w-second')['example'] == 'I need everyone to stop for one second.'
sw = sit(doc, 20, T20)['nuance'][2]
assert sw['kind'] == 'swap' and 'w-second' not in sw['words'] and sw['answer'] == "Let's take a moment to do this step right."
order_line(20, T20, 2, "Instead, let's take thirty seconds to do it right.",
           {'en': "Instead, let's take a moment to do it right.",
            'ko': '대신 제대로 하게 잠깐만 시간을 들여요'})
order_why(20, T20,
          '압박을 인정하며 환자를 위한 것이라 말하고, 그래서 건너뛸 수 없다고 하고, 대신 삼십 초만 쓰자고 제안하고, 끝나면 수술을 이어 간다고 해요.',
          '압박을 인정하며 환자를 위한 것이라 말하고, 그래서 건너뛸 수 없다고 하고, 대신 잠깐 시간을 들여 제대로 하자고 제안하고, '
          '끝나면 수술을 이어 간다고 해요.')

# ── 2. 남겨 둔 손질 ─────
# 3.1 둘째 오답 — '소리 내면 숫자가 남아요'는 어색한 한국어. 같은 틀에서 with you(같이)만 바꿈(거즈·적- 상한이라 안 씀)
dk_fix(3, '계수 기본 참여', 1, "I'll count out loud with you.",
       ['소리 내어 셀 수 있게 설게요.', '소리 내면 숫자가 남아요.'],
       ['소리 내어 셀 수 있게 설게요.', '같이 짚어 가며 셀게요.'],
       "둘째 오답이 어색한 한국어 — 같은 틀에서 '같이'(이중 계수)는 남기고 방식어만 바꿈(소리 내어 → 짚어 가며), 정답 길이 이하")

# ── 3. keyPhrase chunks 다시 자르기 (en 그대로) — fix-core-safety-or-A.md §9 끝 목록 ─────
recut(1, '부위 표시 확인', 0, 'Is the surgical site marked?',
      ['Is', 'the surgical site', 'marked', '?'], {'decoy': 'the surgical gown'})
recut(3, '계수 기본 참여', 2, 'The initial count is correct.',
      ['The initial count', 'is', 'correct', '.'], {'decoy': 'written'})
recut(5, '화재 위험 인지', 1, 'Oxygen, prep alcohol, and cautery together are a risk.',
      ['Oxygen,', 'prep alcohol,', 'and cautery together', 'are a risk', '.'], {'decoy': 'and gloves together'})
recut(9, 'wrong-site 예방 재확인', 0, "Let's re-verify the correct side.",
      ["Let's", 're-verify', 'the correct side', '.'], {'decoy': 'the correct table'})
recut(10, T10, 0, 'This is a high fire-risk case.',
      ['This', 'is', 'a high fire-risk case', '.'], {'decoy': 'a long fire-risk case'})
recut(11, '안전 체크리스트 준수', 0, "Let's complete the full safety checklist.",
      ["Let's", 'complete', 'the full safety checklist', '.'], {'decoy': 'the full supply list'})
recut(12, '이식물·기기 안전 확인', 2, "I'll document the implant details.",
      ["I'll", 'document', 'the implant details', '.'], {'decoy': 'the supply details'})
recut(18, '검체 분실 위기', 0, 'One specimen is unaccounted for.',
      ['One specimen', 'is', 'unaccounted for', '.'])
recut(20, T20, 0, "I can't skip this safety step.",
      ["I can't", 'skip', 'this safety step', '.'], {'decoy': 'this extra step'})
recut(17, '수술 화재 발생 대응', 0, 'Fire on the field—stop the oxygen.',
      ['Fire', 'on the field—stop', 'the oxygen', '.'])
recut(2, '타임아웃 참여', 1, 'Patient, procedure, and site—everyone agree?',
      # (독립 리뷰 1) 'and time—everyone agree'는 부위가 빠진 자연스러운 확인 질문이 됨 → 확인 대상은 두고 동사만 틀리게
      ['Patient,', 'procedure,', 'and site—everyone agree', '?'], {'decoy': 'and site—everyone scrub'})
recut(2, '타임아웃 참여', 2, 'Any concerns before we start?',
      ['Any concerns', 'before', 'we start', '?'])
recut(14, '팀 안전 브리핑', 1, 'Any concerns before we begin?',
      ['Any concerns', 'before', 'we begin', '?'])

# ── 4. 남은 옛 문장·옛 주장 확인 ─────
check(doc, OLD)
raw = yaml.safe_dump(doc, allow_unicode=True, width=10000)
for bad in ['thirty', '삼십', 'and get an X-ray', 'let prep dry', "can't close", 'Whatever the recount', '센 결과와 상관없이',
            '엑스레이를 하고', '산소와 소독액을 줄이자고', '산소를 낮추고 소독액을 말려요', '찾을 때까지 봉합할 수 없어요',
            '엑스레이를 찍어요', '제대로 하려면', '할 때까지 닫지 않는다', '산소를 낮추기 전에 마취과와 맞춰요',
            '소리 내면 숫자가', '산소 쪽에 대해 하는 일']:
    assert bad not in raw, bad
dump(doc, os.path.join(HERE, 'core-safety-or.yaml'))
append_changes(os.path.join(HERE, 'changes-core-safety-or.yaml'), CH)

# ── 5. 저작 입력(in-json) keyPhrases 4줄 — 형식(indent=1, ensure_ascii=False, 끝 개행 없음) 그대로, 다시 돌려도 같음 ─────
KP = {
    "Let's search the field and get an X-ray.": "Let's search the field and ask for an X-ray.",
    "We can't close until it's found.": "We shouldn't close until it's found or the X-ray is clear.",
    "Let's lower the oxygen and let prep dry.": "Let's ask anesthesia to lower the oxygen and let the prep dry.",
    "Let's take thirty seconds to do it right.": "Let's take a moment to do it right.",
}
inp = os.path.join(HERE, 'in-core-safety-or.json')
src = io.open(inp, encoding='utf-8').read()
j = json.loads(src)
n = 0
for s in j['situations']:
    new = [KP.get(k, k) for k in s['keyPhrases']]
    n += sum(1 for a, b in zip(s['keyPhrases'], new) if a != b)
    s['keyPhrases'] = new
kps = [k for s in j['situations'] for k in s['keyPhrases']]
assert all(v in kps for v in KP.values()) and not any(k in kps for k in KP), 'in-json keyPhrases'
out = json.dumps(j, ensure_ascii=False, indent=1)
if out != src:
    io.open(inp, 'w', encoding='utf-8').write(out)
print(f'  in-json: keyPhrases {n}줄 바꿈(이미 바뀌었으면 0)')

for nt in NOTE:
    print('  note:', nt)
print(f'  changes {len(CH)}건 · note {len(NOTE)}건')
print('core-safety-or.yaml 저장')
