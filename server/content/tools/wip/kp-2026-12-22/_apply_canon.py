"""정본 nurse/topics/or.yaml의 keyPhrases와 seed를 텍스트로 고친다(2026-12-22, OR 묶음 14).

    python3 _apply_canon.py kp     → in-json과 다른 keyPhrase 줄을 바꾼다(induction-airway·regional-spinal, 오너 결정 수만큼)
    python3 _apply_canon.py seed   → or/seed-<주제>.yaml의 항목(situation·field·old·new)을 적용한다
    python3 _apply_canon.py seed r2 → or/seed-<주제>-r2.yaml(첫 seed 적용 뒤 추가분이 생기면)

줄 단위로만 고치고, 고친 뒤 파일 전체를 다시 읽어 고친 값 말고는 아무것도 바뀌지 않았는지 대조한다.
같은 모드를 두 번 돌리면 old가 맞지 않아 멈춘다(이미 적용됨).
"""
import copy, io, json, os, sys, yaml

HERE = os.path.dirname(os.path.abspath(__file__))
CANON = os.path.normpath(os.path.join(HERE, '..', '..', '..', 'nurse', 'topics', 'or.yaml'))
THEMES = ['or-induction-airway', 'or-regional-spinal']
q = lambda s: json.dumps(s, ensure_ascii=False)


def blocks(lines, theme):
    starts = [i for i, l in enumerate(lines) if l == f'- theme: {theme}']
    out = []
    for i in starts:
        j = i + 1
        while j < len(lines) and not lines[j].startswith('- theme: '):
            j += 1
        out.append((i, j))
    return out


def find_key(lines, a, b, key):
    hit = [k for k in range(a, b) if lines[k].startswith(f'  {key}:')]
    assert len(hit) == 1, (key, a, hit)
    return hit[0]


def list_items(lines, k):
    items = []
    m = k + 1
    while m < len(lines) and lines[m].startswith('    - '):
        items.append(m)
        m += 1
    return items


def apply_kp(lines, data, expect):
    n = 0
    for t in THEMES:
        inj = json.load(io.open(os.path.join(HERE, 'or', f'in-{t}.json'), encoding='utf-8'))
        for si, (a, b) in enumerate(blocks(lines, t)):
            k = find_key(lines, a, b, 'keyPhrases')
            rows = list_items(lines, k)
            old = [yaml.safe_load(lines[r][6:]) for r in rows]
            new = inj['situations'][si]['keyPhrases']
            assert len(old) == len(new) == 3, (t, si)
            for r, o, nw in zip(rows, old, new):
                if o != nw:
                    lines[r] = '    - ' + q(nw)
                    expect.append((t, si, 'keyPhrases', o, nw))
                    n += 1
    return n


SUFFIX = ''


def apply_seed(lines, data, expect):
    n = 0
    for t in THEMES:
        p = os.path.join(HERE, 'or', f'seed-{t}{SUFFIX}.yaml')
        if not os.path.exists(p):
            print('seed 파일 없음, 건너뜀:', p)
            continue
        bl = blocks(lines, t)
        for e in yaml.safe_load(io.open(p, encoding='utf-8')):
            si, f, old, new = e['situation'], e['field'], e['old'], e['new']
            a, b = bl[si]
            if f in ('tagline', 'brief'):
                k = find_key(lines, a, b, f)
                assert yaml.safe_load(lines[k][len(f) + 4:]) == old, (t, si, f, lines[k])
                lines[k] = f'  {f}: ' + q(new)
            elif f == 'title':
                # 정본 title은 따옴표 없는 꼴이다. 합칠 lesson 파일의 제목도 새 값이어야 merge가 찾는다.
                k = find_key(lines, a, b, 'title')
                assert yaml.safe_load(lines[k][len('  title: '):]) == old, (t, si, f, lines[k])
                lines[k] = '  title: ' + new
                assert yaml.safe_load(lines[k][len('  title: '):]) == new, (t, si, f, lines[k])
            elif f == 'goals':
                k = find_key(lines, a, b, 'goals')
                rows = list_items(lines, k)
                assert [yaml.safe_load(lines[r][6:]) for r in rows] == old, (t, si, f)
                assert len(new) == len(rows), (t, si, '목록 길이가 바뀌면 블록 경계가 어긋남')
                lines[k + 1:k + 1 + len(rows)] = ['    - ' + q(g) for g in new]
            elif f == 'skills':
                # 정본 skills는 한 줄 목록([a, b, c])이다
                k = find_key(lines, a, b, 'skills')
                assert yaml.safe_load(lines[k][len('  skills: '):]) == old, (t, si, f, lines[k])
                lines[k] = '  skills: [' + ', '.join(new) + ']'
                assert yaml.safe_load(lines[k][len('  skills: '):]) == new, (t, si, f, lines[k])
            elif f.startswith('persona.'):
                key = f.split('.', 1)[1]
                k = find_key(lines, a, b, 'persona')
                cur = yaml.safe_load(lines[k][len('  persona: '):])
                assert cur[key] == old, (t, si, f, cur[key], old)
                cands = [f'{key}: {old},', f'{key}: {old} }}', f'{key}: {q(old)},', f'{key}: {q(old)} }}']
                hit = [c for c in cands if c in lines[k]]
                assert len(hit) == 1 and lines[k].count(hit[0]) == 1, (t, si, f, lines[k])
                lines[k] = lines[k].replace(hit[0], f'{key}: {q(new)}' + hit[0][-1:] if hit[0].endswith(',') else f'{key}: {q(new)} }}')
                assert yaml.safe_load(lines[k][len('  persona: '):])[key] == new, (t, si, f, lines[k])
            else:
                raise SystemExit(f'모르는 field: {f}')
            expect.append((t, si, f, old, new))
            n += 1
    return n


def main(mode):
    text = io.open(CANON, encoding='utf-8').read()
    lines = text.split('\n')
    before = yaml.safe_load(text)
    expect = []
    n = (apply_kp if mode == 'kp' else apply_seed)(lines, before, expect)
    out = '\n'.join(lines)
    after = yaml.safe_load(out)
    want = copy.deepcopy(before)
    idx = {t: [i for i, s in enumerate(want) if s['theme'] == t] for t in THEMES}
    for t, si, f, old, new in expect:
        s = want[idx[t][si]]
        if f == 'keyPhrases':
            s['keyPhrases'][s['keyPhrases'].index(old)] = new
        elif f.startswith('persona.'):
            s['persona'][f.split('.', 1)[1]] = new
        else:
            s[f] = new
    assert after == want, '고친 값 말고 다른 것이 바뀜'
    io.open(CANON, 'w', encoding='utf-8').write(out)
    print(mode, '적용', n, '건')
    for e in expect:
        print('  ', e[0], e[1], e[2], '|', e[3], '→', e[4])


if __name__ == '__main__':
    if len(sys.argv) > 2:
        SUFFIX = '-' + sys.argv[2]
    main(sys.argv[1])
