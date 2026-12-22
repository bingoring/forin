import yaml, os
D = os.path.dirname(os.path.abspath(__file__))
T = 'or-anaphylaxis'
def load(n):
    with open(os.path.join(D, n), encoding='utf-8') as f:
        return yaml.safe_load(f)
base = load(f'base-{T}.yaml')
base_sits = load(f'base-{T}.yaml')['situations']

REMOVE = {
    'w-time': '공통 쉬운 단어(time)', 'w-room': '공통 쉬운 단어(room)', 'w-know': '공통 쉬운 단어(know)',
    'w-hour': '공통 쉬운 단어(hour)', 'w-minute': '공통 쉬운 단어(minute)', 'w-see': '공통 쉬운 단어(see)',
    'w-door': '간호사가 이미 아는 말', 'w-small': '간호사가 이미 아는 말', 'w-arm': '간호사가 이미 아는 말',
}
HEAD = {
    'w-draw': ({'ko': '뽑아 두다'}, '용어 지침: draw up은 뽑아 두다'),
    'w-bag': ({'ko': '백(주머니)'}, '환기 백·수액 백 — 가방이 아님'),
    'w-confirm': ({'ko': '재확인하다'}, 'w-check의 ko(확인하다)와 같아 가름'),
    'w-document': ({'ko': '차트에 기록하다'}, 'w-note의 ko(기록하다)와 같아 가름'),
    'w-react': ({'ko': '과민 반응을 일으키다'}, 'w-respond의 ko(반응하다)와 같아 가름'),
    'w-respond': ({'ko': '(치료에) 반응하다'}, 'w-react의 ko와 가름'),
    'w-set': ({'ko': '(장비를) 차려 두다'}, 'w-prep의 ko(준비하다)와 같아 가름'),
    'w-lead': ({'en': 'leading', 'ko': '주된', 'ipa': '/ˈliːdɪŋ/'}, '유일한 태그 문장이 a leading cause — 이끌다는 틀린 뜻'),
    'w-flush': ({'en': 'flushing', 'ipa': '/ˈflʌʃɪŋ/'}, '문장에서 쓰는 증상 이름은 flushing'),
    'w-call': ({'ko': '불러 알리다'}, '태그 문장 대부분이 call for help·call the code — 소리 내어 알리다는 좁음'),
    'w-difficult': ({'ko': '어려운'}, 'difficult airway의 뜻에 맞춤'),
    'w-surgical': ({'ko': '외과적인'}, 'surgical airway는 외과적 기도'),
    'w-anesthesia': ({'ko': '마취(과)'}, '태그 문장 call anesthesia는 마취과'),
}
EXKO = {'w-cart': '응급 카트는 문 바로 밖에 있어요.'}

add = {}
for i in range(1, 6):
    for k, v in load(f'add_{T}_A_words_{i}.yaml').items():
        assert k not in add, k
        add[k] = v
sent_ko = {x['en']: x['ko'] for s in base['situations'] for x in s['sentences']}
split = lambda s: [t.strip() for t in s.split(',')]

words, changes = [], []
for w in base['words']:
    wid = w['id']
    if wid in REMOVE:
        changes.append({'kind': 'word-remove', 'id': wid, 'why': REMOVE[wid] + ' — 어느 문장도 태그하지 않게 됨'})
        continue
    if wid in HEAD:
        upd, why = HEAD[wid]
        upd = {k: v for k, v in upd.items() if w.get(k) != v}
        w.update(upd)
        changes.append({'kind': 'word', 'id': wid, 'fields': list(upd), 'why': why})
    cue, tag, den, dko, chips, decoy = add.pop(wid)
    w['exKo'] = EXKO.get(wid) or sent_ko[w['example']]
    w['cue'], w['tag'] = cue, tag
    w['distractorsEn'], w['distractorsKo'] = split(den), split(dko)
    w['chips'] = [p.replace('|', '| ').split('| ') for p in chips.split(' ')]
    w['chips'] = [[f for f in p.split('|') if f] for p in chips.split(' ')]
    w['decoyChips'] = decoy.split(' ')
    words.append(w)
assert not add, list(add)

for s in base['situations']:
    for i, x in enumerate(s['sentences']):
        gone = [w for w in x['words'] if w in REMOVE]
        if gone:
            x['words'] = [w for w in x['words'] if w not in REMOVE]
            changes.append({'kind': 'sentence', 'situation': s['title'], 'index': i, 'fields': ['words'],
                            'why': ', '.join(gone) + ' 태그를 뺌(쉬운 단어)'})

nu = {}
for i in range(1, 5):
    nu.update(load(f'add_{T}_A_nuance_{i}.yaml'))
# (swap answer slot, context odd-scene slot)
POS = [(0,1),(1,2),(2,0),(1,0),(2,1),(0,2),(2,2),(0,1),(1,0),(2,1),(0,0),(1,2),(0,2),(2,0),(1,1),(1,2),(2,0),(0,1),(2,1),(0,0),(1,2)]
for n, s in enumerate(base['situations']):
    d, (sp, cp) = nu[n], POS[n]
    sl = {'kind': 'slider', **d['slider']}

    w = d['swap']
    ans, orig = w['options'][0], w['options'][1]
    notes = dict(zip(w['options'], w['notes']))
    opts = w['options'][1:]
    opts.insert(sp, ans)
    sw = {'kind': 'swap', 'words': w['words'], 'who': w['who'], 'icon': w['icon'],
          'before': [w['before'][0], orig, w['before'][1]], 'options': opts, 'answer': ans,
          'notes': {o: notes[o] for o in opts}, 'why': w['why'], 'ko': w['ko']}

    c = d['context']
    bad = [sc for sc in c['scenes'] if 'fix' in sc]
    good = [sc for sc in c['scenes'] if 'fix' not in sc]
    assert len(bad) == 1 and len(good) == 2, n
    scenes = good[:]
    scenes.insert(cp, bad[0])
    scenes = [{'who': sc['who'], 'icon': sc['icon'], 'en': sc['en'], 'ok': 'fix' not in sc,
               **({'fix': sc['fix']} if 'fix' in sc else {})} for sc in scenes]
    cx = {'kind': 'context', 'words': c['words'], 'word': c['word'], 'ko': c['ko'], 'scenes': scenes, 'why': c['why']}
    s['nuance'] = [sl, cx, sw]

base['words'] = words
with open(os.path.join(D, f'{T}.A.yaml'), 'w', encoding='utf-8') as f:
    yaml.safe_dump(base, f, allow_unicode=True, sort_keys=False, width=1000)
with open(os.path.join(D, f'changes-{T}.yaml'), 'w', encoding='utf-8') as f:
    yaml.safe_dump({'theme': T, 'changes': changes}, f, allow_unicode=True, sort_keys=False, width=1000)
print(len(words), len(changes))
