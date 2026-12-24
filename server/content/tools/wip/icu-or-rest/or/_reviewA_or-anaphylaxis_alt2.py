"""A 검토(or-anaphylaxis) 2단계 값 검증 — 읽기 전용. 수정 단계 뒤(옛 KP)와 교체 단계 뒤(새 KP) 두 상태를 메모리에서 만든다."""
import sys, pathlib, yaml, copy, collections, re
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H.parents[2])); sys.path.insert(0, str(H))
import verify_lesson_content as V
import importlib.util
sp = importlib.util.spec_from_file_location('vals', H/'_reviewA_or-anaphylaxis_vals.py'); X = importlib.util.module_from_spec(sp); sp.loader.exec_module(X)
D0 = yaml.safe_load(open(H/'or-anaphylaxis.yaml'))
KD = yaml.safe_load(open(H.parents[1]/'kp-2026-12-22b/or/kpdata-or-anaphylaxis.yaml'))
def at(D, k): i, j = map(int, k.split('.')); return D['situations'][i]['sentences'][j]
def fix(D):
    for k, (sev, en, ch, w, ko, why) in X.SENT.items(): at(D, k).update(en=en, chunks=ch, words=w, ko=ko, why=why)
    for k, (s, st, why) in X.WHY.items():
        if st == 'fix': at(D, k)['why'] = why
    for k, ko in {**X.KO, **X.KPKO}.items(): at(D, k)['ko'] = ko
    for i, (s, ko, why, L) in X.ORDER.items():
        o = D['situations'][i]['order']; o['ko'], o['why'] = ko, why
        for l, (en, k, n) in zip(o['lines'], L): l.update(en=en, ko=k, note=n)
    for (i, kind, f), (s, v) in X.NU.items():
        n = next(n for n in D['situations'][i]['nuance'] if n['kind'] == kind); assert f in n, (i, kind, f); n[f] = v
    n = next(n for n in D['situations'][14]['nuance'] if n['kind'] == 'swap'); n.update(X.SW14)
    n = next(n for n in D['situations'][15]['nuance'] if n['kind'] == 'swap')
    n.update(options=X.SW15['options'], answer=X.SW15['answer'], ko=X.SW15['ko']); n['notes'] = {('Steven' if k == 'Jenny' else k): v for k, v in n['notes'].items()}
    for (i, who, f), (s, v, r) in X.CTXX.items():
        c = next(c for n in D['situations'][i]['nuance'] if n['kind'] == 'context' for c in n['scenes'] if c['who'] == who); assert f in c; c[f] = v
    for i, (old, new) in X.CTXWHO.items():
        n = next(n for n in D['situations'][i]['nuance'] if n['kind'] == 'context'); hit = [c for c in n['scenes'] if c['who'] == old]; assert len(hit) == 1, i; hit[0]['who'] = new
    W = {w['id']: w for w in D['words']}
    for k, (s, f, r) in X.WORD.items(): W[k].update(f)
    for k, v in X.DE.items(): W['w-'+k]['distractorsEn'] = v
    for k, v in X.TAGADD.items(): at(D, k)['words'] = at(D, k)['words'] + v
def swap(D):
    for k in KD:
        t = at(D, k['sentence']); assert t['en'] == k.get('old' if k['kind'] == 'en' else 'en'), k['sentence']
        t['chunks'] = k['chunks']
        if k['kind'] == 'en': t['en'], t['ko'] = k['en'], k['ko']
    for k, w in X.KPW.items(): at(D, k)['words'] = w
def report(name, D):
    print('=====', name); W = {w['id']: w for w in D['words']}; use = collections.Counter(); bad = 0
    for i, s in enumerate(D['situations']):
        for j, t in enumerate(s['sentences']):
            k = f'{i}.{j}'; en, ch = t['en'], t['chunks']; use.update(t['words'])
            p = []
            if not V.assembles_to(ch, en): p.append('V5')
            if V.meaningful_chunks(ch) < V.min_chunks_for(en): p.append(f'V8 {V.meaningful_chunks(ch)}<{V.min_chunks_for(en)}')
            if V.dangling_chunks(ch): p.append(f'V9 {V.dangling_chunks(ch)}')
            p += [f'NOWORD {w}' for w in t['words'] if not V.word_appears(en, W[w]['en'])]
            p += [str(r) for r in V.check_sentence_v46(j, t)]
            if p: print(k, en, p); bad += 1
        used = {w for t in s['sentences'] for w in t['words']}
        for r in V.check_nuance(s['nuance'], used, True): print('NU', i, r)
        for r in V.check_order(s['order']): print('OR', i, r)
    print('per-situation', [len({w for t in s['sentences'] for w in t['words']}) for s in D['situations']])
    print('orphans', [w for w in W if not use[w]])
    for w in D['words']:
        for r in V.check_word_v45(w): print('WORD', w['id'], r)
    ens = {t['en'] for s in D['situations'] for t in s['sentences']}
    m = collections.defaultdict(list); km = {t['en']: (f'{i}.{j}', t['ko']) for i, s in enumerate(D['situations']) for j, t in enumerate(s['sentences'])}
    o = {t['en']: f'{i}.{j}' for i, s in enumerate(D0['situations']) for j, t in enumerate(s['sentences'])}
    ek = collections.defaultdict(list)
    for w in D['words']:
        if w['example'] not in ens: m[o[w['example']]].append(w['id'])
        elif w['exKo'] != km[w['example']][1]: ek[km[w['example']][0]].append(w['id'])
    print('example en gone', dict(m)); print('exKo differs', dict(ek))
    ko = collections.defaultdict(list)
    for w in D['words']: ko[w['ko']].append(w['id'])
    print('dup ko', {k: v for k, v in ko.items() if len(v) > 1})
    print('swap ans pos', collections.Counter(n['options'].index(n['answer']) for s in D['situations'] for n in s['nuance'] if n['kind'] == 'swap'))
A = copy.deepcopy(D0); fix(A); report('수정 단계 뒤', A)
B = copy.deepcopy(A); swap(B); report('교체 단계 뒤', B)
print('===== order 예시 낱말 수')
for i, (s, ko, why, L) in X.ORDER.items():
    for en, k, n in L: print(i, len(re.findall(r"[\w'’-]+", en)), en)
for i, L in X.ORDER_DIR.items():
    for en in L:
        if en: print(i, len(re.findall(r"[\w'’-]+", en)), en)
print('===== 비KP decoy·blank 자리')
for k, v in X.SENT.items():
    t = at(D0, k); en = v[1]; dc = t.get('decoy'); d = dc if isinstance(dc, str) else (dc or [None])[0]
    print(k, 'blank', t['blank']['answer'], V.count_word_occurrences(en, t['blank']['answer']), '| decoy', dc, '| old chunks', t['chunks'], '| dKo', t['distractorsKo'])
print('words changed old->new'); 
for k, v in X.SENT.items(): print(k, at(D0, k)['words'], '->', v[3])
print('why 길이', max((len(v[2]), k) for k, v in X.WHY.items()), max((len(v[5]), k) for k, v in X.SENT.items()))
