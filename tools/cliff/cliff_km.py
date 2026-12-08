#!/usr/bin/env python3
"""크메르어 절벽구간 산출 — 라오어·우즈베크어앱과 같은 방식(누적 55·60·70·80% 에 처음 닿는 순위 = 구간 끝).

  ~/venvs/km/bin/python tools/cliff/cliff_km.py <말뭉치 폴더> <출력 폴더>          # 빈도표 + 요약
  ~/venvs/km/bin/python tools/cliff/cliff_km.py conv <출력 폴더>                    # 새 회화(data/newconv/review)의 레벨별 커버율

- 말뭉치: 폴더 안 spoken_*.txt.gz(영상 자막·강연 자막·짧은 예문) · web_*.txt.gz(웹 문장)를 읽는다. 공개 저장소라 제공처 이름은 적지 않는다.
  크메르 문자가 절반이 안 되는 줄(다른 언어가 섞인 줄)은 뺀다. 같은 줄이 되풀이되면 한 번만 센다.
- 낱말 쪼개기: 크메르어는 띄어쓰기가 없어 학습된 분절기(khmer-nltk, CRF)를 쓴다. 회화 커버율도 같은 쪼개기로 센다(tokens()).
  분절 오류가 있다(이름+동사가 붙거나 មកពី 처럼 붙었다 떨어졌다 함) — 순위표 위쪽은 사람이 한 번 본다.
  글자 하나뿐인 조각·숫자·부호(។ ៗ 등)·크메르 문자가 아닌 것은 뺀다. 철자 ឲ្យ·អោយ 는 ឱ្យ 로 모은다.
- 섞는 법: plain(그냥 합침) · balanced(구어와 웹이 토큰 수로 반반이 되게 가중치) · spoken · web. 기준은 plain.
출력: km_top2500_<mix>.csv(rank,token,freq,cum_pct) · km_cliff_summary.json · (conv) km_conv_coverage.json
"""
import csv, gzip, json, logging, re, sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

logging.disable(logging.CRITICAL)
from khmernltk import word_tokenize  # noqa: E402

KH = re.compile(r'[ក-៿]')
KH_RUN = re.compile(r'[ក-៿]+')
WORD = re.compile(r'^[ក-៓ៜ៝]+$')          # 글자·모음·부호만(숫자 ០-៩, 문장 부호 ។៕៖ៗ៘៙៚, 화폐 ៛ 제외)
TARGETS = (55, 60, 70, 80)
ONE = set()                                # 글자 하나로 된 낱말을 살릴 때 여기에(지금은 전부 조각으로 보고 뺌)


def norm(s):
    for z in ('​', '‌', '‍', '﻿'):
        s = s.replace(z, '')
    return s.replace('ឲ្យ', 'ឱ្យ').replace('អោយ', 'ឱ្យ')


def tokens(line):
    """한 줄 → 크메르어 낱말 목록(빈도표와 회화 커버율이 함께 쓰는 쪼개기)."""
    out = []
    for run in KH_RUN.findall(norm(line)):
        for w in word_tokenize(run, return_tokens=True):
            w = w.strip()
            if not w or not WORD.match(w):
                continue
            if len(w) < 2 and w not in ONE:
                continue
            out.append(w)
    return out


def load(src, kind):
    seen, lines = set(), []
    for p in sorted(Path(src).glob(f'{kind}_*.txt.gz')):
        try:
            with gzip.open(p, 'rt', encoding='utf-8', errors='ignore') as fh:
                for l in fh:
                    l = l.strip()
                    if not l or l in seen:
                        continue
                    n = len(KH.findall(l))
                    if n < 4 or n < len(l.replace(' ', '')) * 0.5:
                        continue
                    seen.add(l); lines.append(l)
        except (EOFError, OSError):
            print(f'! {p.name}: 파일이 끊겨 있음 — 읽은 데까지만 씀', file=sys.stderr)
    return lines


def count_chunk(lines):
    c = Counter()
    for l in lines:
        c.update(tokens(l))
    return c


def count(lines, procs=8, size=5000):
    c = Counter()
    parts = [lines[i:i + size] for i in range(0, len(lines), size)]
    with Pool(procs) as pool:
        for i, part in enumerate(pool.imap_unordered(count_chunk, parts)):
            c.update(part)
            if i and i % 40 == 0:
                print(f'  {i}/{len(parts)}', file=sys.stderr)
    return c


def cliff(c):
    total = sum(c.values())
    rows, s, ends, ti = [], 0, [], 0
    for r, (t, f) in enumerate(sorted(c.items(), key=lambda x: (-x[1], x[0])), 1):
        s += f
        p = s / total * 100
        rows.append((r, t, f, round(p, 2)))
        while ti < len(TARGETS) and p >= TARGETS[ti]:
            ends.append(r); ti += 1
    cov = {n: rows[n - 1][3] for n in (500, 1000, 1500, 2000, 2500) if len(rows) >= n}
    return rows, ends, cov, total


def main(src, out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    cnt, nlines = {}, {}
    for kind in ('spoken', 'web'):
        lines = load(src, kind)
        nlines[kind] = len(lines)
        print(kind, len(lines), file=sys.stderr)
        cnt[kind] = count(lines)
    ns, nw = sum(cnt['spoken'].values()), sum(cnt['web'].values())
    mixes = {'plain': cnt['spoken'] + cnt['web'], 'spoken': cnt['spoken'], 'web': cnt['web']}
    wgt = nw / ns if ns else 1
    bal = Counter({t: f * wgt for t, f in cnt['spoken'].items()}); bal.update(cnt['web'])
    mixes['balanced'] = bal
    summary = {'lines': nlines, 'tokens': {'spoken': ns, 'web': nw}, 'balanced_spoken_weight': round(wgt, 2), 'mixes': {}}
    for name, c in mixes.items():
        rows, ends, cov, total = cliff(c)
        if not total:
            continue
        summary['mixes'][name] = {'ends': ends, 'coverage_at': cov, 'types': len(rows)}
        with open(out / f'km_top2500_{name}.csv', 'w', newline='', encoding='utf-8') as fh:
            w = csv.writer(fh); w.writerow(['rank', 'token', 'freq', 'cum_pct'])
            for r, t, f, p in rows[:2500]:
                w.writerow([r, t, round(f, 1), p])
    json.dump(summary, open(out / 'km_cliff_summary.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps(summary, ensure_ascii=False, indent=1))


def conv(out):
    """새 회화 확정본의 낱말이 plain 순위표 상위 500·1,000·1,500·2,500 에 드는 비율(토큰 기준)과 표 밖 낱말."""
    out = Path(out)
    rank = {r['token']: int(r['rank']) for r in csv.DictReader(open(out / 'km_top2500_plain.csv', encoding='utf-8'))}
    root = Path(__file__).resolve().parents[2] / 'data/newconv/review'
    lv = {}
    for f in sorted(root.glob('*.txt')):
        key = f.stem.split('_')[0]
        for ln in f.read_text(encoding='utf-8').splitlines():
            p = ln.split('|')
            if p[0] in ('A', 'B'):
                lv.setdefault(key, []).extend(tokens(p[1].replace('{name}', '')))
    res = {}
    for key, toks in sorted(lv.items()):
        n = len(toks); c = Counter(toks)
        res[key] = {'tokens': n, 'types': len(c),
                    'token_coverage': {str(k): round(sum(1 for t in toks if rank.get(t, 9999) <= k) / n * 100, 1) for k in (500, 1000, 1500, 2500)},
                    'type_coverage_1500': round(sum(1 for t in c if rank.get(t, 9999) <= 1500) / len(c) * 100, 1),
                    'outside_1500_top': [t for t, _ in Counter({t: f for t, f in c.items() if rank.get(t, 9999) > 1500}).most_common(40)]}
    json.dump(res, open(out / 'km_conv_coverage.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps({k: {x: v[x] for x in ('tokens', 'types', 'token_coverage', 'type_coverage_1500')} for k, v in res.items()}, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    if sys.argv[1] == 'conv':
        conv(sys.argv[2])
    else:
        main(sys.argv[1], sys.argv[2])
