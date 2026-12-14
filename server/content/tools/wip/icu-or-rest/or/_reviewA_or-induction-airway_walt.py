"""A 검토(or-induction-airway) 단어 카드 대안 검증 — 읽기 전용. 고친 카드를 check_word_v45로 다시 보고 불쾌 목록·같은 ko를 본다."""
import sys, copy, pathlib, yaml
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import verify_lesson_content as V
D = yaml.safe_load(open(HERE / 'or-induction-airway.yaml'))
W = {w['id']: w for w in D['words']}
ALT = {
 'w-check': {'decoyChips': ['chock']},
 'w-help': {'distractorsEn': ['held', 'yelp']},
 'w-drawup': {'ko': '(약물을) 뽑다'},
 'w-stay': {'ko': '머물다'},
 'w-rise': {'ko': '상승', 'distractorsKo': ['하강', '정지']},
 'w-wideopen': {'ko': '최대 속도로'},
 'w-possible': {'distractorsEn': ['passable', 'portable']},
 'w-reoxygenate': {'distractorsKo': ['탈산소화하다', '재삽관하다']},
 'w-depth': {'distractorsEn': ['dept', 'width'], 'decoyChips': ['dent']},
}
kos = {w['ko'] for k, w in W.items() if k not in ALT}
for k, ch in ALT.items():
    w = copy.deepcopy(W[k]); w.update(ch)
    r = V.check_word_v45(w)
    off = [x for x in (w.get('decoyChips') or []) + (w.get('distractorsEn') or []) if x.lower() in V.OFFENSIVE_CHIPS]
    same = w['ko'] in kos
    print(k, ch, '| findings', r, '| offensive', off, '| 같은 ko', same)
from collections import Counter
print('w-rise 쓰임', [t['en'] for s in D['situations'] for t in s['sentences'] if 'w-rise' in t['words']])
print('w-help 쓰임', [t['en'] for s in D['situations'] for t in s['sentences'] if 'w-help' in t['words']])
print('w-wideopen 쓰임', [t['en'] for s in D['situations'] for t in s['sentences'] if 'w-wideopen' in t['words']])
