"""A 검토(or-induction-airway) 결과 파일의 인용 확인 — 읽기 전용. 백틱 영어와 「」 한국어가 대상 yaml·정본 seed·notes에 있는지 본다.
없는 것은 이 검토의 제안 값이거나 잘못 옮긴 인용이다. 눈으로 가른다."""
import re, json, pathlib, yaml
H = pathlib.Path(__file__).resolve().parent
src = json.dumps(yaml.safe_load(open(H/'or-induction-airway.yaml')), ensure_ascii=False)
seed = [t for t in yaml.safe_load(open(H.parents[3]/'nurse/topics/or.yaml')) if t.get('theme')=='or-induction-airway']
src += json.dumps(seed, ensure_ascii=False)
for f in H.glob('notes-or-induction-airway*'): src += f.read_text()
for f in H.glob('changes-or-induction-airway*'): src += f.read_text()
src = src.replace('\\"','"')
doc = (H/'fix-or-induction-airway-A.md').read_text()
def parts(q): return [x.strip(' .') for x in re.split(r'…', q) if len(x.strip(' .'))>=6]
miss = []
for lineno, line in enumerate(doc.split('\n'), 1):
    for q in re.findall(r'`([^`]+)`', line):
        if not re.search(r'[A-Za-z]{3}', q) or ' ' not in q: continue
        ps = parts(q.replace(' / ', ' '))
        if ps and not all(p in src for p in ps): miss.append((lineno, 'EN', q))
    for q in re.findall(r'「([^」]+)」', line):
        ps = parts(q)
        if ps and not all(p in src for p in ps): miss.append((lineno, 'KO', q))
for m in miss: print(*m, sep=' | ')
print('miss', len(miss))
