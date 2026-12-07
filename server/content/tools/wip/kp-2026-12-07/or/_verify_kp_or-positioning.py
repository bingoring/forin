"""정본 seed(nurse/topics/or.yaml)의 or-positioning keyPhrases 6줄을 메모리에서만 새 문장으로 바꿔 verify_one_theme를 돌린다(파일은 안 바꿈).
(검사기는 seed에서 keyPhrases만 읽고 persona·tagline은 읽지 않는다 — 새 seed 값은 메인 세션이 정본에서 고친다.)
    python3 _verify_kp_or-positioning.py or/or-positioning.yaml"""
import os, sys, yaml
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch12-bf1f2b/server/content/tools'
sys.path.insert(0, TOOLS)
import verify_one_theme as vot
assert vot.__file__.startswith(TOOLS + '/'), vot.__file__

KP = {
    'or-positioning': {
        'Palm up, so the arm is in a neutral position.': 'Palm up, with the arm in neutral alignment.',
        'Watch his shoulders — no pressure on the braces.': "Watch his shoulders — he shouldn't slide toward the head.",
        "I'll grab fluids and let anesthesia know.": 'Do you want me to grab some fluids?',
        "I'm concerned about compartment syndrome — let's lower the legs.": "I'm concerned about compartment syndrome — can we lower the legs?",
        'Be ready to turn him supine if we lose the airway.': 'Should we get ready to turn him supine if we lose the airway?',
        'Move only on my count.': 'Move only on the count.',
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
