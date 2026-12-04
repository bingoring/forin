import yaml, json
ROOT='/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch11-506e72/server/content'
T=yaml.safe_load(open(ROOT+'/nurse/topics/or.yaml'))
def walk(o):
    if isinstance(o,dict):
        if o.get('theme')=='or-latex-allergy': yield o
        for v in o.values(): yield from walk(v)
    elif isinstance(o,list):
        for v in o: yield from walk(v)
items=list(walk(T))
D=yaml.safe_load(open('or-latex-allergy.yaml'))
IN=json.load(open('in-or-latex-allergy.json'))
print(len(items))
for i,(s,it) in enumerate(zip(IN['situations'],items)):
    p=it.get('persona',{})
    o=D['situations'][i]['order']['lines'][0]
    print(f"=== {i} {s['title']} | room={s.get('room')} | role={s.get('role')}")
    print("  persona:", json.dumps(p,ensure_ascii=False))
    print("  tagline:", s['tagline'], "| canon:", it.get('tagline')==s['tagline'])
    print("  brief:", s['brief'])
    print("  goals:", s['goals'])
    print("  KP:", s['keyPhrases'])
    print("  order1:", o['en'], '|', o.get('ko'))
    same=[j for j,t in enumerate(D['situations'][i]['sentences']) if t['en']==s['tagline']]
    print("  tagline==sent:", same)
