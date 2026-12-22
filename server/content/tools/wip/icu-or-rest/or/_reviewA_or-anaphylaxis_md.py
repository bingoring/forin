"""A 검토 2단계 표를 값 파일에서 만들어 낸다(md와 검증 값이 같게). 표준 출력으로만 쓴다."""
import importlib.util, pathlib, yaml, sys, json
H = pathlib.Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location('vals', H/'_reviewA_or-anaphylaxis_vals.py'); X = importlib.util.module_from_spec(sp); sp.loader.exec_module(X)
D = yaml.safe_load(open(H/'or-anaphylaxis.yaml')); W = {w['id']: w for w in D['words']}
at = lambda k: D['situations'][int(k.split('.')[0])]['sentences'][int(k.split('.')[1])]
key = lambda k: tuple(map(int, k.split('.')))
def sents():
    n = 1
    for k in sorted(X.SENT, key=key):
        s, en, ch, w, ko, why = X.SENT[k]; o = at(k)
        print(f"**S{n}. {k} — {s}** · {X.REASON[k]}\n")
        print(f"- 옛 en: `{o['en']}` · 옛 ko: {o['ko']}\n- **새 en:** `{en}`\n- chunks: " + ' / '.join(f'`{c}`' for c in ch) + f"\n- words: {', '.join(w)}" + (f" (뺌: {', '.join(x for x in o['words'] if x not in w)})" if set(o['words'])-set(w) else '') + (f" (더함: {', '.join(x for x in w if x not in o['words'])})" if set(w)-set(o['words']) else '') + f" · goal {o['goal']}\n- **새 ko:** {ko}\n- **새 why:** {why}\n"); n += 1
def whys(st):
    print('| 문장 | 심각도 | 새 why |\n|---|---|---|')
    for k in sorted(X.WHY, key=key):
        s, t, y = X.WHY[k]
        if t == st and k not in ('17.0', '4.2', '15.2'): print(f'| {k} | {s} | {y} |')
def words():
    R = {'HIGH': 0, 'MEDIUM': 1, 'LOW': 2}; n = 1
    print('| 번호 | 심각도 | 단어 | 필드: 지금 → 새 값 | 이유 |\n|---|---|---|---|---|')
    for k in sorted(X.WORD, key=lambda k: R[X.WORD[k][0]]):
        s, f, r = X.WORD[k]; g = lambda v: ' · '.join(v) if isinstance(v, list) else v
        print(f"| W{n} | {s} | {W[k]['en']} | " + '<br>'.join(f'{a}: {g(W[k][a])} → **{g(b)}**' for a, b in f.items()) + f' | {r} |'); n += 1
def orders(ks):
    for i in ks:
        s, ko, why, L = X.ORDER[i]; print(f"**order {i} — {s}** · {X.OREASON[i]}\n\n- ko: {ko}\n- why: {why}\n\n| 줄 | en | ko | note |\n|---|---|---|---|")
        for a, (en, k, n) in enumerate(L, 1): print(f'| {a} | `{en}` | {k} | {n} |')
        print()
def odir():
    for i in sorted(X.ORDER_DIR):
        s, t = X.ODIR_NOTE[i]; print(f'- **order {i} — {s}** {t}'); print('  - 예: ' + ' / '.join(f'`{e}`' if e else f'({a}줄 그대로)' for a, e in enumerate(X.ORDER_DIR[i], 1)))
def nu():
    R = {'HIGH': 0, 'MEDIUM': 1, 'LOW': 2}; n = 1
    print('| 번호 | 심각도 | 카드·필드 | 지금 | 새 값 | 이유 |\n|---|---|---|---|---|---|')
    for (i, k, f) in sorted(X.NU, key=lambda x: (R[X.NU[x][0]], x)):
        s, v = X.NU[(i, k, f)]; o = next(c for c in D['situations'][i]['nuance'] if c['kind'] == k)[f]
        print(f'| N{n} | {s} | {k} {i} {f} | {o} | **{v}** | {X.NREASON[(i, k, f)]} |'); n += 1
def ctx():
    print('| 번호 | 심각도 | 장면·필드 | 지금 | 새 값 | 이유 |\n|---|---|---|---|---|---|'); n = 2
    for (i, who, f), (s, v, r) in X.CTXX.items():
        c = next(c for x in D['situations'][i]['nuance'] if x['kind'] == 'context' for c in x['scenes'] if c['who'] == who)
        print(f'| C{n} | {s} | context {i} 「{who}」 {f} | {c[f]} | **{v}** | {r} |'); n += 1
def ctxwho():
    print('| 상황 | 지금 who | 새 who |\n|---|---|---|')
    for i, (a, b) in X.CTXWHO.items(): print(f'| {i} | {a} | **{b}** |')
def de():
    print('| 단어 | 지금 | 대안 |\n|---|---|---|')
    for k, v in X.DE.items():
        w = W['w-'+k]; print(f"| {w['en']} | {' · '.join(w['distractorsEn'])} | {' · '.join(v)} |")
for a in sys.argv[1:]:
    if a.startswith('orders:'): orders([int(x) for x in a[7:].split(',')])
    elif a.startswith('whys:'): whys(a[5:])
    else: globals()[a]()
