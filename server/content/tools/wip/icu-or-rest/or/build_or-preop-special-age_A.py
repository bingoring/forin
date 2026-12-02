#!/usr/bin/env python3
"""or-preop-special-age A(단어·뉘앙스): base에 v45 필드와 nuance를 얹고 결정 11 정리를 한다."""
import glob, os, re, sys, yaml

HERE = os.path.dirname(os.path.abspath(__file__))
THEME = 'or-preop-special-age'
BASE = os.path.join(HERE, f'base-{THEME}.yaml')
OUT = os.path.join(HERE, f'{THEME}.A.yaml')
CHG = os.path.join(HERE, f'changes-{THEME}.yaml')

REMOVE_COMMON = ['w-name', 'w-today', 'w-morning', 'w-minute', 'w-room']
REMOVE_JUDGE = {
    'w-door': '간호사가 이미 아는 쉬운 말(isolette door의 door)이고 같은 문장에 배울 말이 많다',
    'w-arm': '간호사가 이미 아는 쉬운 신체 부위 말이고 두 문장 모두 다른 단어가 더 배울 만하다',
    'w-age': '간호사가 이미 아는 쉬운 말이고 같은 문장에 dose·calculate·weight가 있다',
}
REMOVED = REMOVE_COMMON + list(REMOVE_JUDGE)

KO_FIX = {
    'w-dry': ('탈수된', "문장은 'he's dry'(탈수 상태)인데 ko '건조한'은 피부가 마른 것으로 읽힌다"),
    'w-double': ('중복되다', "문장은 'gets missed or doubled'(약이 중복되다)인데 ko '두 번'은 맞지 않는다"),
    'w-bleed': ('출혈', "문장은 'bleeding risk'(출혈 위험)인데 ko '출혈되다'는 어색하다"),
    'w-numb': ('무감각하게 하다', "문장은 'numbing cream'(감각을 둔하게 하는 크림)인데 ko '마비시키다'는 근육 마비로 읽힌다"),
    'w-apply': ('적용하다', "16-0 'apply positive pressure'(적용하다)와 14-2 'applies'가 있어 '적용되다'보다 '적용하다'가 두 문장에 맞는다"),
    'w-file': ('보관 기록', 'w-record와 ko(기록)가 같아 듣고 뜻 고르기에서 정답이 둘이 된다. 문장은 on file(보관된 기록)'),
    'w-temp': ('체온(약어)', 'w-temperature와 ko(체온)가 같아 정답이 둘이 된다. temp는 체온의 줄임말'),
}

# 문장 태그 변경: (상황 제목, index) → (뺄 id, 더할 id, 이유)
SENT_TAG = {
    ('소아 정맥로 확보 배려', 2): (['w-quick'], ['w-quickly'], "'as quickly and gently'의 quickly는 부사라 헤드워드 quick(빠른)과 맞지 않아 부사 단어 quickly로 바꿔 태그한다"),
    ('노쇠 환자 수술 위험 재논의', 4): (['w-push'], [], "'push him into a bad outcome'의 push는 몰아가다라 헤드워드 push(투여하다)와 맞지 않아 태그를 뺀다"),
    ('노인 사전연명의향 확인', 2): (['w-will'], [], "'The team will discuss'의 will은 조동사라 헤드워드 will(유언장)과 맞지 않아 태그를 뺀다"),
}


def norm(s):
    return re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()


def load_yaml_files(kind):
    data = {}
    for fn in sorted(glob.glob(os.path.join(HERE, f'add_{THEME}_A_{kind}_*.yaml'))):
        d = yaml.safe_load(open(fn, encoding='utf-8'))
        for k, v in d.items():
            if k in data:
                sys.exit(f'duplicate {kind} data {k}')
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
    wdata = load_yaml_files('words')
    ndata = load_yaml_files('nuance')
    changes = []

    sent_ko = {}
    for s in base['situations']:
        for i, x in enumerate(s['sentences']):
            sent_ko[norm(x['en'])] = x['ko']
            before = list(x['words'])
            after = [w for w in before if w not in REMOVED]
            drop, add, why = SENT_TAG.get((s['title'], i), ([], [], ''))
            after = [w for w in after if w not in drop] + [a for a in add if a not in after]
            if after != before:
                removed = [w for w in before if w not in after]
                added = [w for w in after if w not in before]
                msg = []
                if removed:
                    msg.append('뺌 ' + ', '.join(removed))
                if added:
                    msg.append('더함 ' + ', '.join(added))
                changes.append({'kind': 'sentence', 'situation': s['title'], 'index': i, 'fields': ['words'],
                                'why': '; '.join(msg) + (f' — {why}' if why else ' — 너무 쉬운 단어 정리')})
                x['words'] = after
            if not x['words']:
                print('EMPTY words:', s['title'], i, x['en'])

    words = [w for w in base['words'] if w['id'] not in REMOVED]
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

    titles = {s['title'] for s in base['situations']}
    if set(ndata) != titles:
        sys.exit(f'nuance titles mismatch: {sorted(titles ^ set(ndata))}')
    for s in base['situations']:
        s['nuance'] = ndata[s['title']]
        ids = {w for x in s['sentences'] for w in x['words']}
        if len(ids) < 8:
            sys.exit(f"V3 floor {s['title']} {len(ids)}")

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

    base['words'] = words
    with open(OUT, 'w', encoding='utf-8') as f:
        yaml.dump(base, f, allow_unicode=True, sort_keys=False, width=1000)
    print(f'words {len(words)} situations {len(base["situations"])} changes {len(ch)}')


main()
