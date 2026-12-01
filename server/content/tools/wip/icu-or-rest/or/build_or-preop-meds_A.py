#!/usr/bin/env python3
"""or-preop-meds A(단어·뉘앙스): base에 v45 필드와 nuance를 얹고 결정 11 정리를 한다."""
import glob, os, re, sys, yaml

HERE = os.path.dirname(os.path.abspath(__file__))
THEME = 'or-preop-meds'
BASE = os.path.join(HERE, f'base-{THEME}.yaml')
OUT = os.path.join(HERE, f'{THEME}.A.yaml')
CHG = os.path.join(HERE, f'changes-{THEME}.yaml')

REMOVE_COMMON = ['w-name', 'w-morning', 'w-time', 'w-today', 'w-doctor', 'w-patient', 'w-body', 'w-hand',
                 'w-home', 'w-room', 'w-know', 'w-hour', 'w-minute', 'w-now']
REMOVE_JUDGE = {
    'w-thing': "'the right thing' 한 문장뿐인 아주 쉬운 말이라 가르칠 값이 적다",
    'w-right': "'right now'(지금 바로)에 붙은 태그가 대부분이라 헤드워드 ko(옳은)와 맞지 않고, w-rightaway가 이미 있다",
    'w-new': "'the new number' 한 문장뿐인 아주 쉬운 말",
}
REMOVED = REMOVE_COMMON + list(REMOVE_JUDGE)

KO_FIX = {
    'w-check': ('점검하다', 'w-confirm과 ko(확인하다)가 같아 듣고 뜻 고르기에서 정답이 둘이 된다'),
    'w-correctly': ('올바르게', 'w-exactly와 ko(정확하게)가 같아 정답이 둘이 된다. 문장은 correctly held(올바르게 중단)'),
    'w-fast': ('빨리', 'w-quickly와 ko(빠르게)가 같아 정답이 둘이 된다. 문장은 breathing fast·need them fast'),
    'w-shot': ('주사(한 대)', 'w-injection과 ko(주사)가 같아 정답이 둘이 된다. 문장은 heparin shots(자가 주사 한 대씩)'),
    'w-concerned': ('우려되는', 'w-worried(걱정하는)와 ko(걱정되는)가 거의 같아 정답이 둘로 읽힌다. 문장은 I\'m concerned(우려돼요)'),
    'w-stat': ('긴급히', 'w-rightaway와 ko(즉시)가 같아 듣고 뜻 고르기에서 정답이 둘이 된다. stat은 의료진 사이에서 바로 해 달라는 긴급 표시'),
    'w-place': ('놓다', "ko(두다)가 'stent placed(삽입)'와 'where your pump is placed(착용)'에 어색하다. 자리에 놓다·넣다로"),
}

# 문장 태그 추가 변경: (상황 제목, index) -> (뺄 id 목록, 이유)
SENT_TAG = {
    ('저혈당 의식 저하', 2): (['w-set'], "'set of hands'(도와줄 손)는 헤드워드 ko(설정하다)와 맞지 않아 태그를 뺀다"),
    ('항응고제 미중단 응급 출혈', 4): (['w-get'], "'get ... ready'(준비하다)는 헤드워드 ko(가져오다)와 맞지 않아 태그를 뺀다"),
    ('인슐린 펌프 착용', 3): (['w-sure'], "'make sure'(확인하다)는 헤드워드 ko(확실한)와 맞지 않아 태그를 뺀다"),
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
    for s in base['situations']:
        for i, x in enumerate(s['sentences']):
            sent_ko[norm(x['en'])] = x['ko']
            before = list(x['words'])
            drop, why = SENT_TAG.get((s['title'], i), ([], ''))
            after = [w for w in before if w not in REMOVED and w not in drop]
            if after != before:
                removed = [w for w in before if w not in after]
                changes.append({'kind': 'sentence', 'situation': s['title'], 'index': i, 'fields': ['words'],
                                'why': '뺌 ' + ', '.join(removed) + (f' — {why}' if why else ' — 너무 쉬운 단어 정리')})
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
        if w['id'] in KO_FIX:
            w['ko'] = KO_FIX[w['id']][0]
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
    for wid, (ko, why) in KO_FIX.items():
        ch.append({'kind': 'word', 'id': wid, 'fields': ['ko'], 'why': why})
    ch.extend(changes)
    with open(CHG, 'w', encoding='utf-8') as f:
        yaml.dump({'theme': THEME, 'changes': ch}, f, allow_unicode=True, sort_keys=False, width=1000)
    with open(OUT, 'w', encoding='utf-8') as f:
        yaml.dump(base, f, allow_unicode=True, sort_keys=False, width=1000)
    print(f'words {len(words)} situations {len(base["situations"])} changes {len(ch)}')


main()
