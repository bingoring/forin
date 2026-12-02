"""메인 세션 대조: base와 결과에서 keyPhrase 문장의 en·chunks 변경 수를 센다. python3 or/_kpcount.py <주제>"""
import json, sys, yaml
t = sys.argv[1]
b = yaml.safe_load(open(f'or/base-{t}.yaml')); r = yaml.safe_load(open(f'or/{t}.yaml'))
kp_new = [set(s['keyPhrases']) for s in json.load(open(f'or/in-{t}.json'))['situations']]
en_ch, ch_ch = [], []
for i, (sb, sr) in enumerate(zip(b['situations'], r['situations'])):
    for j, (x, y) in enumerate(zip(sb['sentences'], sr['sentences'])):
        if y['en'] not in kp_new[i]:
            assert x['en'] == y['en'] and x['chunks'] == y['chunks'], (i, j)
            continue
        if x['en'] != y['en']: en_ch.append(f'{i}.{j}')
        elif x['chunks'] != y['chunks']: ch_ch.append(f'{i}.{j}')
print(t, 'KP en 변경', len(en_ch), en_ch, '| chunks만 변경', len(ch_ch))
