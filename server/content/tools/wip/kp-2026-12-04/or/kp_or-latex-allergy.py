"""or-latex-allergy — keyPhrase 4문장 교체 + keyPhrase chunks 다시 자르기 19문장 + seed(persona·tagline·brief·goals) 변경에 맞춘 정리
(2026-12-04 OR 묶음 11 결정, '권고대로') + 메인 세션 덧붙임 18.4(비KP, wide open 관용구가 끊긴 en).
base-or-latex-allergy.yaml → or-latex-allergy.yaml (+ in-or-latex-allergy.json keyPhrases 4줄·tagline·brief·goals, changes 이어 적기,
seed-or-latex-allergy.yaml — 메인 세션이 정본에 적용할 seed 변경 목록)
근거: wip/icu-or-rest/or/fix-or-latex-allergy-A.md §9-1(seed)·§9-2(K1~K4)·§9-3(KP chunks), kp-2026-12-04/BRIEF.md 「or-latex-allergy」.
수정 단계에서 바뀐 값(10.5·12.3·15.4·18.3·18.4·19.3·19.5, order 19 줄 4 등)을 기준으로 한다 — 검토 A의 옛 값이 아니라 지금 base.
새 seed(정본은 메인 세션 몫): (가) 14 상대를 신규 순회간호사로, (나) 7·9·10·11·12·17, (다) 0·1·4·15·16·20 tagline(20은 말투도),
(약) 6 tagline, K2 연쇄 19 goals 둘째 줄. 상황 제목은 그대로."""
import io, json, os, re, sys, collections
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch11-506e72/server/content/tools'
assert HERE == os.path.join(TOOLS, 'wip', 'kp-2026-12-04', 'or'), HERE
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, TOOLS)
import kp_common
from kp_common import *  # noqa
import verify_lesson_content
from verify_lesson_content import min_chunks_for, meaningful_chunks, dangling_chunks
assert verify_lesson_content.__file__.startswith(TOOLS + '/'), verify_lesson_content.__file__
assert kp_common.__file__.startswith(os.path.dirname(HERE) + '/'), kp_common.__file__
assert kp_common.MARK == 'keyPhrase 교체(2026-12-04 사용자 결정, 묶음 11)', kp_common.MARK

T = 'or-latex-allergy'
doc = load(os.path.join(HERE, f'base-{T}.yaml'))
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
assert BASE_POS == collections.Counter({0: 32, 1: 32, 2: 31, 3: 31}), BASE_POS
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
    return [join_chunks(chunks[:i] + [decoy] + chunks[i + 1:]) for i, c in enumerate(chunks) if c not in ('.', '?', '!')]


# 대화 상대를 그 사람 앞에서 부르는 역할어 — 오답(말로 하는 부분)에는 넣지 않는다
ROLE_WORDS = re.compile('마취과|순회|스크럽|동료|간호사')


def ko_ending(x):
    x = x.rstrip('.?!')
    return '시다' if x.endswith('시다') else '요' if x.endswith('요') else x[-2:]


def check_dko(s):
    """오답 ko 기준(BRIEF 「v46 필드 기준」·지시문 「오답과 안전」)."""
    assert len(s['distractorsKo']) == 2 and s['ko'] not in s['distractorsKo']
    assert len(set(s['distractorsKo'])) == 2
    a = klen(s['ko'])
    for x in s['distractorsKo']:
        b = klen(x)
        assert max(a, b) / min(a, b) <= 1.25 or abs(a - b) <= 3, (s['ko'], x, a, b)  # V20
        assert not re.search(r'니다[.?!]?$', x), x                 # 합쇼체 없음(정답은 해요체·청유)
        assert not re.search('답니다|랍니다', x), x
        assert '려고' not in x and '절반' not in x, x
        assert not re.search(r'만(?=[\s.?!,]|$)', x), x             # 오답 전용 표지 '~만'
        assert ko_ending(x) == ko_ending(s['ko']), (x, s['ko'])     # 정답과 같은 어미 계열
        assert not ROLE_WORDS.search(x), x                          # 대화 상대를 3인칭으로 부르지 않음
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
    assert meaningful_chunks(s['chunks']) >= min_chunks_for(s['en']), (s['en'], s['chunks'])
    assert not dangling_chunks(s['chunks']), s['chunks']
    assert verify_lesson_content.assembles_to(s['chunks'], s['en']), (s['chunks'], s['en'])
    for w in s['words']:
        assert w in {x['id'] for x in doc['words']}, w
        assert verify_lesson_content.word_appears(s['en'], word(doc, w)['en']), (w, s['en'])
    # decoy를 조각 자리마다 끼운 조립문이 새 문장 자신이 되지 않는지(모양 확인은 아래 note로 사람이 본다)
    assert s['en'] not in wrong_sentences(s['chunks'], s['decoy'])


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
        NOTE.append({'kind': 'sentence', 'index': f'{si}.{index}', 'decoy 그대로': s['decoy'], 'slot': slot, 'wrong': wrong})
    return s


def order_line(si, li, old_en, new):
    od = sit(doc, si, TT[si])['order']
    l = od['lines'][li]
    assert l['en'] == old_en, (si, li, l['en'])
    l.update(new)
    assert len(l['en'].split()) <= 15, l['en']
    assert l['icon'] in verify_lesson_content.NB_ICONS, l['icon']
    NOTE.append({'kind': 'order', 'situation': TT[si], 'line': li, 'fields': sorted(new)})


def order_why(si, old, new, why):
    od = sit(doc, si, TT[si])['order']
    assert od['why'] == old, (si, od['why'])
    od['why'] = new
    NOTE.append({'kind': 'order', 'situation': TT[si], 'fields': ['why'], 'why': why})


# 저작 입력 in-json(정본과 같은 keyPhrases 63문장) — 재절단 문장이 keyPhrase인지 대조
JP = os.path.join(HERE, f'in-{T}.json')
JD = json.loads(io.open(JP, encoding='utf-8').read())
KPS = [k for s in CANON for k in s['keyPhrases']]  # 정본 기준(in-json은 다시 돌리면 새 값이라 정본으로 본다)
assert len(KPS) == 63 and len(set(KPS)) == 63

# ── 1. keyPhrase 문장 교체 4 (검토 A §9-2 K1~K4, BRIEF 값) ─────────────────────────────

# 1-1. K1 10.1 — 마개를 벗기는 방법을 정답으로 가르침(F5) → 성분이 분명하지 않으면 약제부에 확인(F6)
o = "Let's use a latex-free vial or remove the stopper."
OLD.append(o)
assert {w['id'] for w in doc['words'] if w.get('example') == o} == {'w-remove'}
s101 = replace(doc, CH, 10, TT[10], 1, o, {
    'en': "Let's use a latex-free vial or check with pharmacy.",
    'ko': '라텍스 프리 약병을 쓰거나 약제부에 확인합시다.',
    'chunks': ["Let's use", 'a latex-free vial', 'or check', 'with pharmacy', '.'],
    'words': ['w-use', 'w-latex', 'w-free', 'w-vial', 'w-check'],  # 다섯 다 은행에 있음(w-pharmacy는 없음)
    'tag': '대안 제시',     # base 그대로 — 쓸 수 있는 길과 물어볼 곳
    'icon': 'handshake2',  # base 그대로
    'why': ("Let's use ... or check with pharmacy로 바로 쓸 수 있는 길과 물어볼 곳을 함께 제시해요. "
            '라텍스 프리 약병이 없거나 성분이 분명하지 않으면 마개를 벗기지 말고 약제부에 확인해요.'),
    # base 그대로 — "Let's use" 자리(Let's + 동사), "Let's warm a latex-free vial…"은 ko '쓰거나'와 어긋남
    'decoy': "Let's warm",
    # 하나는 같은 틀·한 군데(들리는 check → 반납 — 약제부라는 대상은 그대로, 마개를 건드리지 않음),
    # 하나는 base 그대로(쓰기 전에 마개를 닦음 — 늘 하는 소독이라 해 없음). 마개를 벗기는 말·라텍스 약병을 쓰는 말은 쓰지 않음
    'distractorsKo': ['라텍스 프리 약병을 쓰거나 약제부에 반납합시다.',
                      '라텍스 프리 약병을 쓰기 전에 마개를 닦읍시다.'],
    # base 정답 그대로(정답 칸 1번). base 오답 tray·bag·glove 가운데 bag(수액백)은 약제부에서 받는 물건이라
    # 'with pharmacy' 앞에서 정답 둘이 될 수 있어 바꿈 — glove·drape·catheter는 약제부가 다루지 않는 물품
    'blank': blank_at('vial', ['glove', 'drape', 'catheter'], 1),
    '_moved': {'w-remove': ('Removing all latex from the field now.', '지금 필드에서 라텍스를 전부 제거하고 있어요.')},
}, ['en', 'ko', 'chunks', 'words'],
    "Let's use a latex-free vial or remove the stopper → Let's use a latex-free vial or check with pharmacy."
    '(마개를 벗기는 방법을 정답으로 가르침 — 성분이 분명하지 않으면 약제부에 확인; 검토 A K1); −w-remove·w-stopper 태그, +w-check')
check_new(s101, 1)
KP[o] = s101['en']
assert sent(doc, 15, TT[15], 2, 'Removing all latex from the field now.')['ko'] == word(doc, 'w-remove')['exKo']

# 1-2. K2 19.1 — 마취기 산소는 마취과 의사가 조절(F7) → 올릴지 묻는다
o = 'Increasing oxygen to one hundred percent.'
OLD.append(o)
assert {w['id'] for w in doc['words'] if w.get('example') == o} == {'w-increase', 'w-oxygen', 'w-percent'}
s191 = replace(doc, CH, 19, TT[19], 1, o, {
    'en': 'Should we increase oxygen to one hundred percent?',
    'ko': '산소를 백 퍼센트로 올릴까요?',
    'chunks': ['Should we increase', 'oxygen', 'to one hundred percent', '?'],
    'words': ['w-increase', 'w-oxygen', 'w-percent'],
    'tag': '산소 묻기',  # 산소 조치 → 올릴지 묻기
    'icon': 'speech',    # gear → 묻는 말
    'why': ('Should we...?로 산소를 올릴지 묻는 꼴이라 결정을 마취과 의사에게 남겨요. '
            '마취기의 산소는 마취과 의사가 조절해요.'),
    # 'oxygen' 자리(명사구) — "Should we increase the room lights to one hundred percent?"는 ko '산소'와 어긋나고 처치가 아님.
    # base 'at the wall'은 'to one hundred percent' 자리에서 "Should we increase oxygen at the wall?"(간호사가 벽 산소를 올리는 꼴)이 됨
    'decoy': 'the room lights',
    # 하나는 같은 틀·질문 꼴(들리는 Should we → 언제 — 여전히 묻는 말이라 결정은 마취과에 남음),
    # 하나는 base 그대로인 사실(산소는 벽 공급관에 연결). 간호사가 산소를 정하는 말·지시·통보는 쓰지 않음
    'distractorsKo': ['산소는 언제 백 퍼센트로 올릴까요?',
                      '산소는 벽 공급관에 연결돼요.'],
    # base 그대로(정답 칸 3번) — 'increase ___ to one hundred percent'에 humidity·volume·brightness는 기관지 경련 처치가 아님
    'blank': blank_at('oxygen', ['humidity', 'volume', 'brightness'], 3),
}, ['en', 'ko', 'chunks'],
    'Increasing oxygen to one hundred percent → Should we increase oxygen to one hundred percent?'
    '(마취기 산소는 마취과 의사가 조절 — 간호사는 묻는다; 검토 A K2); words 그대로')
check_new(s191, 3)
KP[o] = s191['en']

# 1-3. K3 19.2 — 에피네프린은 아나필락시스 기관지 경련의 1차 약(F7) → '악화되면'이 아니라 지금 쓸지 묻는다
o = 'Epinephrine is standing by if she worsens.'
OLD.append(o)
assert {w['id'] for w in doc['words'] if w.get('example') == o} == {'w-stand', 'w-worsen'}
used_worsen = [f'{si}.{i}' for si, s in enumerate(doc['situations']) for i, se in enumerate(s['sentences']) if 'w-worsen' in se['words']]
assert used_worsen == ['19.2'], used_worsen
nu_worsen = [(si, n['kind']) for si, s in enumerate(doc['situations']) for n in s['nuance'] if 'w-worsen' in n['words']]
assert nu_worsen == [(19, 'swap')], nu_worsen  # swap 19 words — 아래 연쇄에서 뺌
s192 = sent(doc, 19, TT[19], 2, o)
s192['words'] = [w for w in s192['words'] if w != 'w-worsen']  # 예문을 옮길 곳이 없으니 태그를 떼고 replace 전에 은행에서 지움
drop_word('w-worsen', '19.2 문장(…if she worsens)을 바꿔(K3) 어느 문장도 태그하지 않게 됨 — swap 19 words에서도 뺌(아래 연쇄)')
s192 = replace(doc, CH, 19, TT[19], 2, o, {
    'en': 'Epinephrine is standing by — do you want it now?',
    'ko': '에피네프린 대기시켜 뒀어요 — 지금 쓰시겠어요?',
    'chunks': ['Epinephrine', 'is standing by', '— do you want it', 'now', '?'],
    'words': ['w-epinephrine', 'w-stand'],
    'tag': '대기 알리고 묻기',  # 대기 알림 → 준비됐다고 알리고 지금 쓸지 묻기
    'icon': 'pill',             # base 그대로
    'why': ('is standing by로 바로 쓸 수 있게 준비해 둔 상태를 알리고, do you want it now?로 지금 쓸지 물어요. '
            '아나필락시스의 기관지 경련에는 에피네프린이 1차 약이라 기다리지 않고 바로 물어요.'),
    # base 그대로 — 'is standing by' 자리(be + 상태), "Epinephrine is moved — …"는 ko '대기시켜 뒀어요'와 어긋남
    'decoy': 'is moved',
    # 하나는 같은 틀·질문 꼴(들리는 do you want it now → 용량 — 여전히 마취과 의사에게 묻는 말),
    # 하나는 참인 사실(에피네프린이 1차 약). '악화되면'·간호사가 투여·용량을 정하는 말·약장에 두는 말은 쓰지 않음
    'distractorsKo': ['에피네프린 대기시켜 뒀어요 — 용량은 어떻게 하시겠어요?',
                      '아나필락시스에는 에피네프린이 1차 약이에요.'],
    # 정답 칸 0번(base 자리). worsens가 문장에서 빠져 stand by의 by로 — 'standing ___'에 down(취소)·out·up은 '대기'가 아님
    'blank': blank_at('by', ['down', 'out', 'up'], 0),
}, ['en', 'ko', 'chunks', 'words'],
    "Epinephrine is standing by if she worsens → Epinephrine is standing by — do you want it now?"
    '(에피네프린은 아나필락시스 기관지 경련의 1차 약 — 악화되면 쓰는 약이 아님, 결정은 마취과; 검토 A K3); −w-worsen(은행에서 지움)')
check_new(s192, 0)
KP[o] = s192['en']
assert word(doc, 'w-stand')['example'] == s192['en'] and word(doc, 'w-stand')['exKo'] == s192['ko']

# 1-4. K4 16.1 — 수술 중 투약·보류는 마취과 의사의 결정 → 보류할지 묻는다
o = 'Hold any new medications while we investigate.'
OLD.append(o)
assert {w['id'] for w in doc['words'] if w.get('example') == o} == {'w-hold', 'w-investigate'}
s161 = replace(doc, CH, 16, TT[16], 1, o, {
    'en': 'Should we hold any new medications while we investigate?',
    'ko': '조사하는 동안 새 약물은 보류할까요?',
    'chunks': ['Should we hold', 'any new medications', 'while', 'we investigate', '?'],
    'words': ['w-hold', 'w-medication', 'w-investigate'],
    'tag': '보류 묻기',  # 약물 보류 → 보류할지 묻기
    'icon': 'pill',      # base 그대로
    'why': ('Should we hold…?로 새 약을 멈출지 묻는 꼴이라 결정은 마취과 의사에게 남겨요. '
            'while we investigate로 원인을 찾는 동안만이라는 기간을 붙여요.'),
    # base 그대로 — 'any new medications' 자리(any new + 명사), "Should we hold any new tubing…?"은 ko '새 약물'과 어긋남
    'decoy': 'any new tubing',
    # 하나는 같은 틀·질문 꼴(들리는 while we investigate → 케이스가 끝날 때까지 — 여전히 묻는 말, 보류는 그대로),
    # 하나는 base 사실을 길이에 맞춰 고쳐 씀(흔한 원인). 보류를 확인으로 바꾸거나 간호사가 정하는 말은 쓰지 않음
    'distractorsKo': ['케이스가 끝날 때까지 새 약물은 보류할까요?',
                      '흔한 원인은 근이완제와 항생제예요.'],
    # base 정답 그대로(정답 칸 1번) — 문장 첫머리가 아니게 되어 소문자로. sort·stack·count는 약을 멈추는 일이 아님
    'blank': blank_at('hold', ['sort', 'stack', 'count'], 1),
}, ['en', 'ko', 'chunks'],
    'Hold any new medications while we investigate → Should we hold any new medications while we investigate?'
    '(수술 중 투약·보류는 마취과 의사의 결정 — 간호사는 묻는다; 검토 A K4); words 그대로')
check_new(s161, 1)
KP[o] = s161['en']

assert len(KP) == 4
# 새 4문장의 en·ko·chunks·words는 BRIEF·검토 A §9-2 값 그대로(옮겨 적다 틀리지 않게)
for s in (s101, s191, s192, s161):
    assert s['en'] in SRC and s['ko'] in SRC, s['en']
    assert json.dumps(s['chunks'], ensure_ascii=False) in SRC, s['chunks']
    assert ', '.join(s['words']) in SRC, s['words']
# 예문 연쇄 확인(BRIEF): w-increase·w-oxygen·w-percent → 새 19.1, w-stand → 새 19.2, w-hold·w-investigate → 새 16.1, w-remove → 15.2
for wid, s in [('w-increase', s191), ('w-oxygen', s191), ('w-percent', s191), ('w-stand', s192),
               ('w-hold', s161), ('w-investigate', s161)]:
    assert word(doc, wid)['example'] == s['en'] and word(doc, wid)['exKo'] == s['ko'], wid
assert word(doc, 'w-remove')['example'] == 'Removing all latex from the field now.'
# w-worsen — 어느 문장·뉘앙스에도 남지 않음 → 은행에서 지움(swap 19 words는 아래 연쇄에서 뺀 뒤 확인)

# ── 1-5. 메인 세션 덧붙임 — 18.4(비KP) en의 'running wide'가 관용구 wide open을 끊음 → en·chunks만 바꿈(ko·words 그대로) ─────
o184 = 'The fluid bolus is running wide through the large-bore line.'
OLD.append(o184)
assert o184 not in KPS
assert {w['id'] for w in doc['words'] if w.get('example') == o184} == {'w-bolus'}
b184 = dict(sent(doc, 18, TT[18], 4, o184))
assert b184['chunks'] == ['The fluid bolus', 'is running wide', 'through', 'the large-bore line', '.'] and b184['decoy'] == 'from the warmer'
w184_base = wrong_sentences(b184['chunks'], b184['decoy'])  # base decoy가 만들던 조립문(맞는 자리 없음 — note)
s184_ko, s184_words, s184_dko, s184_blank = b184['ko'], list(b184['words']), list(b184['distractorsKo']), b184['blank']
s184 = replace(doc, CH, 18, TT[18], 4, o184, {
    'en': 'The fluid bolus is running wide open through the large-bore line.',
    'chunks': ['The fluid bolus', 'is running wide open', 'through', 'the large-bore line', '.'],
    'why': ('is running wide open으로 수액이 지금 활짝 들어가고 있다는 상태를 보고하고, '
            'through the large-bore line으로 어느 통로인지 밝혀요.'),
    # base 'from the warmer'는 어느 조각 자리에도 맞지 않음(…through from the warmer.) — 'the large-bore line' 자리(관사 + 명사구)에
    # base 낱말 warmer로: "…running wide open through the warmer."는 ko '대구경 라인'과 어긋남
    'decoy': 'the warmer',
}, ['en', 'chunks'],
    "The fluid bolus is running wide through the large-bore line → The fluid bolus is running wide open through the large-bore line."
    '(running wide가 관용구 wide open을 끊음 — 메인 세션 판정); ko·words 그대로')
assert s184['ko'] == s184_ko and s184['words'] == s184_words and s184['distractorsKo'] == s184_dko and s184['blank'] == s184_blank
check_new(s184, 0)
assert word(doc, 'w-bolus')['example'] == s184['en'] and word(doc, 'w-bolus')['exKo'] == s184['ko']
assert join_chunks(s184['chunks'][:3] + ['the warmer', '.']) in wrong_sentences(s184['chunks'], s184['decoy'])
NOTE.append({'kind': 'sentence', 'situation': TT[18], 'index': '18.4', 'fields': ['why', 'decoy'],
             'decoy': "'from the warmer' → 'the warmer'", 'wrong': join_chunks(s184['chunks'][:3] + ['the warmer', '.']),
             'base wrong': w184_base,
             'why': '메인 세션 덧붙임 — en·chunks를 바꾸며 why 첫 표현을 새 조각에 맞추고, 맞는 자리가 없던 decoy를 같은 낱말로 맞춤. blank(bolus 0번)는 그대로'})

# ── 2. 바뀐 문장에 걸린 nuance·order 연쇄 ─────────────────────────────

# swap 19(검토 A N1) — 정답·note·words·ko·why. 오답 둘·before는 새 정답과 어긋나지 않아 그대로(간호사가 투여를 정함 · 자리가 모호함)
sw = sit(doc, 19, TT[19])['nuance'][2]
assert sw['kind'] == 'swap' and sw['who'] == '간호사 → 마취과 의사 · 에피네프린을 대기시켜 두고'
old_ans = 'Epinephrine is standing by if she worsens.'
assert sw['answer'] == old_ans and sw['options'][0] == old_ans
assert sw['options'][1:] == ["I'll give epinephrine if she worsens.", 'Epinephrine is somewhere in the room if you need it.']
assert sw['before'] == ['', "I'll give epinephrine if she worsens.", '']
assert sw['words'] == ['w-epinephrine', 'w-stand', 'w-worsen']
assert sw['ko'] == '악화되면 쓰도록 에피네프린을 대기시켜 뒀어요'
assert sw['why'] == '투여할지 말지는 마취과 의사가 정해요. 간호사는 바로 쓸 수 있게 준비해 두었다고 알려요.'
new_ans = s192['en']
sw['options'][0] = new_ans
sw['answer'] = new_ans
sw['notes'] = {(new_ans if k == old_ans else k): ('준비됐다는 사실과 함께 지금 쓸지 물어, 결정은 마취과 의사에게 남긴다.' if k == old_ans else v)
               for k, v in sw['notes'].items()}
assert list(sw['notes']) == sw['options']
sw['words'] = ['w-epinephrine', 'w-stand']
sw['ko'] = '에피네프린 대기시켜 뒀어요 — 지금 쓰시겠어요?'
sw['why'] = '투여할지, 언제 쓸지는 마취과 의사가 정해요. 간호사는 바로 쓸 수 있게 준비해 두고 지금 쓸지 물어요.'
for v in (sw['notes'][new_ans], sw['ko'], sw['why']):
    assert v in BRIEF, v
NOTE.append({'kind': 'nuance swap', 'situation': TT[19], 'field': 'options[0]·answer·notes(정답 키·값)·words·ko·why',
             'why': 'K3 — 검토 A N1·BRIEF 값. 오답 둘(I\'ll give…if she worsens · somewhere in the room)과 before는 새 정답과 어긋나지 않아 그대로'})

# w-worsen — 은행에서 지운 단어가 어느 문장·뉘앙스 words에도 남지 않음
assert not any('w-worsen' in se['words'] for s in doc['situations'] for se in s['sentences'])
assert not any('w-worsen' in n['words'] for s in doc['situations'] for n in s['nuance'])
assert 'w-worsen' not in {w['id'] for w in doc['words']}

# order 19 — K3: 줄 4는 에피네프린도 준비됐다며 지금 쓸지 묻기, why
order_line(19, 3, "If that doesn't ease her breathing, epinephrine is standing by.",
           {'en': 'Epinephrine is standing by too — do you want it now?', 'ko': '에피네프린도 대기시켜 뒀어요 — 지금 쓰시겠어요?'})
assert 'Epinephrine is standing by too — do you want it now?' in BRIEF and '에피네프린도 대기시켜 뒀어요 — 지금 쓰시겠어요?' in BRIEF
order_why(19,
          '라텍스로 인한 기관지 경련이라 알리며 라텍스 물품을 치우겠다고 하고, 그래서 도움을 부르고, 도움이 오는 동안 기관지 확장제를 준비하고, '
          '그걸로 나아지지 않을 때에 대비해 에피네프린을 대기시켜요.',
          '라텍스로 인한 기관지 경련이라 알리며 라텍스 물품을 치우겠다고 하고, 그래서 도움을 부르고, 도움이 오는 동안 기관지 확장제를 준비하고, '
          '에피네프린도 준비됐다며 지금 쓸지 물어요.',
          "K3 — 지금 base의 「그걸로 나아지지 않을 때에 대비해 에피네프린을 대기시켜요」 → BRIEF 「에피네프린도 준비됐다며 지금 쓸지 물어요」")
od19 = sit(doc, 19, TT[19])['order']
assert [l['en'] for l in od19['lines'][:3]] == [
    'Bronchospasm from the latex — I\'ll pull every latex item.', "So I'm calling for help now.",
    "While help comes, I'll get the bronchodilator ready for your order."]
# 줄 순서: 라텍스 치우기 → 도움 → 기관지 확장제 준비 → 에피네프린 지금 쓸지 묻기(too가 줄 3을 받음). 산소 줄은 order에 없음(K2는 문장 19.1에만)

# order 16 — K4: 줄 3은 같은 질문 꼴, why
order_line(16, 2, "While they're coming off, hold any new medications.",
           {'en': "While they're coming off, should we hold any new medications?", 'ko': '그것들을 빼는 동안 새 약물은 보류할까요?'})
order_why(16,
          '반응이 있다고 알리며 라텍스 확인이 먼저임을 말하고, 라텍스 물품을 필드에서 빼내고, 그것들을 빼는 동안 새 약물은 보류하고, '
          '다 빠지면 접촉한 라텍스가 무엇인지 확인해요.',
          '반응이 있다고 알리며 라텍스 확인이 먼저임을 말하고, 라텍스 물품을 필드에서 빼내고, 그것들을 빼는 동안 새 약물은 보류할지 묻고, '
          '다 빠지면 접촉한 라텍스가 무엇인지 확인해요.',
          'K4 — 보류는 마취과 의사에게 묻는 일')
# 16.5 'I'm holding the medications…'는 마취과 의사가 동의한 뒤의 수행 보고로 읽혀 그대로(BRIEF)
assert sit(doc, 16, TT[16])['sentences'][5]['en'] == "I'm holding the medications while we investigate the reaction."

# order 10 — 새 10.1·10.5와 어긋나지 않음(줄 2는 꽂지 말고 라텍스 프리 약병을 쓰자 — 마개를 벗기는 말 없음). 그대로
od10 = sit(doc, 10, TT[10])['order']
assert [l['en'] for l in od10['lines']] == [
    'Watch that vial — the rubber stopper has latex.', "Don't spike it — let's use a latex-free vial for this medication.",
    "I'll double-check every medication we draw up from it.", "After the case, I'll chart which vial had the latex stopper."]
assert sit(doc, 10, TT[10])['sentences'][5]['en'] == "This vial is latex-free, so I'll add it to the bag."

# ── 3. keyPhrase chunks 다시 자르기 19문장 (en 그대로) — 검토 A §9-3, BRIEF 목록 ─────
# decoy를 그대로 두는 문장: 지금 decoy가 새 조각 하나(slot)와 같은 자리·모양으로 남는다
recut(0, 4, "I'll flag your chart as a latex allergy.",
      ["I'll flag", 'your chart', 'as a latex', 'allergy', '.'],
      ["I'll flag", 'your chart', 'as a latex allergy', '.'], slot='your chart')
recut(1, 0, "Let's stock only latex-free supplies in here.",
      ["Let's stock", 'only latex-free', 'supplies', 'in here', '.'],
      ["Let's stock", 'only latex-free supplies', 'in here', '.'], slot="Let's stock")
#  1.3 'needs to wear'는 새 조각 'needs to know'와 같은 자리·모양(조립문은 base에서도 비문 — 보고)
recut(1, 3, "Everyone entering needs to know it's a latex case.",
      ['Everyone entering', 'needs to know', "it's a latex", 'case', '.'],
      ['Everyone entering', 'needs to know', "it's", 'a latex case', '.'], slot='needs to know')
recut(3, 1, "This tourniquet is latex — let's swap it out.",
      ['This tourniquet', 'is latex', "— let's swap", 'it out', '.'],
      ['This tourniquet', 'is latex', "— let's swap it out", '.'], slot='is latex')
recut(5, 2, 'This is an extra step to keep you safe.',
      ['This is', 'an extra step', 'to keep you', 'safe', '.'],
      ['This', 'is', 'an extra step', 'to keep you safe', '.'], slot='to keep you safe')
recut(12, 2, 'No powdered latex gloves anywhere near this case.',
      ['No powdered', 'latex gloves', 'anywhere near', 'this case', '.'],
      ['No powdered latex gloves', 'anywhere near', 'this case', '.'], slot='this case')
recut(17, 1, 'Everyone re-glove with latex-free gloves.',
      ['Everyone re-glove', 'with latex-free', 'gloves', '.'],
      ['Everyone', 're-glove', 'with latex-free gloves', '.'], slot='with latex-free gloves')
recut(20, 2, 'Keep watching her for any recurrence.',
      ['Keep watching her', 'for any', 'recurrence', '.'],
      ['Keep watching her', 'for', 'any recurrence', '.'], slot='Keep watching her')
recut(4, 0, 'The latex allergy sign goes on the door.',
      ['The latex allergy sign', 'goes on', 'the door', '.'],
      ['The latex allergy sign', 'goes', 'on the door', '.'], slot='on the door')
recut(15, 0, 'Epinephrine is drawn up and ready.',
      ['Epinephrine is', 'drawn up', 'and ready', '.'],
      ['Epinephrine', 'is drawn up', 'and ready', '.'], slot='and ready')

# decoy를 새 조각 모양으로 맞추는 문장 — base의 틀린 조립문을 그대로 남긴다(낱말은 base 그대로, 장면 밖 말로 넓히지 않음)
recut(6, 2, 'This helps us gauge your latex allergy risk.',
      ['This helps us', 'gauge your latex allergy', 'risk', '.'],
      ['This helps us', 'gauge', 'your latex allergy risk', '.'],
      {'decoy': 'your pain risk'})  # "This helps us gauge your pain risk." 그대로
recut(13, 0, 'Yes, spina bifida raises her latex allergy risk.',
      ['Yes,', 'spina bifida raises', 'her latex allergy', 'risk', '.'],
      ['Yes,', 'spina bifida', 'raises', 'her latex allergy risk', '.'],
      {'decoy': 'her fall risk'})  # "Yes, spina bifida raises her fall risk." 그대로
recut(13, 2, "We're taking every precaution to keep her safe.",
      ["We're taking", 'every precaution', 'to keep her', 'safe', '.'],
      ["We're taking", 'every precaution', 'to keep her safe', '.'],
      {'decoy': 'to keep her comfortable'})  # "…to keep her comfortable." 그대로
recut(16, 0, "Let's check what latex she may have contacted.",
      ["Let's check", 'what latex', 'she may have', 'contacted', '.'],
      ["Let's check", 'what latex', 'she may have contacted', '.'],
      {'decoy': 'she may have swallowed'})  # "…what latex she may have swallowed." 그대로
recut(18, 1, 'Fluids are wide open through the large-bore line.',
      ['Fluids are', 'wide open', 'through the large-bore', 'line', '.'],
      ['Fluids', 'are wide open', 'through the large-bore line', '.'],
      {'decoy': 'are running slow'})  # "Fluids are running slow through the large-bore line." 그대로
#  17.2 base 'the floor'는 옛 조각 'latex' 자리에서 "Wipe down anything that touched the floor."였음 — 새 조각 'anything' 자리에
#  그대로 두면 "Wipe down the floor that touched latex."(닦을 범위가 바닥으로 좁아지는 다른 틀린 문장)가 되므로 같은 조립문을 남기게 맞춤
recut(17, 2, 'Wipe down anything that touched latex.',
      ['Wipe down', 'anything that touched', 'latex', '.'],
      ['Wipe down', 'anything', 'that touched latex', '.'],
      {'decoy': 'that touched the floor'})  # "Wipe down anything that touched the floor." 그대로
recut(5, 1, 'The room is cleanest at the start of the day.',
      ['The room', 'is cleanest', 'at the start', 'of the day', '.'],
      ['The room', 'is', 'cleanest', 'at the start of the day', '.'],
      {'decoy': 'at the start of the week'})  # "…cleanest at the start of the week." 그대로
# base decoy가 어느 옛 조각에도 꼭 맞지 않던 문장 — 장면 안의 같은 모양 낱말로 새 조각 자리 하나에
#  2.0 'for sterile use'는 'gloves' 자리에서 "…latex-free for sterile use."로 끊김 → 'latex-free gloves' 자리에 sterile을 남긴 명사구
recut(2, 0, 'These are nitrile, latex-free gloves.',
      ['These are nitrile,', 'latex-free', 'gloves', '.'],
      ['These are', 'nitrile,', 'latex-free gloves', '.'],
      {'decoy': 'sterile gloves'}, intended='These are nitrile, sterile gloves.')
#  16.2 'were found'는 어느 자리에도 맞지 않음(…all latex were found off the field.) → 'all latex items' 자리에 재질만 바꾼 명사구
recut(16, 2, "I'll pull all latex items off the field.",
      ["I'll pull", 'all latex', 'items', 'off the field', '.'],
      ["I'll pull", 'all latex items', 'off the field', '.'],
      {'decoy': 'all nitrile items'}, intended="I'll pull all nitrile items off the field.")
assert sum(1 for c in CH if c['kind'] == 'sentence' and c['fields'] == ['chunks']) == 19
RECUT19 = [(0, 4), (1, 0), (1, 3), (2, 0), (3, 1), (5, 2), (6, 2), (12, 2), (13, 0), (13, 2), (16, 0), (16, 2), (17, 1),
           (18, 1), (20, 2), (4, 0), (15, 0), (17, 2), (5, 1)]
assert len(set(RECUT19)) == 19
for si, i in RECUT19:
    c = doc['situations'][si]['sentences'][i]['chunks']
    assert json.dumps(c, ensure_ascii=False) in BRIEF, (si, i, c)  # 재절단 chunks도 BRIEF 값 그대로

# 15.0 why — 새 tagline 15(마취과 의사가 에피네프린을 먼저 요청)에 맞춰 '요청할 수 있게' → 요청한 약을 바로 쓸 수 있게
s150 = sit(doc, 15, TT[15])['sentences'][0]
assert s150['why'] == 'is drawn up and ready로 뽑아 올림과 준비 완료를 한 번에 알려 마취과 의사가 바로 요청할 수 있게 해요.'
s150['why'] = 'is drawn up and ready로 뽑아 올림과 준비 완료를 한 번에 알려, 요청한 약을 마취과 의사가 바로 쓸 수 있게 해요.'
NOTE.append({'kind': 'sentence', 'situation': TT[15], 'index': '15.0', 'fields': ['why'],
             'why': '새 tagline에서 마취과 의사가 에피네프린을 먼저 요청 — 준비 보고는 요청에 대한 응답이라 「요청할 수 있게」 → 「요청한 약을 바로 쓸 수 있게」'})

# ── 4. seed가 바뀌는 15상황(0·1·4·6·7·9·10·11·12·14·15·16·17·19·20) — nuance·order·why·오답 전부 읽은 결과 ─────

# 상황 14 — 새 persona는 첫 라텍스 케이스를 맡은 신규 순회간호사(무엇을 볼지 묻는 쪽). 문장 14.0~14.5·order 줄은 학습자가
#  신규 동료에게 하는 말로 맞음. order why의 「지금 지켜보고 있다고 답해요」와 줄 4 note '응답'은 학습자가 상대의 요청에 답하는
#  쪽(옛 persona 구도) — 새 구도에서 줄 4는 학습자가 자기도 지켜보고 있다고 알리는 말
od14 = sit(doc, 14, TT[14])['order']
assert [l['en'] for l in od14['lines']] == [
    'Watch for flushing, hives, or wheezing.', 'A drop in pressure could be one of those early signs.',
    'If you see any of them, including that drop, tell me immediately.', "I'm watching her pressure and skin closely right now."]
assert od14['lines'][3]['note'] == '응답'
od14['lines'][3]['note'] = '보고'
NOTE.append({'kind': 'order', 'situation': TT[14], 'line': 3, 'fields': ['note'],
             'why': "'응답' → '보고' — 새 persona(신규 순회간호사)는 요청하는 쪽이 아님. 줄 4는 학습자가 지금 하는 감시를 알리는 말(14.5 tag '감시 보고'와 같음)"})
order_why(14,
          '무엇을 지켜볼지 먼저 말하고, 혈압 저하도 그런 이른 징후일 수 있다고 덧붙인 뒤, 그 저하를 포함해 무엇이든 보이면 바로 말해 달라고 하고, '
          '지금 지켜보고 있다고 답해요.',
          '무엇을 지켜볼지 먼저 말하고, 혈압 저하도 그런 이른 징후일 수 있다고 덧붙인 뒤, 그 저하를 포함해 무엇이든 보이면 바로 말해 달라고 하고, '
          '나도 지금 가까이서 지켜보고 있다고 알려요.',
          '새 persona(신규 순회간호사)에게 학습자가 짚어 주는 구도 — 「답해요」는 학습자가 상대의 요청에 답하는 쪽(옛 마취과 의사 구도)')
nu14 = sit(doc, 14, TT[14])['nuance']
#  slider·context·swap 14는 마취과 의사에게 따로 말하는 장면(cue·who에 이름이 있음) — 새 persona와 겹치지 않아 그대로(검토 A와 같은 판정)
assert '마취과 의사에게 지금 보이는 것만 알리는 한 줄은?' in nu14[0]['cue']
assert [sc['who'] for sc in nu14[1]['scenes']] == ['간호사 → 마취과 의사', '간호사 → 마취과 의사', '수술 기록']
assert nu14[2]['who'] == '간호사 → 마취과 의사 · 지금 보고 있는 것을 알리며'

# 상황 4 — context why 「지금 표지를 붙이는 동료에게는」은 표지를 붙이는 사람을 동료로 둠 — 붙이는 사람은 학습자
#  (order 첫 줄 'I'm putting the latex allergy sign on the door right now.', context 장면도 학습자의 말). 새 tagline(상대가 묻는 말)과 맞춤
c4 = sit(doc, 4, TT[4])['nuance'][1]
assert c4['kind'] == 'context'
assert c4['why'] == "뜻은 셋 다 '문'이에요. 지금 표지를 붙이는 동료에게는 하는 일만 짧게 말해요. 규정 문장을 읽듯이 말하면 길기만 해요."
c4['why'] = "뜻은 셋 다 '문'이에요. 표지를 붙이면서 동료에게는 지금 하는 일만 짧게 말해요. 규정 문장을 읽듯이 말하면 길기만 해요."
NOTE.append({'kind': 'nuance context', 'situation': TT[4], 'field': 'why',
             'why': '표지를 붙이는 사람은 학습자(장면·order 첫 줄) — 「표지를 붙이는 동료에게는」은 역할을 거꾸로 적음'})

# 나머지 — 읽고 그대로 둔 곳(새 역할과 맞음). 바뀌면 다시 읽도록 고정
nu = {si: sit(doc, si, TT[si])['nuance'] for si in (0, 1, 6, 7, 9, 10, 11, 12, 15, 16, 17, 20)}
od = {si: sit(doc, si, TT[si])['order'] for si in (0, 1, 6, 7, 9, 11, 12, 15, 17, 20)}
assert od[9]['lines'][0]['en'] == 'Before we bring the patient in, everyone needs to hear this.'  # 새 tagline 9의 답
assert od[12]['lines'][0]['en'] == 'Latex gloves were used in this room for the last case.'        # 새 tagline 12의 답(수정 단계 S8)
assert od[15]['lines'][0]['en'] == "She's flushed and wheezing — this looks like anaphylaxis."       # 새 tagline 15(진단 없음)에 학습자가 알림
assert od[1]['lines'][0]['en'] == "This one's a latex allergy, so let's stock only latex-free supplies in here."
assert od[20]['lines'][0]['en'] == 'She reacted once already, so let\'s stay careful.'
assert sit(doc, 17, TT[17])['sentences'][3]['en'] == 'Latex gloves are still on the field — strip them off.'  # 학습자가 찾아낸 것으로 남음

# ── 5. 남은 옛 문장·옛 주장 확인 ─────
check(doc, OLD)
raw = yaml.safe_dump(doc, allow_unicode=True, width=10000)
for bad in ['remove the stopper', 'Increasing oxygen', 'standing by if she worsens', 'Hold any new medications', 'running wide through',
            '마개를 제거합시다', '백 퍼센트로 늘리고', '악화되면 쓰도록', '보류해 주세요', '나아지지 않을 때에 대비해',
            '지금 지켜보고 있다고 답해요', '표지를 붙이는 동료에게는', '바로 요청할 수 있게', 'from the warmer', 'were found']:
    assert bad not in raw, bad
# 'worsens'는 swap 19 오답 "I'll give epinephrine if she worsens."(간호사가 투여를 정하는 틀린 보기)에만 남는다
assert raw.count('worsen') == 3 and "I'll give epinephrine if she worsens." in raw, raw.count('worsen')
for se_en in KPS:  # 바꾸지 않는 keyPhrase en 59문장이 모두 그대로 문장에 있다
    if se_en in KP:
        continue
    assert any(se['en'] == se_en for s in doc['situations'] for se in s['sentences']), se_en
for si in range(len(doc['situations'])):
    ws = {w for se in doc['situations'][si]['sentences'] for w in se['words']}
    assert len(ws) >= 8, (si, len(ws))  # V3
    for n in doc['situations'][si]['nuance']:
        assert set(n['words']) <= ws, (si, n['kind'], n['words'])  # V15
pos = collections.Counter(blank_pos(se) for s in doc['situations'] for se in s['sentences'])
assert pos == BASE_POS == collections.Counter({0: 32, 1: 32, 2: 31, 3: 31}), (pos, BASE_POS)  # 빈칸 정답 칸 분포 그대로
nu_pos = collections.Counter((n['kind'], nuance_pos(n)) for s in doc['situations'] for n in s['nuance'])
assert nu_pos == BASE_NU, (nu_pos, BASE_NU)  # slider·swap·context 정답 칸 분포 그대로
sl = collections.Counter(n['answerAt'] for s in doc['situations'] for n in s['nuance'] if n['kind'] == 'slider')
assert sl == BASE_SLIDER, (sl, BASE_SLIDER)
slider_longest = sum(1 for s in doc['situations'] for n in s['nuance'] if n['kind'] == 'slider'
                     and len(n['scale'][n['answerAt']]) >= max(len(x) for x in n['scale']) and len({len(x) for x in n['scale']}) > 1)
print('  slider 정답이 가장 긴 보기:', slider_longest, '/', sum(sl.values()))
assert slider_longest / sum(sl.values()) <= 0.7  # W20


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
ko_base = ko_only_counts(load(os.path.join(HERE, f'base-{T}.yaml')))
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
print('  새 빈칸 오답 횟수:', {w: bw[w] for w in ('glove', 'drape', 'catheter', 'down', 'out', 'up', 'sort', 'stack', 'count')})

# 상황 19 — 새 19.1·19.2와 이웃 문장이 같은 연습으로 되풀이되지 않는지(blank 정답·decoy·오답)
s19 = sit(doc, 19, TT[19])['sentences']
assert len({x['blank']['answer'] for x in s19}) == 6 and len({x['decoy'] for x in s19}) == 6
assert len({d for x in s19 for d in x['distractorsKo']}) == 12
s16 = sit(doc, 16, TT[16])['sentences']
assert len({x['blank']['answer'].lower() for x in s16}) == 5  # 16.0·16.2 모두 latex(base 그대로) — 16.1은 hold
# 상황 18 — 메인 세션 덧붙임: 새 18.4와 18.1의 겹침(보고만 — en은 그대로 둠)
s18 = sit(doc, 18, TT[18])['sentences']
print('  18.1 vs 18.4 en:', s18[1]['en'], '|', s18[4]['en'])
print('  18.1 vs 18.4 blank:', s18[1]['blank']['answer'], [o['en'] for o in s18[1]['blank']['options']], '|',
      s18[4]['blank']['answer'], [o['en'] for o in s18[4]['blank']['options']])
print('  18.1 vs 18.4 decoy:', s18[1]['decoy'], '|', s18[4]['decoy'])
print('  18.1 vs 18.4 오답:', s18[1]['distractorsKo'], '|', s18[4]['distractorsKo'])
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


# (다) tagline만 — persona 그대로
seed(0, 'tagline', 'Rubber gloves sometimes bother my skin — does that count as a latex allergy?')
seed(1, 'tagline', "I'm setting up this room for the next case — anything special I should know?")
seed(4, 'tagline', 'Should we put anything up for the latex-allergy patient?')
# (약) 6
seed(6, 'tagline', 'Bananas and avocado make my mouth itch — could that be related to my latex allergy?', '§9-1(약)')
# (나) 7 — 서두르며 확인을 구하는 동료. sub '동료 간호사' 그대로
seed(7, 'persona.personality', '성실하지만 서두름')
seed(7, 'persona.speakingStyle', '물품을 꺼내며 확인을 구한다')
seed(7, 'tagline', "I'm opening the drain pack for this case — is everything in here okay to use?")
# (나) 9 — 시작 전에 확인할 것을 묻는 스크럽 간호사(학습자가 팀에 공지). brief·goals 그대로
assert CANON[9]['persona']['sub'] == '순회 간호사'
seed(9, 'persona.sub', '스크럽 간호사')
seed(9, 'persona.personality', '바쁘고 실무적')
seed(9, 'persona.speakingStyle', '시작 전에 확인할 것을 묻는다')
seed(9, 'tagline', "The team's almost all here — anything before we get started?")
# (나) 10 — 확신이 없어 묻는 동료(mood worried·personality 그대로)
seed(10, 'persona.speakingStyle', '확신이 없을 때 묻는다')
seed(10, 'tagline', "Before I draw this up — is this vial's stopper okay for our latex patient?")
# (나) 11 — tagline만(persona 그대로 — §9-1)
seed(11, 'tagline', "I've got the tourniquet and IV tubing out for this case — are these okay to use?")
# (나) 12 — 걱정되는 점을 묻는 동료(파우더 장갑 장면을 뺀 새 값). mood worried 그대로
seed(12, 'persona.personality', '신중함')
seed(12, 'persona.speakingStyle', '걱정되는 점을 묻는다')
seed(12, 'tagline', 'Our latex-allergy patient is next in this room — is there anything we need to do first?')
# (가) 14 — 첫 라텍스 케이스를 맡은 신규 순회간호사(mood worried·name·ageRange·gender 그대로)
seed(14, 'persona.sub', '신규 순회간호사')
seed(14, 'persona.personality', '성실하지만 경험이 적음')
seed(14, 'persona.speakingStyle', '무엇을 볼지 묻는다')
seed(14, 'tagline', 'This is my first latex-allergy case — what should I be watching for?')
seed(14, 'brief', '라텍스 노출이 의심되는 환자를 함께 보는 신규 동료에게 초기 반응 징후를 짚어 주고, 변화가 보이면 바로 알리게 하세요.')
seed(14, 'goals', ['라텍스 노출 초기 징후를 짚어 준다', '변화가 보이면 바로 보고하게 한다'])
# (다) 15·16 — tagline만(persona 그대로 — §9-1)
seed(15, 'tagline', "Her pressure's tanking — get me epinephrine and open the fluids wide!")
seed(16, 'tagline', 'This rash came out of nowhere — my first guess is one of the drugs.')
#  16 speakingStyle '감별 과정을 짚어 말한다'는 학습자의 감별(16.3·16.4)과 겹쳐 보이지만, §9-1이 「persona 그대로」라고 이유를 들어 정함
#  → seed에 넣지 않고 돌려줄 말에 관찰로만 적는다
# (나) 17 — 당황한 스크럽 간호사(지시를 구함). mood panic 그대로, brief·goals 그대로
assert CANON[17]['persona']['sub'] == '순회 간호사' and CANON[17]['persona']['mood'] == 'panic'
seed(17, 'persona.sub', '스크럽 간호사')
seed(17, 'persona.personality', '당황했지만 빨리 움직인다')
seed(17, 'persona.speakingStyle', '본 것을 다급하게 알리고 지시를 구한다')
seed(17, 'tagline', "She's starting to flush — what do you need from us on the field?")
# K2 연쇄 — 19 goals 둘째 줄
assert CANON[19]['goals'][1] == '기관지 확장제와 산소를 신속히 준비한다'
seed(19, 'goals', [CANON[19]['goals'][0], '기관지 확장제를 준비하고 산소는 마취과와 확인한다'], 'K2(§9-2)')
assert '기관지 확장제를 준비하고 산소는 마취과와 확인한다' in REVIEW_A
# (다) 20 — tagline과 말투
seed(20, 'persona.speakingStyle', '다음 할 일을 묻는다')
seed(20, 'tagline', "She's stable again — what do we change for the rest of this case?")

assert sorted({x['situation'] for x in SEED}) == [0, 1, 4, 6, 7, 9, 10, 11, 12, 14, 15, 16, 17, 19, 20]
assert not any(x['source'] == PROP for x in SEED)  # §9-1에 없던 제안 값 없음
assert all(x['field'] != 'title' for x in SEED)  # 상황 제목은 하나도 바꾸지 않음
assert not any(x['field'] in ('persona.name', 'persona.ageRange', 'persona.gender') for x in SEED)
assert all(x['field'] in ('tagline', 'brief', 'goals', 'persona.sub', 'persona.mood', 'persona.personality', 'persona.speakingStyle')
           for x in SEED)
for x in SEED:  # goals는 목록 길이 그대로(_apply_canon.py)
    if x['field'] == 'goals':
        assert len(x['old']) == len(x['new']), x
# 새 tagline이 그 상황 학습자의 첫 keyPhrase·order 첫 줄을 그대로 되풀이하지 않는지(세 낱말 연속 겹침 출력 — 사람이 봄)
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
    f.write('# or-latex-allergy seed 변경 목록 — 메인 세션이 정본 nurse/topics/or.yaml(theme: or-latex-allergy)에 적용한다.\n'
            '# situation은 0부터(정본의 이 주제 항목 순서), old는 지금 정본 값 그대로(kp_or-latex-allergy.py가 대조), goals는 목록 전체.\n'
            "# 항목의 title·source는 참고용(적용에는 situation·field·old·new만 씀). source: '§9-1' = fix-or-latex-allergy-A.md §9-1 값 ·\n"
            "#   '제안(§9-1에 없음)' = 지금 값이 옛 역할(학습자 쪽)을 묘사해 새로 제안한 값 · 그 밖은 적힌 근거.\n"
            '# keyPhrases 4줄(같은 상황의 keyPhrases 목록에서 옛 → 새, 순서 그대로 — in-json과 같음):\n')
    for si, cs in enumerate(CANON):
        for o in cs['keyPhrases']:
            if o in KP:
                f.write(f'#   {si}: {o}  →  {KP[o]}\n')
    yaml.safe_dump(SEED, f, allow_unicode=True, sort_keys=False, width=10000)
print(f'  seed 파일: {len(SEED)}항목(제안 {sum(1 for x in SEED if x["source"] == PROP)}) + keyPhrases {len(KP)}줄')

# ── 7. 저작 입력 in-json — keyPhrases 4줄과 tagline·brief·goals(persona는 in-json에 없음). 서식(indent 1)은 json.dumps와 같음(확인) ─────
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
