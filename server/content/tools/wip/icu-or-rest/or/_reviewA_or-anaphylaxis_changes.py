"""A 검토(or-anaphylaxis) 변경 목록 대조·태그 누락·같은 ko — 읽기 전용."""
import sys, yaml, pathlib, collections, re
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H.parents[2])); import verify_lesson_content as V
L = lambda f: yaml.safe_load(open(H/f))
D, B, C = L('or-anaphylaxis.yaml'), L('base-or-anaphylaxis.yaml'), L('changes-or-anaphylaxis.yaml')['changes']
W = {w['id']: w for w in D['words']}; BW = {w['id']: w for w in B['words']}
print('changes', len(C), collections.Counter(c['kind'] for c in C))
rm = {c['id'] for c in C if c['kind'] == 'word-remove'}; print('removed mismatch', (set(BW)-set(W)) ^ rm, 'added', set(W)-set(BW))
wc = {c['id']: set(c['fields']) for c in C if c['kind'] == 'word'}
for i, w in W.items():
    d = {k for k in V.V44_WORD_KEYS if BW.get(i, {}).get(k) != w.get(k)}
    if d != wc.get(i, set()): print('WORD', i, 'diff', d, 'listed', wc.get(i))
sc = {(c['situation'], c['index']): set(c['fields']) for c in C if c['kind'] == 'sentence'}
bs = {s['title']: s for s in B['situations']}
for s in D['situations']:
    b = bs[s['title']]['sentences']
    for j, t in enumerate(s['sentences']):
        d = {k for k in V.V44_SENTENCE_KEYS if b[j].get(k) != t.get(k)}
        if d != sc.get((s['title'], j), set()): print('SENT', s['title'], j, d, sc.get((s['title'], j)))
print('-- 문장에 나오지만 태그 안 된 단어')
for i, s in enumerate(D['situations']):
    for j, t in enumerate(s['sentences']):
        m = [w for w, x in W.items() if w not in t['words'] and V.word_appears(t['en'], x['en'])]
        if m: print(f"{i}.{j} {t['en']} | {m} | n={len(t['words'])}")
ko = collections.defaultdict(list)
for i, w in W.items(): ko[w['ko']].append(i)
print('-- 같은 ko', {k: v for k, v in ko.items() if len(v) > 1})
print('-- 지운 단어 쓰임', {r: [f'{i}.{j}' for i, s in enumerate(D['situations']) for j, t in enumerate(s['sentences']) if V.word_appears(t['en'], BW[r]['en'])] for r in rm})
print('-- ipa ɒ', sum('ɒ' in w['ipa'] for w in W.values()), [i for i, w in W.items() if 'ɒ' in w['ipa']])
print('-- why 길이 최대', sorted(((len(t['why']), f'{i}.{j}') for i, s in enumerate(D['situations']) for j, t in enumerate(s['sentences'])), reverse=True)[:5])
