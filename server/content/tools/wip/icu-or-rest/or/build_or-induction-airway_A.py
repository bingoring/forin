#!/usr/bin/env python3
"""or-induction-airway A(단어·뉘앙스) 빌드 — base에 v45 필드와 결정 11 정리, nuance를 얹는다."""
import glob, os, sys, yaml

HERE = os.path.dirname(os.path.abspath(__file__))
T = 'or-induction-airway'
BASE = os.path.join(HERE, f'base-{T}.yaml')
OUT = os.path.join(HERE, f'{T}.A.yaml')
CHG = os.path.join(HERE, f'changes-{T}.yaml')

# 결정 11 — 공통 쉬운 단어 목록 + 목록 밖 판단분(mom·why·give·look·fine·need = 6, 상한 10)
REMOVE_LIST = ['w-hand', 'w-room', 'w-know', 'w-head', 'w-time', 'w-minute', 'w-see', 'w-good']
REMOVE_JUDGE = ['w-mom', 'w-why', 'w-give', 'w-look', 'w-fine', 'w-need']
REMOVE = set(REMOVE_LIST + REMOVE_JUDGE)

# 헤드워드·ko 정리 (id 유지)
WORD_FIX = {
    'w-quick': dict(en='quickly', ipa='/ˈkwɪkli/', ko='빨리', why='문장이 quickly(부사)인데 형용사 헤드워드 — 부사로'),
    'w-immediate': dict(en='immediately', ipa='/ɪˈmiːdiətli/', ko='즉시', why='문장이 immediately(부사)인데 형용사 헤드워드 — 부사로'),
    'w-gentle': dict(en='gently', ipa='/ˈdʒɛntli/', ko='부드럽게', why='문장이 gently(부사)인데 형용사 헤드워드 — 부사로'),
    'w-fast': dict(ko='빠르게', why='태그된 문장 4개 중 3개(2.5·3.4·15.3)가 부사 용법이고 w-quick의 「빠른」과 ko가 겹쳤다'),
    'w-raise': dict(ko='높이다', why='w-lift와 ko가 「들어 올리다」로 겹쳐 가른다 — 11.2는 머리를 더 높이는 말'),
    'w-confirm': dict(ko='맞는지 확인하다', why='w-check와 ko가 「확인하다」로 겹쳐 가른다'),
}
NEW_FIELDS = ['cue', 'exKo', 'tag', 'distractorsEn', 'distractorsKo', 'chips', 'decoyChips']


def load_words():
    data = {}
    for f in sorted(glob.glob(os.path.join(HERE, f'add_{T}_A_words_*.yaml'))):
        for e in yaml.safe_load(open(f, encoding='utf-8')) or []:
            assert e['id'] not in data, f"dup word data {e['id']}"
            data[e['id']] = e
    return data


def load_nuance():
    data = {}
    for f in sorted(glob.glob(os.path.join(HERE, f'add_{T}_A_nuance_*.yaml'))):
        for e in yaml.safe_load(open(f, encoding='utf-8')) or []:
            assert e['sit'] not in data, f"dup nuance sit {e['sit']}"
            data[e['sit']] = e['items']
    return data


def main():
    base = yaml.safe_load(open(BASE, encoding='utf-8'))
    wd = load_words()
    nd = load_nuance()
    sent_ko = {s['en']: s['ko'] for sit in base['situations'] for s in sit['sentences']}
    changes = []

    words = []
    base_ids = [w['id'] for w in base['words']]
    for w in base['words']:
        wid = w['id']
        if wid in REMOVE:
            why = ('너무 쉬움 — 공통 쉬운 단어 목록(%s); 어느 문장도 태그하지 않게 됐다' % w['en']) if wid in REMOVE_LIST \
                else ('너무 쉬움 — 목록 밖 판단분(%s); 어느 문장도 태그하지 않게 됐다' % w['en'])
            changes.append({'kind': 'word-remove', 'id': wid, 'why': why})
            continue
        nw = dict(w)
        fx = WORD_FIX.get(wid)
        if fx:
            fields = [k for k in ('en', 'ipa', 'ko') if k in fx]
            for k in fields:
                nw[k] = fx[k]
            changes.append({'kind': 'word', 'id': wid, 'fields': fields, 'why': fx['why']})
        e = wd.get(wid)
        if e is None:
            sys.exit(f'단어 데이터 없음: {wid}')
        nw['cue'] = e['cue']
        nw['exKo'] = sent_ko[w['example']]
        nw['tag'] = e['tag']
        nw['distractorsEn'] = list(e['de'])
        nw['distractorsKo'] = list(e['dk'])
        nw['chips'] = [list(c) for c in e['ch']]
        nw['decoyChips'] = list(e['dc'])
        words.append(nw)
    extra = set(wd) - set(base_ids)
    if extra:
        sys.exit(f'base에 없는 단어 데이터: {sorted(extra)}')
    removed_data = set(wd) & REMOVE
    if removed_data:
        sys.exit(f'지운 단어에 데이터가 있다: {sorted(removed_data)}')

    sits = []
    for si, sit in enumerate(base['situations']):
        ns = dict(sit)
        sents = []
        for j, s in enumerate(sit['sentences']):
            s2 = dict(s)
            kept = [x for x in s['words'] if x not in REMOVE]
            if kept != s['words']:
                s2['words'] = kept
                dropped = [x for x in s['words'] if x in REMOVE]
                changes.append({'kind': 'sentence', 'situation': sit['title'], 'index': j, 'fields': ['words'],
                                'why': '쉬운 단어 태그 빼기: ' + ', '.join(dropped)})
                assert kept, f'문장 {si}.{j}에 태그가 하나도 안 남는다'
            sents.append(s2)
        ns['sentences'] = sents
        ids = {x for s in sents for x in s['words']}
        assert len(ids) >= 8, f'상황 {si} 단어 {len(ids)}개'
        if si in nd:
            ns['nuance'] = nd[si]
        sits.append(ns)

    out = {'theme': base['theme'], 'words': words, 'situations': sits}
    with open(OUT, 'w', encoding='utf-8') as f:
        yaml.safe_dump(out, f, allow_unicode=True, sort_keys=False, width=200)
    with open(CHG, 'w', encoding='utf-8') as f:
        yaml.safe_dump({'theme': T, 'changes': changes}, f, allow_unicode=True, sort_keys=False, width=200)
    print(f'words {len(words)}  situations {len(sits)}  nuance sits {len(nd)}  changes {len(changes)}')


main()
