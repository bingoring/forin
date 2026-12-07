"""or-position-injury — keyPhrase 4문장 교체 + keyPhrase chunks 다시 자르기 12문장 + seed(persona·tagline·brief·goals) 변경에 맞춘 정리
(2026-12-07 OR 묶음 12 결정 1~3, '권고대로').
base-or-position-injury.yaml → or-position-injury.yaml (+ in-or-position-injury.json keyPhrases 4줄·tagline·brief·goals, changes 이어 적기,
seed-or-position-injury.yaml — 메인 세션이 정본에 적용할 seed 변경 목록)
근거: wip/icu-or-rest/or/fix-or-position-injury-A.md §9-1(seed)·§9-2(K1~K4)·§9-3(KP chunks)·§3 W7·W15, kp-2026-12-07/BRIEF.md 「or-position-injury」.
수정 단계에서 바뀐 값(0.3 팔 받침대 장면·7.4·13.0·14.0 ko·order 3 줄 1·w-eight·w-tuck 삭제 등)을 기준으로 한다 — 검토 A의 옛 값이 아니라 지금 base.
새 seed(정본은 메인 세션 몫): 선택 A — 0~14 상대를 신규 순회간호사로, 17~20 상대를 신규 회복실간호사로(name·ageRange·gender·mood 그대로),
3 brief·goals(약), 18 goals 둘째 줄(K3 연쇄). 15·16은 그대로. 상황 제목은 그대로."""
import io, json, os, re, sys, collections
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch12-bf1f2b/server/content/tools'
assert HERE == os.path.join(TOOLS, 'wip', 'kp-2026-12-07', 'or'), HERE
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, TOOLS)
import kp_common
from kp_common import *  # noqa
import verify_lesson_content
from verify_lesson_content import min_chunks_for, meaningful_chunks, dangling_chunks
assert verify_lesson_content.__file__.startswith(TOOLS + '/'), verify_lesson_content.__file__
assert kp_common.__file__.startswith(os.path.dirname(HERE) + '/'), kp_common.__file__
assert kp_common.MARK == 'keyPhrase 교체(2026-12-07 사용자 결정, 묶음 12)', kp_common.MARK

T = 'or-position-injury'
BASE_PATH = os.path.join(HERE, f'base-{T}.yaml')
doc = load(BASE_PATH)
CANON_PATH = os.path.join(TOOLS, '..', 'nurse', 'topics', 'or.yaml')
CANON = [s for s in load(CANON_PATH) if s.get('theme') == T]  # 정본 — 읽기만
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
assert BASE_POS == collections.Counter({0: 26, 1: 26, 2: 26, 3: 27}), BASE_POS
BASE_NU = collections.Counter((n['kind'], nuance_pos(n)) for s in doc['situations'] for n in s['nuance'])
assert all(v == 7 for v in BASE_NU.values()) and len(BASE_NU) == 9, BASE_NU  # slider·swap·context 정답 칸 7·7·7
BASE_SLIDER = collections.Counter(n['answerAt'] for s in doc['situations'] for n in s['nuance'] if n['kind'] == 'slider')

# 단계 표지 — 이 주제는 오답에만 약 40칸(B 메모). 새 오답에는 하나도 넣지 않고, 주제 전체 수가 base보다 늘지 않게
STAGE = re.compile(r'려고|기 전에|기에 앞서|고 나서|고 나면|한 다음|은 다음|고서|한 뒤|은 뒤')


def stage_count(d):
    return sum(1 for s in d['situations'] for se in s['sentences'] for x in se['distractorsKo'] if STAGE.search(x))


BASE_STAGE = stage_count(doc)
assert BASE_STAGE == 45, BASE_STAGE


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


# 대화 상대를 그 사람 앞에서 부르는 역할어 — 오답(말로 하는 부분)에는 넣지 않는다(새 persona: 신규 순회·회복실간호사)
ROLE_WORDS = re.compile('마취과|순회|스크럽|동료|간호사|회복실|선배')


def ko_ending(x):
    x = x.rstrip('.?!')
    return '시다' if x.endswith('시다') else '요' if x.endswith('요') else x[-2:]


def check_dko(s, ask_ok=False):
    """오답 ko 기준(BRIEF 「v46 필드 기준」·지시문 「오답과 안전」)."""
    assert len(s['distractorsKo']) == 2 and s['ko'] not in s['distractorsKo']
    assert len(set(s['distractorsKo'])) == 2
    a = klen(s['ko'])
    for x in s['distractorsKo']:
        b = klen(x)
        assert max(a, b) / min(a, b) <= 1.25 or abs(a - b) <= 3, (s['ko'], x, a, b)  # V20
        assert not re.search(r'니다[.?!]?$', x), x                 # 합쇼체 없음(정답은 해요체)
        assert not re.search('답니다|랍니다', x), x
        assert not STAGE.search(x), ('새 오답에 단계 표지', x)      # 단계 표지를 늘리지 않음
        assert '절반' not in x, x
        assert not re.search(r'만(?=[\s.?!,]|$)', x), x             # 오답 전용 표지 '~만'
        assert ko_ending(x) == ko_ending(s['ko']), (x, s['ko'])     # 정답과 같은 어미 계열
        assert not ROLE_WORDS.search(x), x                          # 대화 상대를 3인칭으로 부르지 않음
        assert ask_ok or '물어' not in x, x                         # 확인을 남에게 넘기는 꼴(18.2 같은 모양 오답만 예외)
        assert '여덟' not in x and not re.search(r'[0-9]', x), x    # 새 수치 없음
    assert min(klen(x) for x in s['distractorsKo']) <= a, ('오답 하나는 정답 길이 이하', s['ko'])


def check_new(s, pos, ask_ok=False):
    assert len(re.findall(r'(?<![\w-])' + re.escape(s['blank']['answer']) + r'(?![\w-])', s['en'])) == 1, s['en']
    assert s['blank']['answer'] in [o['en'] for o in s['blank']['options']]
    assert blank_pos(s) == pos, (s['en'], blank_pos(s), pos)
    assert blank_in_one_chunk(s), (s['en'], s['blank']['answer'], s['chunks'])
    assert s['decoy'] not in s['chunks'] and s['decoy'] not in s['en'], s['decoy']
    check_dko(s, ask_ok)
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
    wrong = verify_lesson_content.length_tell
    opts = [o['en'] for o in s['blank']['options'] if o['en'] != s['blank']['answer']]
    assert not all(wrong(s['blank']['answer'], o) for o in opts), ('W17', s['blank'])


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
    assert join_chunks(old_chunks) == en, (join_chunks(old_chunks), en)   # 지금 base의 en과 옛 chunks를 이은 값이 같다
    assert join_chunks(chunks) == en, (join_chunks(chunks), en)           # BRIEF의 새 chunks를 이은 값도 같다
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
    assert s['en'] not in wrong_sentences(s['chunks'], s['decoy'])
    CH.append({'kind': 'sentence', 'situation': title, 'index': index, 'fields': ['chunks'],
               'why': f"keyPhrase chunks가 구 경계를 끊음({' / '.join(old_chunks[:-1])}) → {' / '.join(chunks[:-1])} — 문장은 그대로(검토 A §9-3)"})
    if extra and 'decoy' in extra:
        before = set(wrong_sentences(old_chunks, old_decoy))
        after = wrong_sentences(chunks, s['decoy'])
        same = [x for x in after if x in before]
        if intended:
            # base decoy가 한 자리로는 base 조립문을 다시 만들 수 없는 경우 — 장면 안의 같은 모양 낱말로 새 조각 자리 하나에
            assert not same and intended in after, (title, index, before, after)
            same = [intended + ' (base 조립문: ' + ' | '.join(sorted(before)) + ')']
        assert same, (title, index, '새 decoy가 base의 틀린 조립문을 남기지 않음', before, after)
        NOTE.append({'kind': 'sentence', 'situation': title, 'index': f'{si}.{index}', 'fields': ['decoy'],
                     'decoy': f'{old_decoy!r} → {s["decoy"]!r}', 'wrong': same,
                     'why': '새 조각에 같은 자리·같은 모양이 없어진 decoy를 새 조각 모양으로'})
    else:
        assert slot in s['chunks'], (title, index, slot, s['chunks'])
        wrong = join_chunks([s['decoy'] if c == slot else c for c in s['chunks']])
        NOTE.append({'kind': 'sentence', 'index': f'{si}.{index}', 'decoy 그대로': s['decoy'], 'slot': slot, 'wrong': wrong})
    return s


# 저작 입력 in-json(정본과 같은 keyPhrases 63문장) — 재절단 문장이 keyPhrase인지 대조
JP = os.path.join(HERE, f'in-{T}.json')
JD = json.loads(io.open(JP, encoding='utf-8').read())
KPS = [k for s in CANON for k in s['keyPhrases']]  # 정본 기준(in-json은 다시 돌리면 새 값이라 정본으로 본다)
assert len(KPS) == 63 and len(set(KPS)) == 63

# ── 1. keyPhrase 문장 교체 4 (검토 A §9-2 K1~K4, BRIEF 값) ─────────────────────────────

# 1-1. K1 0.0 — 조건 없는 뒤침은 "팔은 늘 뒤침"으로 배움(몸 옆에 붙인 팔은 중립·손바닥 몸쪽, F1·F2) → 팔 받침대 조건을 문장 안에
o = 'Keep the forearms supinated to protect the ulnar nerve.'
OLD.append(o)
assert {w['id'] for w in doc['words'] if w.get('example') == o} == {'w-protect', 'w-ulnar', 'w-nerve'}
assert 'w-board' in {w['id'] for w in doc['words']}  # 새 words의 w-board는 은행에 있음(0.3·6.2·6.4·10.1·10.4가 씀)
# 수정 단계의 0.3과 같은 장면(정답이 둘로 읽히지 않게 — 오답에 「손바닥 위」를 쓰지 않음)
assert sent(doc, 0, TT[0], 3, "I'll keep both palms turned up on the arm boards.")['ko'] == '팔 받침대 위에서 양쪽 손바닥이 위를 향하게 둘게요.'
s00 = replace(doc, CH, 0, TT[0], 0, o, {
    'en': 'On arm boards, keep the forearms supinated to protect the ulnar nerve.',
    'ko': '팔 받침대 위에서는 척골신경을 보호하도록 아래팔을 뒤침 자세로 두세요.',
    'chunks': ['On arm boards,', 'keep the forearms supinated', 'to protect', 'the ulnar nerve', '.'],
    'words': ['w-board', 'w-forearm', 'w-supinate', 'w-protect', 'w-ulnar', 'w-nerve'],
    'tag': '신경 보호',  # base 그대로 — 새 상대(신규 순회간호사)에게 신경을 지키는 자세를 짚어 줌
    'icon': 'shield',    # base 그대로
    'why': ('On arm boards,로 어느 자리의 자세인지 먼저 정해요. 팔 받침대 위에서는 뒤침이 팔꿈치 안쪽 신경을 덜 누르고, '
            '몸 옆에 붙인 팔은 중립으로 두기 때문에 조건을 붙여 말해요.'),
    # base 그대로 — 'the ulnar nerve' 자리(the + 명사구), "…to protect the IV line."은 ko '척골신경'과 어긋남
    'decoy': 'the IV line',
    # 하나는 같은 틀·한 군데(들리는 to protect the ulnar nerve → 팔이 편하도록 — 받침대·뒤침은 그대로라 따라 해도 해 없음),
    # 하나는 참인 해부 사실(base 사실을 길이에 맞춰 늘림). 엎침·손바닥 아래·요골/정중신경·몸에 붙인 팔·「손바닥 위」(0.3과 같은 뜻)는 쓰지 않음
    'distractorsKo': ['팔 받침대 위에서는 팔이 편하도록 아래팔을 뒤침 자세로 두세요.',
                      '척골신경은 팔꿈치 안쪽 뼈 뒤쪽 홈을 지나 새끼손가락까지 가요.'],
    # base 그대로(정답 칸 2번) — 'supinated to ___ the ulnar nerve'에 palpate·test·mark는 자세를 두는 목적이 아님
    'blank': blank_at('protect', ['palpate', 'test', 'mark'], 2),
}, ['en', 'ko', 'chunks', 'words'],
    'Keep the forearms supinated to protect the ulnar nerve → On arm boards, keep the forearms supinated to protect the ulnar nerve.'
    '(조건 없는 뒤침 — 팔 받침대 위에서만 맞음, 몸 옆에 붙인 팔은 중립; 검토 A K1); +w-board')
check_new(s00, 2)
KP[o] = s00['en']
# W15 — w-forearm·w-supinate의 주제 밖 예문(조건 없는 뒤침과 같은 꼴)을 새 0.0으로
for wid, old_ex in [('w-forearm', 'Keep the forearm supinated.'), ('w-supinate', 'Supinate the forearm to protect the nerve.')]:
    w = word(doc, wid)
    assert w['example'] == old_ex, (wid, w['example'])
    assert wid in s00['words']
    w['example'], w['exKo'] = s00['en'], s00['ko']
    CH.append({'kind': 'word', 'id': wid, 'fields': ['example'],
               'why': '주제 밖 예문이 조건 없는 뒤침과 같은 꼴 — 새 0.0(팔 받침대 조건)으로(검토 A W15)'})
assert not any('supinate' in w['example'].lower() and w['example'] != s00['en'] for w in doc['words'])

# 1-2. K2 15.1 — 환자에게 원인(체위)을 사실상 인정하고 호전을 예측(F8), swap 15가 오답으로 가르치는 말과 같음 → 아직 원인을 말할 수 없다
o = 'Some positioning-related numbness can happen and often improves.'
OLD.append(o)
assert {w['id'] for w in doc['words'] if w.get('example') == o} == {'w-numbness', 'w-improve'}
used_improve = [f'{si}.{i}' for si, s in enumerate(doc['situations']) for i, se in enumerate(s['sentences']) if 'w-improve' in se['words']]
assert used_improve == ['15.1'], used_improve
nu_improve = [(si, n['kind']) for si, s in enumerate(doc['situations']) for n in s['nuance'] if 'w-improve' in n['words']]
assert nu_improve == [(15, 'swap')], nu_improve
# 문장 en·order·nuance 글에 improve가 남는 곳은 옛 15.1 자신뿐(word 항목·words 목록 밖)
txt_improve = [f'{si}.{i}' for si, s in enumerate(doc['situations']) for i, se in enumerate(s['sentences']) if 'improve' in se['en'].lower()]
txt_improve += [f'order {si}' for si, s in enumerate(doc['situations']) for l in s['order']['lines'] if 'improve' in l['en'].lower()]
txt_improve += [f'nuance {si}' for si, s in enumerate(doc['situations']) for n in s['nuance']
                if 'improve' in yaml.safe_dump({k: v for k, v in n.items() if k != 'words'}, allow_unicode=True).lower()]
assert txt_improve == ['15.1'], txt_improve
s151 = sent(doc, 15, TT[15], 1, o)
s151['words'] = [w for w in s151['words'] if w != 'w-improve']  # 예문을 옮길 곳이 없으니 태그를 떼고 replace 전에 은행에서 지움
sw15 = [n for n in sit(doc, 15, TT[15])['nuance'] if n['kind'] == 'swap'][0]
assert sw15['words'] == ['w-check', 'w-team', 'w-numbness', 'w-improve']
sw15['words'] = ['w-check', 'w-team', 'w-numbness']
NOTE.append({'kind': 'nuance swap', 'situation': TT[15], 'field': 'words', 'why': 'w-improve를 은행에서 지워 swap 15 words에서도 뺌(검토 A W7)'})
drop_word('w-improve', '15.1 문장(…often improves)을 바꿔(K2) 어느 문장도 태그하지 않게 됨 — swap 15 words에서도 뺐다(검토 A W7)')
s151 = replace(doc, CH, 15, TT[15], 1, o, {
    'en': "I can't say yet what's causing the numbness.",
    'ko': '아직은 저림의 원인을 말씀드릴 수 없어요.',
    'chunks': ["I can't say yet", "what's causing", 'the numbness', '.'],
    'words': ['w-numbness'],
    'tag': '정직한 답',  # 저림 설명 → 아직 모른다고 솔직히 답함
    'icon': 'speech',    # base 그대로
    'why': ("I can't say yet으로 지금은 모른다고 솔직히 말하고, yet으로 평가가 이어진다는 여지를 남겨요. "
            '저림의 원인과 경과는 의사가 평가하니 짐작해서 안심시키지 않아요.'),
    # 'what's causing' 자리(what's + 동사-ing) — "…what's helping the numbness."는 ko '원인'과 어긋남(원인을 단정하는 조립 아님).
    # base 'needs a check'는 새 조각 어느 자리에도 맞지 않음. weakness류는 환자가 실제로 말한 증상이라 쓰지 않음
    'decoy': "what's helping",
    # 하나는 같은 틀·한 군데(들리는 what's causing → 얼마나 갈지 — 여전히 단정하지 않는 말),
    # 하나는 참인 사실(언제 시작됐는지가 중요). 원인(체위)·호전(곧 나아짐)을 단정하는 말, 「의사가 살펴볼 거예요」(15.2와 겹침)는 쓰지 않음
    'distractorsKo': ['아직은 저림이 얼마나 갈지 말씀드릴 수 없어요.',
                      '저림이 언제 시작됐는지가 중요해요.'],
    # 정답 칸 1번(base 자리). improves가 문장에서 빠져 가르치는 말 numbness로 — 'what's causing the ___'에 bruising·nausea·itching은
    # 이 환자가 말한 증상이 아님(weakness는 환자가 말한 증상이라 정답이 둘이 되므로 쓰지 않음)
    'blank': blank_at('numbness', ['bruising', 'nausea', 'itching'], 1),
}, ['en', 'ko', 'chunks', 'words'],
    "Some positioning-related numbness can happen and often improves → I can't say yet what's causing the numbness."
    '(환자에게 원인을 사실상 인정하고 호전을 예측 — 원인·경과는 의사가 평가, swap 15가 오답으로 가르치는 말; 검토 A K2); −w-improve(은행에서 지움)')
check_new(s151, 1)
KP[o] = s151['en']
assert word(doc, 'w-numbness')['example'] == s151['en'] and word(doc, 'w-numbness')['exKo'] == s151['ko']
# 15.2로 이어짐(모른다고 말한 뒤 기록하고 팀이 평가하게 함)
assert sit(doc, 15, TT[15])['sentences'][2]['en'] == "I'll document this and have the team evaluate it."

# 1-3. K3 18.2 — 오더 없이 간호사가 검사를 보내는 꼴(F7), swap 18 오답과 거의 같은 말 → 팀에 알리고 CK를 보낼지 묻는다
o = "Let's send a CK and notify the team."
OLD.append(o)
assert {w['id'] for w in doc['words'] if w.get('example') == o} == {'w-send', 'w-ck', 'w-notify'}
assert word(doc, 'w-team')['example'] == "I'll document this and have the team evaluate it."  # w-team 예문은 15.2 — 그대로
s182 = replace(doc, CH, 18, TT[18], 2, o, {
    'en': "Let's notify the team and ask whether to send a CK.",
    'ko': '팀에 알리고 CK 검사를 보낼지 물어볼게요.',
    'chunks': ["Let's notify", 'the team', 'and ask whether', 'to send a CK', '.'],
    'words': ['w-notify', 'w-team', 'w-send', 'w-ck'],
    'tag': '알리고 묻기',  # 검사·알림 → 알리고 검사 여부를 묻기
    'icon': 'speech',      # lab → 묻는 말
    'why': ("Let's notify…and ask whether…로 소견을 알리는 일과 검사 여부를 묻는 일을 한 문장에 묶어요. "
            'CK 같은 혈액검사는 오더나 기관 프로토콜에 따라 보내니, 보낼지는 의사가 정해요.'),
    # 'to send a CK' 자리(to send a + 검사) — "…ask whether to send a culture."는 ko 'CK'와 어긋나고 이 장면에 맞는 검사가 아님.
    # base 'a note'는 새 조각 어느 자리에도 맞지 않음. 간호사가 정하는 조립(and decide whether)·보고 대상을 바꾸는 조립은 쓰지 않음
    'decoy': 'to send a culture',
    # 하나는 같은 모양(묻는 꼴, 들리는 send → 미룰지 — 보고는 지금 하고 결정은 팀에 남음),
    # 하나는 base 그대로인 참인 사실(CK가 무엇인지). 혼자 보내기·보고 늦추기·보고 대상 바꾸기·보고를 남에게 넘기기는 쓰지 않음
    'distractorsKo': ['팀에 알리고 CK 검사를 미룰지 물어볼게요.',
                      'CK는 근육 상태를 보는 혈액검사예요.'],
    # base 그대로(정답 칸 2번) — '___ the team'에 thank·teach·greet는 소견을 알리는 일이 아님
    'blank': blank_at('notify', ['thank', 'teach', 'greet'], 2),
}, ['en', 'ko', 'chunks', 'words'],
    "Let's send a CK and notify the team → Let's notify the team and ask whether to send a CK."
    '(오더 없이 간호사가 검사를 보내는 꼴 — 검사는 오더·프로토콜에 따라, 간호사는 알리고 묻는다; 검토 A K3); words 순서를 새 문장 순으로')
check_new(s182, 2, ask_ok=True)
KP[o] = s182['en']

# 1-4. K4 19.1 — 홀로 읽으면 "여덟 시간이 지나야 확인한다"는 규칙(F9 — 그런 기준 없음) → 이렇게 긴 수술 뒤에는
o = 'After eight hours we check every pressure point.'
OLD.append(o)
assert {w['id'] for w in doc['words'] if w.get('example') == o} == set()  # w-eight는 수정 단계에서 이미 지움, 예문 연쇄 없음
assert 'w-eight' not in {w['id'] for w in doc['words']}
s191 = replace(doc, CH, 19, TT[19], 1, o, {
    'en': 'After a long case like this, we check every pressure point.',
    'ko': '이렇게 긴 수술 뒤에는 압력점을 전부 확인해요.',
    'chunks': ['After a long case', 'like this,', 'we check', 'every pressure point', '.'],
    'words': ['w-check', 'w-pressure', 'w-point'],
    'tag': '압력점 확인',  # base 그대로
    'icon': 'magnify',     # base 그대로
    'why': ('After a long case like this로 지금 장면을 짚어, 몇 시간이 지나야 본다는 규칙이 아니라 긴 수술 뒤라서 본다는 말이 돼요. '
            'every pressure point가 하나도 빼지 않는다는 뜻이에요.'),
    # base 그대로 — 'every pressure point' 자리(every + 명사구), "…we check every skin fold."는 ko '압력점'과 어긋남
    'decoy': 'every skin fold',
    # 확인 범위(일부 압력점)·시점(미루기)·대상·확인 주체를 바꾸면 모두 안전 실패라 같은 모양으로 바꿀 세부가 없음 → 둘 다 참인 사실.
    # 하나는 정답과 같은 머리(이렇게 긴 수술 뒤에는)에 참인 다른 사실, 하나는 base 그대로(수술이 길면 눌린 시간도 김). 수치·「여덟」 없음
    'distractorsKo': ['이렇게 긴 수술 뒤에는 눌린 자리가 붉게 남기 쉬워요.',
                      '수술이 길면 압력점이 눌린 시간도 길어요.'],
    # base 그대로(정답 칸 1번) — 'we ___ every pressure point'에 cover·count·draw는 확인이 아님
    'blank': blank_at('check', ['cover', 'count', 'draw'], 1),
}, ['en', 'ko', 'chunks'],
    'After eight hours we check every pressure point → After a long case like this, we check every pressure point.'
    '(여덟 시간이 지나야 본다는 규칙으로 읽힘 — 정해진 시간 기준 없음; 검토 A K4); words 그대로')
check_new(s191, 1)
KP[o] = s191['en']

assert len(KP) == 4
# 새 4문장의 en·ko·chunks·words는 BRIEF·검토 A §9-2 값 그대로(옮겨 적다 틀리지 않게)
for s in (s00, s151, s182, s191):
    assert s['en'] in BRIEF and s['ko'] in BRIEF, s['en']
    assert json.dumps(s['chunks'], ensure_ascii=False) in BRIEF, s['chunks']
    assert ', '.join(s['words']) in BRIEF, s['words']
# 예문 연쇄 확인(BRIEF): w-protect·w-ulnar·w-nerve·w-forearm·w-supinate → 새 0.0, w-numbness → 새 15.1, w-send·w-ck·w-notify → 새 18.2
for wid, s in [('w-protect', s00), ('w-ulnar', s00), ('w-nerve', s00), ('w-forearm', s00), ('w-supinate', s00),
               ('w-numbness', s151), ('w-send', s182), ('w-ck', s182), ('w-notify', s182)]:
    assert word(doc, wid)['example'] == s['en'] and word(doc, wid)['exKo'] == s['ko'], wid
# K4 단어(w-check·w-pressure·w-point)는 예문이 19.1이 아니라 그대로
for wid in ('w-check', 'w-pressure', 'w-point'):
    assert word(doc, wid)['example'] != s191['en'], wid
# w-improve — 어느 문장·뉘앙스에도 남지 않음
assert not any('w-improve' in se['words'] for s in doc['situations'] for se in s['sentences'])
assert not any('w-improve' in n['words'] for s in doc['situations'] for n in s['nuance'])
assert 'w-improve' not in {w['id'] for w in doc['words']}

# ── 2. 바뀐 문장에 걸린 nuance·order 연쇄 — 읽고 그대로 둔 곳(새 15.1·18.2·19.1과 맞음). base가 바뀌면 다시 읽도록 고정 ─────
nu15 = {n['kind']: n for n in sit(doc, 15, TT[15])['nuance']}
# swap 15 — 오답 「It's from the way you were lying, and it should get better soon.」(원인·호전 단정)이 이제 KP와 같은 방향으로 오답
assert nu15['swap']['answer'] == "Let me check your hand now, and I'll have the team take a look."
assert "It's from the way you were lying, and it should get better soon." in nu15['swap']['options']
assert nu15['swap']['notes'][nu15['swap']['answer']] == '원인이나 경과를 말하지 않고 지금 할 일을 말해서, 약속할 수 있는 것만 말한다.'
# slider 15 — 가운데 'It could be from positioning; the team will look.'(원인 짐작)는 비정답, why 「원인을 짐작해 말하거나」와 새 KP가 맞음
assert nu15['slider']['scale'][1] == 'It could be from positioning; the team will look.' and nu15['slider']['answerAt'] == 2
assert '원인을 짐작해 말하거나' in nu15['slider']['why']
# context 15 — 환자에게 진단을 말하는 장면이 어색한 장면(새 KP와 같은 방향), 수정 단계 C1(his) 반영됨
assert nu15['context']['scenes'][0]['en'] == 'Patient reports numbness in his hand since waking up.'
assert not nu15['context']['scenes'][2]['ok']
# order 15 — 사정 → 보고 → 지시 따르기 → 기록. 원인·호전을 말하는 줄 없음
assert [l['en'] for l in sit(doc, 15, TT[15])['order']['lines']] == [
    'Let me test the grip in your hand.', "Numbness after surgery matters, so I'm telling the doctor now.",
    "We'll do whatever the doctor orders next.", "Afterward, I'll chart what happened and what the doctor decided."]
# swap 18 — 오답 「I'll send a CK now…」(혼자 보냄)·정답 「…ask if they want labs」가 새 18.2와 같은 방향
nu18 = {n['kind']: n for n in sit(doc, 18, TT[18])['nuance']}
assert nu18['swap']['answer'] == "I'll tell the team about the urine and ask if they want labs."
assert "I'll send a CK now so the results are ready for the team." in nu18['swap']['options']
assert nu18['swap']['why'] == '진한 소변은 바로 알려야 하지만, 어떤 검사를 할지는 의사가 정해요. 간호사는 본 것을 알리고 검사를 원하는지 물어요.'
assert '수액이나 CK 같은 검사를 정하는 것은 의사의 몫' in nu18['slider']['why']
# order 18 — 소견 보고 → 외과의에게 알림 → 검사·수액은 지시를 따름(줄 3 그대로 맞음, BRIEF) → 기록
od18 = sit(doc, 18, TT[18])['order']
assert [l['en'] for l in od18['lines']] == [
    'His urine is dark and the output is low.', "That worries me for muscle injury, so I'm notifying the surgeon now.",
    "We'll follow his orders for labs and fluids.", "Once that's settled, I'll chart what we found and did."]
assert od18['why'] == '소견을 사정하고, 바로 외과의에게 알리고, 지시를 따른 뒤 기록하는 순서예요.'
# 18.0·18.1(소견·걱정 보고) 다음 18.2(알리고 묻기) — 손대지 않는 keyPhrase
assert [x['en'] for x in sit(doc, 18, TT[18])['sentences'][:2]] == ['The urine is dark, tea-colored.', "After prolonged pressure I'm concerned about rhabdo."]
# order 19 — 전신 사정 → 이상 보고 → 지시 따르기 → 기록. 「여덟」 없음, 새 19.1과 어긋나지 않음
od19 = sit(doc, 19, TT[19])['order']
assert [l['en'] for l in od19['lines']] == [
    "I'm doing a full skin and neuro check after this long case.", "If anything looks abnormal, I'll tell the surgeon right away.",
    "Then we'll follow whatever he orders for it.", "Once that's settled, I'll chart what we found and what we did."]
# 상황 0 — 뉘앙스·order에 뒤침이 나오지 않아 K1 연쇄 없음(검토 A)
assert 'supinat' not in yaml.safe_dump(sit(doc, 0, TT[0])['nuance'], allow_unicode=True) + yaml.safe_dump(sit(doc, 0, TT[0])['order'], allow_unicode=True)

# ── 3. keyPhrase chunks 다시 자르기 12문장 (en 그대로) — 검토 A §9-3, BRIEF 목록 ─────
# decoy를 그대로 두는 문장: 지금 decoy가 새 조각 하나(slot)와 같은 자리·모양으로 남는다
recut(4, 2, 'Nothing on the face is being pinched.',
      ['Nothing on', 'the face', 'is being pinched', '.'],
      ['Nothing', 'on the face', 'is being pinched', '.'], slot='is being pinched')
recut(11, 0, 'This patient is thin, so bony prominences are at higher risk.',
      ['This patient is thin,', 'so bony prominences', 'are at', 'higher risk', '.'],
      ['This patient is thin,', 'so bony prominences', 'are', 'at higher risk', '.'], slot='so bony prominences')
recut(12, 0, "She's diabetic with compromised circulation.",
      ["She's diabetic", 'with compromised', 'circulation', '.'],
      ["She's diabetic", 'with', 'compromised circulation', '.'], slot="She's diabetic")
recut(17, 1, 'Pain is out of proportion to the exam.',
      ['Pain is', 'out of proportion', 'to the exam', '.'],
      ['Pain', 'is out of proportion', 'to the exam', '.'], slot='to the exam')
recut(18, 0, 'The urine is dark, tea-colored.',
      ['The urine is', 'dark,', 'tea-colored', '.'],
      ['The urine', 'is dark,', 'tea-colored', '.'], slot='tea-colored')
recut(19, 2, 'Document findings before we hand off.',
      ['Document findings', 'before we', 'hand off', '.'],
      ['Document findings', 'before', 'we hand off', '.'], slot='Document findings')
#  13.2 base 'tape position'은 옛 조각 'perfusion periodically' 자리에서 "I'll recheck tape position."이었음 — 새 조각 'perfusion'
#  자리에 같은 모양(명사구)으로 남고, 조립문은 "I'll recheck tape position periodically."(ko '관류'와 어긋나는 같은 뜻의 틀린 문장)
recut(13, 2, "I'll recheck perfusion periodically.",
      ["I'll recheck", 'perfusion periodically', '.'],
      ["I'll recheck", 'perfusion', 'periodically', '.'], slot='perfusion')

# decoy를 새 조각 모양으로 맞추는 문장 — base의 틀린 조립문을 그대로 남긴다(낱말은 base 그대로, 장면 밖 말로 넓히지 않음)
#  0.2 base 'the drape clamp'는 새 조각 'the arm' 자리에 들어가 "Make sure the drape clamp isn't pressing against the rail."(다른 문장)이
#  되므로, 닿는 면만 바꾸던 base 조립문을 남기게 'against the rail' 자리로
recut(0, 2, "Make sure the arm isn't pressing against the rail.",
      ['Make sure', "the arm isn't", 'pressing against', 'the rail', '.'],
      ['Make sure', 'the arm', "isn't pressing", 'against the rail', '.'],
      {'decoy': 'against the drape clamp'})  # "Make sure the arm isn't pressing against the drape clamp." 그대로
recut(2, 1, 'Heels, elbows, sacrum, and back of the head.',
      ['Heels, elbows, sacrum,', 'and back', 'of the head', '.'],
      ['Heels, elbows,', 'sacrum,', 'and back of the head', '.'],
      {'decoy': 'and back of the hands'})  # "Heels, elbows, sacrum, and back of the hands." 그대로
recut(4, 0, "Let me make sure the ear isn't folded under.",
      ['Let me', 'make sure', "the ear isn't", 'folded under', '.'],
      ['Let me', 'make sure', 'the ear', "isn't folded under", '.'],
      {'decoy': "isn't covered up"})  # "Let me make sure the ear isn't covered up." 그대로
# base 조립문을 한 자리로는 다시 만들 수 없는 문장 — 장면 안의 같은 모양 낱말로 새 조각 자리 하나에
#  3.2 base 'hang over'는 'rest against' 자리에서 "Nothing should hang over the eyes."였음. 새 조각은 'should rest'·'against the eyes'로
#  동사와 전치사가 갈려, 'should hang'·'over the eyes'로 맞추면 ko(눈에 아무것도 닿아 있으면 안 돼요)와 거의 같은 뜻이 됨
#  → 'against the eyes' 자리에 부위만 바꾼 같은 모양(base 9.0 decoy 'The elbows and ears'처럼 장면 안의 얼굴 부위)
recut(3, 2, 'Nothing should rest against the eyes.',
      ['Nothing should', 'rest against', 'the eyes', '.'],
      ['Nothing', 'should rest', 'against the eyes', '.'],
      {'decoy': 'against the ears'}, intended='Nothing should rest against the ears.')
#  17.2 base 'the dressing'은 어느 옛 조각에도 맞지 않았음(We need to the dressing immediately.). 위기 문장이라 escalate를 다른 행동
#  (check·document·loosen the dressing)이나 늦은 시점·다른 호출 대상으로 바꾸는 조립은 쓰지 않음 → 'to escalate this' 자리에 base 낱말을
#  남긴 같은 모양(to + escalate + 목적어). 조립문 "We need to escalate the dressing immediately."는 ko '이건'과 어긋나고 처치를 늦추지 않음
recut(17, 2, 'We need to escalate this immediately.',
      ['We need to', 'escalate this', 'immediately', '.'],
      ['We need', 'to escalate this', 'immediately', '.'],
      {'decoy': 'to escalate the dressing'}, intended='We need to escalate the dressing immediately.')
assert sum(1 for c in CH if c['kind'] == 'sentence' and c['fields'] == ['chunks']) == 12
RECUT12 = [(0, 2), (2, 1), (3, 2), (4, 0), (4, 2), (11, 0), (12, 0), (17, 1), (18, 0), (19, 2), (13, 2), (17, 2)]
assert len(set(RECUT12)) == 12
for si, i in RECUT12:
    c = doc['situations'][si]['sentences'][i]['chunks']
    assert json.dumps(c, ensure_ascii=False) in BRIEF, (si, i, c)  # 재절단 chunks도 BRIEF 값 그대로

# ── 4. seed가 바뀌는 19상황(0~14·17~20) — nuance·order·why·오답 전부 읽은 결과 ─────
# 새 상대: 0~14 경험이 적어 묻는 신규 순회간호사(학습자가 볼 것을 짚고 지시·확인), 17·18 확신 없이 봐 달라는 신규 회복실간호사
# (학습자가 징후를 확인하고 보고·호출), 19·20 순서와 할 일을 묻는 신규 회복실간호사(학습자가 재평가·기록·보고를 이끔).
# 말로 하는 부분(문장 en·ko·오답·decoy·빈칸, order 줄, slider 보기·예문, context 장면·fix, swap 보기·before·ko)을 전부 뽑아 읽었다:
#  - 상대를 경험 많은 동료로 전제하는 말(말씀하신·선배·as you said·you mentioned 등) 0
#  - 상대가 진단명(구획증후군·횡문근융해)을 먼저 말했다고 전제하는 학습자 문장 0(17.x·18.x 모두 학습자가 처음 말함)
#  - 역할어: 19.4 'the next nurse'·19.4 오답 「인계받는 간호사」·20.2 오답 「다음 간호사」(다음 근무자), swap 20 오답 'the circulator'
#    (수술실 순회간호사 — 상대는 회복실간호사)뿐 → 대화 상대를 3인칭으로 부르는 곳 0
#  - 학습자의 첫 keyPhrase와 order 첫 줄이 새 tagline의 질문에 응답으로 이어짐(아래 고정)
# → 고칠 곳 0. 판정한 곳: slider 1 cue(동료가 이미 패딩 중)·slider 13(학습자가 확신 없이 같이 짚어 달라고 함)·slider 20 cue
#   (학습자가 손상을 발견, 「체위와 관련된」)은 cue가 화자 → 청자와 장면을 따로 적은 선 장면이라 새 persona와 모순되지 않아 둠.
SPOKEN_BAD = re.compile(r"말씀하신|선배|하신 대로|as you said|you said|you mentioned|you told|like you (said|told|mentioned)", re.I)
ROLE_SPOKEN = re.compile(r"\bnurse\b|circulator|간호사|순회|회복실|동료")


def spoken(si):
    s = doc['situations'][si]
    for i, se in enumerate(s['sentences']):
        for k in ('en', 'ko', 'decoy'):
            yield f'{si}.{i} {k}', se[k]
        for k, x in enumerate(se['distractorsKo']):
            yield f'{si}.{i} dKo{k}', x
        for op in se['blank']['options']:
            yield f'{si}.{i} blank', op['en']
    for li, l in enumerate(s['order']['lines']):
        yield f'{si} order{li} en', l['en']
        yield f'{si} order{li} ko', l.get('ko', '')
    for n in s['nuance']:
        if n['kind'] == 'slider':
            for x in n['scale'] + [n['example'], n['exKo']]:
                yield f'{si} slider', x
        elif n['kind'] == 'context':
            for sc in n['scenes']:
                yield f'{si} context', sc['en']
                if sc.get('fix'):
                    yield f'{si} context fix', sc['fix']
        else:
            for x in n['options'] + n['before'] + [n['ko']]:
                yield f'{si} swap', x


SEED_SITS = list(range(15)) + [17, 18, 19, 20]
bad_spoken = [(k, x) for si in SEED_SITS for k, x in spoken(si) if SPOKEN_BAD.search(x)]
assert not bad_spoken, bad_spoken
role_spoken = sorted({(k, x) for si in SEED_SITS for k, x in spoken(si) if ROLE_SPOKEN.search(x)})
assert role_spoken == sorted({
    ('19.4 en', "Let's write it all down clearly before the next nurse takes over."),
    ('19.4 ko', '다음 간호사가 인계받기 전에 전부 명확히 적어둘게요.'),
    ('19.4 dKo1', '인계받는 간호사는 기록을 먼저 읽고 질문해요.'),
    ('19.4 blank', 'nurse'),
    ('20.2 dKo0', '정확한 기록은 다음 간호사가 이어 돌보게 해요.'),
    ('20 swap', "I'll write that the circulator positioned him badly."),
}), role_spoken
assert not any(re.search('compartment syndrome|rhabdo', se['en']) and 'concerned' not in se['en']
               for si in (17, 18) for se in sit(doc, si, TT[si])['sentences'])  # 18.1 'I'm concerned about rhabdo'는 학습자가 먼저 말하는 걱정
nu = {si: {n['kind']: n for n in doc['situations'][si]['nuance']} for si in range(21)}
od = {si: [l['en'] for l in doc['situations'][si]['order']['lines']] for si in range(21)}
first = {si: doc['situations'][si]['sentences'][0]['en'] for si in range(21)}
# 0~14 — 뉘앙스 청자가 「동료 간호사」(14만 집도의, 따로 선 장면). 새 tagline의 질문에 첫 KP·order 첫 줄이 응답
for si in range(14):
    assert nu[si]['slider']['cue'].startswith('순회간호사 → 동료 간호사'), si
    assert nu[si]['swap']['who'].startswith('순회간호사 → 동료 간호사'), si
assert nu[14]['slider']['cue'].startswith('순회간호사 → 집도의') and nu[14]['swap']['who'].startswith('순회간호사 → 집도의')
ANSWERS = {  # 상황: (새 tagline이 묻는 것, order 첫 줄)
    0: "First, I'm checking where the arm touches the rail.",            # 무엇을 볼지 → 0.0 받침대 위 뒤침, 난간 닿는 곳
    1: 'Let me look at both knees now that the legs are up.',            # 무엇을 볼지 → 1.0 비골두
    2: "Before we drape, I'm going to look at every pressure point.",    # 덮어도 되나 → 2.0 먼저 점검
    3: "His eyes are lubricated and taped closed — I've checked them.",  # 눈에 할 일 → 3.0 이미 되어 있음(확인)
    4: "I'm looking at both ears and the nose first.",                   # 괜찮아 보이나 → 4.0 귀부터 확인
    5: "First, I'm checking how the strap sits on the skin.",            # 이대로 괜찮나 → 5.0 패딩
    6: "I'm checking how far out the arm is on the board.",              # 어때 보이나 → 6.0 90도 미만
    7: "I'm lifting each pad to look at the skin under it.",             # 그동안 할 일 → 7.0 재평가
    8: "I'm checking his face and eyes for swelling or pressure.",       # 계속 볼 것 → 8.0 안면 부종
    9: "I'm looking at the sacrum and heels first.",                     # 어디서 시작 → 9.0 엉치뼈·발꿈치
    10: "I'm checking how far the arm is out before we drape.",          # 덮어도 되나 → 10.0 90도 넘음
    11: "He's thin, so I'm looking at his bony points first.",           # 늘 하던 패딩이면 되나 → 11.0 마른 체형
    12: "Because of her diabetes, I'm checking her fingers and toes.",   # 다른 점 → 12.0 당뇨·순환
    13: "I'm checking the pulses in both feet now.",                     # 다 됐나 → 13.0 맥박·온도 먼저
    14: "I'm looking for a spot that a small shift could relieve.",      # 할 수 있는 것 → 14.0 미세 재배치
    17: 'The calf is swollen and tight, and the pain is out of proportion.',  # 봐 달라 → 17.0 소견 확인
    18: 'His urine is dark and the output is low.',                      # 색이 맞나 → 18.0 찻빛
    19: "I'm doing a full skin and neuro check after this long case.",   # 어디서 시작 → 19.0 전신 재평가
    20: "I've examined the injury and noted what I can see.",            # 이제 뭘 하나 → 20.0 객관적 기록
}
for si, l0 in ANSWERS.items():
    assert od[si][0] == l0, (si, od[si][0])
assert first[0] == s00['en'] and first[2] == "Let's check all the pressure points before draping."
assert first[3] == 'The eyes are lubricated and taped shut.' and first[10] == 'That abduction looks over ninety degrees.'
assert first[11] == 'This patient is thin, so bony prominences are at higher risk.'
assert first[17] == 'The compartment feels tense and firm.' and first[19] == "Let's do a full skin and neuro reassessment."
# 판정하고 둔 곳(따로 선 장면)
assert '동료가 이미 패딩을 하고 있어서' in nu[1]['slider']['cue']
assert '확신이 없다' in nu[13]['slider']['cue'] and nu[13]['slider']['example'].endswith('can you feel it too?')
assert nu[20]['slider']['cue'].startswith('회복실 간호사 → 동료 간호사: 체위와 관련된 손상을 발견했다.')
# 14 — 14.1·14.4·order 줄 2·3의 the surgeon은 상대(신규 순회간호사)가 아니라 3인칭 괜찮음(상대를 집도의로 바꾸지 않은 이유)
assert sit(doc, 14, TT[14])['sentences'][1]['en'] == "I'll clear it with the surgeon first."
assert od[14][1] == "Before we move anything, I'll ask the surgeon."
# 2 order 줄 3 'Once you've seen it'·0 줄 3 'While you hold it up'·4 줄 3 'While you support it'의 you는 새 상대(신규 순회간호사)가
#  학습자의 요청대로 하는 쪽 — 새 구도와 맞음
assert od[2][2] == "Once you've seen it, we'll add padding there." and od[0][2] == "While you hold it up, I'll pad under the elbow."
assert od[4][2] == "While you support it, I'll ease the ear flat."
# 문장 goal 번호 — 3·18의 새 goals와 그대로 맞음(3 goal 1 = 「각막 보호 조치를 확인한다」: 3.0 상태 보고·3.1 이유·3.3 테이프 재확인,
#  18 goal 2 = 「소견을 신속히 보고하고 검사 여부를 확인한다」: 새 18.2·18.4 알림)
assert [se['goal'] for se in sit(doc, 3, TT[3])['sentences']] == [1, 1, 2, 1, 2]
assert [se['goal'] for se in sit(doc, 18, TT[18])['sentences']] == [1, 1, 2, 1, 2]

# ── 5. 남은 옛 문장·옛 주장 확인 ─────
check(doc, OLD)
raw = yaml.safe_dump(doc, allow_unicode=True, width=10000)
for bad in ['positioning-related numbness', 'often improves', 'improve', "Let's send a CK", 'After eight hours', 'Keep the forearms supinated',
            'Keep the forearm supinated.', 'Supinate the forearm', '대개 좋아져요', '여덟 시간', '보내고 팀에 알릴게요',
            'needs a check', 'hang over', '팔 받침대를 닦으세요', '몸을 옆으로 돌려요', '의사가 살펴볼 거예요', '검사 결과는 의사가 해석해요']:
    assert bad not in raw, bad
all_decoys = {se['decoy'] for s in doc['situations'] for se in s['sentences']}
for old_decoy in ('needs a check', 'a note', 'the drape clamp', 'of the hands', 'covered up', 'hang over', 'the dressing'):
    assert old_decoy not in all_decoys, old_decoy  # 바꾼 decoy가 남지 않음(17.1 'to the dressing'은 다른 문장의 base decoy)
assert not any(re.search(r'\beight\b', se['en'], re.I) for s in doc['situations'] for se in s['sentences'])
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
assert pos == BASE_POS == collections.Counter({0: 26, 1: 26, 2: 26, 3: 27}), (pos, BASE_POS)  # 빈칸 정답 칸 분포 그대로
nu_pos = collections.Counter((n['kind'], nuance_pos(n)) for s in doc['situations'] for n in s['nuance'])
assert nu_pos == BASE_NU, (nu_pos, BASE_NU)  # slider·swap·context 정답 칸 분포 그대로(7·7·7)
sl = collections.Counter(n['answerAt'] for s in doc['situations'] for n in s['nuance'] if n['kind'] == 'slider')
assert sl == BASE_SLIDER, (sl, BASE_SLIDER)
assert stage_count(doc) <= BASE_STAGE, (stage_count(doc), BASE_STAGE)  # 단계 표지가 base보다 늘지 않음
print(f'  오답 단계 표지: base {BASE_STAGE} → {stage_count(doc)}')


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
ko_base = ko_only_counts(load(BASE_PATH))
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
print('  새 빈칸 오답 횟수:', {w: bw[w] for w in ('bruising', 'nausea', 'itching')})
print('  새·바뀐 decoy 횟수:', {d: decoys[d] for d in ("what's helping", 'to send a culture', 'against the drape clamp', 'and back of the hands',
                                                      "isn't covered up", 'against the ears', 'to escalate the dressing')})
# 바뀐 4상황 — 새 문장과 이웃 문장이 같은 연습으로 되풀이되지 않는지(blank 정답·decoy·오답)
for si in (0, 15, 18, 19):
    ss = sit(doc, si, TT[si])['sentences']
    assert len({d for x in ss for d in x['distractorsKo']}) == 2 * len(ss), si
    assert len({x['decoy'] for x in ss}) == len(ss), si
    print(f'  {si} blank 정답:', [x['blank']['answer'] for x in ss])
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
    if source.startswith(S91):  # §9-1 값은 검토 A·BRIEF에서 그대로 옮겼는지(문자열마다 — 백틱으로 감싼 꼴, goals는 목록째)
        if isinstance(new, list):
            assert str(new) in SRC or all(v in old or f'`{v}`' in SRC for v in new), (si, field, new)
        else:
            assert f'`{new}`' in SRC, (si, field, new)
    SEED.append({'situation': si, 'title': cs['title'], 'field': field, 'old': old, 'new': new, 'source': source})


SS = {  # speakingStyle — §9-1 상황별 값
    0: '하는 일을 말하고 주의할 점을 묻는다', 1: '다음 단계를 알리고 볼 것을 묻는다', 2: '진행해도 되는지 묻는다',
    3: '할 일이 있는지 묻는다', 4: '괜찮은지 확인을 구한다', 5: '해 놓은 것을 보여 주고 묻는다',
    6: '자기가 놓은 자리를 봐 달라고 한다', 7: '남은 시간 동안 할 일을 묻는다', 8: '계속 볼 것을 묻는다',
    9: '어디서 시작할지 묻는다', 10: '다음 단계로 가도 되는지 묻는다', 11: '늘 하던 대로 했다며 충분한지 묻는다',
    12: '이 환자에게 다른 점이 있는지 묻는다', 13: '준비가 끝났는지 묻는다', 14: '환자를 걱정하며 할 일을 묻는다',
    17: '본 것을 조심스럽게 묻는다', 18: '색이 맞는지 확신 없이 묻는다', 19: '순서를 묻는다', 20: '발견한 것을 알리고 할 일을 묻는다',
}
TG = {  # tagline — §9-1 상황별 값(19는 K4를 받은 쪽)
    0: "I'm putting the arms out on the boards now — anything I should watch for?",
    1: "We're lifting the legs into lithotomy now — what should I keep an eye on?",
    2: "They're ready to drape — can I tell them to go ahead?",
    3: "He's asleep now — do I need to do anything about his eyes?",
    4: "His head's on the headrest now — does everything look okay to you?",
    5: "I'm putting the strap on now — is it okay like this?",
    6: "I've set the arm on the board — how does that look to you?",
    7: "We're still a while from closing — anything we should do in the meantime?",
    8: "He's prone now and they've started — anything I should keep watching?",
    9: "He'll be flat on his back for a long one — where should I start?",
    10: "I've set up the arm board — okay to start draping?",
    11: 'I put our usual padding on him — is that enough?',
    12: "She's positioned now — anything different I should know about her?",
    13: "The strap's on across the legs — are we all set?",
    14: 'This case is going really long — is there anything we can do for him?',
    17: "Can you come look at his leg? Something doesn't seem right to me.",
    18: "Can you look at his urine bag? I'm not sure about the color.",
    19: 'He just came out of that long case — where do we start?',
    20: 'I found an injury on him after the case — what do we do now?',
}
PERS = {si: '성실하지만 경험이 적음' for si in range(15)}
PERS.update({17: '경험이 적어 확신이 없음', 18: '경험이 적어 확신이 없음', 19: '성실하지만 경험이 적음', 20: '정직하지만 절차에 익숙하지 않음'})
for si in range(15):  # 선택 A — 0~14 상대를 경험이 적어 묻는 신규 순회간호사로(name·ageRange·gender·mood 그대로)
    assert CANON[si]['persona']['sub'] == '순회간호사', si
    seed(si, 'persona.sub', '신규 순회간호사')
    seed(si, 'persona.personality', PERS[si])
    seed(si, 'persona.speakingStyle', SS[si])
    seed(si, 'tagline', TG[si])
    if si == 3:  # (약) brief·goals — 눈 보호는 대개 마취 담당자 몫, 순회간호사는 확인(F2·F4, O1과 맞춤). goals 개수 그대로
        seed(3, 'brief', '각막 손상을 막도록 눈 보호 상태를 확인하세요.')
        assert CANON[3]['goals'] == ['각막 보호 조치를 적용한다', '안구 압박을 예방한다']
        seed(3, 'goals', ['각막 보호 조치를 확인한다', '안구 압박을 예방한다'])
for si in (17, 18, 19, 20):  # 선택 A — 17~20 상대를 신규 회복실간호사로(정본에 없던 sub 값). mood 그대로(17·18 anxious, 19·20 neutral)
    assert CANON[si]['persona']['sub'] == '회복실간호사', si
    seed(si, 'persona.sub', '신규 회복실간호사')
    seed(si, 'persona.personality', PERS[si])
    seed(si, 'persona.speakingStyle', SS[si])
    seed(si, 'tagline', TG[si])
    if si == 18:  # K3 연쇄 — goals 둘째 줄(간호사가 검사를 진행하는 것으로 읽힘, F7)
        assert CANON[18]['goals'][1] == '검사와 보고를 신속히 진행한다'
        seed(18, 'goals', [CANON[18]['goals'][0], '소견을 신속히 보고하고 검사 여부를 확인한다'], '§9-1·K3')
assert [CANON[si]['persona']['mood'] for si in (17, 18, 19, 20)] == ['anxious', 'anxious', 'neutral', 'neutral']
assert sorted({x['situation'] for x in SEED}) == SEED_SITS  # 15·16(환자)은 그대로
assert len(SEED) == 79, len(SEED)
assert not any(x['source'] == PROP for x in SEED)  # §9-1에 없던 제안 값 없음(표가 sub·personality·speakingStyle·tagline을 모두 적음)
assert all(x['field'] != 'title' for x in SEED)  # 상황 제목은 하나도 바꾸지 않음
assert not any(x['field'] in ('persona.name', 'persona.ageRange', 'persona.gender', 'persona.mood') for x in SEED)
assert all(x['field'] in ('tagline', 'brief', 'goals', 'persona.sub', 'persona.personality', 'persona.speakingStyle') for x in SEED)
for x in SEED:  # goals는 목록 길이 그대로(_apply_canon.py)
    if x['field'] == 'goals':
        assert len(x['old']) == len(x['new']), x
# 남은 persona 필드(mood)는 역할을 묘사하지 않음 — 옛 역할(학습자 쪽)을 묘사하는 필드가 seed 밖에 남지 않음
for si in SEED_SITS:
    fs = {x['field'] for x in SEED if x['situation'] == si}
    assert {'persona.sub', 'persona.personality', 'persona.speakingStyle', 'tagline'} <= fs, si
assert len({TG[si] for si in TG}) == len(TG)  # 상황끼리 같은 tagline을 돌려쓰지 않음
# 새 tagline이 그 상황 학습자의 문장·order 줄을 그대로 되풀이하지 않는지(세 낱말 연속 겹침 출력 — 사람이 봄)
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
    f.write('# or-position-injury seed 변경 목록 — 메인 세션이 정본 nurse/topics/or.yaml(theme: or-position-injury)에 적용한다.\n'
            '# situation은 0부터(정본의 이 주제 항목 순서), old는 지금 정본 값 그대로(kp_or-position-injury.py가 대조), goals는 목록 전체.\n'
            "# 항목의 title·source는 참고용(적용에는 situation·field·old·new만 씀). source: '§9-1' = fix-or-position-injury-A.md §9-1 값 ·\n"
            "#   '제안(§9-1에 없음)' = 지금 값이 옛 역할(학습자 쪽)을 묘사해 새로 제안한 값(이번에는 0건) · 그 밖은 적힌 근거.\n"
            '# 선택 A: 0~14 sub 순회간호사 → 신규 순회간호사, 17~20 sub 회복실간호사 → 신규 회복실간호사(정본에 없던 새 값). 15·16 그대로.\n'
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
assert 'persona' not in json.dumps(JD, ensure_ascii=False)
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
for si, js in enumerate(JD['situations']):  # seed 목록 밖 필드는 정본 그대로(role 포함 — 바꾸지 않음)
    for k in ('tagline', 'brief', 'goals', 'room', 'role', 'skills'):
        changed = any(x['situation'] == si and x['field'] == k for x in SEED)
        assert changed or js[k] == CANON[si][k], (si, k)
io.open(JP, 'w', encoding='utf-8').write(json.dumps(JD, ensure_ascii=False, indent=1))
kps = [k for s in JD['situations'] for k in s['keyPhrases']]
assert len(kps) == 63 and all(n in kps for n in KP.values()) and not any(o in kps for o in KP)
print(f'  in-json keyPhrases {len(kps)}개 — 바꾼 {len(KP)}줄 · tagline·brief·goals {sum(1 for x in SEED if x["field"] in ("tagline", "brief", "goals"))}항목 반영')

# ── 8. 소비자 시험 — 메인 세션의 _apply_canon.py(kp·seed)를 정본 텍스트 사본에 메모리에서만 돌려, 이 주제 말고는 바뀌지 않는지 ─────
import copy  # noqa: E402
import _apply_canon as AC  # noqa: E402
assert os.path.samefile(AC.CANON, CANON_PATH), (AC.CANON, CANON_PATH)
AC.THEMES = [T]  # 같은 폴더의 or-positioning 파일은 건드리지 않게(메모리에서만)
AC.SUFFIX = ''
ctext = io.open(CANON_PATH, encoding='utf-8').read()
cbefore = yaml.safe_load(ctext)
for mode, fn, n_expect in (('kp', AC.apply_kp, 4), ('seed', AC.apply_seed, 79)):
    lines = ctext.split('\n')
    expect = []
    n = fn(lines, cbefore, expect)
    assert n == n_expect, (mode, n)
    after = yaml.safe_load('\n'.join(lines))
    want = copy.deepcopy(cbefore)
    idx = [i for i, s in enumerate(want) if s['theme'] == T]
    for t, si, fld, old, new in expect:
        s = want[idx[si]]
        if fld == 'keyPhrases':
            s['keyPhrases'][s['keyPhrases'].index(old)] = new
        elif fld.startswith('persona.'):
            s['persona'][fld.split('.', 1)[1]] = new
        else:
            s[fld] = new
    assert after == want, (mode, '고친 값 말고 다른 것이 바뀜')
    print(f'  _apply_canon {mode} 시험(메모리): {n}건 적용 가능, 다른 값 변화 없음')
assert io.open(CANON_PATH, encoding='utf-8').read() == ctext  # 정본 파일은 그대로

for n in NOTE:
    print('  note:', n)
print(f'  changes {len(CH)}건 · note {len(NOTE)}건')
print(f'{T}.yaml 저장')
