import yaml, re, collections
d=yaml.safe_load(open('or-induction-airway.A.yaml',encoding='utf-8'))
sw=collections.Counter(); cx=collections.Counter(); sl=collections.Counter(); kinds=collections.Counter()
texts=[]
for i,s in enumerate(d['situations']):
    for n in s['nuance']:
        kinds[n['kind']]+=1
        if n['kind']=='swap':
            sw[n['options'].index(n['answer'])]+=1
            assert set(n['notes'])==set(n['options']),i
            texts+=n['options']
        if n['kind']=='context':
            cx[[x['ok'] for x in n['scenes']].index(False)]+=1
            texts+=[x['en'] for x in n['scenes']]+[x.get('fix','') for x in n['scenes']]
            for x in n['scenes']: assert n['word'].lower() in x['en'].lower(), (i,n['word'],x['en'])
        if n['kind']=='slider':
            sl[n['answerAt']]+=1; texts+=n['scale']
            L=[len(x) for x in n['scale']]
            print(i,'slider lens',L,'at',n['answerAt'])
print(kinds,'swap',sw,'ctx',cx,'slider',sl)
pat=re.compile(r'\d|\b(one|two|three|four|five|ten|twenty|hundred|percent|second|seconds|minute|minutes|hour)\b|anesthesia|anesthesiologist|come |hold on',re.I)
for t in texts:
    if pat.search(t): print('SCAN:',t)
