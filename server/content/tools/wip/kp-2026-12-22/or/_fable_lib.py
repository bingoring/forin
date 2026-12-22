"""독립 리뷰 반영에 쓰는 도구(묶음 14). 모든 고침은 옛 값을 확인하고, 이미 새 값이면 지나간다."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from kp_common import load, dump


class Doc:
    def __init__(self, theme):
        self.t = theme; self.path = os.path.join(HERE, f'{theme}.yaml'); self.d = load(self.path)
        self.S = self.d['situations']; self.n = 0

    def s(self, ref):
        i, j = map(int, ref.split('.')); return self.S[i]['sentences'][j]

    def _set(self, box, key, old, new, where):
        if box[key] == new: return
        assert box[key] == old, (where, key, box[key]); box[key] = new; self.n += 1

    def f(self, ref, key, old, new): self._set(self.s(ref), key, old, new, ref)

    def dk(self, ref, k, old, new): self._set(self.s(ref)['distractorsKo'], k, old, new, ref)

    def blank(self, ref, swap):
        """빈칸 보기를 제자리에서 바꾼다. 정답까지 바꾸면 정답 칸은 그대로다."""
        b = self.s(ref)['blank']; opts = b['options']; got = [o['en'] for o in opts]
        if set(swap.values()) <= set(got) and not set(swap) & set(got): return
        assert set(swap) <= set(got), (ref, got)
        for o in opts:
            o['en'] = swap.get(o['en'], o['en'])
        b['answer'] = swap.get(b['answer'], b['answer']); self.n += 1
        assert len({o['en'] for o in opts}) == 4 and b['answer'] in [o['en'] for o in opts], ref

    def nu(self, i, kind):
        n, = [n for n in self.S[i]['nuance'] if n['kind'] == kind]; return n

    def nf(self, i, kind, key, old, new): self._set(self.nu(i, kind), key, old, new, (i, kind))

    def line(self, i, k, old_en, **new):
        l = self.S[i]['order']['lines'][k - 1]
        if l['en'] == new.get('en', old_en) and all(l[a] == b for a, b in new.items()): return
        assert l['en'] == old_en, (i, k, l['en']); l.update(new); self.n += 1; assert len(l['en'].split()) <= 15, l['en']

    def why(self, i, old, new):
        o = self.S[i]['order']
        if new in o['why']: return
        assert o['why'].count(old) == 1, (i, o['why']); o['why'] = o['why'].replace(old, new); self.n += 1

    def word(self, wid, **vals):
        w, = [w for w in self.d['words'] if w['id'] == wid]
        for k, (old, new) in vals.items(): self._set(w, k, old, new, wid)

    def save(self): dump(self.d, self.path); print(self.t, '고침', self.n)
