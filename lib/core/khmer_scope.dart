/// 크메르어 내용이 아직 없는 메뉴를 가리는 스위치(2026-12-08).
///
/// 이 앱은 태국어앱에서 갈라 왔다. 지금 크메르어로 들어 있는 것은 **회화 150편과 커리큘럼**뿐이고,
/// 글자와 발음 · L0 자주 쓰는 문장 · 낱말 · 문법/언어감각 · 성조 · 말하기 시험 · 옛 스토리(학습 탭) ·
/// 바로 문장 · 복습 · 청크 검색 · 키보드연습 · 부록은 태국어 자료다 → 메뉴 자체를 뺀다(빈 화면·「준비 중」으로 남기지 않음).
/// 크메르어 자료가 들어가는 대로 해당 스위치를 true 로.
const bool kKmStory = false; // 학습 탭 · 홈 「오늘의 학습」 카드 · 복습(옛 스토리 L1~L3 턴)
const bool kKmBasics = false; // L0 문장 · 문자와 발음 · 문자 · 성조 · 성조연습 · 바로 문장
const bool kKmGrammar = false; // 문법 · 언어감각
const bool kKmCliffWords = true; // 절벽 단어(자주 쓰는 낱말 빈도표) — 2026-12-08 크메르어 자료(km_cliff_words.json)로 엶
const bool kKmWords = false; // 단어장(주제별·중요 단어) — 태국어 자료
const bool kKmSpeaking = false; // 문장 말하기 · OPI
const bool kKmExtras = false; // 청크 검색 · 키보드연습 · 부록 · 내 코스
const bool kKmFont = false; // 글꼴 고르기(프로필·회화 앱바) — 들어 있는 글꼴이 태국 글자용이다
const bool kKmReading = false; // 한글 독음 표시 켜고 끄기(프로필·회화 앱바) — 독음(rd)이 아직 비어 있다
const bool kKmGenderHint = false; // 「성별에 따라 1인칭·어미가 달라져요」 안내 — 여자판 변환이 아직 없다
const bool kKmAbout = false; // 프로필 「앱 소개」(절벽구간 설명) — 태국 드라마 말뭉치 수치다
const bool kKmSceneArt = false; // 회화 장면 그림 — 아직 없다. 없으면 회화 홈 「오늘의 컷」의 그림 칸을 빼고 글만(uk 리뷰 12-09)
