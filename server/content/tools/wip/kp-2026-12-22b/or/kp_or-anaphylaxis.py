"""or-anaphylaxis — keyPhrase 19문장 교체 + keyPhrase chunks 다시 자르기 12문장 + seed(tagline 21·말투 21·상대 13) 변경에 맞춘 정리
(2026-12-22 OR 묶음 15 결정 1~3, 중재자(자동) '권고대로').
base-or-anaphylaxis.yaml → or-anaphylaxis.yaml (+ in-or-anaphylaxis.json, changes 합치기).
근거: BRIEF.md 「or-anaphylaxis」, 요청서 prompts/batch15/owner-decisions.md, wip/icu-or-rest/or/fix-or-anaphylaxis-A.md §9·§5-4·§11.
오답·빈칸·decoy 판정은 fix-or-anaphylaxis-B.md 「판정 기준」과 문장별 「피할 것」. 새 en·chunks·ko는 kpdata에서 읽는다(여기 다시 적지 않는다).
seed 파일과 정본은 읽기만 한다. changes는 첫 실행 전에 뜬 _pre_changes-or-anaphylaxis.yaml에서 매번 다시 만든다.
    python3 or/kp_or-anaphylaxis.py [-v]"""
import collections, copy, io, json, os, re, sys
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch15-b578c0/server/content/tools'
assert HERE == os.path.join(TOOLS, 'wip', 'kp-2026-12-22b', 'or'), HERE
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, TOOLS)
import kp_common
from kp_common import *  # noqa
import verify_lesson_content as V
assert V.__file__.startswith(TOOLS + '/'), V.__file__
assert kp_common.__file__.startswith(os.path.dirname(HERE) + '/'), kp_common.__file__
assert kp_common.MARK == 'keyPhrase 교체(2026-12-22 중재자(자동) 결정, 묶음 15)', kp_common.MARK

T = 'or-anaphylaxis'
P = lambda name: os.path.join(HERE, name)
doc = load(P(f'base-{T}.yaml'))
BASE = load(P(f'base-{T}.yaml'))      # 비교용(고치지 않음)
CANON = [s for s in load(os.path.join(TOOLS, '..', 'nurse', 'topics', 'or.yaml')) if s.get('theme') == T]  # 정본 — 읽기만
KPDATA = {k['sentence']: k for k in load(P(f'kpdata-{T}.yaml'))}
SEED = load(P(f'seed-{T}.yaml'))      # 읽기만
EN19 = [r for r, k in KPDATA.items() if k['kind'] == 'en']
CH12 = [r for r, k in KPDATA.items() if k['kind'] == 'chunks']
assert len(EN19) == 19 and len(CH12) == 12 and len(KPDATA) == 31
assert len(CANON) == 21 and [s['title'] for s in CANON] == [s['title'] for s in doc['situations']]
TT = [s['title'] for s in CANON]
KPS = [k for s in CANON for k in s['keyPhrases']]
assert len(KPS) == 63 == len(set(KPS))
CH, NOTE, READ = [], [], []
# 상대가 마취 제공자로 남는 상황 — 오답에 「마취과」를 3인칭으로 부르지 않는다
ANES = {0, 2, 6, 9, 11, 12, 16, 19}


def at(d, ref):
    si, i = map(int, ref.split('.'))
    return d['situations'][si]['sentences'][i]


def old_en(ref):
    return at(BASE, ref)['en']


for r, k in KPDATA.items():           # kpdata의 옛 값 = 지금 base
    o = k['old']
    if isinstance(o, dict):
        assert all(at(BASE, r)[f] == v for f, v in o.items()), (r, o)
    else:
        assert o in (at(BASE, r)['en'], at(BASE, r)['chunks']), (r, o)
    assert old_en(r) in KPS, r
KP = {old_en(r): KPDATA[r]['en'] for r in EN19}
assert len(KP) == 19 and all(o != n for o, n in KP.items())


def blank_pos(s):
    return [o['en'] for o in s['blank']['options']].index(s['blank']['answer'])


def nuance_pos(n):
    if n['kind'] == 'slider':
        return n['answerAt']
    if n['kind'] == 'swap':
        return n['options'].index(n['answer'])
    return tuple(i for i, sc in enumerate(n['scenes']) if not sc['ok'])


def positions(d):
    return (collections.Counter(blank_pos(se) for s in d['situations'] for se in s['sentences']),
            collections.Counter((n['kind'], nuance_pos(n)) for s in d['situations'] for n in s['nuance']))


BASE_POS, BASE_NU = positions(doc)
assert BASE_POS == collections.Counter({0: 26, 1: 26, 2: 27, 3: 26}), BASE_POS


def klen(s):
    return len(re.sub(r'\s', '', s))


def blank_of(options):
    """'*'가 붙은 것이 정답 — 적은 칸 순서 그대로."""
    ans = [o[1:] for o in options if o.startswith('*')]
    opts = [o.lstrip('*') for o in options]
    assert len(ans) == 1 and len(opts) == 4 == len({o.lower() for o in opts}), options
    return {'answer': ans[0], 'options': [{'en': o} for o in opts]}


# 모양 단서 표지 — 검토 B 통계(_reviewB_or-anaphylaxis_stats.py)의 MARK·GE·rieul과 같은 식
MARK_RE = {'~면': r'[가-힣]면(?=[\s,.?!]|$)', '~ㄹ 때': r'[가-힣] ?때(?=[\s,.?!]|에|는|도|마다|$)|땐', '~고 나서': r'고 나(서|면)',
           '~ㄴ 뒤': r'[가-힣] 뒤(?=[\s,에의엔]|$)', '전에': r'전에', '~려고': r'려고', '~ㄹ수록': r'수록', '~는데': r'는데',
           '안 ~': r'(?<![가-힣])안 ', '거의': r'거의', '아직': r'아직', '도록': r'도록', '부터': r'[가-힣]부터', '앞서': r'앞서',
           '~도': r'[가-힣]도 (?=[가-힣])', '동안': r'동안',
           '~게(목적)': r'(?<!급)(하게|좋게|들리게|드러나게|보이게|참고하게|듣게|쉽게|올라오게) '}


def rieul(t):
    out = []
    w = re.sub(r'[,.?!]', '', t).split()
    for a, b in zip(w, w[1:]):
        if (ord(a[-1]) - 0xAC00) % 28 == 8 and not re.match(r'(수|때|것|만|거|땐)', b) \
                and a not in ('을', '를', '팔', '손', '줄', '월', '일') and not re.search(r'(를|을)$', a):
            out.append(a + ' ' + b)
        elif re.search(r'(을|를)$', a) and len(a) >= 2 and a[:-1] in ('볼', '있', '없', '찾', '읽', '적', '받'):
            out.append(a + ' ' + b)
    return out


def marks(d, field):
    c = collections.Counter({m: 0 for m in list(MARK_RE) + ['ㄹ+명사']})
    for s in d['situations']:
        for se in s['sentences']:
            for t in ([se['ko']] if field == 'ko' else se['distractorsKo']):
                for m, r in MARK_RE.items():
                    c[m] += bool(re.search(r, t))
                c['ㄹ+명사'] += bool(rieul(t))
    return c


def ending(x):
    x = x.rstrip('.?! ')
    for a, b in (('시다', '청유'), ('세요', '하세요'), ('게요', '할게요'), ('까요', '할까요')):
        if x.endswith(a):
            return b
    return '해요' if x.endswith('요') else x[-2:]


def wrong_with(chunks, slot, decoy):
    assert slot in chunks, (slot, chunks)
    return join_chunks([decoy if c == slot else c for c in chunks])


def check_new(ref, s, pos, slot):
    si = int(ref.split('.')[0])
    a = s['blank']['answer']
    assert V.count_word_occurrences(s['en'], a) == 1, (s['en'], a)
    assert blank_pos(s) == pos, (ref, blank_pos(s), pos)                          # 빈칸 정답 칸은 base 자리
    assert any(V.count_word_occurrences(c, a) == 1 for c in s['chunks']), (a, s['chunks'])
    assert s['decoy'] not in s['chunks'] and s['decoy'] not in s['en'], s['decoy']
    assert (s['decoy'][:1] if s['decoy'][:1] in ',—' else '') == (slot[:1] if slot[:1] in ',—' else ''), (slot, s['decoy'])
    assert len(s['distractorsKo']) == 2 == len(set(s['distractorsKo'])) and s['ko'] not in s['distractorsKo']
    for x in s['distractorsKo']:
        assert not V.length_tell(s['ko'], x), (ref, klen(s['ko']), x, klen(x))    # V20
        assert ending(x) == ending(s['ko']), (ref, x, s['ko'])                    # 어미·격식은 정답과 같게
        assert x.endswith('?') == s['ko'].endswith('?'), (ref, x)
        assert not re.search('답니다|랍니다|려고|정맥로|압력백', x), x
        if si in ANES:
            assert not re.search('마취과|마취 ?의사|마취간호사', x), x
    assert min(klen(x) for x in s['distractorsKo']) <= klen(s['ko']), (ref, '오답 하나는 정답 길이 이하')
    assert len(s['tag']) <= 10 and s['icon'] in V.NB_ICONS, (s['tag'], s['icon'])
    assert s['ko'] not in s['why'] and '정맥로' not in s['why'], s['why']
    assert V.meaningful_chunks(s['chunks']) >= V.min_chunks_for(s['en']), s['chunks']
    assert not V.dangling_chunks(s['chunks']) and V.assembles_to(s['chunks'], s['en']), s['chunks']
    for w in s['words']:
        assert V.word_appears(s['en'], word(doc, w)['en']), (w, s['en'])
    READ.append((ref, s, wrong_with(s['chunks'], slot, s['decoy'])))


V44 = ('en', 'ko', 'chunks', 'words', 'goal')
DONE = set()


def newkp(ref, reason, slot, **f):
    """kpdata의 새 en·chunks·ko에 나머지 필드를 붙여 문장 하나를 바꾼다. blank는 '*정답'이 든 네 칸."""
    k = KPDATA[ref]
    assert k['kind'] == 'en' and ref not in DONE
    DONE.add(ref)
    si, i = map(int, ref.split('.'))
    old = at(BASE, ref)
    need = {'tag', 'icon', 'why', 'decoy', 'distractorsKo', 'blank', 'words'}
    assert need <= set(f) <= need | {'goal'}, set(f) ^ need
    assert set(k.get('wordsGone') or []) == set(old['words']) - set(f['words']), (ref, k.get('wordsGone'))
    new = {'en': k['en'], 'ko': k['ko'], 'chunks': list(k['chunks']), **f, 'blank': blank_of(f['blank'])}
    assert not set(new['distractorsKo']) & set(old['distractorsKo']) or ref == '13.2', ref  # 옛 오답을 옮기지 않는다
    fields = [x for x in V44 if x in new and new[x] != old[x]]
    s = replace(doc, CH, si, TT[si], i, old['en'], new, fields, reason)
    check_new(ref, s, blank_pos(old), slot)


# ── 1. keyPhrase 문장 교체 19 ───────────────────────────────────────

newkp('1.1', '수술실에서 라텍스는 이제 흔한 원인이 아니어서 덜 흔하지만 여전히 위험하다는 말로',
      'a less common cause',
      words=['w-latex', 'w-common', 'w-cause'], tag='라텍스 주의', icon='shield',
      why='a less common cause now로 예전보다 줄었다고 말하고, but still a risk를 붙여 그래도 조심해야 한다고 전해요.',
      decoy='a less common color',
      distractorsKo=['라텍스는 이제 덜 쓰지만 이 방에는 조금 남아 있어요.', '라텍스에 대한 반응은 환자에게 미리 물어 두었어요.'],
      blank=['shift', 'heartbeat', 'appointment', '*cause'])

newkp('5.0', '「if needed」가 필요해진 뒤에 준비하라는 말로 들려 미리 갖춰 두라는 in case로',
      'we need it',
      words=['w-set', 'w-percent', 'w-oxygen', 'w-need'], tag='산소 대비', icon='gear',
      why="in case는 '혹시 모르니 미리'라는 뜻이라, 필요해진 뒤가 아니라 지금 갖춰 두자는 말이에요.",
      decoy='we fold it',
      distractorsKo=['혹시 모르니 마취기 옆 통로를 넓게 비워 두세요.', '벽 산소 배관이 단단히 연결됐는지 손으로 점검하세요.'],
      blank=['suture', '*need', 'drape', 'staple'])

newkp('6.1', '수액을 여는 일은 마취 제공자가 정해 제안이 아니라 질문으로, 집도의에게는 내가 알린다고',
      'to open the fluids',
      words=['w-tell', 'w-surgeon', 'w-open', 'w-fluid'], tag='대응 제안', icon='run',
      why="I'll tell로 내가 할 일은 바로 맡고, want me to…?로 수액을 열지는 마취간호사에게 물어요.",
      decoy='to open the mail',
      distractorsKo=['집도의에게는 제가 알렸어요. 수액은 얼마나 열까요?', '집도의도 들었어요. 수액 백을 새로 걸까요?'],
      blank=['*surgeon', 'scalpel', 'footrest', 'forceps'])

newkp('8.1', '「the line」은 정맥 라인을 빼라는 말로 들려 바꿀 것이 수액 세트(IV tubing)임을 밝힘; −w-line',
      'the IV tubing',
      words=['w-clamp', 'w-antibiotic', 'w-swap'], tag='세트 교체', icon='redo',
      why='Clamp와 swap을 순서대로 말해 먼저 막고 그다음 바꾸게 해요. 바꾸는 것은 약이 남아 있는 수액 세트이고, 정맥 라인은 그대로 둬요.',
      decoy='the gown',
      distractorsKo=['잠근 항생제의 이름을 소리 내어 읽으세요.', '교체한 세트에 새 수액을 흘려보내세요.'],
      blank=['sponge', '*tubing', 'blanket', 'stool'])

newkp('9.1', '상대가 마취과 의사라 지시가 아니라 내가 하는 일을 알리는 말로',
      'the dose and time',
      words=['w-stop', 'w-infusion', 'w-note', 'w-dose'], tag='중단·기록', icon='pencil',
      why="I'm stopping을 먼저 두고 noting을 뒤에 두어 기록 때문에 중단이 밀리지 않게 해요. 진행형이라 지금 하고 있다는 보고로 들려요.",
      decoy='the ceiling color',
      distractorsKo=['주입을 멈추고 백에 적힌 약 이름을 크게 읽을게요.', '주입을 멈추고 항생제 백을 보관해 둘게요.'],
      blank=['footrest', '*infusion', 'dressing', 'armrest'])

newkp('9.2', '대응 경로를 시작할지는 의사가 정해 제안이 아니라 질문으로',
      'the anaphylaxis pathway',
      words=['w-start', 'w-anaphylaxis', 'w-pathway'], tag='대응 질문', icon='run',
      why='pathway는 아나필락시스 때 할 일을 순서대로 정해 둔 절차를 가리켜요. 시작할지는 의사가 정하니 Should we…?로 물어요.',
      decoy='the anaphylaxis poster',
      distractorsKo=['대응 경로의 첫 단계를 제가 읽을까요?', '대응 경로를 시작한 시각도 적을까요?'],
      blank=['*pathway', 'blanket', 'armrest', 'laundry'])

newkp('12.1', '저혈압만으로는 3등급이 아니어서 severe를 넣음(검토 A §5-4의 교체 단계 why)',
      'severe hypotension',
      words=['w-hypotension', 'w-grade'], tag='등급 판단', icon='monitor',
      why='so this is로 소견에서 등급으로 넘어가요. severe가 붙어서 3등급이고, 심하지 않은 저혈압은 2등급이에요. 등급 체계마다 경계는 조금 달라요.',
      decoy='new dentures',
      distractorsKo=['심한 저혈압이 있으니 혈압을 계속 재고 있어요.', '등급마다 대표 소견이 카드에 나와요.'],
      blank=['footwear', 'furniture', '*hypotension', 'signage'])

newkp('13.2', '「pressure lines」는 동맥압 라인으로 들려 가압백(pressure bags)으로; −w-line',
      'pressure bags ready',
      words=['w-squeeze', 'w-bag', 'w-pressure', 'w-ready'], tag='가압 준비', icon='gear',
      why='Squeeze처럼 몸으로 하는 동사를 쓰면 지금 손을 대라는 뜻이 분명해요. pressure bag은 수액 백을 감싸 눌러 빨리 들어가게 하는 가압백이에요.',
      decoy='pressure cookers ready',
      distractorsKo=['짜는 백에 공기가 드는지 살피세요.', '백을 짜고 빈 백은 모아 두세요.'],
      blank=['Iron', '*Squeeze', 'Braid', 'Mail'])

newkp('15.0', '쇼크 선언은 마취과가 하고 간호사는 동료에게 전함; +w-anesthesia',
      "it's anaphylactic shock",
      words=['w-anesthesia', 'w-anaphylactic', 'w-shock', 'w-epi', 'w-draw'], tag='쇼크 전달', icon='siren',
      why='Anesthesia says로 쇼크라는 판단이 마취과에서 나왔다고 밝혀요. get the epi drawn은 짧아서 할 일이 바로 들리고, 언제 얼마나 넣을지는 마취과가 정해요.',
      decoy="it's an allergy poster",
      distractorsKo=['마취과에서 아나필락시스 쇼크라고 해요. 뽑은 용량을 되읽으세요.', '마취과가 쇼크라고 해요. 들어간 에피를 하나씩 세어 두세요.'],
      blank=['label', 'carpet', 'survey', '*shock'])

newkp('15.1', '산소를 올리는 일은 마취과가 하고 유발 요인 중단을 동료가 맡게; +w-anesthesia',
      'to 100 percent oxygen',
      words=['w-stop', 'w-trigger', 'w-anesthesia', 'w-percent', 'w-oxygen'], tag='유발 중단', icon='cross',
      why='while로 두 일이 동시에 간다고 말해요. 산소는 마취과가 올리고, 유발 요인을 끊는 일은 이쪽이 맡아요.',
      decoy='to 100 percent cotton',
      distractorsKo=['마취과가 100퍼센트 산소로 올리는 동안 중단한 약의 이름을 부르세요.', '유발 요인을 모두 중단했다고 마취과에 또렷한 소리로 알리세요.'],
      blank=['cotton', 'silk', 'wool', '*oxygen'])

newkp('16.0', '에피를 넣는 사람은 마취간호사이고 학습자는 기록을 맡음; +w-tell',
      'the dose and time',
      words=['w-tell', 'w-push', 'w-epi', 'w-note', 'w-dose'], tag='투여·기록', icon='pill',
      why="Tell me when으로 넣는 순간을 알려 달라고 하고, I'll note로 적는 일은 내가 맡아요. 넣는 사람과 적는 사람을 나누면 기록이 빠질 일이 줄어요.",
      decoy='the chair and time',
      distractorsKo=['에피를 넣을 때 말해 주세요. 모두에게 다시 전할게요.', '용량과 시각은 적었어요. 맥박 변화를 이어서 부를게요.'],
      blank=['*dose', 'gown', 'bed', 'chair'])

newkp('16.1', '반복 투여는 마취 제공자가 정해 지시가 아니라 질문으로',
      "if she doesn't respond",
      words=['w-repeat', 'w-respond'], tag='반복 질문', icon='redo',
      why="if she doesn't respond로 반응이 없을 때라는 조건을 붙이고, Do you want…?로 반복할지는 에피를 넣는 사람에게 물어요.",
      decoy='if the printer jams',
      distractorsKo=['반응이 없으면 반복한다고 모두에게 말할까요?', '몇 번 반복했는지 제가 함께 세어 볼까요?'],
      blank=['sneeze', 'smile', 'snore', '*respond'])

newkp('16.2', '되읽는 사람은 학습자라 지시가 아니라 내가 하겠다는 말로; goal은 새 목표 1(복창·기록)',
      "so we're closed-loop",
      words=['w-read', 'w-dose', 'w-back', 'w-closedloop'], goal=1, tag='복창 확인', icon='speech',
      why='read back은 들은 말을 그대로 되말해 맞춰 보는 일이에요. 되읽은 용량에 맞다는 답까지 들어야 closed-loop가 돼요.',
      decoy="so we're double-gloved",
      distractorsKo=['제가 되읽는 사이 주변을 조용히 시킬게요.', '폐쇄루프가 되도록 제 목소리를 키울게요.'],
      blank=['sideways', 'upstairs', '*back', 'east'])

newkp('17.2', '기도는 마취과가 맡으므로 「누군가」를 빼고 맡는 쪽을 밝힘; +w-anesthesia',
      'owns the airway',
      words=['w-assign', 'w-role', 'w-anesthesia', 'w-own', 'w-airway'], tag='역할 배정', icon='me',
      why='anesthesia owns the airway로 맡을 일과 맡는 쪽을 함께 정해 줘요. 역할을 나누는 중이라도 압박할 때가 되면 바로 시작해요.',
      decoy='owns the elevator',
      distractorsKo=['역할을 다 나눴어요. 기록하는 사람이 시간을 재요.', '맡은 대로 움직입시다. 약은 마취과가 줘요.'],
      blank=['calendar', 'hallway', '*airway', 'wallpaper'])

newkp('18.2', '「if we can\'t」는 안 된 뒤에 준비하라는 말로 들려 미리 갖춰 두라는 in case로',
      "we can't intubate",
      words=['w-ready', 'w-surgical', 'w-airway', 'w-intubate'], tag='대비 요청', icon='scalpel',
      why="in case we can't intubate로 삽관이 안 된 뒤가 아니라 지금 갖춰 두라는 뜻을 전해요. 외과적 기도를 쓸지는 의사들이 정해요.",
      decoy="we can't park",
      distractorsKo=['준비한 외과적 기도 세트를 마취과 쪽으로 옮기세요.', '삽관 실패에 대비한 준비가 끝났다고 마취과에 알리세요.'],
      blank=['musical', 'visual', 'verbal', '*surgical'])

newkp('19.0', '승압제는 마취과 의사가 정해 필요하다는 말이 아니라 어느 것인지 묻는 말로; −w-need',
      "If she's refractory",
      words=['w-refractory', 'w-epi', 'w-norepi', 'w-drip'], tag='승압제 질문', icon='chartup',
      why='refractory는 앞선 치료에 잘 반응하지 않는다는 뜻을 한 낱말로 전해요. 두 약을 나란히 대고 어느 것을 쓸지는 의사에게 물어요.',
      decoy="If she's hungry",
      distractorsKo=['점적을 시작했다고 집도의에게도 제가 전할까요?', '난치성이라 점적을 고르셨다고 차트에 적을까요?'],
      blank=['*refractory', 'portable', 'alphabetical', 'varnished'])

newkp('19.1', '글루카곤을 쓸지는 의사가 정해 지시가 아니라 질문으로',
      "if she's on beta blockers",
      words=['w-consider', 'w-glucagon', 'w-betablocker'], tag='고려 질문', icon='bulb',
      why="if she's on beta blockers로 왜 이 약을 떠올렸는지 까닭을 함께 말해요. 쓸지는 의사가 정하니 Should we…?로 물어요.",
      decoy="if she's on vacation",
      distractorsKo=['베타차단제 때문에 글루카곤을 썼다고 중환자실에 전할까요?', '넣으신 글루카곤의 용량을 그대로 되읽을까요?'],
      blank=['*beta', 'sun', 'road', 'door'])

newkp('19.2', '상대가 마취과 의사라 지시가 아니라 수액은 내가 맡겠다는 말로',
      'alongside the pressor',
      words=['w-fluid', 'w-run', 'w-alongside', 'w-pressor'], tag='병행 유지', icon='run',
      why="alongside로 하나를 다른 것으로 바꾸는 게 아니라 함께 간다는 뜻을 전해요. I'll keep으로 수액은 내가 맡아 이어 간다고 알려요.",
      decoy='alongside the parade',
      distractorsKo=['승압제를 쓰는 사이 들어간 수액량을 제가 셀게요.', '승압제를 쓰는 사이 맥박과 산소 포화도를 부를게요.'],
      blank=['brochure', 'melody', 'stairwell', '*pressor'])

newkp('20.1', '기도는 마취과가 지키고 동료는 점적을 맡게; +w-anesthesia',
      'keeps the airway secured',
      words=['w-drip', 'w-run', 'w-anesthesia', 'w-airway', 'w-secure'], tag='유지 당부', icon='lock',
      why='while로 두 일이 나란히 이어진다고 말해요. 기도는 마취과가 지키고, 동료는 점적이 끊기지 않게 봐요.',
      decoy='sings a lullaby',
      distractorsKo=['마취과가 기도를 지키는 사이 점적 펌프의 속도를 읽으세요.', '지속 점적이 걸린 폴대를 침상에 고정하세요.'],
      blank=['*running', 'knitted', 'upholstered', 'alphabetized'])

assert DONE == set(EN19), set(EN19) - DONE

# ── 2. keyPhrase chunks 다시 자르기 12 (en 그대로, kpdata 값) ─────────────────


def recut(ref, slot, decoy=None, why=''):
    k = KPDATA[ref]
    assert k['kind'] == 'chunks' and ref not in DONE
    DONE.add(ref)
    s, si, i = at(doc, ref), *map(int, ref.split('.'))
    old, new = list(s['chunks']), list(k['chunks'])
    assert s['en'] == k['en'] and s['en'] in KPS and s['en'] not in KP
    assert join_chunks(old) == s['en'] == join_chunks(new) and old != new
    s['chunks'] = new
    note = ''
    if decoy:
        NOTE.append(f"재절단 {ref} decoy {s['decoy']!r} → {decoy!r}: {why}")
        note = f"; decoy를 새 조각 자리 모양으로({decoy})"
        s['decoy'] = decoy
    CH.append({'kind': 'sentence', 'situation': TT[si], 'index': i, 'fields': ['chunks'],
               'why': f"keyPhrase chunks가 구 경계를 끊음({' / '.join(old[:-1])}) → {' / '.join(new[:-1])} — 문장은 그대로{note}"})
    assert s['decoy'] not in new and s['decoy'] not in s['en']
    assert V.meaningful_chunks(new) >= V.min_chunks_for(s['en']) and not V.dangling_chunks(new) and V.assembles_to(new, s['en'])
    assert any(V.count_word_occurrences(c, s['blank']['answer']) == 1 for c in new)
    READ.append((ref + ' 재절단', s, ' // '.join(wrong_with(new, c, s['decoy']) for c in new[:-1])))


recut('2.0', 'if we need it fast')
recut('2.2', 'right outside the door')
recut('3.2', 'us time')
recut('4.1', 'the drapes are hiding')
recut('5.1', 'are ready')
recut('6.0', "and heart rate's climbing", "and the table's rising", '새 조각이 서술어까지 묶여 옛 값은 문장이 깨짐(검토 B)')
recut('7.0', 'and rising airway pressures', 'and rising table height', '새 조각이 and로 시작함(검토 B)')
recut('7.1', 'to ventilate her')
recut('8.0', 'we just started')
recut('14.2', 'at the bedside')
recut('17.1', 'the defibrillator pads')
recut('18.0', 'is edematous', 'is sterile', '새 조각이 is를 포함함(검토 B)')
assert DONE == set(KPDATA)

# ── 3. 용어와 seed 대조 정리 ─────────────────────────────────────────


def term(si, i, fields, why):
    CH.append({'kind': 'sentence', 'situation': TT[si], 'index': i, 'fields': fields, 'why': why})


def edit(where, box, key, old, new, why):
    assert box[key] == old, (where, box[key])
    box[key] = new
    NOTE.append(f'{where}: {old!r} → {new!r} — {why}')




s41 = at(doc, '4.1')
edit('4.1 오답2', s41['distractorsKo'], 1, '수술포를 들어도 되는지 물어보세요.', '확인한 부위는 수술포로 도로 덮으세요.',
     '4.1 why(들추기 전에 스크럽 간호사와 맞춘다)와 order 4 줄 2(스크럽 간호사에게 들어 달라고 한다)가 가르치는 행동이라 정답이 둘로 읽힘')
term(4, 1, ['distractorsKo'], '오답2가 같은 문장 why와 order 줄 2가 가르치는 행동(들기 전에 묻기)과 같아 뒤 단계로 바꿈')
IV = '정맥로 → 정맥 라인(IV 카드의 ko)'
s80, s83, o8, o13 = at(doc, '8.0'), at(doc, '8.3'), doc['situations'][8]['order'], doc['situations'][13]['order']
edit('8.0 why', s80, 'why', s80['why'], s80['why'].replace('정맥로는', '정맥 라인은'), IV)
edit('8.0 오답1', s80['distractorsKo'], 0, '중단해도 정맥로는 빼지 마세요.', '멈춰도 정맥 라인은 빼지 마세요.', IV + '; 그대로 바꾸면 오답 둘이 모두 정답보다 길어져 「중단해도」를 「멈춰도」로 줄임')
edit('8.3 why', s83, 'why', s83['why'], s83['why'].replace('정맥로까지', '정맥 라인까지'), IV)
edit('order 8 why', o8, 'why', o8['why'], o8['why'].replace('정맥로는', '정맥 라인은'), IV)
edit('order 8 줄 2 ko', o8['lines'][1], 'ko', o8['lines'][1]['ko'], o8['lines'][1]['ko'].replace('정맥로는', '정맥 라인은'), IV)
edit('order 13 줄 2 ko', o13['lines'][1], 'ko', '이제 둘 다 흐르니 압력백을 씌워 주세요.', '이제 둘 다 흐르니 가압백을 씌워 주세요.', '새 13.2 ko의 「가압백」')
sq = word(doc, 'w-squeeze')
edit('w-squeeze cue', sq, 'cue', '손이나 압박 주머니로 눌러 빨리 들어가게 할 때', '손이나 가압백으로 눌러 빨리 들어가게 할 때', 'pressure bag은 「가압백」')
CH.append({'kind': 'word', 'id': 'w-squeeze', 'fields': ['cue'], 'why': 'cue의 「압박 주머니」 → 「가압백」'})
term(8, 0, ['why', 'distractorsKo'], '용어 「정맥로」 → 「정맥 라인」(why·오답1, 같은 상황 order의 why·줄 2도)')
term(8, 3, ['why'], '용어 「정맥로」 → 「정맥 라인」')
term(13, 2, [], '같은 상황 order 줄 2의 「압력백」 → 「가압백」')

# ── 4. 전체 확인 ────────────────────────────────────────────────
check(doc, list(KP))
raw = yaml.safe_dump(doc, allow_unicode=True, width=10000)
for bad in ('정맥로', '압력백', '압박 주머니', '압력 라인', '누군가는 기도', '한 약을 고려하세요'):
    assert bad not in raw, bad
ens = [se['en'] for s in doc['situations'] for se in s['sentences']]
assert all(ens.count(KP.get(k, k)) == 1 for k in KPS)
for si, s in enumerate(doc['situations']):
    ws = {w for se in s['sentences'] for w in se['words']}
    assert len(ws) >= 8, (si, len(ws))                                     # V3
    for n in s['nuance']:
        assert set(n['words']) <= ws, (si, n['kind'], n['words'])          # V15
    kos = {se['ko'] for se in s['sentences']} | {l['ko'] for l in s['order']['lines']}
    for se in s['sentences']:
        assert not kos & set(se['distractorsKo']), (si, se['en'])          # 이웃 정답·order 줄이 오답이 되지 않음
pos, nu = positions(doc)
assert (pos, nu) == (BASE_POS, BASE_NU), (pos, nu)
for w in doc['words']:                                                     # 예문은 그 단어가 든 문장이고 뜻도 그 문장의 ko
    if w['example'] in ens:
        se, = [se for s in doc['situations'] for se in s['sentences'] if se['en'] == w['example']]
        assert w['id'] in se['words'] and w['exKo'] == se['ko'], (w['id'], w['exKo'], se['ko'])
# 검토 A §5-4·§5-5의 조건 — 17·4·15
w170 = at(doc, '17.0')['why']
assert at(doc, '17.0')['en'] == 'Pulse is fading, prep for compressions.' and '맥박이 있어도' in w170 and '50 아래' in w170 and '바로 압박' in w170
assert '피부가 깨끗해도 아나필락시스일 수 있' in at(doc, '4.2')['why'] and '쇼크라는 말을 들은 순간' in at(doc, '15.2')['why']
L = lambda si, j: doc['situations'][si]['order']['lines'][j]
assert 'under fifty, so start compressions now' in L(17, 3)['en'] and '지금 압박을 시작' in L(17, 3)['ko']
assert "clear skin doesn't rule it out" in L(4, 0)['en'] and '안심할 수는 없' in L(4, 0)['ko']
assert 'please call for help right now' in L(15, 0)['en']
assert at(doc, '17.3') == at(BASE, '17.3') and doc['situations'][12]['order'] == BASE['situations'][12]['order']


def bad_values(x, path=''):
    out = []
    if isinstance(x, dict):
        for k, v in x.items():
            out += bad_values(v, f'{path}.{k}')
    elif isinstance(x, list):
        for i, v in enumerate(x):
            if isinstance(v, bool) or v in ('True', 'False'):
                out.append(f'{path}[{i}]={v!r}')
            out += bad_values(v, f'{path}[{i}]')
    elif isinstance(x, bool) and not path.endswith('.ok'):
        out.append(f'{path}={x!r}')
    return out


assert bad_values(doc) == [], bad_values(doc)


def ko_only(d):
    c = collections.Counter()
    for s in d['situations']:
        for se in s['sentences']:
            for dk in se['distractorsKo']:
                c.update(V._ko_stems(dk) - V._ko_stems(se['ko']))
    return c


kb, kn = ko_only(BASE), ko_only(doc)
over = {st: c for st, c in kn.items() if c > (7 if V._KO_QUESTION_OR_NUMBER.match(st) else 5)}
assert not over, over                                                      # W19
decoys = collections.Counter(se['decoy'].strip().lower() for s in doc['situations'] for se in s['sentences'])
bw = collections.Counter(o['en'].strip().lower() for s in doc['situations'] for se in s['sentences']
                         for o in se['blank']['options'] if o['en'] != se['blank']['answer'])
assert max(decoys.values()) <= 3 and max(bw.values()) <= 3, (decoys.most_common(3), bw.most_common(3))  # W18
assert not set(bw) & V.NEGATING_BLANKS                                                                 # W21
mb, mn = marks(BASE, 'dk'), marks(doc, 'dk')
assert all(mn[m] <= mb[m] for m in mb), {m: (mb[m], mn[m]) for m in mb if mn[m] > mb[m]}
hanzi = re.findall(r'[\u3040-\u30ff\u3400-\u9fff\u0400-\u04ff\u0600-\u06ff]', raw)
assert not hanzi, hanzi

# ── 5. changes 합치기 — 스냅숏에서 매번 다시 만든다 ───────────────────────────
PRE = io.open(P(f'_pre_changes-{T}.yaml'), encoding='utf-8').read()
assert MARK not in PRE
CD = yaml.safe_load(PRE)
key = lambda c: (c['kind'], c.get('situation'), c.get('index')) if c['kind'] == 'sentence' else (c['kind'], c.get('id'))
have = {}
for c in CD['changes']:
    assert key(c) not in have, key(c)
    have[key(c)] = c
mine = {}
for c in CH:                                                               # 이번 변경끼리 먼저 합친다
    m = mine.setdefault(key(c), {**{k: v for k, v in c.items() if k not in ('fields', 'why')}, 'fields': [], 'why': []})
    m['fields'] += [f for f in c['fields'] if f not in m['fields']]
    m['why'].append(c['why'])
merged = added = 0
for k, m in mine.items():
    text = f"{MARK}: {' / '.join(m['why'])}"
    if k in have:
        c = have[k]
        c['fields'] = c['fields'] + [f for f in m['fields'] if f not in c['fields']]
        c['why'] = f"{text} / 앞선 변경: {c['why']}"
        merged += 1
    else:
        CD['changes'].append({**m, 'why': text})
        added += 1
assert len({key(c) for c in CD['changes']}) == len(CD['changes'])

# ── 6. in-json — keyPhrases·seed. 지금 값은 옛 값이거나 새 값이어야 한다(다시 돌려도 같음) ──────
FIELDS = ('title', 'tagline', 'brief', 'goals', 'room', 'role', 'skills')
for x in SEED:                                                             # seed의 old = 정본(이미 적용됐으면 new)
    c = CANON[x['situation']]
    cur = c['persona'][x['field'].split('.')[1]] if x['field'].startswith('persona.') else c[x['field']]
    assert cur == x['old'], (x['situation'], x['field'], cur)
jraw = io.open(P(f'in-{T}.json'), encoding='utf-8').read()
JD = json.loads(jraw)
assert json.dumps(JD, ensure_ascii=False, indent=1) == jraw and len(JD['situations']) == 21
for si, js in enumerate(JD['situations']):
    assert 'persona' not in js
    want = [KP.get(k, k) for k in CANON[si]['keyPhrases']]
    assert js['keyPhrases'] in (CANON[si]['keyPhrases'], want), si
    js['keyPhrases'] = want
    new = {x['field']: x for x in SEED if x['situation'] == si}
    for k in FIELDS:
        if k in new:
            assert js[k] in (new[k]['old'], new[k]['new']), (si, k, js[k])
            js[k] = new[k]['new']
        elif k in js:
            assert js[k] == CANON[si][k], (si, k)

dump(doc, P(f'{T}.yaml'))
io.open(P(f'changes-{T}.yaml'), 'w', encoding='utf-8').write(yaml.safe_dump(CD, allow_unicode=True, sort_keys=False))
io.open(P(f'in-{T}.json'), 'w', encoding='utf-8').write(json.dumps(JD, ensure_ascii=False, indent=1))

# ── 7. 읽을 거리 ─────────────────────────────────────────────────
if '-v' in sys.argv:
    for ref, s, wrong in READ:
        print(f"\n[{ref}] {s['en']} | {s['ko']}  ({klen(s['ko'])}자) {s['tag']}·{s['icon']}")
        for x in s['distractorsKo']:
            print(f'    X {x}  ({klen(x)}자)')
        print(f"    decoy {s['decoy']!r}: {wrong}")
        for o in s['blank']['options']:
            print(f"    blank {'*' if o['en'] == s['blank']['answer'] else ' '} "
                  + re.sub(r'(?<![\w-])' + re.escape(s['blank']['answer']) + r'(?![\w-])', '[' + o['en'] + ']', s['en'], count=1))
print('\n'.join('  note: ' + n for n in NOTE))
print('  모양 표지 오답 칸(base → 지금):', {m: (mb[m], mn[m]) for m in mb if mb[m] or mn[m]})
kb2, kn2 = marks(BASE, 'ko'), marks(doc, 'ko')
print('  모양 표지 정답 ko(달라진 것):', {m: (kb2[m], kn2[m]) for m in kb2 if kb2[m] != kn2[m]})
print('  오답 전용 어간 5회 이상:', {k: v for k, v in kn.items() if v >= 5}, '· 4회:', sorted(k for k, v in kn.items() if v == 4))
print('  빈칸 오답 3회:', {k: v for k, v in bw.items() if v >= 3}, '· decoy 2회:', {k: v for k, v in decoys.items() if v >= 2})
print('  빈칸 정답 칸:', dict(sorted(pos.items())), '· 단어', len(doc['words']))
print(f"  changes: 이번 {len(CH)}건을 {len(mine)}항목으로 — 합침 {merged} · 새로 {added} · 전체 {len(CD['changes'])}"
      f"(문장 {sum(k[0] == 'sentence' for k in mine)} · 단어 {sum(k[0] == 'word' for k in mine)})")
print(f'{T}.yaml 저장')
