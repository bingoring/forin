import yaml, re, collections, itertools
d = yaml.safe_load(open('or-position-injury.A.yaml', encoding='utf-8'))
sw = collections.Counter(); cx = collections.Counter(); sl = collections.Counter(); longest = 0
num = re.compile(r'\d|\b(one|two|three|four|five|six|seven|eight|nine|ten|ninety|hour|hours|minutes?|degrees?)\b|[0-9]|시간|분 |도\b|두 |세 |네 |한 시간', re.I)
for i, s in enumerate(d['situations']):
    sl_, cxt, swp = s['nuance']
    sl[sl_['answerAt']] += 1
    L = [len(re.sub(r'\s','',x)) for x in sl_['scale']]
    if L[sl_['answerAt']] == max(L): longest += 1
    cx[[k for k, sc in enumerate(cxt['scenes']) if not sc['ok']][0]] += 1
    sw[swp['options'].index(swp['answer'])] += 1
    # 길이
    SL = [len(re.sub(r'\s','',o)) for o in swp['options']]
    # 수치 스캔
    txt = ' '.join([sl_['cue'], ' '.join(sl_['scale']), sl_['why'], sl_['example'], sl_['exKo'], cxt['why'], ' '.join(sc['en']+sc.get('fix','') for sc in cxt['scenes']), ' '.join(swp['notes'].values()), swp['why'], swp['ko'], ' '.join(swp['options'])])
    for m in num.finditer(txt):
        print('NUM?', i, m.group(0), '|', txt[max(0,m.start()-25):m.end()+25].replace('\n',' '))
    # W14 및 swap 길이
    print(i, 'slider', L, sl_['answerAt'], '| swap', SL, swp['options'].index(swp['answer']), '| odd', [k for k, sc in enumerate(cxt['scenes']) if not sc['ok']][0])
print('swap', dict(sw), 'context', dict(cx), 'slider', dict(sl), 'slider longest', longest)
# decoy 재조립: 정답 철자를 다른 경로로
for w in d['words']:
    frs = [f for wd in w['chips'] for f in wd]
    ans = ''.join(frs)
    pool = frs + w['decoyChips']
    # 단일 낱말: 조각 순열로 같은 철자 만들기
    if len(w['chips']) == 1:
        target = ''.join(w['chips'][0]).lower()
        for r in range(1, 5):
            for p in itertools.permutations(pool, r):
                if ''.join(p).lower() == target and list(p) != frs:
                    print('REBUILD', w['id'], p)
# cue에 정답 어형 / 한국어 cue에 영어 섞임
for w in d['words']:
    if re.search(r'[A-Za-z]', w['cue']): print('CUE-EN', w['id'], w['cue'])
