import yaml,sys
sys.path.insert(0,'../../..')
from verify_lesson_content import _ko_stems
d=yaml.safe_load(open('or-positioning.B.yaml',encoding='utf-8'))
for si,s in enumerate(d['situations']):
    for i,x in enumerate(s['sentences']):
        if 'blank' not in x: continue
        mine=_ko_stems(x['ko'])
        for o in x['distractorsKo']:
            hit=[st for st in sys.argv[1:] if st in (_ko_stems(o)-mine)]
            if hit: print(f'{si}.{i}',hit,'|',o)
