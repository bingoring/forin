"""or-induction-airway — keyPhrase 5문장 교체(K4~K8) + keyPhrase chunks 다시 자르기 19문장 + seed(tagline 9) 변경에 맞춘 정리
(2026-12-22 OR 묶음 14 결정 1~3, '권고대로').
base-or-induction-airway.yaml → or-induction-airway.yaml (+ in-or-induction-airway.json keyPhrases 5줄·tagline 9, changes 이어 적기,
seed-or-induction-airway.yaml — 메인 세션이 정본에 적용할 seed 변경 목록)
근거: BRIEF.md 「or-induction-airway」, wip/icu-or-rest/prompts/batch14/owner-decisions.md 결정 1~3,
wip/icu-or-rest/or/fix-or-induction-airway-A.md §9-1-2·§9-2·§9-3, 오답·빈칸·decoy는 fix-or-induction-airway-B.md 「판정 기준」.
base는 Sonnet 수정 + 메인 세션 보정 결과다 — 검토 A의 옛 값이 아니라 지금 base를 기준으로 한다.
persona·brief·goals·title·role·skills는 하나도 바꾸지 않는다. 뉘앙스도 그대로다(읽은 결과 고칠 곳이 없음)."""
import io, json, os, re, sys, collections
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch14-18d230/server/content/tools'
assert HERE == os.path.join(TOOLS, 'wip', 'kp-2026-12-22', 'or'), HERE
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, TOOLS)
import kp_common
from kp_common import *  # noqa
import verify_lesson_content
from verify_lesson_content import min_chunks_for, meaningful_chunks, dangling_chunks
assert verify_lesson_content.__file__.startswith(TOOLS + '/'), verify_lesson_content.__file__
assert kp_common.__file__.startswith(os.path.dirname(HERE) + '/'), kp_common.__file__
assert kp_common.MARK == 'keyPhrase 교체(2026-12-22 사용자 결정, 묶음 14)', kp_common.MARK

T = 'or-induction-airway'
read = lambda *p: io.open(os.path.join(*p), encoding='utf-8').read()
doc = load(os.path.join(HERE, f'base-{T}.yaml'))
BASE = load(os.path.join(HERE, f'base-{T}.yaml'))  # 비교용(고치지 않음)
CANON = [s for s in load(os.path.join(TOOLS, '..', 'nurse', 'topics', 'or.yaml')) if s.get('theme') == T]  # 정본 — 읽기만
REVIEW_A = read(TOOLS, 'wip', 'icu-or-rest', 'or', f'fix-{T}-A.md')
BRIEF = read(os.path.dirname(HERE), 'BRIEF.md').split('\n## or-induction-airway\n')[1].split('\n## ')[0]  # 이 주제 절만(다른 주제도 K 번호가 있음)
OWNER = read(TOOLS, 'wip', 'icu-or-rest', 'prompts', 'batch14', 'owner-decisions.md')
assert len(CANON) == 21 and [s['title'] for s in CANON] == [s['title'] for s in doc['situations']]
TT = [s['title'] for s in CANON]
CH = []    # changes(V16이 보는 v44 필드)
NOTE = []  # v45·v46 필드 고침과 확인 — changes 목록 대상이 아님
OLD = []
KP = {}    # 옛 keyPhrase → 새 keyPhrase(in-json·_verify와 같은 값)
KPS = [k for s in json.loads(read(TOOLS, 'wip', 'icu-or-rest', 'or', f'in-{T}.json'))['situations'] for k in s['keyPhrases']]
assert len(KPS) == 63 and len(set(KPS)) == 63  # 저작 입력(옛 값) — 정본이 나중에 바뀌어도 다시 돌릴 수 있게


# ── 도우미 ─────────────────────────────
def blank_pos(s):
    return [o['en'] for o in s['blank']['options']].index(s['blank']['answer'])


def blank_dist(d):
    return collections.Counter(blank_pos(se) for s in d['situations'] for se in s['sentences'])


BASE_POS = blank_dist(doc)
assert BASE_POS == collections.Counter({0: 32, 1: 32, 2: 31, 3: 31}), BASE_POS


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
    """빈칸 정답이 조각 하나 안에 낱말 경계로 들어 있는지."""
    return any(verify_lesson_content.count_word_occurrences(c, s['blank']['answer']) == 1 for c in s['chunks'])


def wrong_sentences(chunks, decoy):
    """decoy를 조각 자리 하나에 바꿔 넣어 만든 조립문들(구두점 자리는 빼고)."""
    return [join_chunks(chunks[:i] + [decoy] + chunks[i + 1:]) for i, c in enumerate(chunks) if c not in ('.', '?', '!', '—')]


def _jong(ch):
    return (ord(ch) - 0xAC00) % 28 if '가' <= ch <= '힣' else -1


_VERB_R = {'누를', '부를', '바를', '고를', '자를', '마를', '들를'}


def kwan(t):
    """관형절 앞 단계 꼴 「~할 X를」 근사 — 검토 B 통계(_reviewB_or-induction-airway_stats.py)와 같은 셈."""
    toks = re.findall(r'[가-힣]+', t)
    return [a + ' ' + b for a, b in zip(toks, toks[1:])
            if _jong(a[-1]) == 8 and (a in _VERB_R or a[-1] not in '를을') and len(a) >= 2 and re.search(r'[을를]$', b) and b not in _VERB_R]


# 모양 단서 표지 — 검토 B 통계와 같은 정규식
MARKS = {
    '~면': r'(?<![려화])면(?!서|밀)', '~ㄹ 때/땐': r'[ㄹ을할] 때|때는|때까지|[할될] 땐', '~았/었으면': r'(았|었|했|웠|렸|켰|졌)으면',
    '~고 나서/나면': r'고 (나서|나면)', '~기 전에': r'기 전에', '~기에 앞서': r'기에 앞서', '부터': r'부터', '먼저': r'먼저',
    '~려고': r'려고', '~려면': r'려면', '~도록': r'도록', '~게(목적)': r'[가-힣]게 (?!요)', '~수 있어요': r'수 있어', '~는 동안': r'는 동안',
}


def mark_counts(d):
    c = collections.Counter()
    for s in d['situations']:
        for se in s['sentences']:
            for x in se['distractorsKo']:
                for m, r in MARKS.items():
                    c[m] += bool(re.search(r, x))
                c['관형절'] += bool(kwan(x))
    return c


BASE_MARKS = mark_counts(BASE)


def ko_only_counts(d):
    c = collections.Counter()
    for s in d['situations']:
        for se in s['sentences']:
            mine = verify_lesson_content._ko_stems(se['ko'])
            for x in se['distractorsKo']:
                c.update(verify_lesson_content._ko_stems(x) - mine)
    return c


# 대화 상대(마취과 의사)를 그 앞에서 부르는 역할어, 출처를 모르는 새 수치
ROLE = re.compile('마취과|마취 ?의사|마취의|CRNA|마취 ?간호사|선생님')


def check_dko(s):
    assert len(s['distractorsKo']) == 2 == len(set(s['distractorsKo'])) and s['ko'] not in s['distractorsKo']
    a = klen(s['ko'])
    for x in s['distractorsKo']:
        assert not verify_lesson_content.length_tell(s['ko'], x), (s['ko'], x)          # V20
        assert x.rstrip('.?!').endswith('요') and not re.search('답니다|랍니다', x), x  # 정답과 같은 해요체
        assert not ROLE.search(x), x
        assert not re.search(r'\d', x), x
    assert min(klen(x) for x in s['distractorsKo']) <= a, ('오답 하나는 정답 길이 이하', s['ko'])
    if s['en'].endswith('?'):
        assert all(x.endswith('?') for x in s['distractorsKo']), s['distractorsKo']      # 질문 꼴은 오답도 질문
    assert sum(x[-3:] == s['ko'][-3:] or x.endswith('?') for x in s['distractorsKo']) >= 1, s['ko']  # 하나는 같은 모양


def check_new(s, pos):
    assert verify_lesson_content.count_word_occurrences(s['en'], s['blank']['answer']) == 1, s['en']
    assert blank_pos(s) == pos and blank_in_one_chunk(s), (s['en'], blank_pos(s), pos)
    assert s['decoy'] not in s['chunks'] and s['decoy'] not in s['en'], s['decoy']
    check_dko(s)
    assert len(s['tag']) <= 10 and s['icon'] in verify_lesson_content.NB_ICONS, (s['tag'], s['icon'])
    assert s['ko'].rstrip('.?') not in s['why'] and 'notes' not in s['why'] and '적음' not in s['why'], s['why']
    assert meaningful_chunks(s['chunks']) >= min_chunks_for(s['en']) and not dangling_chunks(s['chunks']), s['chunks']
    assert verify_lesson_content.assembles_to(s['chunks'], s['en']), (s['chunks'], s['en'])
    for w in s['words']:
        assert verify_lesson_content.word_appears(s['en'], word(doc, w)['en']), (w, s['en'])


def new_kp(si, i, old_en, slot, new, why):
    """keyPhrase 하나를 바꾼다. words·goal·빈칸 정답과 정답 칸은 base 그대로. slot은 decoy가 겨누는 조각."""
    b = sit(BASE, si, TT[si])['sentences'][i]
    assert old_en in KPS and b['en'] == old_en, (si, i, b['en'])
    row = [l for l in BRIEF.split('\n') if f'| {si}.{i} |' in l and l.startswith('| K')]
    assert len(row) == 1, (si, i, row)
    for v in (new['en'], ' / '.join(new['chunks'])):
        assert f'`{v}`' in row[0], (si, i, v)                      # BRIEF(결정 1) 값 그대로
    assert f"| {new['ko'].rstrip('.?')}" in row[0], (si, i, new['ko'])
    pos = blank_pos(b)
    ans, others = new.pop('blank')
    assert ans == b['blank']['answer'], (si, i, ans)
    new['blank'] = blank_at(ans, others, pos)
    new['words'] = list(b['words'])
    OLD.append(old_en)
    s = replace(doc, CH, si, TT[si], i, old_en, new, ['en', 'ko', 'chunks'], why)
    check_new(s, pos)
    assert slot in s['chunks'], slot
    KP[old_en] = s['en']
    NOTE.append({'kind': 'new keyPhrase', 'at': f'{si}.{i}', 'decoy': s['decoy'], 'slot': slot,
                 'wrong': join_chunks([s['decoy'] if c == slot else c for c in s['chunks']])})


def recut(si, i, chunks, slot, decoy=None):
    """en은 그대로 두고 chunks만 다시 자른다. decoy를 주면 새 조각 모양으로 맞춘다. slot은 decoy가 겨누는 새 조각."""
    s = sit(doc, si, TT[si])['sentences'][i]
    old_chunks, old_decoy, pos = s['chunks'], s['decoy'], blank_pos(s)
    assert s['en'] in KPS, ('keyPhrase가 아님', s['en'])
    assert join_chunks(old_chunks) == s['en'] == join_chunks(chunks), (si, i)
    assert verify_lesson_content.assembles_to(chunks, s['en']) and chunks != old_chunks
    assert f"| {si}.{i} |" in REVIEW_A and json.dumps(chunks, ensure_ascii=False) in REVIEW_A, (si, i, chunks)  # A §9-3 값 그대로
    s['chunks'] = chunks
    if decoy:
        assert decoy != old_decoy
        s['decoy'] = decoy
    d = s['decoy']
    assert d not in chunks and d not in s['en'] and slot in chunks, (si, i, d)
    assert meaningful_chunks(chunks) >= min_chunks_for(s['en']) and not dangling_chunks(chunks), chunks
    assert blank_pos(s) == pos and blank_in_one_chunk(s), (si, i, s['blank'])
    CH.append({'kind': 'sentence', 'situation': TT[si], 'index': i, 'fields': ['chunks'],
               'why': f"keyPhrase chunks가 구 경계를 끊음({' / '.join(old_chunks[:-1])}) → {' / '.join(chunks[:-1])} — 문장은 그대로"})
    wrong = join_chunks([d if c == slot else c for c in chunks])
    NOTE.append({'kind': 'recut', 'at': f'{si}.{i}', 'decoy': f'{old_decoy!r} → {d!r}' if decoy else f'{d!r} 그대로', 'slot': slot, 'wrong': wrong,
                 'base에도 있던 조립문': wrong in wrong_sentences(old_chunks, old_decoy)})


def order_line(si, li, old_en, new):
    l = sit(doc, si, TT[si])['order']['lines'][li]
    assert l['en'] == old_en, (si, li, l['en'])
    l.update(new)
    assert len(l['en'].split()) <= 15 and l['icon'] in verify_lesson_content.NB_ICONS, l
    NOTE.append({'kind': 'order', 'at': f'{si} 줄 {li + 1}', 'fields': sorted(new), 'en': l['en'], 'ko': l['ko'], 'note': l['note']})


def order_why(si, old, new):
    od = sit(doc, si, TT[si])['order']
    assert od['why'].count(old) == 1, (si, od['why'])
    od['why'] = od['why'].replace(old, new)
    NOTE.append({'kind': 'order why', 'at': si, 'why': od['why']})


# ── 1. keyPhrase 5문장(결정 1, K4~K8) ─────────────────────────────
# K4 5.2 — 고정할지·깊이는 마취과가 정한다. 오답 둘 다 질문이고 깊이·방향을 바꾸거나 위치 확인(5.0·5.1)과 겹치지 않는다.
new_kp(5, 2, "Let's secure the tube at this depth.", 'the tube', {
    'en': 'Do you want the tube secured at this depth?',
    'ko': '이 깊이에서 튜브를 고정할까요?',
    'chunks': ['Do you want', 'the tube', 'secured', 'at this depth', '?'],
    'tag': '고정 질문', 'icon': 'lock',
    'why': 'Do you want …?로 물어 고정할지와 깊이를 마취과 의사가 정하게 하고, at this depth로 지금 깊이를 가리켜요.',
    # base 'on the left side'는 새 문장에서 튜브 방향을 바꾸는 그럴듯한 질문이 됨 → 모니터 선(깊이와 맞지 않아 뜻이 서지 않음)
    'decoy': 'the cable',
    # 고정 → 표시(같은 틀, 한 낱말) / 깊이를 기록(옆 단계). base 「…튜브를 확인해요」는 5.0·5.1의 확인과 겹쳐 버림
    'distractorsKo': ['이 깊이에서 튜브를 표시할까요?', '이 깊이를 기록에 적어 둘까요?'],
    # base angle은 「이 각도에서 고정할까요」로 읽힘 → dose
    'blank': ('depth', ['dose', 'speed', 'volume']),
}, "Let's secure the tube at this depth → Do you want the tube secured at this depth?(고정할 깊이는 마취과가 정함 — 간호사는 묻는다; 검토 A K4); words 그대로")

# K5 8.2 — 기구 선택은 마취과. 넣겠다는 통보·환기를 멈추는 말·더 나빠질 때까지 미루는 말은 쓰지 않는다.
new_kp(8, 2, "Let's add an oral airway if it's still tight.", 'an oral airway', {
    'en': "Do you want an oral airway if it's still tight?",
    'ko': '여전히 빡빡하면 구강 기도기를 넣을까요?',
    'chunks': ['Do you want', 'an oral airway', "if it's", 'still tight', '?'],
    'tag': '기도기 질문', 'icon': 'speech',
    'why': "Do you want …?로 물어 기구를 쓸지는 마취과 의사가 고르게 하고, if it's still tight로 어떤 때를 말하는지 밝혀요.",
    'decoy': 'an extra pillow',  # base 그대로 — 같은 자리·같은 모양, 넣어 읽으면 해 없는 다른 질문
    # 묻는 길만 바꿈(넣을까요 → 몇 호로) / 묻는 때만 바꿈(빡빡하면 → 마스크가 새면 — 더 나빠진 단계로 미루는 「가슴이 안 오르면」은 쓰지 않음). 「꺼낼까요·준비할까요」는 en에 넣는다는 말이 없어 정답이 둘이 됨
    'distractorsKo': ['여전히 빡빡하면 구강 기도기를 몇 호로 할까요?', '마스크가 새면 구강 기도기를 넣을까요?'],
    # base loose는 마스크 밀착이 헐거울 때로 그럴듯하게 읽힘 → folded
    'blank': ('tight', ['folded', 'wet', 'cold']),
}, "Let's add an oral airway if it's still tight → Do you want an oral airway if it's still tight?(기구 선택은 마취과 — 간호사는 묻는다; 검토 A K5); words 그대로")

# K6 9.2 — 산소를 채우지 않고 바로 다시 넣자는 말은 쓰지 않는다. 오답 둘 다 「백으로 산소를 채운다」를 남긴다.
new_kp(9, 2, "Let's bag him back up before you try again.", 'before you try again', {
    'en': 'Can we bag him back up before you try again?',
    'ko': '다시 시도하기 전에 백으로 산소부터 채울까요?',
    'chunks': ['Can we', 'bag him', 'back up', 'before you try again', '?'],
    'tag': '환기 질문', 'icon': 'mic',
    'why': 'Can we …?로 제안하듯 물어 환기할 때를 마취과 의사가 정하게 하고, before you try again으로 산소화가 재시도보다 앞선다는 순서를 밝혀요.',
    'decoy': 'before you chart again',  # base 'before you call'은 새 조각보다 짧고, call은 도움 호출보다 앞선다는 말로 읽힘 → 기록보다 산소가 먼저(해 없음)
    'distractorsKo': ['머리 자세를 잡으면서 백으로 산소를 채울까요?', '다시 시도하기 전에 백으로 산소를 얼마나 채울까요?'],
    # base lift·strap·wrap은 자세 잡기·안전띠·덮기로 그럴듯하게 읽힘 → him back up과 뜻이 서지 않는 수술실 동사
    'blank': ('bag', ['label', 'chart', 'scan']),
}, "Let's bag him back up before you try again → Can we bag him back up before you try again?(환기는 마취과가 하는 일 — 간호사는 묻는다; 검토 A K6); words 그대로")

# K7 15.1(위기) — 준비를 늦추거나 다시 삽관을 권하는 말은 쓰지 않는다.
new_kp(15, 1, "Let's rescue with an LMA while you reoxygenate.", 'with it', {
    'en': 'The LMA is ready if you want to rescue and reoxygenate with it.',
    'ko': '후두마스크로 구조해서 산소화하실 수 있게 준비해 뒀어요.',
    'chunks': ['The LMA is ready', 'if you want', 'to rescue and reoxygenate', 'with it', '.'],
    'tag': '구조 준비', 'icon': 'check',
    'why': 'The LMA is ready로 기구가 준비됐다는 것만 알리고, if you want to로 그것으로 구조할지는 마취과 의사가 정하게 해요.',
    'decoy': 'with the tape',  # base 'with a smile'은 장면 밖 → 같은 자리(with + 명사)의 장면 낱말, 넣어 읽으면 뜻이 서지 않음
    # 준비됐다는 말은 남기고 이유만 바꿈(산소화 → 시간 벌기) / 참인 사실(성문상 기구). base 「삽관이 안 되니 후두마스크로 구조해요」는 간호사가 정하는 말
    'distractorsKo': ['후두마스크로 구조해서 시간을 버실 수 있게 준비해 뒀어요.', '후두마스크는 성대 위쪽에 놓여서 산소를 넣어 줘요.'],
    # base celebrate·decorate·translate는 소리만 닮은 장면 밖 낱말 → 후두마스크로는 할 수 없는 수술실 동사
    'blank': ('reoxygenate', ['cauterize', 'irrigate', 'sterilize']),
}, "Let's rescue with an LMA while you reoxygenate → The LMA is ready if you want to rescue and reoxygenate with it(성문상 기구로 구조할지는 마취과의 기도 계획 — 간호사는 준비를 알린다; 검토 A K7); words 그대로")

# K8 19.2(위기) — 세 보기 모두 지금 부른다(호출을 미루거나 조건을 붙이지 않음). 이유만 다르다.
new_kp(19, 2, "Calling for help if he doesn't come up quickly.", 'quickly', {
    'en': "Calling for help now in case he doesn't come up quickly.",
    'ko': '빨리 회복되지 않을 수 있으니 지금 도움을 부를게요.',
    'chunks': ['Calling for help now', 'in case', "he doesn't come up", 'quickly', '.'],
    'tag': '지금 호출', 'icon': 'siren',
    'why': 'Calling for help now를 앞에 두어 기다리지 않고 부른다는 것을 먼저 알리고, in case로 미리 부르는 이유를 붙여요.',
    'decoy': 'quietly',  # base 'calm down'은 새 조각 모양과 맞지 않음 → 같은 자리(부사). 도움 호출은 그대로 남음
    'distractorsKo': ['응급 카트도 필요할 수 있으니 지금 도움을 부를게요.', '심박수도 느려질 수 있으니 지금 도움을 부를게요.'],
    'blank': ('quickly', ['slowly', 'loudly', 'politely']),  # base 그대로 — 새 문장에 넣어도 틀림
}, "Calling for help if he doesn't come up quickly → Calling for help now in case he doesn't come up quickly([사실] 급히 떨어지는 장면에서 도움 요청에 조건을 붙이지 않음; 검토 A K8); words 그대로")
assert len(KP) == 5

# ── 2. 바뀐 keyPhrase에 걸린 order 연쇄(BRIEF, 수정 단계 값 위에서) ─────────────────────────────
order_line(5, 3, "With that confirmed, tell me the depth and I'll help secure it.",
           {'en': 'With that confirmed, do you want the tube secured at this depth?', 'ko': '그게 확인됐으니 이 깊이에서 튜브를 고정할까요?'})
order_why(5, '확인이 끝났으니 깊이를 알려 주면 고정을 돕겠다고 해요.', '확인이 끝났으니 이 깊이에서 고정할지 물어요.')
# 줄 3(턱 밀어 올리기)과 바꿔 읽히지 않게 with the jaw thrust로 묶음
order_line(8, 3, "Let's add an oral airway if it's still tight.",
           {'en': "If it's still tight with the jaw thrust, do you want an oral airway?", 'ko': '턱을 밀어 올려도 여전히 빡빡하면 구강 기도기를 넣을까요?',
            'icon': 'speech', 'note': '질문'})
order_why(8, '그래도 빡빡하면 구강 기도기를 추가해요.', '그래도 빡빡하면 구강 기도기를 넣을지 물어요.')
# 줄 1의 the next attempt를 that attempt로 받아 묶음(줄 3 While you bag him은 이 줄을 받음)
order_line(9, 1, "Let's bag him back up before you try again.",
           {'en': 'Before that attempt, can we bag him back up?', 'ko': '그 시도 전에 백으로 산소부터 채울까요?'})
order_why(9, '재시도 전에 환기하자고 한 뒤,', '재시도 전에 백으로 산소를 채울지 물은 뒤,')
assert sit(doc, 15, TT[15])['order']['lines'][3]['en'] == "Until the surgeon gets here, I'm holding the LMA ready for you."  # 바꾸지 않음(BRIEF)

# ── 3. keyPhrase chunks 다시 자르기 19문장(결정 3, 검토 A §9-3 값) ─────────────────────────────
recut(1, 2, ["You're breathing", 'perfectly', '— keep it steady', '.'], 'perfectly')
recut(2, 2, ['Stylet', 'and backup', 'are within reach', '.'], 'are within reach', 'are within the cabinet')
recut(3, 0, ['Suction', 'is on', 'and tested', '.'], 'is on', 'is brand new')
recut(3, 1, ['The Yankauer', 'is right here', 'within reach', '.'], 'within reach')
recut(4, 0, ['Propofol', 'is drawn up', 'and labeled', '.'], 'is drawn up', 'is white')
# base 'and fully charged'는 끝 조각 자리에 꼭 맞아 「손에 있다」를 뺀 자연스러운 보고가 됨 → 가운데 자리(손에 있다는 말은 남음)
recut(7, 0, ['Suction', 'is on', 'and right at my hand', '.'], 'is on', 'is loud')
# base 'a fast lunch'는 for가 빠져 맞는 자리가 없음 → for만 붙임(base가 만들던 조립문 그대로). 장면 낱말 handoff는 말이 되는 보고라 쓰지 않음
recut(7, 2, ['Tube', 'and backup', 'are prepped', 'for a fast intubation', '.'], 'for a fast intubation', 'for a fast lunch')
recut(9, 1, ["Here's", 'the video laryngoscope', 'for the next attempt', '.'], 'for the next attempt', 'for the last attempt')
recut(10, 1, ['Phenylephrine', 'is drawn up', 'and ready', '.'], 'and ready')
recut(11, 1, ['His ear', 'is now', 'level', 'with the sternal notch', '.'], 'is now')
# base 'Marking the chart'는 두 조각을 합친 모양이라 맞는 자리가 없음 → 'the tube' 자리
recut(12, 0, ['Securing', 'the tube', 'at twenty-two centimeters', '.'], 'the tube', 'the chart')
recut(13, 0, ["I'll hold", 'the mask', 'gently', 'and keep him calm', '.'], 'and keep him calm')
recut(13, 2, ['Watching', 'his breathing', 'as he goes under', '.'], 'as he goes under')
recut(14, 1, ['Cuff', 'is tested', 'and lubricated', '.'], 'and lubricated')
# 'for a simple surgical airway'(base 조립문)·'planned'(A 예)는 위기를 가볍게·예정된 일로 바꿈 → 'is alerted' 자리, 뜻이 서지 않는 장면 낱말
recut(15, 2, ['Surgeon', 'is alerted', 'for a possible surgical airway', '.'], 'is alerted', 'is labeled')
# 'with a clean seal'(base 조립문)은 「밀착이 잘 됐다」로도 읽히고 'loose'(A 예)는 밀착을 풂 → 같은 모양, 뜻이 서지 않는 장면 낱말
recut(18, 0, ['Applying', 'positive pressure', 'with a tight seal', '.'], 'with a tight seal', 'with a tight knot')
recut(18, 1, ['Succinylcholine', 'is drawn up', 'and ready', '.'], 'and ready')
# base 'in the circuit'은 새 조각에서 「회로의 산소를 올린다」는 자연스러운 보고가 되어 위기에서 100퍼센트가 빠짐 → 같은 모양, 뜻이 서지 않는 단위
recut(18, 2, ['Increasing', 'oxygen', 'to one hundred percent', '.'], 'to one hundred percent', 'to one hundred degrees')
recut(19, 0, ['Bagging', 'with one hundred percent oxygen', 'now', '.'], 'with one hundred percent oxygen', 'with a lighter bag')
assert sum(n['kind'] == 'recut' for n in NOTE) == 19

# ── 4. seed가 바뀌는 9상황 — 문장 오답·빈칸·decoy·why, order, nuance를 전부 읽은 결과 ─────────────────────────────
# 1: 새 tagline이 「이 마스크가 꼭 필요해요?」라고 묻는데 order 첫 줄은 지시뿐이고, 줄 2의 That이 마스크를 가리켜 줄 1·2를 바꿔 읽어도 자연스럽다.
#    줄 1을 답으로 열고, 줄 2가 줄 1의 숨쉬기를 받게 묶는다(새 임상 사실·약속 없음).
order_line(1, 0, 'Take slow, deep breaths through the mask.',
           {'en': 'It really helps — take slow, deep breaths through the mask.', 'ko': '정말 도움이 돼요 — 마스크로 천천히 깊게 숨을 쉬세요'})
order_line(1, 1, 'That builds up your oxygen before we start.',
           {'en': 'Breathing like that builds up your oxygen before we start.', 'ko': '그렇게 숨을 쉬면 시작하기 전에 산소가 채워져요'})
order_why(1, '호흡을 지시하고, 그것이 산소를 채운다는 이유를 알리고,', '마스크가 도움이 된다고 답하며 호흡을 지시하고, 그렇게 쉬는 숨이 산소를 채운다는 이유를 알리고,')
READ = {
    0: '고칠 곳 없음 — 0.0과 order 줄 1이 「스티커가 뭐예요」에 바로 답하고 0.2가 걱정을 받는다',
    1: 'order 줄 1·2와 why를 고침',
    2: '고칠 곳 없음 — 2.0이 지시에 대한 보고, 2.1이 학습자의 질문',
    10: '고칠 곳 없음 — 10.3이 첫 보고, 10.0·10.1·10.2가 요청에 대한 답, swap 오답(승압제 시작)은 「준비」만 요청받아 여전히 틀림',
    15: '고칠 곳 없음 — 15.3이 산소포화도의 첫 보고, 15.0이 호출 요청의 답',
    17: '고칠 곳 없음 — order 줄 1은 수정 단계에서 17.3으로 바뀌어 있음, 17.4는 상대의 진단을 받는 말',
    18: '고칠 곳 없음 — 18.0·18.1·18.2가 모두 요청받은 일의 보고',
    19: '고칠 곳 없음 — 19.3이 산소포화도 하락의 첫 보고',
    20: '고칠 곳 없음 — 20.3의 겹침은 메인 세션이 정한 값(전하겠다는 말)',
}

# ── 5. 확인 ─────────────────────────────
check(doc, OLD)
for en in KPS:
    want = KP.get(en, en)
    assert sum(se['en'] == want for s in doc['situations'] for se in s['sentences']) == 1, want
for si, s in enumerate(doc['situations']):
    ws = {w for se in s['sentences'] for w in se['words']}
    assert len(ws) >= 8, (si, len(ws))                                      # V3
    assert all(set(n['words']) <= ws for n in s['nuance']), si               # V15
    assert s['nuance'] == BASE['situations'][si]['nuance'], si              # 뉘앙스는 그대로
    ens = [l['en'] for l in s['order']['lines']]
    assert len(ens) == 4 == len(set(ens)), si
ENS = {se['en']: se['ko'] for s in doc['situations'] for se in s['sentences']}
for w in doc['words']:
    assert w['example'] in ENS, (w['id'], w['example'])                       # 예문이 모두 지금 문장
assert blank_dist(doc) == BASE_POS, blank_dist(doc)


def bad_list_values(x, path=''):
    """목록 필드 안의 불리언·문자열 'True'/'False'(YAML on·off·yes·no가 풀린 값)."""
    out = []
    if isinstance(x, dict):
        for k, v in x.items():
            out += bad_list_values(v, f'{path}.{k}')
    elif isinstance(x, list):
        for i, v in enumerate(x):
            if isinstance(v, bool) or (isinstance(v, str) and v in ('True', 'False')):
                out.append(f'{path}[{i}]={v!r}')
            out += bad_list_values(v, f'{path}[{i}]')
    return out


assert bad_list_values(doc) == [], bad_list_values(doc)
stems = ko_only_counts(doc)
for st, c in stems.items():  # W19
    assert c <= (7 if verify_lesson_content._KO_QUESTION_OR_NUMBER.match(st) else 5), (st, c)
decoys = collections.Counter(se['decoy'].strip().lower() for s in doc['situations'] for se in s['sentences'])
bw = collections.Counter(o['en'].strip().lower() for s in doc['situations'] for se in s['sentences']
                         for o in se['blank']['options'] if o['en'] != se['blank']['answer'])
assert max(decoys.values()) <= 3 and max(bw.values()) <= 3, (decoys.most_common(3), bw.most_common(3))  # W18
assert not set(bw) & verify_lesson_content.NEGATING_BLANKS  # W21
MARKS_NOW = mark_counts(doc)
for m in list(MARKS) + ['관형절']:
    assert MARKS_NOW[m] <= BASE_MARKS[m], (m, BASE_MARKS[m], MARKS_NOW[m])
print('  모양 단서 표지 오답 칸(base → 지금):', {m: (BASE_MARKS[m], MARKS_NOW[m]) for m in list(MARKS) + ['관형절']})
print('  오답 전용 어간 상위:', stems.most_common(14))
print('  decoy 최다', decoys.most_common(2), '· 빈칸 오답 최다', max(bw.values()), '· 빈칸 정답 칸', dict(sorted(blank_dist(doc).items())),
      '· 은행 단어', len(doc['words']))
dump(doc, os.path.join(HERE, f'{T}.yaml'))
append_changes(os.path.join(HERE, f'changes-{T}.yaml'), CH)

# ── 6. seed 변경 목록 — tagline 9개뿐(결정 2) ─────────────────────────────
TAGLINE = {
    0: 'What are all these stickers for? Is something wrong with my heart?',
    1: "Do I really need this mask? It feels like I can't get enough air.",
    2: "Let's get the blade, tube, and stylet ready before we put him to sleep.",
    10: 'Watch his pressure after induction — if it drops, open the fluids and have phenylephrine ready.',
    15: "I can't intubate — go to the difficult airway algorithm and call for help.",
    17: 'This looks like anaphylaxis — get epinephrine and stop the agent.',
    18: "He's laryngospasming — a hundred percent oxygen, positive pressure, jaw thrust, and draw up succinylcholine.",
    19: "He doesn't look right — bag him with a hundred percent oxygen and let's find the problem.",
    20: "We can't intubate or ventilate — open the cricothyrotomy kit and get the surgeon here now.",
}
assert sorted(TAGLINE) == sorted(READ) == [0, 1, 2, 10, 15, 17, 18, 19, 20]
JOLD = json.loads(read(TOOLS, 'wip', 'icu-or-rest', 'or', f'in-{T}.json'))['situations']  # 옛 값(정본과 같은 저작 입력)
SEED = []
sec2 = OWNER.split('## 결정 2')[1].split('\n## ')[0]
for si, new in TAGLINE.items():
    old = JOLD[si]['tagline']
    row = [l for l in sec2.split('\n') if re.match(rf'\s*\| {si} ', l)]
    assert len(row) == 1, (si, row)
    cells = [c.strip() for c in row[0].strip().strip('|').split(' | ')]
    assert cells[1] == old and cells[2] == new, (si, cells[1:3])              # 요청서 표의 「지금」·「제안」 열과 글자까지 같음
    assert CANON[si]['tagline'] in (old, new), (si, CANON[si]['tagline'])     # 정본은 아직 old(메인 세션이 적용한 뒤에는 new)
    SEED.append({'situation': si, 'title': TT[si], 'field': 'tagline', 'old': old, 'new': new})
print('  seed old = 정본:', sum(CANON[x['situation']]['tagline'] == x['old'] for x in SEED), '/', len(SEED))
with io.open(os.path.join(HERE, f'seed-{T}.yaml'), 'w', encoding='utf-8') as f:
    f.write(f'# {T} seed 변경 목록 — 메인 세션이 정본 nurse/topics/or.yaml(theme: {T})에 적용한다(결정 2, tagline 9개뿐).\n'
            '# situation은 0부터, old는 지금 정본 값 그대로(kp 스크립트가 대조). title은 참고용. persona·brief·goals·title·role·skills는 그대로.\n'
            '# keyPhrases 5줄(같은 자리에서 옛 → 새, in-json과 같음)은 _apply_canon.py kp가 in-json에서 읽는다:\n')
    for si, js in enumerate(JOLD):
        for k in js['keyPhrases']:
            if k in KP:
                f.write(f'#   {si}: {k}  →  {KP[k]}\n')
    yaml.safe_dump(SEED, f, allow_unicode=True, sort_keys=False, width=10000)

# ── 7. 저작 입력 in-json — keyPhrases 5줄과 tagline 9개 ─────────────────────────────
JP = os.path.join(HERE, f'in-{T}.json')
jraw = read(JP)
JD = json.loads(jraw)
assert json.dumps(JD, ensure_ascii=False, indent=1) == jraw.rstrip('\n')  # 다시 써도 서식이 같다
tail = jraw[len(jraw.rstrip('\n')):]
assert len(JD['situations']) == 21 and not any('persona' in js for js in JD['situations'])
for si, (js, jo) in enumerate(zip(JD['situations'], JOLD)):
    js['keyPhrases'] = [KP.get(k, k) for k in js['keyPhrases']]
    if si in TAGLINE:
        js['tagline'] = TAGLINE[si]
    want = dict(jo, keyPhrases=[KP.get(k, k) for k in jo['keyPhrases']], tagline=TAGLINE.get(si, jo['tagline']))
    assert js == want, si                                                      # 그 밖의 필드는 옛 입력 그대로
io.open(JP, 'w', encoding='utf-8').write(json.dumps(JD, ensure_ascii=False, indent=1) + tail)

for n in NOTE:
    print('  note:', n)
for si, r in READ.items():
    print(f'  seed {si}: {r}')
print(f'  changes {len(CH)}건 · note {len(NOTE)}건 · seed {len(SEED)}항목 · keyPhrases {len(KP)}줄')
print(f'{T}.yaml 저장')
