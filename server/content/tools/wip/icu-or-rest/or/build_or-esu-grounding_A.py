#!/usr/bin/env python3
# or-esu-grounding A 산출물 조립 — base에 v45 필드·nuance를 얹고 changes를 쓴다.
import glob, os, copy, yaml
D = os.path.dirname(os.path.abspath(__file__))
T = 'or-esu-grounding'
P = lambda n: os.path.join(D, n)
base = yaml.safe_load(open(P(f'base-{T}.yaml'), encoding='utf-8'))
clean = yaml.safe_load(open(P(f'add_{T}_A_cleanup.yaml'), encoding='utf-8'))
W = {}
for f in sorted(glob.glob(P(f'add_{T}_A_words_*.yaml'))):
    W.update(yaml.safe_load(open(f, encoding='utf-8')))
N = {}
for f in sorted(glob.glob(P(f'add_{T}_A_nuance_*.yaml'))):
    for e in yaml.safe_load(open(f, encoding='utf-8')):
        N[e['sit']] = e

removed = set(clean['remove'])
kochg = clean['ko']
S = {t['en']: t['ko'] for s in base['situations'] for t in s['sentences']}

def sched(i):
    return {'swap': (i + 1) % 3, 'odd': (i + 2) % 3}

out = copy.deepcopy(base)
words = []
for w in out['words']:
    if w['id'] in removed:
        continue
    a = W[w['id']]
    if w['id'] in kochg:
        w['ko'] = kochg[w['id']][0]
    w['exKo'] = S[w['example']]
    w['cue'] = a['cue']; w['tag'] = a['tag']
    w['distractorsEn'] = list(a['dEn']); w['distractorsKo'] = list(a['dKo'])
    w['chips'] = [x.split('/') for x in a['chips'].split(' ')]
    w['decoyChips'] = [str(x) for x in a['decoy']]
    words.append(w)
out['words'] = words

changes = [{'kind': 'word-remove', 'id': i, 'why': why} for i, why in clean['remove'].items()]
for wid, (ko, why) in kochg.items():
    changes.append({'kind': 'word', 'id': wid, 'fields': ['ko'], 'why': why})

for i, s in enumerate(out['situations']):
    for j, t in enumerate(s['sentences']):
        nw = [x for x in t['words'] if x not in removed]
        if nw != t['words']:
            gone = [x for x in t['words'] if x in removed]
            t['words'] = nw
            changes.append({'kind': 'sentence', 'situation': s['title'], 'index': j, 'fields': ['words'],
                            'why': '쉬운 단어 태그 빼기: ' + ', '.join(gone)})
    n = N[i]; sc = sched(i)
    sl = n['slider']
    items = [{'kind': 'slider', 'words': sl['words'], 'cue': sl['cue'], 'scale': sl['scale'], 'answerAt': sl['at'],
              'why': sl['why'], 'example': sl['example'], 'exKo': sl['exKo']}]
    cx = n['context']
    ok = [dict(cx['scenes']['ok1'], ok=True), dict(cx['scenes']['ok2'], ok=True)]
    odd = dict(cx['scenes']['odd'], ok=False)
    scenes = ok[:]
    scenes.insert(sc['odd'], odd)
    items.append({'kind': 'context', 'words': cx['words'], 'word': cx['word'], 'ko': cx['ko'], 'scenes': scenes, 'why': cx['why']})
    sw = n['swap']; o = sw['opts']
    order = [o['orig'], o['other']]
    order.insert(sc['swap'], o['ans'])
    items.append({'kind': 'swap', 'words': sw['words'], 'who': sw['who'], 'icon': sw['icon'],
                  'before': ['', o['orig'][0], ''], 'options': [x[0] for x in order], 'answer': o['ans'][0],
                  'notes': {x[0]: x[1] for x in order}, 'why': sw['why'], 'ko': sw['ko']})
    s['nuance'] = items

yaml.safe_dump(out, open(P(f'{T}.A.yaml'), 'w', encoding='utf-8'), allow_unicode=True, sort_keys=False, width=1000)
yaml.safe_dump({'theme': T, 'changes': changes}, open(P(f'changes-{T}.yaml'), 'w', encoding='utf-8'), allow_unicode=True, sort_keys=False, width=1000)
print('words', len(words), 'changes', len(changes))
