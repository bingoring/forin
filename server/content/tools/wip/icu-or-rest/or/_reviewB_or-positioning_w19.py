import sys, re, yaml, collections
sys.path.insert(0, '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch12-bf1f2b/server/content/tools')
from verify_lesson_content import _ko_stems, _KO_QUESTION_OR_NUMBER
path = sys.argv[1]; want = sys.argv[2:] 
d = yaml.safe_load(open(path))
seeds = d['situations']
c = collections.Counter(); where = collections.defaultdict(list)
for si, s in enumerate(seeds):
    for ti, t in enumerate(s.get('sentences') or []):
        mine = _ko_stems(t.get('ko'))
        for k, dk in enumerate(t.get('distractorsKo') or []):
            for st in _ko_stems(dk) - mine:
                c[st] += 1; where[st].append(f"{si}.{ti}/{k}")
over = [(st, n) for st, n in c.items() if n > (7 if _KO_QUESTION_OR_NUMBER.match(st) else 5)]
print('over', over)
print('top', c.most_common(15))
for st in want: print(st, c[st], where[st])
