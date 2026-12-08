#!/usr/bin/python3
"""새 회화(data/newconv/review/*.txt) 뜻풀이 번역 조각 — content_work.py 와 같은 검사를 쓴다.

  /usr/bin/python3 tools/i18n/newconv_work.py split           # review/<묶음>.txt → build/tr_work/src/nc_<묶음>.tsv (번호·한국어·크메르어)
  /usr/bin/python3 tools/i18n/newconv_work.py status <코드>   # 조각마다 끝남/어긋남
  /usr/bin/python3 tools/i18n/newconv_work.py merge <코드>    # build/tr_work/<코드>/nc_<묶음>.tsv → data/i18n/content_tr/<코드>/newconv.json (끝난 조각만 더함)

옮기는 것: 편 제목·장면, 대사의 한국어 뜻, 표현의 뜻과 「언제」. 검사: 번호 빠짐없이 · 자리표 같음 · 한글 안 남음.
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from content_work import ROOT, WORK, enc, check

REV = ROOT / 'data/newconv/review'


def chunks():
    for f in sorted(REV.glob('*.txt')):
        rows, seen = [], set()
        def add(ko, km=''):
            ko = ko.strip()
            if ko and ko not in seen: seen.add(ko); rows.append({'ko': ko, 'km': km})
        for ln in f.read_text(encoding='utf-8').splitlines():
            if not ln.strip() or ln.startswith('#'): continue
            p = ln.split('|')
            if ln.startswith('@'): add(p[2]); add(p[3])
            elif p[0] == '+': add(p[2], p[1]); add(p[3])
            else: add(p[2], p[1])
        yield f'nc_{f.stem}', rows


def main():
    cmd = sys.argv[1]
    if cmd == 'split':
        (WORK / 'src').mkdir(parents=True, exist_ok=True)
        for name, rows in chunks():
            (WORK / f'src/{name}.tsv').write_text(''.join(f'{i}\t{enc(r["ko"])}\t{enc(r["km"])}\n' for i, r in enumerate(rows, 1)), encoding='utf-8')
            print(name, len(rows))
        return
    code = sys.argv[2]
    merged, total, wrong, done = {}, 0, 0, 0
    for name, rows in chunks():
        path = WORK / f'{code}/{name}.tsv'
        if not path.exists():
            if cmd == 'status': print(f'{name}: 없음')
            continue
        good, bad = check(rows, path)
        merged.update(good); total += len(rows); wrong += len(bad); done += 1
        if cmd == 'status': print(f'{name}: {len(good)}/{len(rows)}' + (f' · 어긋남 {len(bad)} 예: {bad[:5]}' if bad else ''))
    print(f'{code}: 조각 {done} · {total - wrong}/{total} · 어긋남·빠짐 {wrong}')
    if cmd == 'merge':
        out = ROOT / f'data/i18n/content_tr/{code}'
        out.mkdir(parents=True, exist_ok=True)
        old = out / 'newconv.json'  # 앞서 합친 조각은 남긴다(작업 폴더 build/ 가 지워져도 잃지 않게)
        if old.exists(): merged = {**json.loads(old.read_text(encoding='utf-8')), **merged}
        (out / 'newconv.json').write_text(json.dumps(merged, ensure_ascii=False, indent=0) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
