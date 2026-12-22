"""A 검토(or-anaphylaxis) — 검토 B의 사본 위에 A의 값을 얹은 상태를 메모리에서 만들어 검사(읽기 전용)."""
import pathlib, io, contextlib, copy, yaml
H = pathlib.Path(__file__).resolve().parent
g = {'__file__': str(H/'_reviewA_or-anaphylaxis_alt2.py'), '__name__': 'alt2'}
with contextlib.redirect_stdout(io.StringIO()): exec((H/'_reviewA_or-anaphylaxis_alt2.py').read_text(), g)
D = yaml.safe_load(open(H/'_reviewB_or-anaphylaxis_after.yaml')); O = g['D0']; at = g['at']
print('B가 값을 바꾼 비KP 13문장:'); 
for k in g['X'].SENT: print(' ', k, [f for f in ('distractorsKo','blank','decoy','why') if at(D, k).get(f) != at(O, k).get(f)])
g['fix'](D); g['report']('B 사본 + A 수정 단계', D); E = copy.deepcopy(D); g['swap'](E); g['report']('B 사본 + A + 교체 단계', E)
