"""정본 seed(nurse/topics/or.yaml)의 or-esu-grounding keyPhrases 6줄을 메모리에서만 새 문장으로 바꿔 verify_one_theme를 돌린다(파일은 안 바꿈).
(검사기는 seed에서 keyPhrases만 읽고 persona·tagline은 읽지 않는다 — 새 seed 값은 메인 세션이 정본에서 고친다.)
    python3 _verify_kp_or-esu-grounding.py or/or-esu-grounding.yaml"""
import os, sys, yaml
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch13-1e3ed5/server/content/tools'
sys.path.insert(0, TOOLS)
import verify_one_theme as vot
assert vot.__file__.startswith(TOOLS + '/'), vot.__file__

KP = {
    'or-esu-grounding': {
        'Bump up the suction so we capture the plume.': "I'll bump up the suction so we capture the plume.",
        'An adult pad on a child concentrates the current.': "An adult pad that doesn't fit a child can concentrate the current.",
        'Switch to bipolar or use short bursts.': 'Can we switch to bipolar or use short bursts?',
        'Turn down the oxygen and remove the fuel source.': "I'll ask anesthesia to turn down the oxygen — remove the fuel source.",
        'Get the fire extinguisher and saline ready.': "Have saline ready — I'll grab the fire extinguisher.",
        'We should suspend the ICD with a magnet or programming.': 'Should we suspend ICD therapy with a magnet or programming?',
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
