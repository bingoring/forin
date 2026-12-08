# 고치기 전(pre-fix)과 후를 필드 단위로 비교해 바뀐 것 전부를 _fixcheck_or-hypothermia.txt에 쓴다. 두 번째 절은 검토 B 사본 대비(= A 목록이 더한 것).
import yaml, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def L(p): return yaml.safe_load(open(p, encoding='utf-8'))
def diff(a, b, path, out):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in list(a) + [k for k in b if k not in a]:
            if k not in a: out.append((path + [k], '(없음)', b[k]))
            elif k not in b: out.append((path + [k], a[k], '(삭제)'))
            else: diff(a[k], b[k], path + [k], out)
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b) and any(isinstance(x, (dict, list)) for x in a):
        for i, (x, y) in enumerate(zip(a, b)): diff(x, y, path + [i], out)
    else:
        if a != b: out.append((path, a, b))
def label(doc, path):
    # 읽기 쉬운 위치 이름
    if path[0] == 'words':
        w = doc['words'][path[1]]; return f"word {w['id']}.{'.'.join(map(str, path[2:]))}"
    if path[0] == 'situations':
        si = path[1]; s = doc['situations'][si]
        if path[2] == 'sentences':
            return f"{si}.{path[3]} {'.'.join(map(str, path[4:]))}"
        if path[2] == 'nuance':
            n = s['nuance'][path[3]]; return f"{si} {n['kind']} {'.'.join(map(str, path[4:]))}"
        if path[2] == 'order': return f"{si} order {'.'.join(map(str, path[3:]))}"
    return '.'.join(map(str, path))
def run(a, b, title, f):
    out = []; diff(a, b, [], out)
    f.write(f'## {title} — 바뀐 값 {len(out)}개\n')
    for p, x, y in out:
        f.write(f'{label(b, p)}\n    - {x}\n    + {y}\n')
    return out
pre = L('or-hypothermia.pre-fix.yaml'); bcp = L('_reviewB_or-hypothermia_after.yaml'); fin = L('or-hypothermia.yaml')
with open('_fixcheck_or-hypothermia.txt', 'w', encoding='utf-8') as f:
    o1 = run(bcp, fin, 'A 목록이 검토 B 사본 위에 더한 것(B 사본 -> 최종)', f)
    f.write('\n')
    o2 = run(pre, fin, '고치기 전(pre-fix) -> 최종 전부', f)
print(len(o1), len(o2))
