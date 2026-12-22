"""or-anaphylaxis B 검토용 표: en|ko|오답1|오답2, why, 빈칸 네 줄, decoy 자리마다, order 인접 교환."""
import sys, yaml
src = sys.argv[1]; lo, hi = int(sys.argv[2]), int(sys.argv[3])
import os,importlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
B=importlib.import_module('_reviewB_or-anaphylaxis_base')
d = yaml.safe_load(open(src, encoding='utf-8'))
ln = lambda s: len(s.replace(' ', ''))
for i, s in enumerate(d['situations']):
    if not lo <= i <= hi: continue
    print(f"\n######## {i}. {s['title']}")
    for j, x in enumerate(s['sentences']):
        print(f"--- {i}.{j} [{x.get('tag')}|{x.get('icon')}] {x['en']}")
        print(f"  ko {ln(x['ko'])} {x['ko']}")
        for k, o in enumerate(x['distractorsKo'], 1): print(f"  x{k} {ln(o)} {o}")
        print(f"  why {x['why']}")
        b = x['blank']; a = b['answer']
        print("  blank " + ' / '.join(('*' if o['en'] == a else '') + o['en'] for o in b['options']) + f"   <- {x['en'].replace(a, '____', 1)}")
        ch = x['chunks']; dc = x['decoy']
        print(f"  decoy `{dc}` chunks {' / '.join(ch)}")
        if f'{i}.{j}' in B.NEWCH:
            nc=B.NEWCH[f'{i}.{j}']; print('  새 chunks '+' / '.join(nc))
            for k in range(len(nc)-1): print(f"     n{k}: " + ' '.join(nc[:k]+[dc]+nc[k+1:]))
        for k in range(len(ch) - 1):
            print(f"     d{k}: " + ' '.join(ch[:k] + [dc] + ch[k+1:]))
    o = s['order']
    print(f"=== order [{o.get('tag')}|{o.get('icon')}] {o['ko']} :: {o['why']}")
    for k, l in enumerate(o['lines'], 1): print(f"   {k} [{l.get('note')}|{l['icon']}] {l['en']} | {l.get('ko')}")
