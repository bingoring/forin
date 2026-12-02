#!/usr/bin/env python3
"""or-sterile-field A 빌드: base에 v45 단어 필드·nuance를 얹고 결정 11 정리를 적용한다."""
import glob, os, sys, yaml

HERE = os.path.dirname(os.path.abspath(__file__))
TH = 'or-sterile-field'
BASE = os.path.join(HERE, f'base-{TH}.yaml')
OUT = os.path.join(HERE, f'{TH}.A.yaml')
CHG = os.path.join(HERE, f'changes-{TH}.yaml')

# ---- 결정 11 정리 ----
REMOVE = {  # id -> 이유
    'w-now': '너무 쉬움(공통 목록)', 'w-patient': '너무 쉬움(공통 목록)', 'w-body': '너무 쉬움(공통 목록)',
    'w-hand': '너무 쉬움(공통 목록)', 'w-head': '너무 쉬움(공통 목록)', 'w-know': '너무 쉬움(공통 목록)',
    'w-go': '너무 쉬움(공통 목록)', 'w-see': '너무 쉬움(공통 목록)', 'w-come': '너무 쉬움(공통 목록)',
    'w-good': '너무 쉬움(공통 목록) — 문장에서는 for good(영구히)라 헤드워드 ko와도 어긋남',
    'w-here': '너무 쉬움 — over here의 일부', 'w-everything': '너무 쉬움', 'w-everyone': '너무 쉬움',
    'w-something': '너무 쉬움', 'w-thank': '너무 쉬움', 'w-later': '너무 쉬움',
    'w-up': '헤드워드 ko(위로)가 cover up(덮다)과 어긋나고 간호사가 이미 아는 말',
    'w-flash': 'flash sterilization은 낡은 용어 — 지금은 immediate-use steam sterilization(IUSS). 카드로 가르치지 않음',
}
KO = {
    'w-need': ('필요하다', '문장은 모두 동사 need라 명사 ko(필요)와 어긋남'),
    'w-check': ('점검하다', 'w-confirm(확인하다)과 ko가 같아 듣고 뜻 고르기에서 정답이 둘이 됨'),
    'w-assume': ('가정하다', 'w-consider(간주하다)와 ko가 같음'),
    'w-section': ('부분', 'w-area·w-zone과 ko(구역)가 같음'),
    'w-zone': ('영역', 'w-area·w-section과 ko(구역)가 같음'),
    'w-pack': ('멸균 팩', 'w-package(포장)와 ko가 같음 — 개별 포장 한 개를 가리킴'),
    'w-grab': ('챙기다', 'w-pick(집다)과 ko가 같음'),
    'w-pick': ('집어 올리다', 'w-grab과 ko가 같음'),
    'w-note': ('적어 두다', 'w-document(기록하다)와 ko가 같음'),
    'w-document': ('문서로 기록하다', 'w-note와 ko가 같음'),
    'w-quick': ('신속히', 'w-fast(빠르게)와 ko가 같음'),
    'w-break': ('깨짐', '태그된 문장 대부분이 명사(a break in sterility)라 동사 ko(깨지다)와 어긋남'),
    'w-turn': ('돌려 처리하다', 'turn it around의 뜻과 어긋남(회전시키다)'),
    'w-cover': ('덮다, 덮개', '태그된 문장 4개 중 3개가 동사 cover — 명사 ko(덮개)만으로는 어긋남'),
}
EN_CHANGE = {'w-quick': {'en': 'quickly', 'ipa': '/ˈkwɪkli/', 'why': '부사 문장(quickly)에 붙은 형용사 헤드워드를 부사로'}}
EXAMPLE_CHANGE = {
    'w-prolong': ('Prolonged exposure raises the contamination risk.', '예문에 헤드워드(prolonged)가 없어 문장 14.1로 바꿈'),
    'w-break': ('There was a break in sterility and I have to document it.', 'ko를 명사(깨짐)로 바꿔서 예문도 명사 용법(문장 20.0)으로'),
}
# (상황 index, 문장 index) -> 뺄 태그
UNTAG_EXTRA = {
    'w-set': [(8, 1), (8, 4), (16, 2), (16, 4), (17, 2), (17, 4)],   # set aside·세트(명사)는 헤드워드 ko와 다름
    'w-over': [(10, 2)],  # over here — 헤드워드 ko(너머로)와 다름
}
EXTRA_WHY = {
    'w-set': '헤드워드 ko(정리되다)가 set aside·verified set(명사)과 맞지 않아 그 문장에서 태그를 뺌',
    'w-over': 'over here의 over는 헤드워드 ko(너머로)와 다름',
}

ICONS = set('baby bandage bell board bulb calendar chartup check coffee compass cross faceAngry faceWorried gear handshake2 home hospital lab lock magnify me mic monitor pencil pill plane pushpin scalpel shield siren speaker speech star stetho trophy'.split())


def main():
    base = yaml.safe_load(open(BASE, encoding='utf-8'))
    add = {}
    for f in sorted(glob.glob(os.path.join(HERE, f'add_{TH}_A_words_*.yaml'))):
        for e in yaml.safe_load(open(f, encoding='utf-8')):
            assert e['id'] not in add, e['id']
            add[e['id']] = e
    # 문장 ko 사전
    ex_ko = {}
    for sit in base['situations']:
        for s in sit['sentences']:
            ex_ko.setdefault(s['en'], s['ko'])

    changes = []
    words = []
    for w in base['words']:
        wid = w['id']
        if wid in REMOVE:
            changes.append({'kind': 'word-remove', 'id': wid, 'why': REMOVE[wid]})
            continue
        n = dict(w)
        fields = []
        if wid in KO:
            n['ko'] = KO[wid][0]; fields.append('ko')
        if wid in EN_CHANGE:
            n['en'] = EN_CHANGE[wid]['en']; n['ipa'] = EN_CHANGE[wid]['ipa']; fields += ['en', 'ipa']
        if wid in EXAMPLE_CHANGE:
            n['example'] = EXAMPLE_CHANGE[wid][0]; fields.append('example')
        if fields:
            whys = []
            if wid in KO: whys.append(KO[wid][1])
            if wid in EN_CHANGE: whys.append(EN_CHANGE[wid]['why'])
            if wid in EXAMPLE_CHANGE: whys.append(EXAMPLE_CHANGE[wid][1])
            why = ' / '.join(whys)
            changes.append({'kind': 'word', 'id': wid, 'fields': fields, 'why': why})
        a = add.pop(wid)
        assert n['icon'] in ICONS, (wid, n['icon'])
        n['exKo'] = ex_ko[n['example']]
        n['cue'] = a['cue']
        n['tag'] = a['tag']
        n['distractorsEn'] = a['de']
        n['distractorsKo'] = a['dk']
        n['chips'] = a['ch']
        n['decoyChips'] = a['dc']
        words.append(n)
    assert not add, f'base에 없는 id: {sorted(add)}'

    sits = []
    for si, sit in enumerate(base['situations']):
        sit = dict(sit)
        sents = []
        for xi, s in enumerate(sit['sentences']):
            s = dict(s)
            ws = [x for x in s['words'] if x not in REMOVE]
            for wid, locs in UNTAG_EXTRA.items():
                if (si, xi) in locs and wid in ws:
                    ws.remove(wid)
            if ws != s['words']:
                changes.append({'kind': 'sentence', 'situation': sit['title'], 'index': xi, 'fields': ['words'],
                                'why': '쉬운 말·낡은 용어·헤드워드와 뜻이 다른 태그를 뺌'})
                s['words'] = ws
            sents.append(s)
        sit['sentences'] = sents
        sits.append(sit)

    # 뉘앙스
    nuance = {}
    for f in sorted(glob.glob(os.path.join(HERE, f'add_{TH}_A_nuance_*.yaml'))):
        for e in yaml.safe_load(open(f, encoding='utf-8')):
            assert e['sit'] not in nuance, e['sit']
            nuance[e['sit']] = e['nuance']
    for si, sit in enumerate(sits):
        if si in nuance:
            lst = []
            for n in nuance[si]:
                n = dict(n)
                if 'ex' in n:
                    sent = sit['sentences'][n.pop('ex')]
                    n['example'] = sent['en']
                    n['exKo'] = sent['ko']
                lst.append(n)
            sit['nuance'] = lst

    out = {'theme': base['theme'], 'words': words, 'situations': sits}
    with open(OUT, 'w', encoding='utf-8') as fh:
        yaml.safe_dump(out, fh, allow_unicode=True, sort_keys=False, width=200)
    with open(CHG, 'w', encoding='utf-8') as fh:
        yaml.safe_dump({'theme': TH, 'changes': changes}, fh, allow_unicode=True, sort_keys=False, width=200)
    print('words', len(words), 'changes', len(changes), 'nuance sits', len(nuance))


if __name__ == '__main__':
    main()
