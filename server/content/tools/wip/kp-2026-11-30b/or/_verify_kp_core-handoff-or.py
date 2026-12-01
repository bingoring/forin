"""정본 seed(nurse/topics/or.yaml)의 core-handoff-or keyPhrases를 메모리에서만 새 문장으로 바꿔 verify_one_theme를 돌린다(파일은 안 바꿈).
    python3 _verify_kp_core-handoff-or.py or/core-handoff-or.yaml
    NOPATCH=1 python3 _verify_kp_core-handoff-or.py or/core-handoff-or.yaml   # 바꿔 끼우지 않고(정본 그대로) — V4가 나야 함"""
import os, sys, yaml
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/charming-maxwell-cf577d/server/content/tools'
sys.path.insert(0, TOOLS)
import verify_one_theme as vot
assert vot.__file__.startswith(TOOLS + '/'), vot.__file__

KP = {
    'core-handoff-or': {
        'Epi drip at ten, read that back to me.': 'Epi drip at ten micrograms a minute, read that back to me.',
    },
}


_orig = vot.yaml.safe_load
hits = {}


def patched(stream):
    data = _orig(stream)
    if isinstance(data, list) and data and isinstance(data[0], dict) and 'keyPhrases' in data[0]:
        for s in data:
            m = KP.get(s.get('theme'))
            if not m:
                continue
            s['keyPhrases'] = [m.get(k, k) for k in s['keyPhrases']]
            for k in s['keyPhrases']:
                if k in m.values():
                    hits[(s['theme'], k)] = True
    return data


class Shim:
    def __getattr__(self, n):
        return getattr(yaml, n)
    safe_load = staticmethod(patched)


if not os.environ.get('NOPATCH'):
    vot.yaml = Shim()
rc = vot.main('or', sys.argv[1])
theme = yaml.safe_load(open(sys.argv[1]))['theme']
print(f'  (메모리에서 바꿔 넣은 keyPhrase {sum(1 for t, _ in hits if t == theme)}/{len(KP[theme])}건)')
sys.exit(rc)
