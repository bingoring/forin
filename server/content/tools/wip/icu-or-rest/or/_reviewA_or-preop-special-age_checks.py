import yaml, itertools, re
W='/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools/wip/icu-or-rest/or'
d=yaml.safe_load(open(f'{W}/or-preop-special-age.yaml'))
def L(s): return len(re.sub(r'\s','',s))
def ok(a,b):
    la,lb=L(a),L(b)
    return abs(la-lb)<=3 or max(la,lb)<=1.25*min(la,lb)
print('== length violations (word distractors)')
for w in d['words']:
    for x in w['distractorsEn']:
        if not ok(w['en'],x): print('EN',w['id'],w['en'],'|',x)
    for x in w['distractorsKo']:
        if not ok(w['ko'],x): print('KO',w['id'],w['ko'],'|',x)
print('== cue contains ko (substring of ko words >=2 chars)')
for w in d['words']:
    ko=re.sub(r'\(.*?\)','',w['ko'])
    for tok in ko.split():
        t=tok.rstrip('다') if len(tok)>2 else tok
        if len(t)>=2 and t in w['cue']:
            print(w['id'],w['ko'],'|',w['cue']); break
print('== cue contains english answer-ish')
for w in d['words']:
    stem=w['en'].lower()[:4]
    if re.search(r'[a-zA-Z]',w['cue']):
        print(w['id'],w['en'],'|',w['cue'])
print('== decoy recombination: answer spelled via other path using decoys')
for w in d['words']:
    target=''.join(''.join(p) for p in w['chips'])
    pieces=[c for p in w['chips'] for c in p]+w['decoyChips']
    found=set()
    for n in range(1,len(pieces)+1):
        for perm in itertools.permutations(range(len(pieces)),n):
            s=''.join(pieces[i] for i in perm)
            if s.lower()==target.lower().replace(' ',''):
                used=[pieces[i] for i in perm]
                if any(i>=len(pieces)-len(w['decoyChips']) for i in perm):
                    found.add(tuple(used))
    if found: print(w['id'],found)
print('== decoy chips list')
for w in d['words']:
    print(w['id'], w['chips'], w['decoyChips'])
