#!/usr/bin/python3
"""밑글 + 검수에서 받은 고침 → 확정본.
  /usr/bin/python3 tools/newconv/apply_review.py l3_fr
읽음: data/newconv/draft/<묶음>.txt · data/newconv/gemini/fix/<묶음>.json
  {"lines": {"<편 번호 두 자리>:<줄 번호>": ["고친 크메르어 또는 null", "고친 한국어 또는 null"]},
   "exp":   {"<편 번호>:<밑글의 표현 크메르어>": ["크메르어 또는 null", "한국어 또는 null", "언제 또는 null"]}}
씀: data/newconv/review/<묶음>.txt (줄 끝에 출처 draft·gemini). 검사: 고침이 다 쓰였는지 · 표현이 대사에 들어 있는지 · 금지 철자."""
import sys, json, pathlib, re
lv = sys.argv[1]
root = pathlib.Path(__file__).resolve().parents[2] / 'data/newconv'
fx = json.loads((root / 'gemini/fix' / f'{lv}.json').read_text(encoding='utf-8'))
F, X = fx.get('lines', {}), fx.get('exp', {})
out = [f'# {lv} 확정본 — Claude 밑글 → Gemini 검수 반영(검수 답 data/newconv/gemini/raw/{lv}_*.md, 받은 고침 data/newconv/gemini/fix/{lv}.json). 줄: 화자|크메르어|한국어|감정|출처(draft·gemini)']
ep, k, used, ux, eps, bad = None, 0, set(), set(), {}, []
for ln in (root / 'draft' / f'{lv}.txt').read_text(encoding='utf-8').splitlines():
    if ln.startswith('#') or not ln.strip(): continue
    p = ln.split('|')
    if ln.startswith('@'):
        ep, k = p[0][-2:], 0; eps[ep] = {'t': [], 'x': []}; out.append(ln); continue
    if p[0] == '+':
        key = f'{ep}:{p[1]}'
        if key in X:
            a, b, c = X[key]; ux.add(key); p[1] = a or p[1]; p[2] = b or p[2]; p[3] = c or p[3]
        eps[ep]['x'].append(p[1]); out.append('|'.join(p)); continue
    k += 1; s = 'draft'; key = f'{ep}:{k}'
    if key in F:
        a, b = F[key]; used.add(key)
        if a and a != p[1]: p[1] = a; s = 'gemini'
        if b: p[2] = b
    eps[ep]['t'].append(p[1]); out.append('|'.join(p + [s]))
if used != set(F): bad.append(('안 쓰인 줄 고침', sorted(set(F) - used)))
if ux != set(X): bad.append(('안 쓰인 표현 고침', sorted(set(X) - ux)))
for e, d in eps.items():
    body = ' '.join(d['t'])
    if len(d['t']) != 14 or len(d['x']) != 3: bad.append((e, '줄 수', len(d['t']), len(d['x'])))
    for x in d['x']:
        parts = [q.strip() for q in re.split(r'…|\.\.\.', x) if q.strip()]
        if not all(q in body for q in parts): bad.append((e, '표현이 대사에 없음', x))
txt = '\n'.join(out) + '\n'
for w in ('អ៊ីចឹង', 'អោយ'):
    if w in txt: bad.append(('금지 철자', w, txt.count(w)))
if any('|' in v for pair in list(F.values()) + list(X.values()) for v in pair if v): bad.append(('고침 안에 | 있음',))
(root / 'review' / f'{lv}.txt').write_text(txt, encoding='utf-8')
print(lv, len(eps), '편', sum(l.endswith('|gemini') for l in out), '줄 고침 · 표현 고침', len(ux))
print('어긋남:', bad if bad else '없음')
