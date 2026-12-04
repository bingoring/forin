#!/usr/bin/env python3
"""or-scrub-gowning A(단어·뉘앙스): base에 v45 필드와 nuance를 얹고 결정 11 정리를 한다."""
import glob, os, re, sys, yaml

HERE = os.path.dirname(os.path.abspath(__file__))
THEME = 'or-scrub-gowning'
BASE = os.path.join(HERE, f'base-{THEME}.yaml')
OUT = os.path.join(HERE, f'{THEME}.A.yaml')
CHG = os.path.join(HERE, f'changes-{THEME}.yaml')

REMOVE_COMMON = ['w-time', 'w-hand', 'w-now', 'w-patient', 'w-room', 'w-hour', 'w-see', 'w-come']
REMOVE_JUDGE = {
    'w-new': "'new glove/brush/pair' 세 문장뿐인 아주 쉬운 말이고 w-fresh(새로운)와 뜻이 겹친다",
    'w-big': "'a bigger gown' 한 문장뿐인 아주 쉬운 말이고 w-large와 ko(큰)가 같아 듣고 뜻 고르기에서 정답이 둘이 된다",
    'w-please': "'please' 두 문장뿐인 아주 쉬운 말",
    'w-two': "'two hours' 한 문장뿐인 아주 쉬운 숫자",
    'w-water': "'under water' 한 문장뿐인 아주 쉬운 말",
}
REMOVED = REMOVE_COMMON + list(REMOVE_JUDGE)

# 단어 필드 변경: id -> ({필드: 값}, 이유). example은 문장 en과 같게 두므로 en을 바꿀 때만 같이 바꾼다.
WORD_FIX = {
    'w-immediate': ({'en': 'immediately', 'ipa': '/ɪˈmiːdiətli/', 'ko': '즉시', 'example': 'My glove is torn, I need to reglove immediately.'},
                    "문장(15.1)은 부사 immediately인데 헤드워드가 형용사였다 — 부사 헤드워드로"),
    'w-drag': ({'ko': '끌려 닿다'}, "ko(스치다(끌다))가 w-brush(스치다)와 거의 같아 정답이 둘로 읽힌다. 문장은 소매가 테이블에 끌려 닿다"),
    'w-cut': ({'ko': '베인 상처'}, "w-wound와 ko(상처)가 같아 듣고 뜻 고르기에서 정답이 둘이 된다. 문장은 open cut(베인 상처)"),
    'w-change': ({'ko': '갈다'}, "w-swap과 ko(교체하다)가 같아 정답이 둘이 된다. 문장은 장갑을 갈다"),
    'w-touch': ({'ko': '만지다'}, "ko(닿다)가 태그된 문장 대부분(안쪽만 만지다·피부를 만지다·필드를 만지다)과 맞지 않는다"),
    'w-lab': ({'ko': '검사'}, "ko(검사실)가 'source patient labs'(검사 결과)와 맞지 않는다"),
    'w-source': ({'ko': '원천'}, "ko(근원)가 'source patient'(노출 원천 환자)와 맞지 않는다"),
    'w-pair': ({'ko': '한 켤레'}, "'fresh pair of gloves'는 한 켤레다. 한 짝이 아니다"),
    'w-cover': ({'ko': '덮다', 'example': "Let's cover the sleeve or start a regown right now."}, "태그된 문장 대부분이 동사(소매를 덮다·상처를 덮다)라 ko(덮개)와 맞지 않는다. 명사 문장(8.3)은 태그를 뺀다. 예문도 8.3(명사)에서 8.4로"),
    'w-double': ({'example': "This is an ortho case with sharp hardware, so let's double glove."}, "예문이 'doubles back'(되돌아오다) 문장이라 태그를 뺀 문장이다 — 이중 장갑 문장으로 바꾼다"),
}

# 문장 태그 변경: (상황 index, 문장 index) -> (뺄 id 목록, 이유)
SENT_TAG = {
    (3, 0): (['w-double'], "'doubles back'(되돌아오다)은 헤드워드 ko(두 겹의)와 맞지 않는다"),
    (10, 2): (['w-double'], "'Double-check'(재확인하다)는 헤드워드 ko(두 겹의)와 맞지 않는다"),
    (7, 0): (['w-over'], "'start over'(처음부터 다시)는 헤드워드 ko(~너머로)와 맞지 않는다"),
    (7, 3): (['w-brush'], "명사 brush(솔)는 헤드워드 ko(스치다)와 맞지 않는다"),
    (8, 3): (['w-cover'], "명사 cover(덮개)는 헤드워드 ko(덮다)와 맞지 않는다"),
    (11, 0): (['w-reach'], "'reached over'(손을 뻗다)는 헤드워드 ko(도달하다)와 맞지 않는다"),
    (12, 0): (['w-open'], "'open cut'(열린 상처)은 헤드워드 ko(열다)와 맞지 않는다"),
    (12, 1): (['w-open'], "'open lesion'(열린 병변)은 헤드워드 ko(열다)와 맞지 않는다"),
    (13, 0): (['w-break'], "'barrier breaks down'(무너지다)은 헤드워드 ko(중단하다)와 맞지 않는다"),
    (17, 0): (['w-get', 'w-sharp', 'w-step'], "'got a needlestick'(찔리다)·'sharps injury steps'(절차)는 헤드워드 ko와 맞지 않는다"),
    (17, 1): (['w-sharp'], "'sharps injury'의 sharps는 명사(날카로운 물품)라 헤드워드 ko(날카로운)와 맞지 않는다"),
    (18, 0): (['w-break', 'w-up'], "'break in technique'(위반)는 명사, 'cover it up'(덮어 버리다)은 헤드워드 ko와 맞지 않는다"),
    (19, 0): (['w-open'], "'crash open'(응급 개복)은 헤드워드 ko(열다)와 맞지 않는다"),
    (19, 2): (['w-break'], "명사 break(위반)는 헤드워드 ko(중단하다)와 맞지 않는다"),
    (19, 4): (['w-break'], "명사 break(위반)는 헤드워드 ko(중단하다)와 맞지 않는다"),
}


def norm(s):
    return re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()


def load(pattern):
    data = {}
    for fn in sorted(glob.glob(os.path.join(HERE, pattern))):
        d = yaml.safe_load(open(fn, encoding='utf-8'))
        for k, v in d.items():
            if k in data:
                sys.exit(f'duplicate data {k}')
            data[k] = v
    return data


SPECIAL = {'y', 'n', 'on', 'off', 'yes', 'no', 'true', 'false', 'null', '~'}


def str_rep(dumper, s):
    if s.lower() in SPECIAL:
        return dumper.represent_scalar('tag:yaml.org,2002:str', s, style='"')
    return dumper.represent_scalar('tag:yaml.org,2002:str', s)


yaml.add_representer(str, str_rep)


def main():
    base = yaml.safe_load(open(BASE, encoding='utf-8'))
    wdata = load(f'add_{THEME}_A_words_*.yaml')
    ndata = load(f'add_{THEME}_A_nuance_*.yaml')
    changes = []

    sent_ko = {}
    for si, s in enumerate(base['situations']):
        for i, x in enumerate(s['sentences']):
            sent_ko[norm(x['en'])] = x['ko']
            before = list(x['words'])
            drop, why = SENT_TAG.get((si, i), ([], ''))
            after = [w for w in before if w not in REMOVED and w not in drop]
            if after != before:
                removed = [w for w in before if w not in after]
                easy = [w for w in removed if w in REMOVED]
                parts = []
                if easy:
                    parts.append('너무 쉬운 단어 정리')
                if why:
                    parts.append(why)
                changes.append({'kind': 'sentence', 'situation': s['title'], 'index': i, 'fields': ['words'],
                                'why': '뺌 ' + ', '.join(removed) + ' — ' + '; '.join(parts)})
                x['words'] = after
            if not x['words']:
                print('EMPTY words:', s['title'], i, x['en'])

    words = [w for w in base['words'] if w['id'] not in REMOVED]
    used = {t for s in base['situations'] for x in s['sentences'] for t in x['words']}
    for w in words:
        if w['id'] not in used:
            print('UNUSED word', w['id'])
    miss = []
    for w in words:
        d = wdata.get(w['id'])
        if d is None:
            miss.append(w['id'])
            continue
        if w['id'] in WORD_FIX:
            w.update(WORD_FIX[w['id']][0])
        exko = sent_ko.get(norm(w['example']))
        if exko is None:
            sys.exit(f"no sentence matches example of {w['id']}: {w['example']}")
        w['exKo'] = exko
        w['cue'] = d['c']
        w['tag'] = d['t']
        w['distractorsEn'] = d['e']
        w['distractorsKo'] = d['k']
        w['chips'] = d['ch']
        w['decoyChips'] = d['d']
    if miss:
        sys.exit(f'missing word data: {miss}')
    extra = set(wdata) - {w['id'] for w in words}
    if extra:
        sys.exit(f'word data for unknown/removed ids: {sorted(extra)}')
    base['words'] = words

    titles = {s['title'] for s in base['situations']}
    if set(ndata) != titles:
        sys.exit(f'nuance titles mismatch: {sorted(titles ^ set(ndata))}')
    for s in base['situations']:
        s['nuance'] = ndata[s['title']]
        ids = {w for x in s['sentences'] for w in x['words']}
        if len(ids) < 8:
            print(f"V3 floor {s['title']} {len(ids)}")

    ch = []
    for wid in REMOVE_COMMON:
        ch.append({'kind': 'word-remove', 'id': wid, 'why': f'너무 쉬움 — 공통 쉬운 단어 목록({wid[2:]}); 어느 문장도 태그하지 않게 됐다'})
    for wid, why in REMOVE_JUDGE.items():
        ch.append({'kind': 'word-remove', 'id': wid, 'why': why + '; 어느 문장도 태그하지 않게 됐다'})
    for wid, (fields, why) in WORD_FIX.items():
        ch.append({'kind': 'word', 'id': wid, 'fields': list(fields), 'why': why})
    ch.extend(changes)
    with open(CHG, 'w', encoding='utf-8') as f:
        yaml.dump({'theme': THEME, 'changes': ch}, f, allow_unicode=True, sort_keys=False, width=1000)
    with open(OUT, 'w', encoding='utf-8') as f:
        yaml.dump(base, f, allow_unicode=True, sort_keys=False, width=1000)
    print(f'words {len(words)} situations {len(base["situations"])} changes {len(ch)}')


main()
