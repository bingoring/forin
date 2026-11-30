"""정본 seed(nurse/topics/or.yaml)의 core-safety-or keyPhrases를 메모리에서만 새 문장으로 바꿔 verify_one_theme를 돌린다(파일은 안 바꿈).
    python3 _verify_kp_core-safety-or.py core-safety-or.yaml"""
import os, sys, yaml
sys.path.insert(0, '/Users/ywyeom/private/forin-2-9/server/content/tools')
import verify_one_theme as vot

KP = {
    'core-safety-or': {
        "Let's search the field and get an X-ray.": "Let's search the field and ask for an X-ray.",
        "We can't close until it's found.": "We shouldn't close until it's found or the X-ray is clear.",
        "Let's lower the oxygen and let prep dry.": "Let's ask anesthesia to lower the oxygen and let the prep dry.",
        "Let's take thirty seconds to do it right.": "Let's take a moment to do it right.",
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
