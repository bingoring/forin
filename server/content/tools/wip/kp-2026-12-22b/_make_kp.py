"""keyPhrase 결정 1·3·4·6의 값을 or/kpdata-<주제>.yaml로 뽑는다(OR 묶음 15).

en·chunks는 검토 A 문서(§9-2·§9-3)에서 읽고 결정 요청서와 대조한다. 요청서가 다르게 정한 둘(anaphylaxis 7.2 유지, pacu 16.0)은
OVERRIDE로 넣는다. V5·V8·V9·단어 확인까지 통과해야 쓴다. ko는 저작 단계의 값이라 뒤 단계(수정·교체)가 바꿀 수 있다.
"""
import io, os, re, sys, json, yaml
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.normpath(os.path.join(HERE, '..', '..'))
WIP = os.path.normpath(os.path.join(HERE, '..', 'icu-or-rest'))
sys.path.insert(0, TOOLS)
import verify_lesson_content as V
OD = io.open(os.path.join(WIP, 'prompts/batch15/owner-decisions.md'), encoding='utf-8').read()
EXPECT = {'or-anaphylaxis': (19, 12), 'or-pacu-emergence': (9, 11)}
DROP = {('or-anaphylaxis', '7.2')}
OVERRIDE = {('or-pacu-emergence', '16.0'): dict(
    en="I think she's in laryngospasm — apply positive pressure now.",
    chunks=['I think', "she's in laryngospasm", '— apply positive pressure', 'now', '.'],
    ko='후두경련 같아요 — 지금 양압을 걸어 주세요.')}
T = re.compile(r'`([^`]+)`')


def entries(theme, doc):
    a = doc[doc.index('### 9-2.'):doc.index('### 9-3.')]
    if theme == 'or-anaphylaxis':
        a = a[:a.index('#### 유지를 권하지만')]
        for m in re.finditer(r'^\*\*K\d+ · (\d+\.\d) .*?(?=^\*\*K\d+ ·|\Z)', a, re.M | re.S):
            b = m.group(0)
            g = lambda k: re.search(rf'^- {k}: (.+)$', b, re.M).group(1)
            ch = re.search(r'^- chunks: (.+?)(?: · words|$)', b, re.M).group(1)
            yield m.group(1), T.search(g('지금')).group(1), T.search(g('대안')).group(1), T.findall(ch), g('ko')
    else:
        a = a[:a.index('#### 유지하되')]
        for m in re.finditer(r'^- \*\*K\d+ · (\d+\.\d)\*\*.*?(?=^- \*\*K\d+ ·|\Z)', a, re.M | re.S):
            b = m.group(0)
            old = re.search(r'지금 `([^`]+)`', b).group(1)
            r = re.search(r'^  - 대안 `([^`]+)` · chunks `(\[.+?\])` .*?ko 「(.+?)」', b, re.M)
            yield m.group(1), old, r.group(1), json.loads(r.group(2)), r.group(3)


def recuts(theme, doc):
    a = doc[doc.index('### 9-3.'):doc.index('### 9-4.')]
    if theme == 'or-anaphylaxis':
        a = a[:a.index('**K를 받지 않을 때만')]
    for m in re.finditer(r'^\| (\d+\.\d) \| (.+?) \| (.+?) \| (.+?) \|$', a, re.M):
        if theme == 'or-anaphylaxis':
            yield m.group(1), T.findall(m.group(3))
        else:
            yield m.group(1), json.loads(T.search(m.group(4)).group(1))


for theme, (nen, nch) in EXPECT.items():
    base = yaml.safe_load(io.open(os.path.join(WIP, 'or', f'{theme}.yaml'), encoding='utf-8'))
    doc = io.open(os.path.join(WIP, 'or', f'fix-{theme}-A.md'), encoding='utf-8').read()
    words = {w['id']: w for w in base['words']}
    sent = lambda n: base['situations'][int(n.split('.')[0])]['sentences'][int(n.split('.')[1])]
    ens = {}
    for n, old, new, ch, ko in entries(theme, doc):
        if (theme, n) in DROP:
            continue
        ens[n] = dict(old=old, en=new, chunks=ch, ko=ko.replace('마취팀', '마취과'))  # 부서 표기는 두 주제 모두 「마취과」
    for (t, n), v in OVERRIDE.items():
        if t == theme:
            ens[n] = dict(old=sent(n)['en'], **v)
    rows = []
    for n, v in ens.items():
        s = sent(n)
        assert s['en'] == v['old'], (theme, n, s['en'], v['old'])
        assert v['old'] in OD and v['en'] in OD, (theme, n, '요청서에 없음')
        if v['chunks'][-1] not in '.?!':
            v['chunks'].append(v['en'][-1])
        v['wordsGone'] = [w for w in s['words'] if not V.word_appears(v['en'], words[w]['en'])]
        rows.append(dict(sentence=n, kind='en', **v))
    for n, ch in recuts(theme, doc):
        if n in ens:
            continue
        s = sent(n)
        if theme == 'or-anaphylaxis' and ch[-1] not in '.?!':
            ch = ch + [s['en'][-1]]
        if ch[-1] not in '.?!':
            ch = ch + [s['en'][-1]]
        rows.append(dict(sentence=n, kind='chunks', en=s['en'], old=s['chunks'], chunks=ch))
    for r in rows:
        c, en = r['chunks'], r['en']
        assert V.assembles_to(c, en), (theme, r['sentence'], c, en)
        assert not V.dangling_chunks(c), (theme, r['sentence'], V.dangling_chunks(c))
        assert V.meaningful_chunks(c) >= V.min_chunks_for(en), (theme, r['sentence'], c)
    got = (sum(r['kind'] == 'en' for r in rows), sum(r['kind'] == 'chunks' for r in rows))
    print(theme, 'en', got[0], 'chunks', got[1], [r['sentence'] for r in rows if r['kind'] == 'chunks'])
    print('   빠지는 단어:', {r['sentence']: r['wordsGone'] for r in rows if r.get('wordsGone')})
    assert got == (nen, nch), (theme, got)
    rows.sort(key=lambda r: [int(x) for x in r['sentence'].split('.')])
    io.open(os.path.join(HERE, 'or', f'kpdata-{theme}.yaml'), 'w', encoding='utf-8').write(
        yaml.safe_dump(rows, allow_unicode=True, sort_keys=False, width=1000))
