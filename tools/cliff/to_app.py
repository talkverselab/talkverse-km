#!/usr/bin/env python3
"""확정 낱말표(data/cliff/km_words_final.tsv) → 앱 절벽 단어 자료 assets/data/wordsets/km_cliff_words.json.

  python3 tools/cliff/to_app.py

순위는 balanced(구어를 더 친 것, 사용자 결정 2026-12-08) 기준. 토막·이름을 뺀 뒤 1번부터 다시 매기고,
구간 끝(ends)은 km_cliff_summary.json 의 balanced 경계를 「그 순위까지 남은 낱말 수」로 옮긴다.
한글 독음(rd)은 아직 없다 — 빈 값. 화면은 words·conv·ends 를 읽는다. lib/services/cliff_service.dart 의
kWordCliffs·kWordCap·kWordCapPct 를 찍힌 값으로 맞출 것.
"""
import csv, json, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
S = json.load(open(R / 'data/cliff/km_cliff_summary.json'))['mixes']['balanced']
rows = [r for r in csv.reader(open(R / 'data/cliff/km_words_final.tsv', encoding='utf-8'), delimiter='\t')][1:]
orig = [int(r[0]) for r in rows]
ends = [sum(1 for o in orig if o <= e) for e in S['ends']] + [len(rows)]
def tier(n):
    for i, e in enumerate(ends, 1):
        if n <= e: return f'R{i}'
words = [{'r': n, 'w': r[1], 'rd': '', 'ko': r[3].strip(), 'g': tier(n)} for n, r in enumerate(rows, 1)]
out = {'_meta': '절벽 단어 화면용 · tools/cliff/to_app.py', 'ends': ends, 'words': words, 'conv': []}
json.dump(out, open(R / 'assets/data/wordsets/km_cliff_words.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(words), '낱말 · 구간 끝', ends, '· 원래 경계', S['ends'], '· 1,500 누적', S['coverage_at']['1500'])
