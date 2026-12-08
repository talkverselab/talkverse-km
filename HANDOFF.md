# 캄보디아어앱(km) HANDOFF

_2026-12-08 새 세션(맥미니6 제어 세션이 만듦, 사용자 지시 「타갈로그어 캄보디아어 세션 추가 … 저장소 새로 만들기 깃새로 만들기」). 12-08 사용자 결정: 소수언어 수준 · 라오어앱 복제 · 첫 빌드를 Zealot 과 TestFlight 에 올림._

## 세션·저장소
- 폴더 `~/talkverse/km` · GitHub `talkverselab/talkverse-km`(공개, README 만 있음) · jhaha 계정 · screen `rc-km-lab` · 재시작 `~/logs/rc/start_km_lab.sh`(원격 제어 이름 「캄보디아어앱」).
- 저장소 안에 CLAUDE.md 는 만들지 않는다. 운영 사실은 이 파일에 적는다.
- 다른 언어 폴더(`~/talkverse/<코드>`)는 읽기만 한다.
- 공개 저장소다. 비밀 값, 개인 정보, 말뭉치·책 본문, written_by 목록은 커밋하지 않는다.

## 정해진 것 (사용자 12-08)
- **범위 = 소수언어 수준**: 절벽 낱말 약 1,500 · 회화 150편 · L3 까지 · 내용 검수에 Gemini 단계. 회화 편 수 기준(L1·L2 몇 편씩)은 아직 묻지 않았다.
- **바탕 = 라오어앱** `talkverse-lo` 9714863(그 바탕은 태국어앱 f70ca16). 그래서 화면 내용은 지금 전부 태국어다.
- **첫 빌드를 Zealot 과 TestFlight 둘 다에 올린다.**

## 앱 운영 사실
- 이름: Dart 패키지 `khmer_universe` · applicationId·번들 ID `com.talkverse.km` · 폰 이름 「크메르어유니버스」 · 로그인 client_id `km`(통합 모드 `talkverse`) · 딥링크 `talkverse.km://auth` · 저장 접두 `km_` · 이용권 언어 `km`, 상품 `lang_km_*`(**스토어 미등록**).
- Zealot 앱 이름 **「크메르어유니버스」**. **빌드 1(0.1.0+1, 커밋 bb48c18) https://apps.talkverse.uk/Qqm4o/1024 (2026-12-08)** — 태국어 내용 그대로. PC 백업 `D:\OneDrive\app project\km\km-latest.apk`, `~/talkverse/BUILD_DONE.tsv` 에 적음. 실제 기기에서 켜 보지는 않았다.
- 빌드 차례: `flutter build apk --release --build-number=<이전+1>` → `~/bin/zealot-upload build/app/outputs/flutter-apk/app-release.apk "크메르어유니버스" -c "<한 줄>"` → PC 백업(scp) → BUILD_DONE.tsv → flutter clean. iOS 는 `bash tools/ios_release.sh`(다른 세션 xcodebuild 가 없을 때만, 레코드가 생긴 뒤 다시 올릴 때는 `--no-build`).
- 서명: 키 파일 없음 → M6 debug 키 폴백(Doppler `ANDROID_DEBUG_KEYSTORE_B64`). 서명 키는 새로 만들지 않는다.
- 아이콘: `/usr/bin/python3 ~/talkverse/branding/make_icon.py ខ --font "/System/Library/Fonts/Supplemental/Khmer Sangam MN.ttf" --index 0`(ខ្មែរ 의 첫 글자). uk 의 ICON_SPEC 표에 km 줄 추가를 알릴 것.
- 로그인은 서버에 client_id `km`·`talkverse.km` 이 등록돼야 된다(uk, 운영 배포는 사용자가 uk 창에서 「배포해」).
- GitHub Actions 워크플로는 없다(라오어가 뺀 상태를 물려받음).

## 아직 태국어 그대로인 것
- 화면 내용 전부(회화·낱말·글자표·성조연습·L0·언어감각·문법·말하기 시험·외래어), 글꼴(`thai_font.dart`), 사전(`thai_dict_service`), 기기 음성·음성 인식 `th-TH`, 화면 문구 속 「태국어」.
- 서버 주소는 태국어 자리(`art/th`·`art/script/th`·`api/curriculum/th`·`api/script/th`)를 읽기만 한다. 크메르어 자료를 넣을 때 `km` 으로 돌린다.
- 올리기 도구는 막혀 있다: `tools/script_publish.py`(PREFIX `script/km` + `KHMER_READY = False`), `tools/tts/pack.py`(맨 위 sys.exit), `tools/i18n/pack_content.py`(`script/km`). 시험 삼아 실행하지 않는다.
- 화면 언어 목록(`lib/core/ui_lang.dart`)에 km 이 들어 있고 th 가 없다. 크메르어 내용이 들어갈 때 km 을 빼고 th 묶음을 만들어 넣는다.
- `test/`·`integration_test/` 는 태국어 자료 기준이다(패키지 이름만 바꿈). `flutter analyze lib` 는 0건, `packages/talkverse_pitch/test` 오류는 바탕 앱에도 있던 것.
- uk 가 라오어에 준 판정이 그대로 해당한다: 이 빌드는 TestFlight 내부 시험까지만이고 심사에는 못 낸다. 태국어가 보이는 메뉴는 숨겨야 한다(아직 안 함).

## 읽고 파악한 것
- **크메르어의 위치**: 출시 43개국 가운데 동남아 11개국에 캄보디아가 들어 있다(`LAUNCH_COUNTRIES.md`). 화면 언어 목록에도 `km`(크메르어 번역)이 있다. 이것은 가르치는 언어로서의 km 앱과는 별개다. 가르치는 언어로서의 범위는 아직 정해지지 않았다.
- **같은 날 생긴 본보기, 라오어(lo, 12-08)**: 사용자는 「태국어를 그대로 가져와 근데 소수언어 수준으로 만들어」라고 했다. 그래서 태국어앱 `talkverse-th` f70ca16 을 통째로 복제했고, 소수언어 범위로 잡았다. 앱 이름 「라오어유니버스」, 번들 ID `com.talkverse.lo`, 상품 `lang_lo_*`. 빌드 1을 Zealot 과 TestFlight 에 올렸다.
  - uk 리뷰: 이름만 바뀐 빌드는 심사에 낼 수 없다. 태국어 내용이 보이는 메뉴는 숨긴다. 바꾸는 차례는 글자와 발음 → L0 → 절벽 → L1 회화 → 언어감각·문법 → 화면 문구 → 음성(맨 뒤).
  - 자세한 내용은 `~/talkverse/lo/HANDOFF.md`. km 도 이 길을 그대로 따라가면 된다.
- **소수언어 범위**(NOTICES 12-03 그리스어 공지):
  - 절벽 낱말 약 1,500개, 회화 150편, L3 까지.
  - 내용은 Gemini 로 검수한다.
  - 회화는 Claude 밑글 그대로 쓴다(12-03 밤부터 젬마 바꿔쓰기 없음).
  - 편 수 기준은 12-02 공지(L1 20편 × 8턴, L2 30편 × 12턴, L3 도메인별)와 12-08 lo HANDOFF(L1 40·L2 30·L3 나머지)가 서로 다르다. km 은 사용자에게 확인해야 한다.
- **VI_STANDARD(베트남어 기준) 항목**: 앱 코드가 아직 없어서 지금은 전부 「해당 없음」이다. 바탕 앱을 복제하면 바탕 앱이 이미 반영해 둔 상태를 물려받는다. 그 뒤 하나씩 확인한다.
  - L0A·L0B·L1~L3 표기
  - S1~S10, S5 까지 무료
  - 열람 기록 v2·환불 문구
  - 기기 TTS 대체
  - 맞춤 회화는 끔
- **지금 전 언어에 걸린 공통 규칙**(12-08 NOTICES): 이 가운데 복제한 뒤 적용할 것들이다.
  - 첫 실행 순서는 내려받기 → 화면 언어 고르기 → 홈.
  - 내려받기 화면 문구는 「그림을 내려받는 중」.
  - 화면 리뷰가 나오면 바로 고친다.
  - 시뮬레이터는 `READY/shots/.queue` 에 줄을 선다.
  - 뜻풀이 20개 언어 번역은 Sonnet 으로 한다.
  - 점검표는 `READY/km.md` 에 쓴다(아직 없음).
- **크메르어 문자·소리 층**:
  - 문자: 자음 33개(두 계열, a-계열과 o-계열). 계열에 따라 모음 읽기가 바뀐다.
  - 받침 아래에 쓰는 글자(coeng)가 있다. 독립 모음과 딸림 모음이 있다.
  - 성조가 없다. 띄어쓰기도 없어서 낱말 나누기 도구가 필요하다(예: khmer-nltk).
  - 태국어·라오어와 같은 브라흐미 계열이라 글자표 화면 구조는 재사용할 수 있다. 성조연습 메뉴는 「자음 계열과 모음 읽기」 연습으로 바꿔야 한다.
- **글꼴과 음성**:
  - 글꼴: M6 에 `Khmer Sangam MN`·`Khmer MN` 이 있다. 앱에는 Noto Sans Khmer 를 넣는 쪽이 안전하다.
  - 기기 음성: macOS 에는 크메르어 목소리가 없다(확인함). iOS 도 없을 가능성이 높다. Android 구글 TTS 는 km-KH 를 지원한다. 소리가 없을 때 알리는 방식은 uz 를 따른다.
  - MOSS 지원은 미확인이다. 지원하지 않으면 `moss_pending/km.tsv` 의 까닭 칸에 `nomoss` 를 적는다.
- **M6 디스크**: 여유 38GB(12-08). 복제·빌드를 하면 산출물을 바로 정리한다.

## 다음 할 일
1. (끝) iOS: 사용자가 앱 레코드를 만들었고(12-08) **TestFlight 업로드 끝 — 빌드 2612081503, 0.1.0, 12-08 16:44**. 태국어 내용 그대로라 내부 시험용. IPA 백업 PC `D:\OneDrive\app project\khmer_universe\ios\`. 내부 테스트 그룹 추가는 사용자.
2. (알림 끝 — 아래 uk 리뷰) `READY/km.md` 9칸을 채운다.
3. 태국어 내용이 보이는 메뉴를 숨긴다(성조연습은 크메르어에 해당 없음 — 계속 숨김).
4. 내용을 바꾸는 차례: 글자와 발음(자음 33·모음·계열) → L0 → 절벽 약 1,500(낱말 쪼개기 도구 시험부터) → L1 회화(Claude 밑글 → Gemini 검수) → 언어감각·문법 → 화면 문구 → 음성.
5. Gemini 크롬은 M4 에서 안 겹치는 포트로 켠다(쓰인 포트는 각 HANDOFF 에서 확인, 구글 로그인은 사용자).
6. 라오어 세션이 쓴 차례 메모: `~/talkverse/lo/docs/NEW_LANG_START_MEMO.md`.

## uk 리뷰(12-08, 빌드 1)
- 판정은 라오어와 같다: 내용이 태국어라 심사 불가(TestFlight 내부 시험은 괜찮다). 태국어 내용이 보이는 메뉴는 숨기고 7단계 차례로 바꾼다.
- 크메르어에서 다른 점: 성조 화면은 뺀다. 글자와 발음은 자음 두 계열(아·오 계열)과 모음 부호 읽기 규칙으로 세운다.
- 비용을 낮게: 그림은 공용 DB 것을 쓰고 새로 그리지 않는다. 음성은 기기 TTS(없으면 알림)로 두고 생성은 맨 뒤.
- uk 가 NOTICES·`READY/km.md`·홈페이지(미배포)·현황 아티팩트에 km 를 넣었다. ICON_SPEC 에는 언어별 표가 없어 줄을 넣지 않는다(아이콘 글자·글꼴은 위 「앱 운영 사실」).
- 서버 km 자리는 운영 배포라 사용자가 uk 창에서 「배포해」 해야 열린다(lo 와 함께 올려 둠). 그때까지 올리기 도구는 막아 둔다.
- 통합 앱에는 내용이 크메르어가 되고 uk 판정이 나온 뒤에 들어간다. 단독 앱 심사 제출은 사용자가 정한 순서가 올 때까지 하지 않는다.
- 읽을 것: `~/talkverse/READY/_uk_common.md`, NOTICES 맨 위(첫 실행 흐름·시뮬레이터 `.queue`). `READY/km.md` 9칸을 채울 것.

## 참고 자료(전자책 세션 전달, 12-08)
- 소장 교재 8권의 원본 위치는 `RELAY_from_ebook.md`(커밋되지 않는 파일)에 있다. 이 문서에는 책 이름을 적지 않는다.
- 문법 순서·주제·표현 범위를 확인하는 참고로만 쓴다. 본문·예문을 저장소나 앱에 그대로 넣지 않는다.
- 가져온 파일은 저장소 밖 작업 폴더에 둔다.

## Gemini 크롬 (12-08)
- M4 포트 **9272**, 프로필 `~/chrome-gemini-km`. 구글 로그인은 사용자가 직접 한다.
- M6 에서 쓸 터널: `ssh -fN -L 9272:127.0.0.1:9272 macmini4`.
- 작업이 끝나면 직접 끈다.

## 새 회화 (12-08, 사용자 「회화만들고 제미나이 검수 부터 마쳐」)
- 길: Claude 밑글 → Gemini 검수(M4 크롬 9272) → 받아들일 줄만 반영해 확정. 젬마 바꿔쓰기는 없다(NOTICES 12-03 밤).
- **L1 20편 × 8줄 확정**(짧은 채팅). 160줄 가운데 46줄을 검수로 고쳤다. `data/newconv/review/l1.txt`.
- **L2 30편 × 12줄 확정**(연애 위주, សុខា 와 가까워지는 한 줄기 이야기). 360줄 가운데 65줄을 고쳤다. `data/newconv/review/l2.txt`.
- **L3 은 아직 안 썼다**(소수언어 목표 150편이면 100편쯤 남음). 도메인 묶음 이름·편 수가 정해지지 않았다 — 사용자에게 물을 것.
- 편 수 기준은 NOTICES 12-02 소수언어 계획(L1 20 · L2 30)을 따랐다. 사용자가 km 창에서 따로 정하면 그쪽이 우선.
- 파일: 밑글 `data/newconv/draft/`, 검수 프롬프트·답 `data/newconv/gemini/`, 도구 `tools/newconv/gemini_prompts.py <레벨> <묶음 크기>` · `tools/gemini_send.py`(`GEMINI_RAW=1 GEMINI_AUTO=1 GEMINI_STABLE=4 GEMINI_CDP_PORT=9272`).
- 줄 형식: `화자|크메르어|한국어|감정|출처(draft·gemini)`, 편 머리 `@id|B 이름(성별)|제목|장면`, 표현 `+|크메르어|한국어|언제`.
- 정한 것:
  - 남자 학습자판 한 벌만 쓴다. 여자판은 A 의 បាទ→ចាស 규칙 변환으로 만든다(아직 안 만듦). L2 연애 줄거리는 상대가 여자인 채 그대로.
  - 연애 장면이 아니면 A 는 여자인 B 를 이름으로 부른다. L2 8편부터 បង/អូន.
  - 철자는 표준(អញ្ចឹង·ឱ្យ)으로. 검수 모델이 권한 구어 철자(អ៊ីចឹង·អោយ)는 받지 않았다. 말끝은 អ្ហ៎·អ្ហី 로 통일.
  - 검수 모델은 지적이 많고 고쳐도 되고 안 고쳐도 되는 말투 제안이 섞인다. 뜻·철자·낱말 선택이 분명히 나아지는 줄만 받았다.
- 안 된 것: 절벽 낱말 목록이 없어 레벨별 낱말 통제·커버율은 재지 않았다(쉬운 말 위주로 썼을 뿐). 낱말 쪼개기 도구도 아직 없다. 한글 독음, 앱 자료(JSON) 반영, 음성, `written_by` 표시(c), `moss_pending`, CONV_DONE 도 아직.
- 사람(원어민) 검수는 없었다. 크메르어는 검수 모델 하나만 거쳤다.
