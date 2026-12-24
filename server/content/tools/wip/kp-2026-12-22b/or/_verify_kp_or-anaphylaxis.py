"""정본 seed(nurse/topics/or.yaml)의 or-anaphylaxis keyPhrases 19줄을 메모리에서만 새 값으로 바꿔 verify_one_theme를 돌린다(파일은 안 바꿈).
바꿔 끼울 표는 kpdata에서 읽는다. 제목은 바뀌지 않는다.
    python3 or/_verify_kp_or-anaphylaxis.py or/or-anaphylaxis.yaml"""
import io, os, sys
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch15-b578c0/server/content/tools'
assert HERE == os.path.join(TOOLS, 'wip', 'kp-2026-12-22b', 'or'), HERE
sys.path.insert(0, TOOLS)
import verify_one_theme as vot
assert vot.__file__.startswith(TOOLS + '/') and vot.v.__file__.startswith(TOOLS + '/'), vot.__file__
T = 'or-anaphylaxis'
L = lambda n: yaml.safe_load(io.open(os.path.join(HERE, n), encoding='utf-8'))
BASE = L(f'base-{T}.yaml')
KP = {}
for k in L(f'kpdata-{T}.yaml'):
    if k['kind'] == 'en':
        si, i = map(int, k['sentence'].split('.'))
        KP[BASE['situations'][si]['sentences'][i]['en']] = k['en']
assert len(KP) == 19
hits = set()


def patched(stream):
    data = yaml.safe_load(stream)
    if isinstance(data, list) and data and isinstance(data[0], dict) and 'keyPhrases' in data[0]:
        for s in data:
            if s.get('theme') == T:
                hits.update(k for k in s['keyPhrases'] if k in KP)
                s['keyPhrases'] = [KP.get(k, k) for k in s['keyPhrases']]
    return data


class Shim:
    def __getattr__(self, n):
        return getattr(yaml, n)
    safe_load = staticmethod(patched)


vot.yaml = Shim()
rc = vot.main('or', sys.argv[1])
print(f'  (메모리에서 바꿔 넣은 keyPhrase {len(hits)}/19건)')
sys.exit(rc or (0 if len(hits) == 19 else 1))
