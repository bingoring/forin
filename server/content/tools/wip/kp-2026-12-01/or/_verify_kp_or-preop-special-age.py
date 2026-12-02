"""정본 seed(nurse/topics/or.yaml)의 or-preop-special-age keyPhrases를 메모리에서만 새 문장으로 바꿔 verify_one_theme를 돌린다(파일은 안 바꿈).
    cd wip/kp-2026-12-01 && python3 or/_verify_kp_or-preop-special-age.py or/or-preop-special-age.yaml"""
import os, sys, yaml
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools'
sys.path.insert(0, TOOLS)
import verify_one_theme as vot
assert vot.__file__.startswith(TOOLS + '/'), vot.__file__

KP = {
    'or-preop-special-age': {
        "I'll apply positive pressure and jaw thrust now.": "I'm ready to help with positive pressure and jaw thrust.",
        'I want anesthesia to weigh in on this plan.': 'I want the whole team to weigh in on this plan.',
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


vot.yaml = Shim()
rc = vot.main('or', sys.argv[1])
theme = yaml.safe_load(open(sys.argv[1]))['theme']
print(f'  (메모리에서 바꿔 넣은 keyPhrase {sum(1 for t, _ in hits if t == theme)}/{len(KP[theme])}건)')
sys.exit(rc)
