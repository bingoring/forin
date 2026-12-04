#!/usr/bin/env python3
"""or-surgical-fire A(단어·뉘앙스) 빌드 — base에 v45 필드·nuance를 얹고 결정 11 정리를 적용한다."""
import glob, os, sys, yaml
HERE = os.path.dirname(os.path.abspath(__file__))
T = 'or-surgical-fire'
os.chdir(HERE)
base = yaml.safe_load(open(f'base-{T}.yaml', encoding='utf-8'))
clean = yaml.safe_load(open(f'add_{T}_A_cleanup.yaml', encoding='utf-8'))
wdata = {}
for f in sorted(glob.glob(f'add_{T}_A_words_*.yaml')):
    wdata.update(yaml.safe_load(open(f, encoding='utf-8')))
ndata = {}
for f in sorted(glob.glob(f'add_{T}_A_nuance_*.yaml')):
    for it in yaml.safe_load(open(f, encoding='utf-8')):
        ndata[it['sit']] = it

# 정답 위치 일정 — (swap 정답 칸, context 어색한 장면 칸) ; slider 정답 칸은 데이터의 at
SCHED = {0:(1,2),1:(0,0),2:(2,1),3:(2,0),4:(1,2),5:(0,1),6:(1,1),7:(2,0),8:(0,2),9:(0,2),10:(2,1),
         11:(1,0),12:(0,2),13:(2,0),14:(1,1),15:(1,2),16:(0,1),17:(2,0),18:(0,1),19:(2,2),20:(1,0)}

removed = set(clean['remove'])
words = []
for w in base['words']:
    if w['id'] in removed:
        continue
    w = dict(w)
    if w['id'] in clean['ko']:
        w['ko'] = clean['ko'][w['id']][0]
    words.append(w)

# 문장 정리 + 예문 번역
sents_by_en = {}
changes_sent = []
sits = []
for si, s in enumerate(base['situations']):
    sentences = []
    for j, x in enumerate(s['sentences']):
        x = dict(x)
        old = list(x['words'])
        drop = set(clean['sentence_tag_drop'].get(f'{si}.{j}', []))
        x['words'] = [t for t in old if t not in removed and t not in drop]
        if x['words'] != old:
            changes_sent.append({'kind': 'sentence', 'situation': s['title'], 'index': j, 'fields': ['words'],
                                 'why': '쉬운 단어 태그 빼기: ' + ', '.join(t for t in old if t not in x['words'])})
        sents_by_en.setdefault(x['en'], x['ko'])
        sentences.append(x)
    sits.append({'title': s['title'], 'sentences': sentences})

def chips(spec):
    return [w.split('/') for w in spec.split(' ')]

out_words = []
for w in words:
    d = wdata[w['id']]
    n = dict(w)
    n['exKo'] = sents_by_en[w['example']]
    n['cue'] = d['cue']
    n['tag'] = d['tag']
    n['distractorsEn'] = d['dEn']
    n['distractorsKo'] = d['dKo']
    n['chips'] = chips(d['chips'])
    n['decoyChips'] = d['decoy']
    out_words.append(n)
assert set(wdata) == {w['id'] for w in words}, (set(wdata) ^ {w['id'] for w in words})

def place(items, pos):
    """items: [odd, ok1, ok2] 가 아니라 (odd, ok1, ok2) 순으로 받아 odd를 pos 칸에 둔다."""
    odd, ok1, ok2 = items
    seq = [ok1, ok2]
    seq.insert(pos, odd)
    return seq

for si, sit in enumerate(sits):
    d = ndata[si]
    sw_pos, cx_pos = SCHED[si]
    sl = d['slider']
    slider = {'kind': 'slider', 'words': sl['words'], 'cue': sl['cue'], 'scale': sl['scale'], 'answerAt': sl['at'],
              'why': sl['why'], 'example': sl['example'], 'exKo': sl['exKo']}
    c = d['context']
    sc = c['scenes']
    scenes = []
    for k, key in enumerate(['ok1', 'ok2', 'odd']):
        pass
    odd = dict(who=sc['odd']['who'], icon=sc['odd']['icon'], en=sc['odd']['en'], ok=False, fix=sc['odd']['fix'])
    ok1 = dict(who=sc['ok1']['who'], icon=sc['ok1']['icon'], en=sc['ok1']['en'], ok=True)
    ok2 = dict(who=sc['ok2']['who'], icon=sc['ok2']['icon'], en=sc['ok2']['en'], ok=True)
    context = {'kind': 'context', 'words': c['words'], 'word': c['word'], 'ko': c['ko'],
               'scenes': place((odd, ok1, ok2), cx_pos), 'why': c['why']}
    s = d['swap']
    o = s['opts']
    ans, orig, other = o['ans'], o['orig'], o['other']
    if si % 2 == 0:
        rest = [orig, other]
    else:
        rest = [other, orig]
    seq = list(rest)
    seq.insert(sw_pos, ans)
    assert s['before'][1] == orig[0], (si, s['before'][1], orig[0])
    swap = {'kind': 'swap', 'words': s['words'], 'who': s['who'], 'icon': s['icon'], 'before': s['before'],
            'options': [x[0] for x in seq], 'answer': ans[0], 'notes': {x[0]: x[1] for x in seq},
            'why': s['why'], 'ko': s['ko']}
    sit['nuance'] = [slider, context, swap]

doc = {'theme': T, 'words': out_words, 'situations': sits}
with open(f'{T}.A.yaml', 'w', encoding='utf-8') as f:
    yaml.safe_dump(doc, f, allow_unicode=True, sort_keys=False, width=100000)

ch = []
for wid, why in clean['remove'].items():
    ch.append({'kind': 'word-remove', 'id': wid, 'why': why})
for wid, (ko, why) in clean['ko'].items():
    ch.append({'kind': 'word', 'id': wid, 'fields': ['ko'], 'why': why})
ch += changes_sent
with open(f'changes-{T}.yaml', 'w', encoding='utf-8') as f:
    yaml.safe_dump({'theme': T, 'changes': ch}, f, allow_unicode=True, sort_keys=False, width=100000)
print('words', len(out_words), 'situations', len(sits), 'changes', len(ch))
