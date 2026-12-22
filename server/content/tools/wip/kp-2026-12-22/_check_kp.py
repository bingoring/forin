"""교체 결과를 base와 직접 비교한다(메인 세션). python3 _check_kp.py <주제>
keyPhrase en·chunks 변경 수, 비KP 문장 변경, 뉘앙스·단어·order 변경, decoy 조립문, 빈칸 칸 이동을 적는다."""
import json, os, sys, yaml
H = os.path.dirname(os.path.abspath(__file__)); t = sys.argv[1]
L = lambda p: yaml.safe_load(open(os.path.join(H, 'or', p), encoding='utf-8'))
B, N = L(f'base-{t}.yaml'), L(f'{t}.yaml')
J = json.load(open(os.path.join(H, 'or', f'in-{t}.json')))['situations']
def join(ch):
    o = ''
    for c in ch: o += c if (not o or c[:1] in ',.?!;') else ' ' + c
    return o
en = ck = 0
for i, (b, n, j) in enumerate(zip(B['situations'], N['situations'], J)):
    if b['title'] != n['title']: print(f'{i} title', b['title'], '→', n['title'], '| in-json', j['title'])
    for k, (x, y) in enumerate(zip(b['sentences'], n['sentences'])):
        d = [f for f in sorted(set(x) | set(y)) if x.get(f) != y.get(f)]
        if not d: continue
        kp = y['en'] in j['keyPhrases']
        en += 'en' in d; ck += 'chunks' in d
        print(f"\n{i}.{k} {'KP' if kp else '!!비KP'} {d}")
        print('  en', y['en'], '| ko', y['ko']); 
        if 'ko' in d: print('  옛 ko', x['ko'])
        print('  오답', y['distractorsKo'], '| why', y['why'] if 'why' in d else '(그대로)')
        ob = [o['en'] for o in y['blank']['options']]
        print('  빈칸', y['blank'].get('answer'), ob, '| 옛', [o['en'] for o in x['blank']['options']] if 'blank' in d else '같음')
        print('  words', y.get('words') if 'words' in d else '같음', '| tag', y['tag'], y['icon'])
        print('  decoy', x['decoy'], '→', y['decoy'])
        for q in range(len(y['chunks']) - 1): print('    ', join(y['chunks'][:q] + [y['decoy']] + y['chunks'][q + 1:]))
    for m, (x, y) in enumerate(zip(b['nuance'], n['nuance'])):
        if x != y:
            print(f'\n{i}·{m} {y["kind"]} 뉘앙스 바뀜')
            for f in y:
                if x.get(f) != y.get(f): print('  ', f, x.get(f), '\n    →', y.get(f))
    if b['order'] != n['order']:
        print(f"\norder {i} why {n['order']['why']} | ko {n['order'].get('ko')}")
        for p, q in zip(b['order']['lines'], n['order']['lines']): print('  *' if p != q else '   ', q['en'], '|', q['ko'], '|', q['note'], '| 옛 ' + p['en'] if p['en'] != q['en'] else '')
bw = {w['id']: w for w in B['words']}; nw = {w['id']: w for w in N['words']}
print('\n단어 추가·삭제', set(nw) - set(bw), set(bw) - set(nw))
for w in nw:
    if w in bw and bw[w] != nw[w]: print('  ', w, {f: (bw[w].get(f), nw[w].get(f)) for f in nw[w] if bw[w].get(f) != nw[w].get(f)})
print('en 변경', en, 'chunks 변경', ck)
S = L(f'seed-{t}.yaml'); print('seed', len(S))
for e in S: print('  ', e['situation'], e['field'], '|', e['new'])
