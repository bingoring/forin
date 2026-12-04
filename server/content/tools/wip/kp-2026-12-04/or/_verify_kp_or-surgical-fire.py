"""정본 seed(nurse/topics/or.yaml)의 or-surgical-fire keyPhrases 5줄을 메모리에서만 새 문장으로 바꿔 verify_one_theme를 돌린다(파일은 안 바꿈).
(검사기는 seed에서 keyPhrases와 goals 개수(V6 범위)만 읽고 persona·tagline·brief·goals 문구는 읽지 않는다 — 새 seed 값은 메인 세션이 정본에서 고친다.
 16·18 goals는 둘에서 둘로 바뀌어 V6 범위가 그대로다.)
    python3 or/_verify_kp_or-surgical-fire.py or/or-surgical-fire.yaml   (kp-2026-12-04에서)"""
import os, sys, yaml
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch11-506e72/server/content/tools'
sys.path.insert(0, TOOLS)
import verify_one_theme as vot
assert vot.__file__.startswith(TOOLS + '/'), vot.__file__

KP = {
    'or-surgical-fire': {
        'Airway fire — stop the gas and disconnect the circuit!': 'Airway fire — there are flames in the tube!',
        'Remove the tube and flood the field with saline.': "Saline's ready for the airway once you remove the tube.",
        "Re-establish the airway once it's out.": 'What do you need to re-establish the airway?',
        'Shut off the oxygen at the source immediately.': 'Is the oxygen to the patient shut off?',
        'We may need early intubation and ICU transfer.': 'Do we need early intubation and ICU transfer?',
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
