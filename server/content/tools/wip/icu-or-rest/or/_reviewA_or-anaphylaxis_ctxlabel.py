"""A 검토(or-anaphylaxis) context 이름표만으로 풀리는지 — 읽기 전용. 정본 or 다른 주제와 비교."""
import yaml, pathlib, collections
H = pathlib.Path(__file__).resolve().parent
LAY = ('환자', '보호자', '가족', '엄마', '아이', '남편', '아내')
MOM = ('중 ', '순간', '직전', '급할', '위기')
def lay(w): return any(x in w for x in LAY)
def mom(w): return any(x in w for x in MOM) and not lay(w)
def stat(name, situations):
    c = collections.Counter()
    for s in situations:
        for n in s.get('nuance') or []:
            if n.get('kind') != 'context': continue
            sc = n['scenes']; bad = next(x for x in sc if x.get('ok') is False); ok = [x for x in sc if x is not bad]
            if lay(bad['who']) and not any(lay(x['who']) for x in ok): c['lay-only'] += 1
            elif mom(bad['who']) and not any(mom(x['who']) for x in ok): c['moment-only'] += 1
            else: c['not-by-label'] += 1
    t = sum(c.values()); print(f"{name}: {dict(c)} / {t}")
stat('or-anaphylaxis', yaml.safe_load(open(H/'or-anaphylaxis.yaml'))['situations'])
for f in sorted(H.glob('or-*.yaml')):
    if f.stem.count('.') or f.stem == 'or-anaphylaxis': continue
    try: d = yaml.safe_load(open(f)); stat(f.stem, d['situations'])
    except Exception as e: print(f.stem, 'skip', type(e).__name__)
