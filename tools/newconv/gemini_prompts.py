#!/usr/bin/python3
"""밑글(data/newconv/draft/<레벨>.txt) → Gemini 검수 프롬프트(편 n개씩 한 묶음).
  /usr/bin/python3 tools/newconv/gemini_prompts.py l1 4
줄: 화자|크메르어|한국어|감정 · 편 머리 @id|B(성별)|제목|장면 · 표현 +|크메르어|한국어|언제"""
import sys, pathlib
lv, n = sys.argv[1], int(sys.argv[2])
root = pathlib.Path(__file__).resolve().parents[2] / 'data/newconv'
HEAD = '''당신은 프놈펜에서 나고 자란 크메르어 원어민 편집자입니다. 한국인이 소리 내어 따라 말하며(섀도잉) 익힐 크메르어 회화를 검수해 주세요.
A 는 크메르어를 배우는 한국인 남자({name} 은 이름 자리), B 는 캄보디아 사람입니다(편 머리에 B 의 이름과 성별 f/m). 줄 앞의 A·B 가 그 줄을 말하는 사람입니다. 연애 장면이 아니면 A 는 여자인 B 를 អូន 이라고 부르지 않고 이름으로 부릅니다. l2_lv·l3_lv 편은 A 와 សុខា 가 가까워져 결혼하는 한 줄기 이야기이고(l3_lv 는 결혼식부터 그 뒤, 가족·친구도 나옴), l2 8편부터 A 는 자기를 បង, សុខា 를 អូន 이라고 부릅니다(한국어 뜻에서는 អូន 을 「너·소카」, បង 을 「오빠」로 옮김).
보는 것: ① 철자·문법 오류(받침 아래 글자·모음 부호 포함) ② 프놈펜 사람이 채팅·일상에서 실제로 이렇게 말하는지(어색하거나 교과서 같은 말) ③ 호칭(បង·អូន·ឯង·이름)과 បាទ/ចាស 가 화자의 성별과 장면에 맞는지 ④ 한국어 뜻이 맞는지 ⑤ [표현] 풀이가 맞는지.
표나 코드 블록 없이 보통 글로 답해 주세요. 고칠 것이 없는 줄은 적지 말고, 고칠 줄만 한 줄에 하나씩 이렇게:
- <편 id> 줄 <번호 또는 표현>: <고친 크메르어 문장 전체> → 뜻: <고친 한국어(바뀔 때만)> → 이유: <한국어 한 줄>
편 전체가 괜찮으면 「- <편 id>: 고칠 것 없음」. 마지막 줄에 「검수 끝」.
'''
eps, cur = [], None
for ln in (root / 'draft' / f'{lv}.txt').read_text(encoding='utf-8').splitlines():
    if not ln.strip() or ln.startswith('#'): continue
    p = ln.split('|')
    if ln.startswith('@'):
        cur = {'id': p[0][1:], 'b': p[1], 'title': p[2], 'scene': p[3], 'turns': [], 'exp': []}; eps.append(cur)
    elif p[0] == '+': cur['exp'].append(p)
    else: cur['turns'].append(p)
out = root / 'gemini/prompts'; out.mkdir(parents=True, exist_ok=True)
for i in range(0, len(eps), n):
    part = eps[i:i + n]; body = [HEAD]
    for e in part:
        body.append(f"### {e['id']} — {e['title']} (B = {e['b']}. {e['scene']})")
        for k, t in enumerate(e['turns'], 1): body.append(f"{k}. {t[0]}: {t[1]}  — {t[2]}")
        for x in e['exp']: body.append(f"   [표현] {x[1]} — {x[2]} ({x[3]})")
        body.append('')
    name = f"{lv}_{part[0]['id'][-2:]}-{part[-1]['id'][-2:]}.md"
    (out / name).write_text('\n'.join(body), encoding='utf-8'); print(name, len(part))
bad = [(e['id'], len(e['turns']), len(e['exp'])) for e in eps]
print(len(eps), 'eps', set((b[1], b[2]) for b in bad))
