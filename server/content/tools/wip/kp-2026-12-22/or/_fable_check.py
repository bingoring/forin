# -*- coding: utf-8 -*-
"""독립 리뷰 반영 전(merge/<주제>.yaml)과 뒤(or/<주제>.yaml)를 대조한다.
바뀐 문장마다 V20·어미 계열·역할어·「오답 하나는 정답 길이 이하」·빈칸·decoy를 보고, 주제 전체의 오답 전용 표지 수와 decoy 되풀이를 센다.
쓰는 법: python3 _fable_check.py <주제>
"""
import collections, io, os, re, sys
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
t = sys.argv[1]
A = yaml.safe_load(io.open(os.path.join(HERE, '..', 'merge', f'{t}.yaml'), encoding='utf-8'))
B = yaml.safe_load(io.open(os.path.join(HERE, f'{t}.yaml'), encoding='utf-8'))


def klen(x):
    return len(re.sub(r'\s', '', x))


def final_of(w):
    hs = [ch for ch in w if 0xAC00 <= ord(ch) <= 0xD7A3]
    return (ord(hs[-1]) - 0xAC00) % 28 if hs else None


def markers(x):
    m = set()
    for k in ('고 나면', '고 나서', '뒤에', '다음에', '후에', '기에 앞서', '도록', '려고', '물어볼게요', '전에'):
        if k in x:
            m.add(k)
    if re.search(r'[가-힣]면(?=[\s,.?!]|$)', x):
        m.add('~면')
    if re.search(r'[가-힣] 때(?=[\s,.?!]|에|는|$)', x):
        m.add('~ㄹ 때')
    if re.search(r'(?:[가-힣]ㄴ|[가-힣]) 뒤(?=[\s,]|$)', x) or re.search(r'[가-힣]+[은인] 뒤 ', x):
        m.add('~ㄴ 뒤')
    toks = x.split()
    for prev, w in zip(toks, toks[1:]):
        if '부터' in w and final_of(prev) in (4, 8):
            m.add('관형절+부터')
    return m


def ending(x):
    x = x.rstrip('.?!')
    if x.endswith('니다') or x.endswith('니까'):
        return '합쇼'
    if x.endswith('시다'):
        return '청유'
    if x.endswith('요'):
        return '해요'
    return x[-2:]


ROLE = re.compile('마취과|마취 쪽|마취팀|마취의|순회|스크럽|동료|간호사|집도의|외과|이송|테크')


def marker_counts(d):
    c = collections.Counter()
    for s in d['situations']:
        for se in s['sentences']:
            mine = markers(se['ko'])
            for x in se['distractorsKo']:
                for k in markers(x) - mine:
                    c[k] += 1
    return c


def ending_mismatch(d):
    out = []
    for i, s in enumerate(d['situations']):
        for j, se in enumerate(s['sentences']):
            a = ending(se['ko'])
            for k, x in enumerate(se['distractorsKo']):
                b = ending(x)
                if a == b or (a == '청유' and b in ('해요', '합쇼')) or (a == '합쇼' and b == '청유'):
                    continue
                out.append((f'{i}.{j}', k, a, b, x))
    return out


bad = []
for i, (sa, sb) in enumerate(zip(A['situations'], B['situations'])):
    for j, (a, b) in enumerate(zip(sa['sentences'], sb['sentences'])):
        if a == b:
            continue
        sid = f'{i}.{j}'
        n = klen(b['ko'])
        for k, x in enumerate(b['distractorsKo']):
            m = klen(x)
            if not (max(n, m) / min(n, m) <= 1.25 or abs(n - m) <= 3):
                bad.append((sid, 'V20', x, n, m))
            if x != a['distractorsKo'][k] and ROLE.search(x) and not ROLE.search(b['ko']):
                bad.append((sid, '역할어', x))
            if x != a['distractorsKo'][k] and (markers(x) - markers(b['ko'])):
                bad.append((sid, '새 오답에 정답에 없는 표지', x, markers(x) - markers(b['ko'])))
        if min(klen(x) for x in b['distractorsKo']) > n:
            bad.append((sid, '오답 둘 다 정답보다 김', b['distractorsKo'], n))
        ans = b['blank']['answer']
        if len(re.findall(r'(?<![\w-])' + re.escape(ans) + r'(?![\w-])', b['en'])) != 1:
            bad.append((sid, '빈칸 정답이 en에 한 번이 아님', ans))
        if not any(re.search(r'(?<![\w-])' + re.escape(ans) + r'(?![\w-])', c) for c in b['chunks']):
            bad.append((sid, '빈칸 정답이 조각 안에 없음', ans))
        if b['decoy'] in b['chunks'] or b['decoy'] in b['en']:
            bad.append((sid, 'decoy가 문장 안에 있음', b['decoy']))
for x in bad:
    print('!!', x)

ca, cb = marker_counts(A), marker_counts(B)
print('오답 전용 표지(반영 전 → 뒤):', {k: (ca.get(k, 0), cb.get(k, 0)) for k in sorted(set(ca) | set(cb))})
ea, eb = ending_mismatch(A), ending_mismatch(B)
print(f'어미 계열이 정답과 다른 오답 칸: {len(ea)} → {len(eb)}')
for x in eb:
    print('   ', x)
dc = collections.Counter(se['decoy'] for s in B['situations'] for se in s['sentences'])
print('decoy 되풀이:', {k: v for k, v in dc.items() if v > 1})
print('문제', len(bad))
