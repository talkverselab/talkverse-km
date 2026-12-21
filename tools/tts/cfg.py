"""크메르어(km) 음성 설정 — 12-21 문법 세션. 본문 칸 이름은 태국어앱에서 물려받아 'th'. whisper 는 크메르어를 못 읽어(표본 0/25) Meta MMS 로 받아쓴다(표본 평균 0.84)."""
def voices(nat, extra):
    v = {'am': f'A young {nat} man in his twenties, clear and gentle voice', 'af': f'A young {nat} woman in her twenties, clear and soft voice',
         'man_y': f'A {nat} man around twenty, natural and clear voice', 'man_m': f'A {nat} man in his forties, steady and calm voice',
         'man_o': f'A {nat} man in his seventies, aged and gentle voice', 'woman_y': f'A {nat} woman around twenty, natural and clear voice',
         'woman_m': f'A {nat} woman in her forties, composed and kind voice', 'woman_o': f'A {nat} woman in her seventies, aged and warm voice'}
    v.update({k: d.format(nat=nat) for k, d in extra.items()})
    return {k: {'desc': d} for k, d in v.items()}


LC = 'km'; TK = 'th'; WL = 'km'; WHISPER = True; ASR = 'mms:khm'; PASS = 0.65; CHW = 0.6; END = '។'; REFLEN = (25, 80)
KEEP = r'[^\u1780-\u17ff0-9]'
CAST = {'សុខា': 'sokha', 'ដារ៉ា': 'dara'}
TITLES = [(r'^(យាយ|លោកយាយ)', 'woman_o'), (r'^(តា|លោកតា)', 'man_o'), (r'^(ម៉ាក់|អ្នកគ្រូ|មីង|អ៊ំស្រី)', 'woman_m'), (r'^(ប៉ា|លោកគ្រូ|ពូ|លោក)', 'man_m')]
GENDER = {}
VOICES = voices('Cambodian Khmer', {'sokha': 'A Cambodian woman in her early twenties, bright, warm and lively voice', 'dara': 'A Cambodian man in his mid twenties, relaxed, friendly and clear voice'})
FILL = {'{name}': {'m': {'text': 'អាឡិច', 'rd': '알렉스', 'ko': '알렉스'}, 'f': {'text': 'ស្តេឡា', 'rd': '스텔라', 'ko': '스텔라'}},
        '{country}': {'text': 'កាណាដា', 'rd': '까나다', 'ko': '캐나다'}, '{city}': {'text': 'តូរ៉ុនតូ', 'rd': '또론또', 'ko': '토론토'}, '{lang}': {'text': 'ភាសាអង់គ្លេស', 'rd': '피어싸 엉클레', 'ko': '영어'}}
