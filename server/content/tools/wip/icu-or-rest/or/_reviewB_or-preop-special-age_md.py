# fix-or-preop-special-age-B.md 생성 — 머리(_head.md) + prop1~5의 고칠 것 목록(상황별)
# 사용: python3 _reviewB_or-preop-special-age_md.py
import yaml, os, importlib.util, collections
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = yaml.safe_load(open(os.path.join(HERE, 'or-preop-special-age.yaml')))
SH = None
try:
    spec = importlib.util.spec_from_file_location('sh', os.path.join(HERE, '_reviewB_or-preop-special-age_shapes.py'))
    SH = importlib.util.module_from_spec(spec); spec.loader.exec_module(SH)
except Exception:
    SH = None
P = []
for i in range(1, 6):
    f = os.path.join(HERE, f'_reviewB_or-preop-special-age_prop{i}.py')
    if os.path.exists(f):
        spec = importlib.util.spec_from_file_location(f'p{i}', f); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); P += m.P
FN = {'d1': '오답1', 'd2': '오답2', 'blank': '빈칸', 'decoy': 'decoy', 'why': 'why', 'tag': 'tag', 'icon': 'icon', 'order': 'order'}
cnt = collections.Counter(); kind = collections.defaultdict(collections.Counter)
for p in P:
    cnt[p['cat']] += 1; kind[FN[p['f']]][p['cat']] += 1
nsent = len({p['k'] for p in P if p['f'] != 'order'}); nord = len({p['k'] for p in P if p['f'] == 'order'})
out = []
head = os.path.join(HERE, '_reviewB_or-preop-special-age_head.md')
if os.path.exists(head):
    out.append(open(head).read().rstrip() + '\n')
out.append(f"## 고칠 것 — {len(P)}건 (안전 {cnt['안전']} · 정답 둘 {cnt['정답둘']} · 기타 {cnt['기타']})")
out.append(' · '.join(f"{k} {sum(v.values())}(안전 {v['안전']} · 정답둘 {v['정답둘']} · 기타 {v['기타']})" for k, v in kind.items()))
out.append('')
out.append(f"문장 {nsent}개 · order {nord}장. 값은 전부 사본 `_reviewB_or-preop-special-age_after.yaml`에 들어 있습니다. [안전]·[정답둘]·[기타]의 사유는 **원래 값**에 대한 것이고, (모양)은 오답 두 칸(S 같은 틀·세부 / P 앞 단계 / N 뒤 단계 / F 사실) 원본→사본입니다. 빈칸 선택지 순서는 사본과 같고 정답 칸 자리는 원래와 같습니다.")
bysit = collections.defaultdict(list)
for p in P:
    si = int(p['k'][1:]) if p['f'] == 'order' else int(p['k'].split('.')[0])
    bysit[si].append(p)
for si in sorted(bysit):
    s = SRC['situations'][si]
    out.append(f"\n### {si}. {s['title']}")
    items = bysit[si]
    keys = []
    for p in items:
        if p['f'] != 'order' and p['k'] not in keys: keys.append(p['k'])
    keys.sort(key=lambda k: int(k.split('.')[1]))
    for k in keys:
        j = int(k.split('.')[1]); x = s['sentences'][j]
        shp = ''
        if SH is not None:
            shp = f"  (모양 {SH.BEFORE.get(k, '?')}→{SH.AFTER.get(k, '?')})"
        out.append(f"- **{k}** `{x['en']}` — {x['ko']}{shp}")
        for p in sorted([q for q in items if q['k'] == k], key=lambda q: ['d1', 'd2', 'blank', 'decoy', 'why', 'tag', 'icon'].index(q['f'])):
            if p['f'] in ('d1', 'd2'):
                out.append(f"  - {FN[p['f']]} [{p['cat']}] \"{p['old']}\" — {p['why']}")
                out.append(f"    - 새 값: **\"{p['new']}\"**")
            elif p['f'] == 'blank':
                out.append(f"  - 빈칸 [{p['cat']}] {p['old']} — {p['why']}")
                out.append(f"    - 새 값: answer `{p['new']['answer']}` · {' / '.join(p['new']['options'])}")
            else:
                out.append(f"  - {FN[p['f']]} [{p['cat']}] `{p['old']}` — {p['why']}")
                out.append(f"    - 새 값: `{p['new']}`")
    for p in [q for q in items if q['f'] == 'order']:
        out.append(f"- **order** [{p['cat']}] {p['why']}")
        o = s['order']
        for idx, ch in sorted(p['lines'].items()):
            old = o['lines'][idx - 1]
            parts = []
            if 'en' in ch: parts.append(f"\"{old['en']}\" → **\"{ch['en']}\"**")
            if 'ko' in ch: parts.append(f"(ko: {ch['ko']})")
            for fk in ('note', 'icon'):
                if fk in ch: parts.append(f"{fk}: {old.get(fk)}→{ch[fk]}")
            out.append(f"  - {idx}줄 " + ' '.join(parts))
        if p.get('why_new'): out.append(f"  - why → {p['why_new']}")
open(os.path.join(HERE, 'fix-or-preop-special-age-B.md'), 'w').write('\n'.join(out) + '\n')
print(f'md: {len(P)}건 (안전 {cnt["안전"]} · 정답둘 {cnt["정답둘"]} · 기타 {cnt["기타"]})')
