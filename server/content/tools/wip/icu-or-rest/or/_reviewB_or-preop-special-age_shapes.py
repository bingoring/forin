# 오답 두 칸의 모양(손으로 단 표): S 같은 틀·세부 / P 앞 단계 / N 뒤 단계 / F 참인 사실(다른 틀)
import yaml, os
_d = yaml.safe_load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'or-preop-special-age.yaml')))
BEFORE = {f'{si}.{j}': 'SS' for si, s in enumerate(_d['situations']) for j in range(len(s['sentences']))}
BEFORE.update({'5.4': 'FF', '16.0': 'PP', '18.0': 'PS'})
AFTER = dict(BEFORE)
AFTER.update({
 '2.0': 'NS', '3.1': 'NF', '3.3': 'SP', '5.0': 'SF', '5.4': 'SF',
 '6.0': 'PN', '6.1': 'NS', '6.2': 'NP', '6.4': 'NS',
 '8.0': 'NS', '8.1': 'FF', '8.2': 'PS', '8.3': 'PF',
 '9.0': 'NP', '9.4': 'FN', '10.0': 'SF',
 '11.0': 'NS', '11.1': 'SF', '11.4': 'SP', '12.1': 'SP', '12.4': 'PF',
 '14.1': 'SN', '14.2': 'PF', '14.3': 'NS',
 '15.1': 'PF', '15.2': 'SF', '15.3': 'SP',
 '16.0': 'PF', '16.2': 'FF', '16.4': 'PF',
 '17.0': 'SF', '17.1': 'SP', '17.4': 'SF',
 '18.0': 'PF', '18.1': 'FF', '18.2': 'SF', '18.4': 'NF',
 '19.0': 'FF', '19.1': 'NS', '19.2': 'FF', '19.3': 'SF', '19.4': 'PF',
 '20.0': 'PF', '20.1': 'PF', '20.2': 'PF', '20.4': 'FF',
})
