"""A 검토(or-induction-airway) 검사기 함수 직접 호출 — 읽기 전용."""
import sys, pathlib, yaml
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import verify_lesson_content as V
D = yaml.safe_load(open(HERE / 'or-induction-airway.yaml'))
n = 0
for w in D['words']:
    for r in V.check_word_v45(w):
        print('WORD', w['id'], r); n += 1
for i, s in enumerate(D['situations']):
    for j, t in enumerate(s['sentences']):
        for r in V.check_sentence_v46(j, t):
            print('SENT', f'{i}.{j}', r); n += 1
    used = {w for t in s['sentences'] for w in t['words']}
    for r in V.check_nuance(s.get('nuance'), used, True):
        print('NU', i, r); n += 1
    for r in V.check_order(s.get('order')):
        print('ORDER', i, r); n += 1
print('total findings', n)
