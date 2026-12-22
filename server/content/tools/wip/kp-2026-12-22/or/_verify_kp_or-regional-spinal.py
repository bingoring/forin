"""정본 seed(nurse/topics/or.yaml)의 or-regional-spinal keyPhrases 18줄과 상황 12의 제목을 메모리에서만 새 값으로 바꿔
verify_one_theme를 돌린다(파일은 안 바꿈). 바꿔 끼울 표(K18·TITLE)는 kp_or-regional-spinal.py에서 읽는다.
제목: verify_one_theme은 상황을 새 제목으로 찾고, 같은 목록을 V16(check_backfill)의 보강 전 seed로도 넘긴다.
V16은 changes의 옛 제목으로 대조하고 `kind: title`로 새 제목을 찾아가므로, V16에는 옛 제목으로 되돌린 사본을 넘긴다.
    python3 or/_verify_kp_or-regional-spinal.py or/or-regional-spinal.yaml"""
import ast, io, os, sys
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch14-18d230/server/content/tools'
assert HERE == os.path.join(TOOLS, 'wip', 'kp-2026-12-22', 'or'), HERE
sys.path.insert(0, TOOLS)
import verify_one_theme as vot
assert vot.__file__.startswith(TOOLS + '/') and vot.v.__file__.startswith(TOOLS + '/'), vot.__file__
T = 'or-regional-spinal'

table = {}
for node in ast.parse(io.open(os.path.join(HERE, f'kp_{T}.py'), encoding='utf-8').read()).body:
    if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', '') in ('K18', 'TITLE'):
        table[node.targets[0].id] = ast.literal_eval(node.value)
KP = {o: n for _, _, o, n in table['K18']}
SI, OLD_TITLE, NEW_TITLE = table['TITLE']
assert len(KP) == 18
hits, title_hits = set(), []


def patched(stream):
    data = yaml.safe_load(stream)
    if isinstance(data, list) and data and isinstance(data[0], dict) and 'keyPhrases' in data[0]:
        mine = [s for s in data if s.get('theme') == T]
        for s in mine:
            hits.update(k for k in s['keyPhrases'] if k in KP)
            s['keyPhrases'] = [KP.get(k, k) for k in s['keyPhrases']]
        assert mine[SI]['title'] == OLD_TITLE, mine[SI]['title']
        mine[SI]['title'] = NEW_TITLE
        title_hits.append(SI)
    return data


class Shim:
    def __getattr__(self, n):
        return getattr(yaml, n)
    safe_load = staticmethod(patched)


_backfill = vot.v.check_backfill
called = []


def backfill(dept, base_banks, base_seeds, *rest):
    called.append(len(base_seeds))
    return _backfill(dept, base_banks, [dict(s, title=OLD_TITLE) if s['title'] == NEW_TITLE else s for s in base_seeds], *rest)


vot.yaml = Shim()
vot.v.check_backfill = backfill
rc = vot.main('or', sys.argv[1])
print(f'  (메모리에서 바꿔 넣은 keyPhrase {len(hits)}/18건 · 제목 {len(title_hits)}/1건 · V16 대조 {called})')
sys.exit(rc or (0 if len(hits) == 18 and len(title_hits) == 1 else 1))
