"""정본 seed(nurse/topics/or.yaml)의 or-induction-airway keyPhrases 5줄을 메모리에서만 새 문장으로 바꿔 verify_one_theme를 돌린다(파일은 안 바꿈).
(검사기는 seed에서 keyPhrases만 읽고 tagline은 읽지 않는다 — 새 seed 값은 메인 세션이 정본에서 고친다.)
    (kp-2026-12-22 폴더에서) python3 or/_verify_kp_or-induction-airway.py or/or-induction-airway.yaml"""
import os, sys, yaml
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch14-18d230/server/content/tools'
sys.path.insert(0, TOOLS)
import verify_one_theme as vot
assert vot.__file__.startswith(TOOLS + '/'), vot.__file__

T = 'or-induction-airway'
KP = {
    "Let's secure the tube at this depth.": 'Do you want the tube secured at this depth?',
    "Let's add an oral airway if it's still tight.": "Do you want an oral airway if it's still tight?",
    "Let's bag him back up before you try again.": 'Can we bag him back up before you try again?',
    "Let's rescue with an LMA while you reoxygenate.": 'The LMA is ready if you want to rescue and reoxygenate with it.',
    "Calling for help if he doesn't come up quickly.": "Calling for help now in case he doesn't come up quickly.",
}
_orig = vot.yaml.safe_load
hits = set()


def patched(stream):
    data = _orig(stream)
    if isinstance(data, list) and data and isinstance(data[0], dict) and 'keyPhrases' in data[0]:
        for s in data:
            if s.get('theme') != T:
                continue
            s['keyPhrases'] = [KP.get(k, k) for k in s['keyPhrases']]
            hits.update(k for k in s['keyPhrases'] if k in KP.values())
    return data


class Shim:
    def __getattr__(self, n):
        return getattr(yaml, n)
    safe_load = staticmethod(patched)


vot.yaml = Shim()
rc = vot.main('or', sys.argv[1])
assert yaml.safe_load(open(sys.argv[1], encoding='utf-8'))['theme'] == T
print(f'  (메모리에서 바꿔 넣은 keyPhrase {len(hits)}/{len(KP)}건)')
sys.exit(rc or (0 if len(hits) == len(KP) else 1))
