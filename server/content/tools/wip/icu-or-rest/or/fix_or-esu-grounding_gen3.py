#!/usr/bin/env python3
"""or-esu-grounding 수정 — 데이터 3b 생성: 검토 A §7-1 품사 표(84단어)의 `옛` → `새` 쌍을 fix-or-esu-grounding-A.md에서 뽑아
fix_or-esu-grounding_data_3b.yaml로 쓴다(손으로 다시 치지 않으려고). W16·W18에서 따로 바꾸는 단어는 표에 없다."""
import re, os, yaml
H = os.path.dirname(os.path.abspath(__file__))
md = open(os.path.join(H, 'fix-or-esu-grounding-A.md'), encoding='utf-8').read()
sec = md.split('### 7-1.')[1].split('### 7-2.')[0]
rows = {}
for line in sec.splitlines():
    m = re.match(r'\|\s*([a-z]+) \(([^)]*)\)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*$', line)
    if not m: continue
    word = m.group(1)
    pairs = re.findall(r'`([A-Za-z]+)`\s*→\s*`([A-Za-z]+)`', m.group(4))
    if pairs: rows[f'w-{word}'] = {a: b for a, b in pairs}
print(len(rows), sum(len(v) for v in rows.values()))
hdr = '# 검토 A §7-1 품사 표 — 단어 id → {옛 distractorsEn: 새 distractorsEn}. gen3이 A 목록에서 뽑음.\n'
open(os.path.join(H, 'fix_or-esu-grounding_data_3b.yaml'), 'w', encoding='utf-8').write(
    hdr + yaml.safe_dump({'swap_en': rows}, allow_unicode=True, sort_keys=True, width=1000))
