"""or-pacu-emergence — keyPhrase 9문장 교체 + keyPhrase chunks 다시 자르기 11문장 + seed(동료 15상황, 17 제목) 변경에 맞춘 정리
(2026-12-22 OR 묶음 15 결정 4~6, 중재자(자동) '권고대로').
base-or-pacu-emergence.yaml → or-pacu-emergence.yaml (+ in-or-pacu-emergence.json, changes 합치기).
근거: BRIEF.md 「or-pacu-emergence」, 요청서 prompts/batch15/owner-decisions.md, wip/icu-or-rest/or/fix-or-pacu-emergence-A.md §0·§3-2·§4-1·§5-4·§9.
오답·빈칸·decoy 판정은 fix-or-pacu-emergence-B.md 「판정 기준」·문장별 「피할 것」과 B2 「판정에 쓴 시험」. 새 en·chunks·ko는 kpdata에서 읽는다.
seed 파일과 정본은 읽기만 한다. changes는 첫 실행 전에 뜬 _pre_changes-or-pacu-emergence.yaml에서 매번 다시 만든다.
    python3 or/kp_or-pacu-emergence.py [-v] [--partial]   # --partial: 9문장을 다 쓰기 전에 중간 결과만 저장"""
import collections, io, json, os, re, sys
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

T = 'or-pacu-emergence'
PARTIAL = '--partial' in sys.argv
P = lambda name: os.path.join(HERE, name)
doc = load(P(f'base-{T}.yaml'))
BASE = load(P(f'base-{T}.yaml'))      # 비교용(고치지 않음)
CANON = [s for s in load(os.path.join(TOOLS, '..', 'nurse', 'topics', 'or.yaml')) if s.get('theme') == T]  # 정본 — 읽기만
KPDATA = {k['sentence']: k for k in load(P(f'kpdata-{T}.yaml'))}
SEED = load(P(f'seed-{T}.yaml'))      # 읽기만
EN9 = [r for r, k in KPDATA.items() if k['kind'] == 'en']
CH11 = [r for r, k in KPDATA.items() if k['kind'] == 'chunks']
assert len(EN9) == 9 and len(CH11) == 11 and len(KPDATA) == 20
assert len(CANON) == 21 and [s['title'] for s in CANON] == [s['title'] for s in doc['situations']]
TT = [s['title'] for s in CANON]
KPS = [k for s in CANON for k in s['keyPhrases']]
assert len(KPS) == 63 == len(set(KPS))
# 상황 제목 — (상황, 옛 제목, 새 제목). seed 파일에서 읽는다
TITLE, = [(x['situation'], x['old'], x['new']) for x in SEED if x['field'] == 'title']
assert TITLE == (17, '재삽관 필요 판단', '재삽관 대비') and TT[17] == TITLE[1]
CH, NOTE, READ = [], [], []


def at(d, ref):
    si, i = map(int, ref.split('.'))
    return d['situations'][si]['sentences'][i]


def old_en(ref):
    return at(BASE, ref)['en']


for r, k in KPDATA.items():           # kpdata의 옛 값 = 지금 base
    assert k['old'] in (at(BASE, r)['en'], at(BASE, r)['chunks']), (r, k['old'])
    assert old_en(r) in KPS, r
KP = {old_en(r): KPDATA[r]['en'] for r in EN9}
assert len(KP) == 9 and all(o != n for o, n in KP.items())


def blank_pos(s):
    return [o['en'] for o in s['blank']['options']].index(s['blank']['answer'])


def nuance_pos(n):
    if n['kind'] == 'slider':
        return n['answerAt']
    if n['kind'] == 'swap':
        return n['options'].index(n['answer'])
    if n['kind'] == 'pair':
        return -1
    return tuple(i for i, sc in enumerate(n['scenes']) if not sc['ok'])


def positions(d):
    return (collections.Counter(blank_pos(se) for s in d['situations'] for se in s['sentences']),
            collections.Counter((n['kind'], nuance_pos(n)) for s in d['situations'] for n in s['nuance']))


BASE_POS, BASE_NU = positions(doc)
assert BASE_POS == collections.Counter({0: 27, 1: 26, 2: 26, 3: 26}), BASE_POS


def klen(s):
    return len(re.sub(r'\s', '', s))


def blank_of(options):
    """'*'가 붙은 것이 정답 — 적은 칸 순서 그대로."""
    ans = [o[1:] for o in options if o.startswith('*')]
    opts = [o.lstrip('*') for o in options]
    assert len(ans) == 1 and len(opts) == 4 == len({o.lower() for o in opts}), options
    return {'answer': ans[0], 'options': [{'en': o} for o in opts]}


# 모양 단서 표지 — 검토 B 통계(_reviewB_or-pacu-emergence_stats.py)의 MARK·adn·end와 같은 식
MARK_RE = {'~면': r'(?<![려화])면(?!서|밀)', '~ㄹ 때': r'[가-힣] 때(?!문)', '~고 나서': r'고 나(서|면)', '~면서·~며': r'[가-힣](면서|며)(?=[ ,])',
           '~는 동안': r'동안', '~ㄴ 뒤': r'(?<!수술)(?<!혀가) 뒤(?!로 처)', '~기 전에': r'기 전에', '~려고': r'려고', '~ㄹ수록': r'수록',
           '~해도': r'[가-힣]+(아|어|해|려|러|워|써|봐)도(?= )', '~는데': r'는데', '안 ~': r'(?<![가-힣])안 [가-힣]', '거의': r'거의', '아직': r'아직',
           '관형절+부터': r'(은|는|ㄴ|인지)부터', '~게·~도록·~러': r'[가-힣]+(?:게|도록|러)(?= )'}


def adn(t):
    w, out = re.findall(r'[가-힣]+', t), []
    for x, y in zip(w, w[1:]):
        if (ord(x[-1]) - 0xAC00) % 28 == 8 and x not in ('잘', '늘', '말', '물', '올', '덜', '뭘', '걸', '제일', '수술', '퇴실', '오늘', '목요일') \
                and not re.match(r'(때|수|만|뿐|거|것|게|지|줄|듯|테)', y) and (x in ('부를', '누를', '들을') or not re.search(r'[을를]$', x)):
            out.append(x + ' ' + y)
    return out


def ending(x):
    for n, r in (('질문', r'\?$'), ('약속 ~게요', r'게요\.?$'), ('청유 ~시다', r'시다\.?$'), ('명령·부탁 ~세요', r'세요\.?$')):
        if re.search(r, x.strip()):
            return n
    return '평서'


def marks(d, field):
    c = collections.Counter({m: 0 for m in list(MARK_RE) + ['동사+ㄹ+명사']})
    for s in d['situations']:
        for se in s['sentences']:
            for t in ([se['ko']] if field == 'ko' else se['distractorsKo']):
                for m, r in MARK_RE.items():
                    c[m] += len(re.findall(r, t)) if '도록' in m else bool(re.search(r, t))
                c['동사+ㄹ+명사'] += len(adn(t))
    return c


def shapes(d):
    """(정답과 어미가 다른 오답 칸, 오답 둘 다 어미가 다른 문장, 명령 정답 + 평서 오답 칸)"""
    miss, both, cmd = [], [], []
    for si, s in enumerate(d['situations']):
        for j, x in enumerate(s['sentences']):
            bad = [i for i, t in enumerate(x['distractorsKo']) if ending(t) != ending(x['ko'])]
            miss += [f'{si}.{j}/{i + 1}' for i in bad]
            both += [f'{si}.{j}'] * (len(bad) == 2)
            cmd += [f'{si}.{j}/{i + 1}' for i in bad if ending(x['ko']) == '명령·부탁 ~세요' and ending(x['distractorsKo'][i]) == '평서']
    return miss, both, cmd


def wrong_with(chunks, slot, decoy):
    assert slot in chunks, (slot, chunks)
    return join_chunks([decoy if c == slot else c for c in chunks])


def check_new(ref, s, pos, slot):
    a = s['blank']['answer']
    assert V.count_word_occurrences(s['en'], a) == 1, (s['en'], a)
    assert blank_pos(s) == pos, (ref, blank_pos(s), pos)                          # 빈칸 정답 칸은 base 자리
    assert any(V.count_word_occurrences(c, a) == 1 for c in s['chunks']), (a, s['chunks'])
    assert s['decoy'] not in s['chunks'] and s['decoy'] not in s['en'], s['decoy']
    assert (s['decoy'][:1] if s['decoy'][:1] in ',—' else '') == (slot[:1] if slot[:1] in ',—' else ''), (slot, s['decoy'])
    assert len(s['distractorsKo']) == 2 == len(set(s['distractorsKo'])) and s['ko'] not in s['distractorsKo']
    for x in s['distractorsKo']:
        assert not V.length_tell(s['ko'], x), (ref, klen(s['ko']), x, klen(x))    # V20
        assert ending(x) == ending(s['ko']), (ref, x, s['ko'])                    # 어미는 정답과 같게
        assert not re.search('답니다|랍니다|려고|마취팀|코드 카트', x), x
    assert min(klen(x) for x in s['distractorsKo']) <= klen(s['ko']), (ref, '오답 하나는 정답 길이 이하')
    assert len(s['tag']) <= 10 and s['icon'] in V.NB_ICONS, (s['tag'], s['icon'])
    assert s['ko'] not in s['why'] and '마취팀' not in s['why'], s['why']
    assert V.meaningful_chunks(s['chunks']) >= V.min_chunks_for(s['en']), s['chunks']
    assert not V.dangling_chunks(s['chunks']) and V.assembles_to(s['chunks'], s['en']), s['chunks']
    for w in s['words']:
        assert V.word_appears(s['en'], word(doc, w)['en']), (w, s['en'])
    READ.append((ref, s))


V44 = ('en', 'ko', 'chunks', 'words', 'goal')
DONE = set()


def newkp(ref, reason, slot, **f):
    """kpdata의 새 en·chunks·ko에 나머지 필드를 붙여 문장 하나를 바꾼다. blank는 '*정답'이 든 네 칸, slot은 decoy가 노리는 조각."""
    k = KPDATA[ref]
    assert k['kind'] == 'en' and ref not in DONE
    DONE.add(ref)
    si, i = map(int, ref.split('.'))
    old = at(BASE, ref)
    need = {'tag', 'icon', 'why', 'decoy', 'distractorsKo', 'blank', 'words'}
    assert set(f) == need, set(f) ^ need
    assert set(k['wordsGone']) == set(old['words']) - set(f['words']), (ref, k['wordsGone'])
    assert not set(f['distractorsKo']) & set(old['distractorsKo']), ref           # 옛 오답을 옮기지 않는다
    new = {'en': k['en'], 'ko': k['ko'], 'chunks': list(k['chunks']), **f, 'blank': blank_of(f['blank'])}
    fields = [x for x in V44 if x in new and new[x] != old[x]]
    s = replace(doc, CH, si, TT[si], i, old['en'], new, fields, reason)
    check_new(ref, s, blank_pos(old), slot)


# ── 1. keyPhrase chunks 다시 자르기 11 (en 그대로, kpdata 값) ─────────────────


def recut(ref, decoy=None, why=''):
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
        note = f'; decoy {s["decoy"]} → {decoy}'
        s['decoy'] = decoy
    CH.append({'kind': 'sentence', 'situation': TT[si], 'index': i, 'fields': ['chunks'],
               'why': f"keyPhrase chunks가 구 경계를 끊음({' / '.join(old[:-1])}) → {' / '.join(new[:-1])} — 문장은 그대로{note}"})
    assert s['decoy'] not in new and s['decoy'] not in s['en']
    assert V.meaningful_chunks(new) >= V.min_chunks_for(s['en']) and not V.dangling_chunks(new) and V.assembles_to(new, s['en'])
    assert any(V.count_word_occurrences(c, s['blank']['answer']) == 1 for c in new)
    READ.append((ref + ' 재절단', s))


recut('1.2')
recut('2.1')
recut('4.2')
recut('5.0')
recut('5.1')
recut('7.1')
recut('8.1', 'as you fax it', '새 조각이 as you wake up 한 덩어리라 옛 값을 넣으면 「일어나 앉으면서 떨리는 건 흔해요」라는 자연스럽고 틀린 안심이 됨')
recut('9.0')
recut('14.2')
recut('15.2')
recut('16.2')

# ── 2. keyPhrase 문장 교체 9 ───────────────────────────────────────

newkp('2.2', '숨이 다 안 쉬어진다고 막 호소한 환자에게 확인 없이 괜찮다고 단정하던 말을 먼저 확인하겠다는 말로',
      'is fine',
      words=['w-breathe', 'w-fine'], tag='호흡 확인', icon='stetho',
      why='숨이 안 쉬어진다는 말에는 괜찮다고 하기 전에 먼저 확인하겠다고 답해요.',
      decoy='is scheduled',
      distractorsKo=['호흡이 답답하시니 제가 옆에 있을게요.', '호흡이 편하시게 침대를 세울게요.'],
      blank=['*fine', 'torn', 'signed', 'stapled'])

newkp('6.2', '「if」가 나빠진 다음에 준비한다는 말로 들려 미리 갖춰 둔다는 in case로',
      'in case it worsens',
      words=['w-naloxone', 'w-ready', 'w-worsen'], tag='길항제 대기', icon='pill',
      why='"in case"는 나빠지기 전에 갖춰 둔다는 말이에요. 쓸지와 용량은 오더나 프로토콜을 따르고, 마취과는 지금 불러요.',
      decoy='in case it snows',
      distractorsKo=['날록손을 준비하고 진통제 맞은 시각도 볼게요.', '악화될 수 있으니 백마스크를 곁에 둘게요.'],
      blank=['scrubs', 'unlocks', '*worsens', 'sterilizes'])

newkp('8.2', '떨림 약은 오더가 있어야 해서 약을 약속하던 말을 의사에게 여쭤보겠다는 말로',
      'about medication',
      words=['w-medication', 'w-help', 'w-settle'], tag='약 문의', icon='pill',
      why='떨림에 약을 쓸지는 오더를 따르는 일이라, 환자에게는 여쭤보겠다고 말해요. 몸을 데우고 체온을 재는 일이 먼저예요.',
      decoy='about the weather',
      distractorsKo=['떨림이 언제쯤 멎을지 의사 선생님께 여쭤볼게요.', '가라앉게 방 온도를 올려 달라고 부탁해 볼게요.'],
      blank=['sterilize', 'staple', '*settle', 'recline'])

newkp('9.2', '「if needed」가 필요해진 다음에 준비하라는 말로 들려 미리 준비하라는 in case로',
      'in case he needs it',
      words=['w-oral', 'w-airway', 'w-ready', 'w-need'], tag='기도기 준비', icon='gear',
      why='필요해지기 전에 손 닿는 곳에 두자는 말이에요. 구역반사가 있으면 넣지 않으니 반사부터 확인해요.',
      decoy='in case he sings it',
      distractorsKo=['도움이 필요할 수 있으니 제 옆에 있어 주세요.', '코를 골고 있으니 구강 기도기를 준비해 주세요.'],
      blank=['ostomy', 'ear', '*oral', 'eye'])

newkp('11.2', '심박수 48에 혈압도 낮은데 나아지는지 보고 알린다던 말을 지금 알린다는 말로(부서 이름도 마취과로)',
      "it doesn't improve",
      words=['w-notify', 'w-anesthesia', 'w-improve'], tag='마취과 알림', icon='pager',
      why='낮은 심박수와 혈압은 나아지는지 보고 나서가 아니라 지금 알려요.',
      decoy="it doesn't rhyme",
      distractorsKo=['어지럽다고 하시니 지금 마취과에 알릴게요.', '마취과에 알리고 옆에서 계속 지켜볼게요.'],
      blank=['print', 'ring', 'unlock', '*improve'])

newkp('16.0', '본 것 없이 진단을 단정하던 말을 I think로 짐작임을 밝히는 말로 — 새 tagline의 「무엇이 문제예요?」에 이어짐',
      "she's in laryngospasm",
      words=['w-laryngospasm', 'w-apply', 'w-positive'], tag='추정·양압', icon='siren',
      why='"I think"로 짐작임을 밝히고 할 일을 바로 말해요. 꼭 맞는 마스크로 산소를 주며 압을 걸고, 세게 짜지는 않아요.',
      decoy="she's in the brochure",
      distractorsKo=['후두경련 같아요 — 사람을 더 불러 주세요.', '포화도가 뚝 떨어져요 — 지금 양압을 걸어 주세요.'],
      blank=['packaging', 'documentation', 'handwriting', '*laryngospasm'])

newkp('18.0', '원인을 먼저 단정하던 말을 본 것(숨이 멈춤)을 먼저 말하는 말로',
      'after the opioids',
      words=['w-breathe', 'w-opioid', 'w-bag'], tag='호흡정지 환기', icon='siren',
      why='본 것("stopped breathing")을 먼저 말하고, 언제부터인지를 뒤에 붙여요.',
      decoy='after the bookshelf',
      distractorsKo=['마약성 진통제를 맞은 뒤 입술이 파래졌어요 — 지금 백을 짜 주세요.', '가끔 헐떡이는 숨만 겨우 나와요 — 지금 백을 짜 주세요.'],
      blank=['labels', 'staplers', '*opioids', 'drawers'])

newkp('18.1', '약을 먼저 말하고 간호사가 투여를 정하던 말을 호출 먼저, 날록손은 프로토콜대로 주는 말로',
      'the code team',
      words=['w-give', 'w-naloxone', 'w-call', 'w-code', 'w-team'], tag='코드·날록손', icon='pager',
      why='호출을 먼저 말해 약 때문에 도움이 늦어지지 않게 해요. 날록손은 오더나 프로토콜에 따라 줘요.',
      decoy='the dress code',
      distractorsKo=['코드팀을 부르고, 제세동기를 가져와 주세요.', '코드팀을 부르고, 맥박이 잡히는지 봐 주세요.'],
      blank=['linen', 'shelf', '*team', 'sink'])

newkp('20.1', '수액을 먼저 말하던 순서를 코드와 도움을 먼저 부르는 순서로(문장에 나오는 start도 태그)',
      ', and start fluids',
      words=['w-fluid', 'w-call', 'w-code', 'w-help', 'w-start'], tag='코드·수액', icon='pager',
      why='"call the code"는 병원 응급팀을 부르는 말이에요. 부르기를 먼저 말하고, 수액은 부르는 일과 동시에 오더나 프로토콜대로 시작해요.',
      decoy=', and the teapot',
      distractorsKo=['코드를 부르고, 도움을 요청하고, 제세동기를 가져오세요.', '코드를 부르고, 침대 옆을 비우고, 지금 수액을 시작하세요.'],
      blank=['curtains', 'visitors', '*fluids', 'shelves'])

if not PARTIAL:
    assert DONE == set(KPDATA), set(KPDATA) - DONE

# ── 3. seed·새 문장에 맞춘 정리 ────────────────────────────────────


def nuance(si, kind):
    n, = [n for n in sit(doc, si, TT[si])['nuance'] if n['kind'] == kind]
    return n


# 검토 A §4-1 N1 — 새 18.0에 w-breathe가 들어온 뒤에만 통과한다(V15)
sw18 = nuance(18, 'swap')
assert sw18['words'] == ['w-opioid'] and sw18['answer'] == 'He stopped breathing'
sw18['words'] = ['w-breathe']
NOTE.append("swap 18 words ['w-opioid'] → ['w-breathe'](검토 A N1)")

# 제목 17 — 옛 제목으로 하는 고침이 모두 끝난 뒤 바꾼다. order 17 ko는 옛 제목을 되풀이하지 않는다
s17 = sit(doc, *TITLE[:2])
assert TITLE[1] not in s17['order']['ko'], s17['order']['ko']
s17['title'] = TITLE[2]
CH.append({'kind': 'title', 'situation': TITLE[1], 'to': TITLE[2],
           'why': '재삽관을 정하는 것은 마취과의 몫이라 「판단」을 「대비」로(요청서 결정 5)'})

# ── 4. 전체 확인 ────────────────────────────────────────────────
raw = yaml.safe_dump(doc, allow_unicode=True, width=10000)
ens = [se['en'] for s in doc['situations'] for se in s['sentences']]
if not PARTIAL:
    check(doc, list(KP))
    for bad in ('마취팀', TITLE[1], '코드 카트', 'if it worsens', 'if needed', "if it doesn't"):
        assert bad not in raw, bad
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
assert (pos, nu) == (BASE_POS, BASE_NU), (pos, nu)                         # 빈칸·뉘앙스 정답 칸 분포 그대로
for w in doc['words']:                                                     # 예문은 그 단어가 든 문장이고 뜻도 그 문장의 ko
    if w['example'] in ens:
        se, = [se for s in doc['situations'] for se in s['sentences'] if se['en'] == w['example']]
        assert w['id'] in se['words'] and w['exKo'] == se['ko'], (w['id'], w['exKo'], se['ko'])
# 수정 단계가 넘긴 것 — 검사기는 잡지 못한다
EX15 = {'2.2': ['w-fine'], '6.2': ['w-naloxone', 'w-ready', 'w-worsen'], '8.2': ['w-medication', 'w-settle'], '9.2': ['w-oral', 'w-need'],
        '11.2': ['w-improve'], '16.0': ['w-laryngospasm', 'w-apply', 'w-positive'], '18.0': ['w-opioid', 'w-bag'], '20.1': ['w-fluid']}
assert sum(map(len, EX15.values())) == 15
if not PARTIAL:
    for ref, ids in EX15.items():
        for w in ids:
            assert (word(doc, w)['example'], word(doc, w)['exKo']) == (KPDATA[ref]['en'], KPDATA[ref]['ko']), (ref, w)
    assert word(doc, 'w-arrest')['example'] == at(doc, '18.3')['en'] == at(BASE, '18.3')['en']
    assert nuance(18, 'swap')['words'] == ['w-breathe'] and 'w-breathe' in at(doc, '18.0')['words']
    assert 'w-start' in at(doc, '20.1')['words']
    assert '구역반사' in at(doc, '9.2')['why'] and '프로토콜' in at(doc, '18.1')['why'] and '동시에' in at(doc, '20.1')['why']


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
assert all(mn[m] <= mb[m] for m in mb), {m: (mb[m], mn[m]) for m in mb if mn[m] > mb[m]}                # 모양 단서 표지가 늘지 않음
shb, shn = shapes(BASE), shapes(doc)
if not PARTIAL:
    assert shn[1] == [] and shn[2] == [], shn[1:]                          # 오답 둘 다 어미가 다른 문장 0, 명령 정답 + 평서 오답 0
hanzi = re.findall(r'[\u3040-\u30ff\u3400-\u9fff\u0400-\u04ff\u0600-\u06ff]', raw)
assert not hanzi, hanzi                                                    # 한국어 산문에 섞인 외국 글자

# ── 5. changes 합치기 — 스냅숏에서 매번 다시 만든다 ───────────────────────────
PRE = io.open(P(f'_pre_changes-{T}.yaml'), encoding='utf-8').read()
assert MARK not in PRE
CD = yaml.safe_load(PRE)
PRE_N = len(CD['changes'])


def key(c):
    return (c['kind'], c['situation'], c['index']) if c['kind'] == 'sentence' else (c['kind'], c.get('id') or c['situation'])


have = {}
for c in CD['changes']:
    assert key(c) not in have, key(c)
    have[key(c)] = c
mine = {}
for c in CH:                                                               # 이번 변경끼리 먼저 합친다
    m = mine.setdefault(key(c), {**{k: v for k, v in c.items() if k not in ('fields', 'why')}, 'fields': [], 'why': []})
    m['fields'] += [f for f in c.get('fields', []) if f not in m['fields']]
    m['why'].append(c['why'])
merged = added = 0
for k, m in mine.items():
    if k[0] == 'title':
        del m['fields']
    text = f"{MARK}: {' / '.join(m['why'])}"
    if k in have:
        c = have[k]
        c['fields'] = c['fields'] + [f for f in m['fields'] if f not in c['fields']]
        c['why'] = f"{text} / 앞선 변경: {c['why']}"
        merged += 1
    else:
        CD['changes'].append({**m, 'why': text})
        added += 1
assert len({key(c) for c in CD['changes']}) == len(CD['changes']) == PRE_N + added

# ── 6. in-json — keyPhrases·seed. 지금 값은 옛 값이거나 새 값이어야 한다(다시 돌려도 같음) ──────
FIELDS = ('title', 'tagline', 'brief', 'goals', 'room', 'role', 'skills')
for x in SEED:                                                             # seed의 old = 정본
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
if not PARTIAL:
    io.open(P(f'changes-{T}.yaml'), 'w', encoding='utf-8').write(yaml.safe_dump(CD, allow_unicode=True, sort_keys=False))
    io.open(P(f'in-{T}.json'), 'w', encoding='utf-8').write(json.dumps(JD, ensure_ascii=False, indent=1))

# ── 7. 읽을 거리 ─────────────────────────────────────────────────
if '-v' in sys.argv:
    for ref, s in READ:
        si = int(ref.split('.')[0])
        print(f"\n[{ref}] {s['en']} | {s['ko']}  ({klen(s['ko'])}자) {s['tag']}·{s['icon']}")
        for x in s['distractorsKo']:
            print(f'    X {x}  ({klen(x)}자)')
        for c in s['chunks'][:-1]:
            print(f"    decoy @{c!r}: {wrong_with(s['chunks'], c, s['decoy'])}")
        for o in s['blank']['options']:
            print(f"    blank {'*' if o['en'] == s['blank']['answer'] else ' '} "
                  + re.sub(r'(?<![\w-])' + re.escape(s['blank']['answer']) + r'(?![\w-])', '[' + o['en'] + ']', s['en'], count=1))
        if '재절단' in ref:
            continue
        x = doc['situations'][si]                                          # 새 오답과 겹치면 안 되는 말
        print('    ── 이웃 ko:', ' / '.join(se['ko'] for se in x['sentences'] if se is not s))
        print('    ── 이웃 오답:', ' / '.join(d for se in x['sentences'] if se is not s for d in se['distractorsKo']))
        print('    ── order:', ' / '.join(l['ko'] for l in x['order']['lines']))
        print('    ── 뉘앙스:', ' / '.join(n.get('ko') or n.get('exKo') or '' for n in x['nuance'] if n['kind'] != 'context'))
        print('    ── tagline:', JD['situations'][si]['tagline'])
print('\n'.join('  note: ' + n for n in NOTE))
print('  모양 표지 오답 칸(base → 지금):', {m: (mb[m], mn[m]) for m in mb if mb[m] or mn[m]})
kb2, kn2 = marks(BASE, 'ko'), marks(doc, 'ko')
print('  모양 표지 정답 ko(달라진 것):', {m: (kb2[m], kn2[m]) for m in kb2 if kb2[m] != kn2[m]})
print('  정답과 어미가 다른 오답 칸:', len(shb[0]), '→', len(shn[0]), '· 둘 다 다른 문장:', shb[1], '→', shn[1], '· 명령 정답+평서 오답:', len(shb[2]), '→', len(shn[2]))
print('  오답 전용 어간 5회 이상:', {k: v for k, v in kn.items() if v >= 5}, '· 4회:', sorted(k for k, v in kn.items() if v == 4))
print('  빈칸 오답 3회:', len([v for v in bw.values() if v >= 3]), '· decoy 2회:', {k: v for k, v in decoys.items() if v >= 2})
print('  빈칸 정답 칸:', dict(sorted(pos.items())), '· 단어', len(doc['words']), '· 「마취팀」', raw.count('마취팀'))
print(f"  changes: 이번 {len(CH)}건을 {len(mine)}항목으로 — 합침 {merged} · 새로 {added} · 전체 {len(CD['changes'])}"
      f"(문장 {sum(k[0] == 'sentence' for k in mine)} · 단어 {sum(k[0] == 'word' for k in mine)} · 제목 {sum(k[0] == 'title' for k in mine)})")
print(f'{T}.yaml 저장' + (' (중간 저장 — changes·in-json은 그대로)' if PARTIAL else ''))
