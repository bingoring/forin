"""or-minimally-invasive — keyPhrase 4문장 교체 + keyPhrase chunks 다시 자르기(2026-11-30 OR 묶음 7 결정, '추천대로').
base-or-minimally-invasive.yaml → or-minimally-invasive.yaml (+ in-or-minimally-invasive.json keyPhrases 4줄, changes 이어 적기)
근거: wip/icu-or-rest/or/fix-or-minimally-invasive-A.md §9 (K1 7.1·K2 13.1·K3 15.0·K4 20.2, KP chunks 목록 7)
대화 상대(정본 persona): 7·15 마취과의사(Peter Hwang·Warren Fox), 13 순회간호사(Craig Bishop), 20 외과의(Julia Stein)."""
import io, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/Users/ywyeom/private/forin-2-9/server/content/tools'
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, TOOLS)
import kp_common
from kp_common import *  # noqa
import verify_lesson_content
from verify_lesson_content import min_chunks_for, meaningful_chunks, dangling_chunks
assert verify_lesson_content.__file__.startswith('/Users/ywyeom/private/forin-2-9/'), verify_lesson_content.__file__
assert kp_common.MARK == 'keyPhrase 교체(2026-11-30 사용자 결정)', kp_common.MARK

doc = load(os.path.join(HERE, 'base-or-minimally-invasive.yaml'))
CH = []
NOTE = []  # v45·v46 필드(order·nuance) 고침 — changes 목록 대상이 아님(V16은 v44만 봄)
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


def check_new(s):
    assert len(re.findall(r'(?<![\w-])' + re.escape(s['blank']['answer']) + r'(?![\w-])', s['en'])) == 1, s['en']
    assert s['blank']['answer'] in [o['en'] for o in s['blank']['options']]
    assert s['decoy'] not in s['chunks'] and s['decoy'] not in s['en'], s['decoy']
    assert len(s['distractorsKo']) == 2 and s['ko'] not in s['distractorsKo']
    a = klen(s['ko'])
    for x in s['distractorsKo']:
        b = klen(x)
        assert max(a, b) / min(a, b) <= 1.25 or abs(a - b) <= 3, (s['ko'], x, a, b)
    assert min(klen(x) for x in s['distractorsKo']) <= a, ('오답 하나는 정답 길이 이하', s['ko'])
    assert meaningful_chunks(s['chunks']) >= min_chunks_for(s['en']), (s['en'], s['chunks'])
    assert not dangling_chunks(s['chunks']), s['chunks']
    for w in s['words']:
        assert w in {x['id'] for x in doc['words']}, w
        assert verify_lesson_content.word_appears(s['en'], word(doc, w)['en']), (w, s['en'])


def recut(si, title, index, en, old_chunks, chunks, extra=None):
    """en은 그대로 두고 chunks만 구 경계로 다시 자른다(필요하면 decoy도 새 조각 자리에 맞춘다).
    old_chunks로 검토 A의 'before'와 지금 chunks가 같은지 먼저 확인한다.
    decoy를 바꿀 때는 base에서 decoy가 만들던 틀린 조립문을 그대로 남긴다(재절단이 오답의 뜻을 바꾸지 않게)."""
    s = sent(doc, si, title, index, en)
    assert s['chunks'] == old_chunks, (title, index, s['chunks'])
    assert join_chunks(chunks) == en, (join_chunks(chunks), en)
    s['chunks'] = chunks
    if extra:
        s.update(extra)
    assert s['decoy'] not in s['chunks'] and s['decoy'] not in s['en'], s['decoy']
    assert meaningful_chunks(s['chunks']) >= min_chunks_for(s['en']), (s['en'], s['chunks'])
    assert not dangling_chunks(s['chunks']), s['chunks']
    CH.append({'kind': 'sentence', 'situation': title, 'index': index, 'fields': ['chunks'],
               'why': f"keyPhrase chunks가 구 경계를 끊음({' / '.join(old_chunks[:-1])}) → {' / '.join(chunks[:-1])} — 문장은 그대로"
                      + (f"; decoy를 새 조각 자리 모양으로({extra['decoy']})" if extra and 'decoy' in extra else '')})
    if extra and 'decoy' in extra:
        NOTE.append({'kind': 'sentence', 'situation': title, 'index': index, 'fields': ['decoy'],
                     'why': f"새 조각에 맞는 자리가 없어진 decoy를 같은 자리·같은 모양으로({extra['decoy']}) — base와 같은 틀린 조립문"})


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


# ── 1. keyPhrase 문장 교체 ─────────────────────────────────────────────

# 1-1. K1 7.1 CO2 흡수 EtCO2 상승 — 마취과의사(상대)에게 환기 설정을 간호사가 정함 → 묻기
#      (같은 상황 swap 7 'I'd like your call on the ventilation'·slider 7과 맞춤)
T = 'CO2 흡수 EtCO2 상승'
o = "Let's increase minute ventilation."
OLD.append(o)
s7 = replace(doc, CH, 7, T, 1, o, {
    'en': 'Should we increase minute ventilation?',
    'ko': '분당 환기량을 늘릴까요?',
    'chunks': ['Should we', 'increase', 'minute ventilation', '?'],
    'tag': '환기 문의',
    'why': ('Should we …?로 환기를 늘릴지 마취과의사에게 물어, 환기 설정을 정하는 판단은 마취과의사에게 남겨요. '
            'minute ventilation은 1분 동안 폐를 드나드는 공기량이라 늘리면 CO2가 더 빠져나가요.'),
    'distractorsKo': ['시간당 환기량을 늘릴까요?',
                      '환기량은 리터로 세요.'],
    'blank': blank_at('ventilation', ['humidity', 'temperature', 'lighting'], 2),
}, ['en', 'ko', 'chunks'],
    "Let's increase minute ventilation → Should we increase minute ventilation?"
    '(마취과의사에게 환기 설정을 간호사가 정함 — 같은 상황 swap 7·slider 7이 가르치는 것과 반대; 검토 A K1)')
assert s7['words'] == ['w-increase', 'w-minute', 'w-ventilation'] and s7['decoy'] == 'the room lights', s7  # decoy는 base 그대로(같은 자리 minute ventilation)
check_new(s7)
KP[o] = s7['en']
order_line(7, T, 1, "To bring it down, let's increase minute ventilation.",
           {'en': 'To bring it down, should we increase minute ventilation?',
            'ko': '낮추려면 분당 환기량을 늘릴까요?'})
# 줄 2는 '이미 올렸다'를 전제했다 — 줄 1이 질문이 되었으니 상대의 결정을 받는 말로 묶는다
order_line(7, T, 2, "With the ventilation up, let's watch the EtCO2 closely.",
           # (독립 리뷰 5) 'Whatever you decide, …'만으로는 줄 2·3을 바꿔도 맺음말로 자연스러움.
           #  (재확인) first/Then은 '환기 조정 전에 먼저 지켜보자'로 읽히고 Then은 금지 묶음말 → 줄 2는 환기 질문에, 줄 3은 줄 2의 watch에 묶음
           {'en': "Whatever you decide on the ventilation, let's watch the EtCO2 closely.",
            'ko': '환기를 어떻게 정하시든 EtCO2를 면밀히 지켜봐요'})
order_line(7, T, 3, 'If it keeps climbing as we watch, we may need to lower the insufflation pressure.',
           {'en': "If watching shows it's still climbing, we may need to lower the insufflation pressure.",
            'ko': '지켜봐도 계속 오르면 기복 압력을 낮춰야 할 수 있어요'})
order_why(7, T,
          'EtCO2 상승을 보고하고, 낮추려고 환기를 늘리고, 늘린 뒤 EtCO2를 지켜보고, 지켜봐도 계속 오르면 압력 인하를 예고하는 순서예요. '
          'it, With the ventilation up, as we watch가 앞 줄을 가리켜 순서가 하나로 정해져요.',
          'EtCO2 상승을 보고하고, 낮추려면 환기를 늘릴지 마취과의사에게 묻고, 환기를 어떻게 정하든 EtCO2를 지켜보고, '
          '지켜봐도 계속 오르면 압력 인하를 예고하는 순서예요. it, Whatever you decide on the ventilation, watching이 앞 줄을 가리켜 순서가 하나로 정해져요.')

# 1-2. K2 13.1 로봇 응급 언도킹 준비 — 확인하지 않은 사실 진술(잘못된 안심) → 묻기. 상황 목표 '팀 역할을 점검한다'
T = '로봇 응급 언도킹 준비'
o = 'Everyone knows their role if we need to convert.'
OLD.append(o)
s13 = replace(doc, CH, 13, T, 1, o, {
    'en': 'Does everyone know their role if we need to convert?',
    'ko': '전환해야 할 경우 모두 자기 역할을 알고 있나요?',
    'chunks': ['Does everyone know', 'their role', 'if we need', 'to convert', '?'],
    'why': ('Does everyone know …?로 모두 안다고 단정하지 않고 팀에 직접 물어 확인해요. '
            'everyone은 단수라 does로 묻고, 그 everyone을 their로 받아 각자의 역할을 their role이라고 해요.'),
    # (메인 세션 손질) 질문이 되면서 확인 문장이 됨 — '역할→위치'는 B 기준의 확인 대상 바꾸기(실패)
    #  → 확인을 남긴 뒤 단계(같은 상황 13.3의 언도킹 순서 점검). 사실문은 base 그대로.
    'distractorsKo': ['모두 자기 역할을 알면 언도킹 순서도 짚어 볼까요?',
                      '전환해야 할 경우 팀이 함께 움직입니다.'],
    'blank': blank_at('role', ['name', 'badge', 'shift'], 2),
}, ['en', 'ko', 'chunks'],
    'Everyone knows their role if we need to convert → Does everyone know their role if we need to convert?'
    "(확인하지 않은 사실 진술 — 잘못된 안심; 상황 목표 '팀 역할을 점검한다'; 검토 A K2)")
assert s13['words'] == ['w-role', 'w-convert'] and s13['decoy'] == 'their names' and s13['tag'] == '역할 확인'
check_new(s13)
KP[o] = s13['en']

# 1-3. K3 15.0 기복 가스 색전 — 상대(마취과의사)의 지시(tagline 'stop insufflation now')를 명령형으로 되말함
#      → 기복기 끄기는 순환간호사가 복창, 가스 빼기(포트 개방은 집도의)는 팀에 제안
T = '기복 가스 색전'
o = 'Stop insufflation and release the pneumoperitoneum.'
OLD.append(o)
s15 = replace(doc, CH, 15, T, 0, o, {
    'en': "Understood—stopping insufflation, and let's release the pneumoperitoneum.",
    # (메인 세션 손질) ', 그리고' 번역투 → '기복은 제가 멈추고'로 I'm stopping(간호사)과 let's(팀)를 가름
    # (독립 리뷰 11) '빼죠'는 '제가'가 뒤 절까지 걸려 간호사가 가스를 빼는 것으로 읽힘 → 이 주제의 Let's 관례 '~ㅂ시다'
    'ko': '알겠습니다 — 기복은 제가 멈추고, 복강 내 가스도 뺍시다.',
    'chunks': ['Understood—stopping insufflation', ", and let's release", 'the pneumoperitoneum', '.'],
    'tag': '중단 복창',
    'why': ('Understood로 마취과의사의 지시를 받았다고 먼저 알리고, stopping insufflation을 진행형으로 말해 '
            "기복기를 지금 끄고 있다고 복창해요. 가스를 빼는 포트 개방은 집도의 몫이라 let's release로 팀에 함께 하자고 해요."),
    'distractorsKo': ['알겠습니다 — 기복을 멈추러 기복기 앞으로 가요.',
                      '알겠습니다 — 가스를 빼면 혈관으로 들어가는 양이 줄어요.'],
    'blank': blank_at('insufflation', ['dissection', 'retraction', 'stapling'], 2),
}, ['en', 'ko', 'chunks'],
    "Stop insufflation and release the pneumoperitoneum → Understood—stopping insufflation, and let's release the pneumoperitoneum."
    '(상대 마취과의사의 지시를 명령형으로 되말함 — 기복기 끄기는 순환간호사가 복창, 가스 빼기는 팀에 제안; 검토 A K3)')
assert s15['words'] == ['w-stop', 'w-insufflation', 'w-release', 'w-pneumoperitoneum'] and s15['decoy'] == 'the light cable'
assert s15['icon'] == 'siren'
check_new(s15)
KP[o] = s15['en']
# order 15 줄 1 — 줄 0이 간호사 자신의 call-out이라 Understood— 없이 간호사 자신의 말로
order_line(15, T, 1, 'On that suspicion, stop insufflation and release the pneumoperitoneum.',
           {'en': "On that suspicion, I'm stopping insufflation, and let's release the pneumoperitoneum.",
            'ko': '그 의심이 드니 기복은 제가 멈추고, 복강 가스도 뺍시다'})
order_why(15, T,
          '징후로 색전을 의심하면 원인인 기복부터 멈추고 가스를 빼고, 가스를 끊었으면 이미 들어간 가스에 왼쪽 측위·머리 낮춤·100% 산소를 하고, '
          '체위를 잡는 동안 도움을 부르는 순서예요. On that suspicion, With the gas off, While we position him이 앞 줄을 가리켜 순서가 하나로 정해져요.',
          '징후로 색전을 의심하면 원인인 기복부터 바로 멈추고 가스를 빼자고 하고, 가스를 끊었으면 이미 들어간 가스에 왼쪽 측위·머리 낮춤·100% 산소를 하고, '
          '체위를 잡는 동안 도움을 부르는 순서예요. On that suspicion, With the gas off, While we position him이 앞 줄을 가리켜 순서가 하나로 정해져요.')

# 1-4. K4 20.2 시야 상실 대량 출혈 — 외과의(상대)에게 하는 명령이고 혈액을 정함 → Do you want …?
T = '시야 상실 대량 출혈'
o = 'Suction and get more units in the room.'
OLD.append(o)
s20 = replace(doc, CH, 20, T, 2, o, {
    'en': 'Do you want more suction and more units in the room?',
    'ko': '흡인을 늘리고, 혈액 팩도 방에 더 들여올까요?',
    'chunks': ['Do you want', 'more suction', 'and more units', 'in the room', '?'],
    'tag': '흡인·혈액 제안',
    # (독립 리뷰 6) swap 20(석션은 간호사가 먼저 챙기고 혈액은 마취과와)과 맞춤 — 필요한 것을 먼저 내밀어 묻는 제안
    'why': ('Do you want …?로 필요한 흡인과 혈액을 먼저 내밀어 집도의에게 묻는 제안이에요. '
            'more를 두 번 써서 두 가지를 한 질문에 묶고, units는 수혈용 혈액 팩을 세는 현장 말이에요. 혈액은 마취과에 요청해 들여와요.'),
    # (메인 세션 손질) '쿨러 놓을 곳을 치울까요'는 위기 순간에 정답 행동 대신 다른 일, 들여올 물건을 바꾸면 혈액이 빠지는
    #  요청 대상 바꾸기. (독립 리뷰 8) 오답 둘 다 평서문이면 물음표만 보고 맞힘 → 하나는 정답 동사(늘리-)를 종속절에 남긴
    #  앞 단계 의문문, 하나는 사실문
    'distractorsKo': ['흡인을 늘리게 흡인 줄을 하나 더 연결할까요?',
                      '흡인은 시야를 가리는 피를 빨아들여요.'],
    # base 오답 tools는 전환을 앞둔 이 장면에서 '기구를 더'로 맞게 읽힐 수 있어 forms로.
    # (독립 리뷰 16) gowns도 일손·외과의를 더 부르는 이 상황(20.5)에서 맞게 읽힐 수 있어 chairs로
    'blank': blank_at('units', ['forms', 'chairs', 'masks'], 2),
}, ['en', 'ko', 'chunks'],
    'Suction and get more units in the room → Do you want more suction and more units in the room?'
    '(외과의에게 하는 명령이고 혈액을 정함 — S9와 같은 기준으로 묻기; 검토 A K4)')
# w-unit: 카드 cue가 '장비 한 대나 혈액 한 팩처럼 하나씩 세는 덩어리'이고 ko '유닛(단위)'의 '단위'가 혈액 단위와 맞으며,
#         같은 상황 20.3(그대로)도 혈액 units에 태그한다 — 태그 유지
assert s20['words'] == ['w-suction', 'w-unit'] and s20['decoy'] == 'with a label' and s20['icon'] == 'siren'
check_new(s20)
KP[o] = s20['en']
order_line(20, T, 3, 'With help on the way, suction and get more units in the room.',
           {'en': 'With help coming, do you want more suction and more units in the room?',
            'ko': '도움이 오는 사이 흡인을 늘리고 혈액 팩도 더 들여올까요?'})
order_why(20, T,
          '시야를 잃었다고 알리고, 그 즉시 압박하며 전환을 준비하고, 압박하는 동안 일손을 더 부르고, 도움이 오는 사이 흡인하며 혈액 팩을 더 들이는 순서예요. '
          '지혈이 먼저이고 호출은 압박과 동시에 해요. With the view gone, While we hold pressure, With help on the way가 앞 줄을 가리켜 순서가 하나로 정해져요.',
          '시야를 잃었다고 알리고, 그 즉시 압박하며 전환을 준비하고, 압박하는 동안 일손을 더 부르고, 도움이 오는 사이 흡인과 혈액 팩을 더 들일지 묻는 순서예요. '
          '지혈이 먼저이고 호출은 압박과 동시에 해요. With the view gone, While we hold pressure, With help coming이 앞 줄을 가리켜 순서가 하나로 정해져요.')

# ── 2. keyPhrase chunks 다시 자르기 (en 그대로) — fix-or-minimally-invasive-A.md §9 끝 목록 ─────
# 20.2는 위 1(K4)에서 새 문장으로 잘랐다. 20.0(선택)·15.1·16.1(피할 수 없음)은 그대로.
recut(1, '기복 CO2 준비', 1, "Let's set the insufflation pressure limit.",
      ["Let's set", 'the insufflation pressure', 'limit', '.'],
      ["Let's", 'set', 'the insufflation pressure limit', '.'], {'decoy': 'the insufflation pressure tubing'})
recut(13, '로봇 응급 언도킹 준비', 0, "Let's review the emergency undocking steps.",
      ["Let's review", 'the emergency', 'undocking steps', '.'],
      ["Let's", 'review', 'the emergency undocking steps', '.'], {'decoy': 'the emergency exit steps'})
recut(17, '긴급 개복 전환', 2, "Let's get another set of hands in the room.",
      ["Let's get", 'another set', 'of hands', 'in the room', '.'],
      ["Let's", 'get', 'another set of hands', 'in the room', '.'])
recut(19, '피하기종 호흡 위기', 0, "There's crepitus up to the neck.",
      ["There's crepitus", 'up to', 'the neck', '.'],
      ["There's", 'crepitus', 'up to the neck', '.'], {'decoy': 'up to the waist'})
recut(12, '렌즈 시야 관리', 0, 'The scope is fogging up.',
      ['The scope', 'is fogging', 'up', '.'],
      ['The scope', 'is', 'fogging up', '.'], {'decoy': 'fogging down'})
recut(16, '트로카 혈관 손상', 2, "Let's prep for open conversion and call for help.",
      ["Let's prep", 'for open conversion', 'and call', 'for help', '.'],
      ["Let's prep", 'for open conversion', 'and', 'call for help', '.'])
recut(5, '체위 조정 확인', 1, 'Are all pressure points protected?',
      ['Are all', 'pressure points', 'protected', '?'],
      ['Are', 'all pressure points', 'protected', '?'])

# ── 3. 남은 옛 문장·옛 주장 확인 ─────
check(doc, OLD)
raw = yaml.safe_dump(doc, allow_unicode=True, width=10000)
# order 줄은 옛 문장을 소문자로 품고 있어 check()가 못 본다. 19의 'release the pneumoperitoneum'·'가스를 빼'는 정당하게 남는다.
for bad in ['increase minute ventilation.', 'knows their role', 'nsufflation and release', 'and get more units',
            'With the ventilation up', 'With help on the way', '가스를 빼세요', '늘립시다', '알고 있습니다',
            '들여오세요', '환기를 늘렸으니', '흡인하며 혈액 팩을 더 들이는']:
    assert bad not in raw, bad
dump(doc, os.path.join(HERE, 'or-minimally-invasive.yaml'))
append_changes(os.path.join(HERE, 'changes-or-minimally-invasive.yaml'), CH)

# ── 4. 저작 입력 in-json의 keyPhrases 4줄 — 서식(indent 1) 그대로 두려고 원문 문자열을 바꾼다(다시 돌려도 같음) ─────
jp = os.path.join(HERE, 'in-or-minimally-invasive.json')
jraw = io.open(jp, encoding='utf-8').read()
for old, new in KP.items():
    qo, qn = '"' + old + '"', '"' + new + '"'
    if qo in jraw:
        assert jraw.count(qo) == 1, old
        jraw = jraw.replace(qo, qn)
    assert jraw.count(qn) == 1 and qo not in jraw, new
io.open(jp, 'w', encoding='utf-8').write(jraw)
import json
kps = [k for s in json.loads(jraw)['situations'] for k in s['keyPhrases']]
assert all(n in kps for n in KP.values()) and not any(o in kps for o in KP)
print(f'  in-json keyPhrases {len(kps)}개 — 바꾼 {len(KP)}줄 반영')

for n in NOTE:
    print('  note:', n)
print('or-minimally-invasive.yaml 저장')
