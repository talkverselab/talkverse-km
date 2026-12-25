#!/usr/bin/python3
"""새 회화 확정본(data/newconv/review/*.txt) → 앱 편 파일 assets/data/dialogues/R<1~3>/<주제>/<id>.json.

  /usr/bin/python3 tools/newconv/to_app.py   # 태국어앱에서 온 편(R0~R4)을 지우고 크메르어 150편을 쓴다 + 커리큘럼 기본값·pubspec 회화 폴더 줄·원고 기준표를 맞춘다

· 단계: l1 → R1(8턴, kind short) · l2 → R2(12턴) · l3_* → R3(14턴). 주제 폴더: L3 는 id 의 도메인(tr 여행 · lf 생활 · lv 연애 · fr 친구 · wk 일),
  L2(l2_lv)는 love, L1 은 제목·장면의 낱말로 고른다(DOM_KEYS, 안 걸리면 life).
· 무료 = L1 앞 절반, L2·L3 는 주제마다 앞 한 편(NOTICES 12-03, 라오어앱과 같은 규칙).
· 턴 칸 이름 th 는 태국어앱 코드가 읽는 자리라 그대로 둔다(내용은 크메르어). rd(한글 독음)·lemmas 는 비워 둔다(독음 규칙·낱말 목록이 생긴 뒤).
· 통째 표현(+ 줄)은 그 표현이 처음 나오는 턴의 note 에 「크메르어 = 뜻 · 언제 쓰는지」로 싣는다. 대사에서 못 찾으면 멈춘다(아무 줄에나 달지 않는다).
· B 의 성별(f/m)은 편의 speaker_gender 에 싣는다. 글쓴이 표시(written_by)·줄 출처(draft·gemini)는 싣지 않는다(공개 저장소).
· 원고 기준표 assets/data/script_rev.json 은 지금 파일로 다시 찍는다(rev 는 그대로, 서버에는 아무것도 올리지 않는다 — 올리기는 tools/script_publish.py).
"""
import json, os, re, shutil, glob, hashlib, pathlib
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = f'{R}/assets/data/dialogues'
REV = f'{R}/data/newconv/review'
FILES = [('l1', 'l1'), ('l2', 'l2'), ('l3', 'l3_tr'), ('l3', 'l3_lf'), ('l3', 'l3_lv'), ('l3', 'l3_fr'), ('l3', 'l3_wk')]
DOM = {'tr': 'travel', 'lf': 'life', 'lv': 'love', 'fr': 'friends', 'wk': 'work'}
DOM_KEYS = [
    ('travel', '택시 툭툭 버스 공항 호텔 게스트하우스 숙소 여행 관광 길을 표 기차 터미널 국경 환전 비자 사원 지도'),
    ('work', '회사 사무실 동료 팀장 회의 출근 퇴근 학교 수업 선생 교실 시험 숙제 면접'),
    ('love', '데이트 고백 소개팅 남자친구 여자친구 연인 사귀'),
    ('friends', '친구 모임 파티 생일 노래 축제 언어교류 SNS 채팅 메신저'),
]
EMOJI = {'travel': '🛺', 'work': '💼', 'love': '💗', 'friends': '🤝', 'life': '🏠'}
_ef = pathlib.Path(__file__).resolve().parents[2] / 'data/newconv/emoji.json'
EMOJIS = json.load(open(_ef, encoding='utf-8')) if _ef.exists() else {}  # 편마다 이모지 — tools/newconv/pick_emoji.py
REGION = {'l1': 'R1', 'l2': 'R2', 'l3': 'R3'}


def episodes(name):
    eps, cur = [], None
    for ln in open(f'{REV}/{name}.txt', encoding='utf-8').read().splitlines():
        if not ln.strip() or ln.startswith('#'): continue
        p = ln.split('|')
        if ln.startswith('@'):
            m = re.match(r'^(.*?)\(([fm])\)$', p[1].strip())
            cur = {'id': p[0][1:], 'b': m.group(1) if m else p[1].strip(), 'g': m.group(2) if m else '', 'title': p[2], 'scene': p[3], 'turns': [], 'chunks': []}
            eps.append(cur)
        elif p[0] == '+': cur['chunks'].append(p[1:4])
        else: cur['turns'].append(p)
    return eps


def domain(e):
    m = re.match(r'l[23]_([a-z]+)_', e['id'])
    if m and m.group(1) in DOM: return DOM[m.group(1)]
    text = e['title'] + ' ' + e['scene']
    for d, keys in DOM_KEYS:
        if any(k in text for k in keys.split()): return d
    return 'life'


def _norm(x):
    """견줄 때는 빈칸·문장부호를 버리고 ្ដ/្ត 두 철자를 같게 본다."""
    return re.sub(r'[\s\u200b\u200c។៕៖?!,.«»"]', '', x).replace('\u17d2\u178a', '\u17d2\u178f')


def find_turn(km, turns):
    """통째 표현이 실제로 들어 있는 첫 턴. 「…」 자리에는 다른 말이 끼고, / 는 둘 중 하나, 괄호는 버린다. 없으면 None.
    「…」 자리가 비지 않은 줄을 먼저 고른다(ហៅ…ថា… → ហៅស្រី…ថា 가 ហៅថា 보다 먼저)."""
    alts = [[re.escape(_norm(x)) for x in re.split(r'…|\.\.\.', a) if _norm(x)] for a in re.sub(r'\([^)]*\)', '', km).split('/')]
    for gap in ('.+?', '.*?'):
        for t in turns:
            if any(a and re.search(gap.join(a), _norm(t['th'])) for a in alts): return t
    return None


def main():
    lost = [f'{e["id"]}: {c[0]}' for _, name in FILES for e in episodes(name) for c in e['chunks'] if not find_turn(c[0], [{'th': t[1]} for t in e['turns']])]
    if lost: raise SystemExit('표현이 대사에 없음 — 아무것도 쓰지 않음\n' + '\n'.join(lost))
    for d in glob.glob(f'{OUT}/R[0-4]'): shutil.rmtree(d)
    total, per, free_n, ids = 0, {}, 0, {'l1': [], 'l2': [], 'l3': []}
    seen = {'l1': {}, 'l2': {}, 'l3': {}}
    for lv, name in FILES:
        eps = episodes(name)
        for k, e in enumerate(eps):
            dom = domain(e)
            seen[lv][dom] = seen[lv].get(dom, 0) + 1
            free = k < len(eps) // 2 if lv == 'l1' else seen[lv][dom] == 1
            turns = [{'num': i, 'speaker': t[0], 'th': t[1], 'rd': '', 'ko': t[2], 'note': '', 'tags': [], 'new': [], 'emotion': t[3] if len(t) > 3 else '', 'lemmas': []}
                     for i, t in enumerate(e['turns'], 1)]
            for km, ko, use in e['chunks']:
                note = f'{km} = {ko} · {use}'
                hit = find_turn(km, turns)
                if hit is None: raise SystemExit(f'{e["id"]}: 표현이 어느 줄에도 없음 — {km}')  # 엉뚱한 줄에 달지 않는다(uk 12-26)
                hit['note'] = (hit['note'] + '\n' if hit['note'] else '') + note
            j = {'id': e['id'], 'region': REGION[lv], 'island': dom, 'kind': 'short' if lv == 'l1' else 'long', 'purpose': [dom], 'domain': [dom],
                 'title': e['title'], 'emoji': EMOJIS.get(e['id'], EMOJI[dom]), 'scene': e['scene'], 'where': '', 'speakers': {'A': '{name}', 'B': e['b']},
                 'speaker_gender': {'A': 'm', 'B': e['g']}, 'register': 'casual', 'twist': 0, 'flags': [], 'goal': '',
                 'expressions': [c[0] for c in e['chunks']], 'free': free, 'turns': turns}
            p = f'{OUT}/{REGION[lv]}/{dom}/{e["id"]}.json'
            os.makedirs(os.path.dirname(p), exist_ok=True)
            json.dump(j, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            total += 1; free_n += free; ids[lv].append(e['id']); per[(REGION[lv], dom)] = per.get((REGION[lv], dom), 0) + 1
    # 옛 스토리(태국어앱의 L1~L3.json) 자리 — 크메르어는 회화(R1~R3)만 쓴다
    for lv, key in (('L1', 'episodes'), ('L2', 'dialogues'), ('L3', 'dialogues')):
        json.dump({'meta': {'level': lv, 'note': '태국어앱의 옛 스토리 자리 — 크메르어는 회화(R1~R3)만 쓴다. 비워 둠.'}, key: []},
                  open(f'{OUT}/{lv}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    # 커리큘럼 기본값 — 단계 = 회화 단계(R1·R2·R3), 편 순서 = 확정본 순서. 서버 판(rev 가 더 높으면)이 이긴다.
    desc = {'l1': '첫 인사·짧은 채팅 — 8턴', 'l2': '가까워지는 사이의 긴 대화 — 12턴', 'l3': '여행·생활·연애와 가족·친구·일 — 긴 대화 14턴'}
    plan = {'lang': 'km', 'rev': 1, 'prep': 0, 'freeSteps': 2, 'freeSenseLevels': 5,
            'stages': [{'n': k, 'title': f'{k}단계', 'desc': desc[lv], 'pick': [3, 5, 10], 'pass': 80, 'daily': {'light': 1, 'normal': 2, 'focus': 3}, 'free': k == 1,
                        'dialogueIds': ids[lv]} for k, lv in enumerate(('l1', 'l2', 'l3'), 1)]}
    json.dump(plan, open(f'{R}/assets/curriculum_km.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    # pubspec 의 회화 폴더 줄을 지금 있는 폴더로
    pp = f'{R}/pubspec.yaml'
    lines = open(pp, encoding='utf-8').read().split('\n')
    pat = re.compile(r'^(\s*)- assets/data/dialogues/R[0-4]/[^/]+/$')
    idx = [i for i, l in enumerate(lines) if pat.match(l)]
    ind = pat.match(lines[idx[0]]).group(1)
    lines[idx[0]:idx[-1] + 1] = [f'{ind}- assets/data/dialogues/{r}/{d}/' for r, d in sorted(per)]
    open(pp, 'w', encoding='utf-8').write('\n'.join(lines))
    # 원고 기준표 — 회화 줄을 지금 파일로 바꾸고 다른 갈래 줄은 해시만 다시 찍는다(rev 는 그대로). 서버에는 올리지 않는다.
    bp = f'{R}/assets/data/script_rev.json'
    base = json.load(open(bp, encoding='utf-8'))
    sha = lambda q: hashlib.sha1(open(q, 'rb').read()).hexdigest()[:12]
    files = {k: (sha(f'{R}/assets/data/{k}') if os.path.exists(f'{R}/assets/data/{k}') else v) for k, v in base['files'].items() if not k.startswith('dialogues/')}
    for p in sorted(glob.glob(f'{OUT}/R[0-4]/*/*.json')):
        files[os.path.relpath(p, f'{R}/assets/data')] = hashlib.sha1(open(p, 'rb').read()).hexdigest()[:12]
    open(bp, 'w', encoding='utf-8').write(json.dumps({'rev': base['rev'], 'files': files}, ensure_ascii=False, indent=0, sort_keys=True) + '\n')
    print(total, '편 · 무료', free_n, '·', ' '.join(f'{r}/{d} {c}' for (r, d), c in sorted(per.items())))


if __name__ == '__main__':
    main()
