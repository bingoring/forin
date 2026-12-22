"""검토 A 문서 §9-1의 「옛 값 → 새 값」을 뽑아 or/seed-<주제>.yaml을 만든다(OR 묶음 15).

옛 값은 정본 topics/or.yaml과, 새 tagline·sub는 결정 요청서와 대조한다. 하나라도 다르면 멈춘다.
"""
import io, json, os, re, yaml
HERE = os.path.dirname(os.path.abspath(__file__))
WIP = os.path.normpath(os.path.join(HERE, '..', 'icu-or-rest'))
CANON = os.path.normpath(os.path.join(HERE, '..', '..', '..', 'nurse', 'topics', 'or.yaml'))
OD = io.open(os.path.join(WIP, 'prompts/batch15/owner-decisions.md'), encoding='utf-8').read()
PERSONA = {'sub', 'personality', 'speakingStyle', 'mood'}
canon = yaml.safe_load(io.open(CANON, encoding='utf-8'))
PAIR = re.compile(r'`([^`]*)`\s*→\s*(?:\*\*)?`([^`]*)`')

def scenes(theme):
    t = io.open(os.path.join(WIP, 'or', f'fix-{theme}-A.md'), encoding='utf-8').read()
    t = t[t.index('### 9-1.'):t.index('### 9-2.')]
    pat = r'^\*\*(\d+) .+? — (.+?)\*\*' if theme == 'or-anaphylaxis' else r'^- \*\*(\d+) → (.+?)\*\*'
    ms = list(re.finditer(pat, t, re.M))
    for i, m in enumerate(ms):
        end = ms[i + 1].start() if i + 1 < len(ms) else len(t)
        yield int(m.group(1)), t[m.start():end]

def fields(body):
    """- sub: `a` → `b` · personality: `c` → `d` 꼴을 읽는다. 이유·단점 줄은 읽지 않는다."""
    out = []
    for line in body.split('\n'):
        m = re.match(r'^\s*- (tagline|sub|personality|speakingStyle|mood|brief|goals?(?: \d)?|제목|title|skills)\b', line)
        if not m:
            continue
        cur = None
        for part in re.finditer(r'(tagline|sub|personality|speakingStyle|mood|brief|goals?(?: \d)?|제목|title|skills)(?:\([^)]*\))?\s*:|`([^`]*)`\s*→\s*(?:\*\*)?`([^`]*)`', line):
            if part.group(1):
                cur = part.group(1)
            else:
                out.append((cur, part.group(2), part.group(3)))
    return out

for theme in ('or-anaphylaxis', 'or-pacu-emergence'):
    sits = [s for s in canon if s['theme'] == theme]
    seed = []; seen = set()
    for si, body in scenes(theme):
        seen.add(si); s = sits[si]; goals = list(s['goals']); skills = list(s['skills']); g = k = False
        for f, old, new in fields(body):
            if f in PERSONA:
                assert s['persona'][f] == old, (theme, si, f, s['persona'][f], old)
                seed.append(dict(situation=si, field=f'persona.{f}', old=old, new=new))
            elif f in ('tagline', 'brief'):
                assert s[f] == old, (theme, si, f, s[f], old)
                seed.append(dict(situation=si, field=f, old=old, new=new))
            elif f in ('제목', 'title'):
                assert s['title'] == old, (theme, si, f, s['title'], old)
                seed.append(dict(situation=si, field='title', old=old, new=new))
            elif f.startswith('goal'):
                assert goals.count(old) == 1, (theme, si, f, goals, old); goals[goals.index(old)] = new; g = True
            elif f == 'skills':
                assert skills.count(old) == 1, (theme, si, f, skills, old); skills[skills.index(old)] = new; k = True
        if g: seed.append(dict(situation=si, field='goals', old=s['goals'], new=goals))
        if k: seed.append(dict(situation=si, field='skills', old=s['skills'], new=skills))
        tag = [e for e in seed if e['situation'] == si and e['field'] == 'tagline']
        assert len(tag) == 1, (theme, si, 'tagline 수', len(tag))
        assert tag[0]['new'] in OD, (theme, si, '요청서에 없는 tagline', tag[0]['new'])
    n = lambda f: sum(e['field'] == f for e in seed)
    from collections import Counter
    print(theme, '상황', len(seen), sorted(seen), dict(Counter(e['field'] for e in seed)))
    io.open(os.path.join(HERE, 'or', f'seed-{theme}.yaml'), 'w', encoding='utf-8').write(yaml.safe_dump(seed, allow_unicode=True, sort_keys=False, width=1000))
