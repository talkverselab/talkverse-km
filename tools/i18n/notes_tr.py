#!/usr/bin/env python3
"""회화 낱말 메모(턴의 note = 「크메르어 = 뜻 · 언제 쓰는지」, 여러 줄일 수 있음)의 번역 원고를 만든다.

  python3 tools/i18n/notes_tr.py

메모는 앱 자료를 만들 때(tools/newconv/to_app.py) 표현의 뜻·쓰임을 이어 붙인 글이라 그 글 통째로는 번역 원고에 없다.
조각(뜻·쓰임)은 content_tr/<코드>/newconv.json 에 있으므로 같은 꼴로 다시 이어 붙여 content_tr/<코드>/notes.json {메모: 번역} 을 쓴다.
조각 번역이 하나라도 없으면 그 메모는 넣지 않는다(앱에서 한국어로 보임) — 수를 찍는다.
"""
import glob, json, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
notes = set()
for f in glob.glob(str(R / 'assets/data/dialogues/R*/*/*.json')):
    for t in json.load(open(f, encoding='utf-8'))['turns']:
        if t.get('note'): notes.add(t['note'])
for d in sorted((R / 'data/i18n/content_tr').iterdir()):
    if not d.is_dir() or not (d / 'newconv.json').exists(): continue
    tr = json.load(open(d / 'newconv.json', encoding='utf-8'))
    out, miss = {}, 0
    for n in sorted(notes):
        lines = []
        for ln in n.split('\n'):
            km, _, rest = ln.partition(' = ')
            ko, _, use = rest.partition(' · ')
            if not tr.get(ko) or (use and not tr.get(use)): lines = None; break
            lines.append(f'{km} = {tr[ko]}' + (f' · {tr[use]}' if use else ''))
        if lines is None: miss += 1
        else: out[n] = '\n'.join(lines)
    (d / 'notes.json').write_text(json.dumps(out, ensure_ascii=False, indent=0) + '\n', encoding='utf-8')
    print(d.name, len(out), '못 넣음', miss)
