"""core-handoff-or — keyPhrase 1문장 교체 + keyPhrase chunks 다시 자르기 15문장(2026-11-30 OR 묶음 8 결정, '추천대로').
base-core-handoff-or.yaml → core-handoff-or.yaml (+ in-core-handoff-or.json keyPhrases 1줄, changes 이어 적기)
근거: wip/icu-or-rest/or/fix-core-handoff-or-A.md §9 (K1 20.1 바꾸기, K2~K6 유지, KP chunks 보고 15),
      kp-2026-11-30b/BRIEF.md. 유지(en): 16.2·8.1·15.2·16.0·20.2.
대화 상대(정본 persona, 읽기만): 상황 20은 Brian Kelly(ICU 간호사, 받는 사람), 상황 6은 Mark Ellis(마취과 의사).
새 seed(상황 6 tagline '…so we're on the same page.')는 메인 세션이 정본에서 고친다 — in-json tagline도 그대로 둔다."""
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

doc = load(os.path.join(HERE, 'base-core-handoff-or.yaml'))
CH = []
NOTE = []  # v45·v46 필드(order·nuance·decoy·why) 고침 — changes 목록 대상이 아님(V16은 v44만 봄)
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
        assert '려고' not in x, x
    assert min(klen(x) for x in s['distractorsKo']) <= a, ('오답 하나는 정답 길이 이하', s['ko'])
    assert len(s['tag']) <= 10, s['tag']
    assert s['icon'] in verify_lesson_content.NB_ICONS, s['icon']
    assert meaningful_chunks(s['chunks']) >= min_chunks_for(s['en']), (s['en'], s['chunks'])
    assert not dangling_chunks(s['chunks']), s['chunks']
    for w in s['words']:
        assert w in {x['id'] for x in doc['words']}, w
        assert verify_lesson_content.word_appears(s['en'], word(doc, w)['en']), (w, s['en'])


def decoy_reads(s):
    """decoy를 각 청크 자리에 넣어 읽은 문장(부르는 쪽 판정용으로 찍음)."""
    out = []
    for i, c in enumerate(s['chunks']):
        if c in '.?!':
            continue
        ch = list(s['chunks'])
        ch[i] = s['decoy']
        out.append(join_chunks(ch))
    return out


def recut(si, title, index, en, old_chunks, chunks, extra=None):
    """en은 그대로 두고 chunks만 구 경계로 다시 자른다(필요하면 decoy도 새 조각 자리에 맞춘다).
    old_chunks로 검토 A의 'before'와 지금 chunks가 같은지 먼저 확인한다.
    decoy를 바꿀 때는 base에서 decoy가 만들던 틀린 조립문을 그대로 남긴다(재절단이 오답의 뜻을 바꾸지 않게).
    단, 장면과 동떨어진 말(billing)은 같은 자리·같은 모양의 다른 틀린 구로 바꾼다."""
    s = sent(doc, si, title, index, en)
    assert s['chunks'] == old_chunks, (title, index, s['chunks'])
    assert join_chunks(chunks) == en, (join_chunks(chunks), en)
    assert verify_lesson_content.assembles_to(chunks, en), (chunks, en)
    old_decoy = s['decoy']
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
                     'why': f"{old_decoy!r} → {extra['decoy']!r} — 새 조각에 맞는 자리가 없어진 decoy를 같은 자리·같은 모양으로"})
    print(f'  recut {si}.{index} decoy {s["decoy"]!r}:')
    for r in decoy_reads(s):
        print('      ', r)


# ── 1. keyPhrase 문장 교체 ─────────────────────────────────────────────

# 1-1. K1 20.1 위기 폐쇄루프 인계 — 되읽기로 확인하는 것이 목적인 용량 문장에 단위가 없음
#      ("10"이 mcg/min인지 mcg/kg/min인지 mL/h인지 되읽어도 확인되지 않음; ISMP 단위 없는 숫자) → 단위·시간을 붙임
T20 = '위기 폐쇄루프 인계'
o = 'Epi drip at ten, read that back to me.'
OLD.append(o)
s201 = replace(doc, CH, 20, T20, 1, o, {
    'en': 'Epi drip at ten micrograms a minute, read that back to me.',
    'ko': '에피 점적은 분당 10마이크로그램이에요, 되읽어 주세요.',
    'chunks': ['Epi drip', 'at ten micrograms a minute', ', read that back', 'to me', '.'],
    'words': ['w-epi', 'w-drip', 'w-read'],
    'tag': '용량 복창',
    'icon': 'redo',
    'why': ('ten micrograms a minute처럼 숫자에 단위와 시간을 함께 붙여 말해야 받는 사람이 다른 단위로 알아듣지 않아요. '
            '이어서 read that back to me로 들은 그대로 되읽게 해 용량 확인을 닫아요.'),
    # base 'at the pump'는 용량 자리에 넣으면 'Epi drip at the pump, read that back to me.' — 용량·단위가 빠진 위험한 문장.
    # 네 조각 모두 뜻을 바꿔도 되는 세부가 없음(약·용량·단위·속도·되읽기·되읽는 상대) → 용량이 아닌 조각 'to me'의 틀린 꼴.
    # 'to the pump'·'to you'는 용량 자리에서 '펌프에 연결/당신에게 넘김'처럼 용량 없는 지시로 읽히고,
    # 'to the team'·'to us'는 맞는 다른 문장, 'to him'은 되읽는 상대 바꾸기라 피함
    'decoy': 'to myself',
    # 오답 둘 다 참인 사실문(2026-11-24 결정의 예외 — 약·용량·단위·속도·되읽기 어느 것도 안전하게 바꿀 수 없음).
    # 약·용량·단위·속도는 정답과 똑같이 두고, 들리는 꼬리(read that back to me)만 다른 사실로: 승압 점적은 펌프로만,
    # 에피 정맥 점적은 고위험 약(ISMP). 둘 다 되읽기를 다른 동작으로 바꾸는 지시가 아님
    'distractorsKo': ['에피 점적은 분당 10마이크로그램이고, 펌프로만 들어가요.',
                      '에피 점적은 분당 10마이크로그램이고, 고위험 약이에요.'],
    # '___ that back to me' — base의 pass·bring은 따를 수 있는 지시(도로 건네기·가져오기), play는 '다시 들려 달라'로 반쯤 맞음.
    # 말로 받은 용량에는 할 수 없는 수술실 손작업 동사로(문법은 맞고 장면에서 틀림). 정답 칸 3번 그대로.
    # 20.0의 stamp·fold·mail은 다시 쓰지 않음
    'blank': blank_at('read', ['sew', 'glue', 'tape'], 3),
}, ['en', 'ko', 'chunks'],
    'Epi drip at ten, read that back to me → Epi drip at ten micrograms a minute, read that back to me.'
    '(폐쇄 루프로 되읽는 용량에 단위가 없음 — 10이 mcg/min·mcg/kg/min·mL/h 어느 것인지 되읽어도 확인되지 않음; 검토 A K1); words 그대로')
check_new(s201)
assert blank_pos(s201) == 3
KP[o] = s201['en']
assert word(doc, 'w-epi')['example'] == s201['en'] and word(doc, 'w-epi')['exKo'] == s201['ko']
print('  20.1 decoy 넣어 읽기:')
for r in decoy_reads(s201):
    print('      ', r)
print('  20.1 빈칸:', [o['en'] for o in s201['blank']['options']])

# ── 2. 상황 20의 nuance·order ─────
nu20 = sit(doc, 20, T20)['nuance']
# slider 20(평상시엔 가볍게 안내, Nothing moves는 위기용 강한 말)·swap 20(Say each number back…)은 옛 문장을 쓰지 않음 — 그대로
assert nu20[0]['kind'] == 'slider' and o not in nu20[0]['scale']
assert nu20[2]['kind'] == 'swap' and nu20[2]['answer'] == 'Say each number back to me before I confirm it.'
# context 20(read — 되읽다): 장면 1(간호사 → 동료, ok)과 장면 2(위기, 완곡한 말)의 fix가 옛 문장 그대로 → 새 문장으로
ctx = nu20[1]
assert ctx['kind'] == 'context' and ctx['word'] == 'read'
assert ctx['scenes'][0]['en'] == o and ctx['scenes'][0]['ok'] is True
ctx['scenes'][0]['en'] = s201['en']
NOTE.append({'kind': 'nuance', 'situation': T20, 'nuance': 'context', 'scene': 0, 'fields': ['en']})
assert ctx['scenes'][1]['fix'] == o and ctx['scenes'][1]['ok'] is False
ctx['scenes'][1]['fix'] = s201['en']
NOTE.append({'kind': 'nuance', 'situation': T20, 'nuance': 'context', 'scene': 1, 'fields': ['fix']})
assert all(verify_lesson_content.word_appears(sc['en'], 'read') for sc in ctx['scenes'])
# context why('위기에서는 짧고 분명한 말')는 새 문장(단위를 붙여도 한 번에 말하는 직접 요청)과 맞음 — 그대로
assert '위기에서는 짧고 분명한 말이 필요해요' in ctx['why']

# order 20 줄 2 = 옛 KP 그대로 → 새 KP로(12단어). why('항목 하나를 말해 되읽게 한 뒤')는 그대로 맞음
od20 = sit(doc, 20, T20)['order']
l = od20['lines'][1]
assert l['en'] == o and l['ko'] == '에피 점적은 10, 되읽어 주세요', l
l['en'], l['ko'] = s201['en'], '에피 점적은 분당 10마이크로그램이에요, 되읽어 주세요'
assert len(l['en'].split()) <= 15 and l['icon'] in verify_lesson_content.NB_ICONS
NOTE.append({'kind': 'order', 'situation': T20, 'line': 1, 'fields': ['en', 'ko']})
assert '항목 하나를 말해 되읽게 한 뒤' in od20['why']

# ── 3. 상황 6 — 새 tagline('…so we're on the same page.')과 nuance·order·why 대조(고칠 것 없음) ─────
T6 = '마취팀 인계 협조'
s6 = sit(doc, 6, T6)
assert s6['sentences'][3]['en'] == "Let's get on the same page before we go back."
assert s6['order']['lines'][3]['en'] == "With that written, let's get on the same page before we go back."
raw6 = yaml.safe_dump(s6, allow_unicode=True, width=10000)
for bad in ['stories', 'line up our', '말을 맞춰', '입 맞']:
    assert bad not in raw6, bad

# ── 4. keyPhrase chunks 다시 자르기 (en 그대로) — fix-core-handoff-or-A.md §9 끝 목록 15 ─────
recut(0, '수술 전 인계 수신', 1, 'Confirm her NPO status and last vitals.',
      ['Confirm her', 'NPO status', 'and last vitals', '.'],
      ['Confirm', 'her NPO status', 'and last vitals', '.'])
recut(4, '활력·검사 인계', 1, 'Hemoglobin and coags are within range.',
      ['Hemoglobin and coags', 'are within', 'range', '.'],
      ['Hemoglobin and coags', 'are', 'within range', '.'])
# base 'the way'는 'is on | the way'(곧 와요) 자리였음 — 새 'on file' 자리에 같은 틀린 조립문으로
recut(4, '활력·검사 인계', 2, 'Type and screen is on file.',
      ['Type and screen', 'is on', 'file', '.'],
      ['Type and screen', 'is', 'on file', '.'], {'decoy': 'on the way'})
# base 'antibiotic'은 'pain med' 자리 — 새 'her last pain med' 자리에 같은 틀린 조립문으로
recut(7, 'OR→PACU 인계', 2, 'Read back the drips and her last pain med.',
      ['Read back', 'the drips', 'and her last', 'pain med', '.'],
      ['Read back', 'the drips', 'and', 'her last pain med', '.'], {'decoy': 'her last antibiotic'})
# base 'times'는 'findings' 자리 — 새 'the key intraoperative findings' 자리에
recut(9, '집도의 술중 소견 인계', 0, 'What were the key intraoperative findings?',
      ['What were', 'the key intraoperative', 'findings', '?'],
      ['What', 'were', 'the key intraoperative findings', '?'], {'decoy': 'the key intraoperative times'})
recut(9, '집도의 술중 소견 인계', 1, 'Any complications I should pass along?',
      ['Any complications', 'I should pass', 'along', '?'],
      ['Any complications', 'I should', 'pass along', '?'])
# base 'that in the ICU'는 'that in the PACU' 자리 — 새 'in the PACU handoff' 자리에
recut(9, '집도의 술중 소견 인계', 2, "I'll include that in the PACU handoff.",
      ["I'll include", 'that in the PACU', 'handoff', '.'],
      ["I'll include", 'that', 'in the PACU handoff', '.'], {'decoy': 'in the ICU handoff'})
# base 'billing'(future | billing)은 장면과 동떨어진 말 — 새 'for future imaging' 자리에 같은 모양의 틀린 목적으로.
# 'for future surgery'(재수술)·'recalls'는 제조사를 실제로 적는 이유라 정답 둘 → 이식물 제조사와 상관없는 임상 일
recut(10, '이식물·기기 정보 인계', 2, 'Note the manufacturer for future imaging.',
      ['Note the manufacturer', 'for future', 'imaging', '.'],
      ['Note', 'the manufacturer', 'for future imaging', '.'], {'decoy': 'for future lab work'})
# base 'is on paper'는 'goes first' 자리 — 새 'first' 자리에 같은 틀린 조립문으로('goes on paper').
# 'last'·'later'는 불안정 환자를 뒤로 미는 위험한 문장이라 피함
recut(14, '다과 인계 우선순위', 0, "The unstable patient's handoff goes first.",
      ["The unstable patient's", 'handoff', 'goes first', '.'],
      ["The unstable patient's handoff", 'goes', 'first', '.'], {'decoy': 'on paper'})
# base 'discharge'는 'transfer' 자리 — 새 'the routine transfer' 자리에
recut(14, '다과 인계 우선순위', 2, 'Who can take the routine transfer?',
      ['Who can take', 'the routine', 'transfer', '?'],
      ['Who', 'can take', 'the routine transfer', '?'], {'decoy': 'the routine discharge'})
# base 'on old'는 'on mismatched' 자리 — 새 'on mismatched information' 자리에(can't proceed 자리는 겨누지 않음)
recut(17, '인계 오류 환자 위험', 1, "We can't proceed on mismatched information.",
      ["We can't proceed", 'on mismatched', 'information', '.'],
      ['We', "can't proceed", 'on mismatched information', '.'], {'decoy': 'on old information'})
recut(19, '인계 누락 사고 대응', 2, "We need a handoff process fix so this can't repeat.",
      ['We need', 'a handoff process fix', 'so this', "can't repeat", '.'],
      ['We need', 'a handoff process fix', 'so', "this can't repeat", '.'])
# base decoy 'awake and calm'(쉼표 없음)은 그대로 — 'post-op lap chole' 자리에 넣으면 시술명이 빠진 틀린 문장
recut(7, 'OR→PACU 인계', 0, "Situation, she's post-op lap chole, extubated and stable.",
      ['Situation', ", she's post-op", 'lap chole', ', extubated and stable', '.'],
      ['Situation', ", she's", 'post-op lap chole', ', extubated and stable', '.'])
# base 'her shift notes'는 'her permanent record' 자리 — 새 'in her permanent record' 자리에
recut(10, '이식물·기기 정보 인계', 1, 'The device card goes in her permanent record.',
      ['The device card', 'goes in', 'her permanent record', '.'],
      ['The device card', 'goes', 'in her permanent record', '.'], {'decoy': 'in her shift notes'})
recut(20, T20, 2, 'Nothing moves until each item is confirmed.',
      ['Nothing moves', 'until each item', 'is confirmed', '.'],
      ['Nothing moves', 'until', 'each item is confirmed', '.'])

# ── 5. 남은 옛 문장·옛 값 확인 ─────
check(doc, OLD)
raw = yaml.safe_dump(doc, allow_unicode=True, width=10000)
for bad in ['at ten,', 'at ten처럼', '점적은 10,', "'billing'", 'decoy: billing', '실제 인계에서는 단위까지']:
    assert bad not in raw, bad
assert raw.count('Epi drip at ten micrograms a minute, read that back to me.') == 5  # 문장·w-epi·context 둘·order
used = {w for s in doc['situations'] for se in s['sentences'] for w in se['words']}
for si in (6, 20):
    ws = {w for se in doc['situations'][si]['sentences'] for w in se['words']}
    assert len(ws) >= 8, (si, len(ws))  # V3
    for n in doc['situations'][si]['nuance']:
        assert set(n['words']) <= ws, (si, n['kind'], n['words'])  # V15
print('  상황별 단어 수(V3):', {si: len({w for se in doc['situations'][si]['sentences'] for w in se['words']}) for si in (6, 20)})
print('  은행 단어:', len(doc['words']))
dump(doc, os.path.join(HERE, 'core-handoff-or.yaml'))
append_changes(os.path.join(HERE, 'changes-core-handoff-or.yaml'), CH)

# ── 6. 저작 입력 in-json의 keyPhrases 1줄 — 서식(indent 1) 그대로 두려고 원문 문자열을 바꾼다(다시 돌려도 같음) ─────
jp = os.path.join(HERE, 'in-core-handoff-or.json')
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
print('core-handoff-or.yaml 저장')
