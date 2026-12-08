#!/usr/bin/env python3
"""낱말 뜻 번역(data/cliff/tr/<코드>.tsv, 번호·번역) → data/i18n/content_tr/<코드>/cliff.json {한국어 뜻: 번역}.

  python3 tools/cliff/tr_merge.py

같은 한국어 뜻이 여러 낱말에 달렸으면 먼저 나온(순위 높은) 번역을 쓴다. 줄 수·번호·한글 남김을 검사해 어긋나면 그 언어는 넣지 않는다.
"""
import json, re, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
src = [l.rstrip('\n').split('\t') for l in open(R / 'data/cliff/tr/src.tsv', encoding='utf-8') if l.strip()]
for p in sorted((R / 'data/cliff/tr').glob('*.tsv')):
    if p.stem == 'src': continue
    L = [l.rstrip('\n').split('\t') for l in open(p, encoding='utf-8') if l.strip()]
    bad = [l for l in L if len(l) != 2 or not l[1].strip() or re.search('[가-힣]', l[-1])]
    if [l[0] for l in L] != [s[0] for s in src] or bad:
        print(p.stem, '어긋남 — 줄', len(L), '나쁜 줄', len(bad)); continue
    out = {}
    for s, l in zip(src, L): out.setdefault(s[3].strip(), l[1].strip())
    d = R / 'data/i18n/content_tr' / p.stem
    (d / 'cliff.json').write_text(json.dumps(out, ensure_ascii=False, indent=0) + '\n', encoding='utf-8')
    print(p.stem, len(out))
