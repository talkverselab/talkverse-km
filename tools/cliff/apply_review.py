#!/usr/bin/env python3
"""낱말 뜻 검수 답(data/cliff/gemini/raw/w*.txt) → data/cliff/km_words_final.tsv (balanced 상위 1,500 기준).

  python3 tools/cliff/apply_review.py

받는 것: 뜻·품사 고침, 「뺌」(토막·사람 이름), 표준 철자(같은 낱말이 표에 이미 있으면 겹치는 줄을 빼고, 없으면 철자를 바꿈).
받지 않는 것은 아래 KEEP(검수가 틀렸거나 뺄 까닭이 약한 줄)·OVERRIDE(뜻을 합쳐 쓴 줄).
남은 「조각」「불확실」 줄은 뺀다. 순위는 balanced 순위 그대로 둔다(앱에 넣을 때 다시 매김).
"""
import csv, glob, re, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
KEEP = {366, 307, 1106, 838, 1156, 1054, 792,   # 뜻 고침을 받지 않음(កាន់ 은 쏘다가 아님, ហ៊ុន 은 주식 뜻이 맞음 …)
        439, 490, 1367, 778, 1239, 1467}        # 빼지 않음(អា·អូខេ 는 입말에서 흔함, បរិសុទ្ធ 은 낱말, 지명 셋)
OVERRIDE = {195: ('접미', '~함, ~성(명사를 만드는 말)'), 233: ('형', '비싸다, 값'), 911: ('동', '만들어 내다, 만들어지다'),
            923: ('명', '~함(명사를 만드는 말), ~든 ~든')}
DROP = {975, 738, 1037, 1156}  # ទ័រ — ត្រាក់ទ័រ 의 토막 · ប៉ូលិស·ក្លិប 은 겹치는 다른 철자 · អេ 는 영어 글자 이름
rows = [r for r in csv.reader(open(R / 'data/cliff/km_top_ko.tsv', encoding='utf-8'), delimiter='\t')][1:]
by = {int(r[6]): r for r in rows if r[6] and int(r[6]) <= 1500}
have = {r[1] for r in by.values()}
KH = re.compile(r'[ក-៿]+')
st = dict(fix=0, drop=0, dup=0, respell=0, frag=0)
out = {}
for k, r in by.items():
    out[k] = [r[1], r[2], r[3], r[4]]
for f in sorted(glob.glob(str(R / 'data/cliff/gemini/raw/w*.txt'))):
    for l in open(f, encoding='utf-8'):
        m = re.match(r'(\d+)\|(고침|뺌)\|([^|]*)\|([^|]*)\|(.*)', l.strip())
        if not m or int(m[1]) not in out or int(m[1]) in KEEP: continue
        k = int(m[1]); o = out[k]
        if m[2] == "뺌":
            del out[k]; st['drop'] += 1; continue
        if k in OVERRIDE:
            o[1], o[2] = OVERRIDE[k]; o[3] = ''; st['fix'] += 1; continue
        if '표준 철자' in m[5]:
            cand = KH.findall(m[5].split('표준 철자')[1].split('(')[0])
            std = cand[-1] if cand else ''
            if std and std != o[0]:
                if std in have: del out[k]; st['dup'] += 1; continue
                have.add(std); o[0] = std; st['respell'] += 1
        if m[4].strip() and m[4].strip() != o[2]:
            o[2] = m[4].strip(); st['fix'] += 1
        if m[3].strip() in ('대', '명', '동', '형', '부', '전치', '접속', '조동', '감탄', '분류사', '접두', '접미', '어말'): o[1] = m[3].strip()
        if o[3] in ('조각', '불확실'): o[3] = ''
for k in DROP:
    if out.pop(k, None): st['drop'] += 1
for k in [k for k, o in out.items() if o[3] in ('조각', '불확실')]:
    del out[k]; st['frag'] += 1
# 한국어 동음이의 뜻 — 번역 원고가 한국어 뜻을 열쇠로 쓰므로 서로 다른 낱말의 뜻이 같은 글자가 되지 않게 한다
KO_FIX = {'កប់': '묻다(땅에)', 'ក្រណាត់': '천, 옷감', 'កប៉ាល់': '배(선박)', 'ពោះ': '배(몸)', 'ធ្មេញ': '이, 치아', 'ទាក់ទាញ': '끌다, 마음을 끌다', 'ជំងឺ': '병, 질병', 'ចម្ងាយ': '거리, 떨어진 정도', 'ផ្សារ': '시장, 장터'}
for o in out.values():
    if o[0] in KO_FIX: o[2] = KO_FIX[o[0]]
with open(R / 'data/cliff/km_words_final.tsv', 'w', encoding='utf-8') as f:
    f.write('balanced순위\t크메르어\t품사\t뜻\t비고\n')
    for k in sorted(out): f.write('\t'.join([str(k)] + out[k]) + '\n')
print(len(out), '낱말 남음 ·', st)
