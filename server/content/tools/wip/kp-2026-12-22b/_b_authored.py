"""메인 세션 점검(2026-12-22, OR 묶음 15 — kp-2026-12-22 사본) — 최종 파일에서 표제 숫자를 다시 세고, 검토 B가 새로 쓴 사실문 오답을 뽑는다.
    python3 _b_authored.py <주제>  → B-facts-<주제>.md
사실문 판정: 오답이 정답 ko와 글자 겹침(SequenceMatcher)이 0.5 미만이면 '같은 틀'이 아닌 것으로 본다(대략적).
검토 B가 쓴 값: 저작 원본(icu-or-rest/or/<주제>.pre-fix.yaml)과 다르고 B 사본(_reviewB_<주제>_after.yaml)과 같고 최종에도 그대로인 칸."""
import difflib, io, os, sys, yaml
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); t = sys.argv[1]
L = lambda p: yaml.safe_load(io.open(p, encoding='utf-8'))
F = L(os.path.join(HERE, 'merge', f'{t}.yaml'))
P = L(os.path.join(HERE, '..', 'icu-or-rest', 'or', f'{t}.pre-fix.yaml'))
# pacu는 검토 B 마지막 점검(B2)까지 넣은 사본이 수정의 기준이다.
B = L(os.path.join(HERE, '..', 'icu-or-rest', 'or', f"_reviewB{'2' if t == 'or-pacu-emergence' else ''}_{t}_after.yaml"))
def same_frame(a, b): return difflib.SequenceMatcher(None, a, b).ratio() >= 0.5
def end(s):
    s = s.rstrip('.?!')
    for e in ['랍니다', '답니다', '습니다', '니다', '이에요', '예요', '게요', '세요', '까요', '나요', '가요', '죠', '요']:
        if s.endswith(e): return e
    return s[-2:]
both = 0; ea = Counter(); ed = Counter(); out = [f'# {t} — 검토 B가 새로 쓴 사실문 오답(최종에 그대로 남은 것)', '']
for i, (fs, ps, bs) in enumerate(zip(F['situations'], P['situations'], B['situations'])):
    for j, (fx, px, bx) in enumerate(zip(fs['sentences'], ps['sentences'], bs['sentences'])):
        ea[end(fx['ko'])] += 1
        facts = [d for d in fx['distractorsKo'] if not same_frame(d, fx['ko'])]
        for d in fx['distractorsKo']: ed[end(d)] += 1
        if len(facts) == 2: both += 1
        new = [d for k, d in enumerate(fx['distractorsKo']) if d in facts and d == bx['distractorsKo'][k] and d != px['distractorsKo'][k]]
        if new:
            out.append(f"- {i}.{j} [{fs['title']}] `{fx['en']}` / ko {fx['ko']}")
            for d in new: out.append(f'  - {d}')
io.open(os.path.join(HERE, f'B-facts-{t}.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(t, '오답 둘 다 사실문(대략):', both, '| B가 쓴 사실문 오답 칸:', sum(1 for l in out if l.startswith('  - ')))
print('  정답 어미', ea.most_common(6)); print('  오답 어미', ed.most_common(8))
