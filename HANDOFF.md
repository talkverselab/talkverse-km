# 캄보디아어앱(km) HANDOFF

_2026-12-08 새 세션(맥미니6 제어 세션이 만듦, 사용자 지시 「타갈로그어 캄보디아어 세션 추가 … 저장소 새로 만들기 깃새로 만들기」). 12-08 사용자 결정: 소수언어 수준 · 라오어앱 복제 · 첫 빌드를 Zealot 과 TestFlight 에 올림._

## 12-29 — 다른 앱의 나은 기능 옮김(다음 빌드부터), 빌드 없음
- 로그인 방법 목록을 못 받으면 네 가지 모두 · 그림 목록 받기 시간 제한. 시작 단계와 상품 10초 제한은 이미 되어 있었음. 기기 확인은 안 함.

## ▶ 12-27 인계 — 미얀마어 세션이 이어받음 (uk 가 전한 사용자 결정: 미얀마어·필리핀어·크메르어·몽골어 코드를 한 벌로, 중심은 미얀마어)
합칠 때 볼 것은 **`MERGE_ANSWERS.md`**(특히 0절: 서명·저장 열쇠). 스토어 앱(번들 ID·상품)은 따로 둔다. 이 세션은 인계 뒤 uk 가 닫는다.

### 12-27 낮 — 인계받은 뒤
- 사용자 결정(12-27, 질문 창): **「네 벌 그대로, 나은 기능만 옮김」** — 코드를 한 벌로 합치지 않는다. 이 세션이 네 앱(my·mn·km·fil)을 맡고, 앱·번들 ID·상품·화면·저장 열쇠는 각자 그대로. 빌드는 사용자가 말할 때만. `MERGE_ANSWERS.md` 의 「한 벌로 합치기」 제안은 쓰지 않고, 앱마다 다른 점·주의점으로만 본다.
- 고친 것(다음 빌드부터): 낱말 그림은 낱말이 정확히 맞을 때만, 아이폰 올리기 성공 판정, 회화 폴더 누락 시험. 남은 옮길 거리는 `~/talkverse/my/HANDOFF.md` 맨 위.

**지금 상태**: 하던 일 없음. 커밋 안 된 것 없음(이 인계 글까지 푸시). 서버 원고 rev 43. 안드로이드 빌드 12 · TestFlight 2612251829(둘 다 f907f59). 마지막 검사(e1337ac): 시험 65개 통과, analyze 오류·경고 0(참고 58). 실제 기기 확인·원어민 확인은 없음.

**기다리는 일**
1. 다음 빌드(안드로이드·아이폰): 사용자가 말할 때만. 빌드 12 뒤에 고친 것이 많다(MERGE_ANSWERS 5절). 빌드 뒤 tv_06 이름표가 「아이」로 나오는지 볼 것.
2. 26편 다시 녹음(PC 가 다시 열린 뒤): 줄 목록 `~/talkverse/READY/rerecord/km.tsv`, 끝난 편을 `tools/script_hold.txt` 에서 빼고 올림.
3. APK 12·IPA 를 PC 에 백업(PC 가 다시 열린 뒤). IPA 는 `~/logs/rc/km_resume_20261225/ios/`.
4. 자주 쓰는 짧은 문장 49개를 크메르어로 새로 만들기(사용자 결정 「크메르어로 새로 만듦」, 원고는 Fable, 메뉴는 닫아 둠).

**남은 일(정해진 때 없음)**: 낱말에 엉뚱한 그림이 붙는 코드 2곳(`art_service.dart` `_byRank`·`urlInText`, uk 공지 12-26 — 낱말 그림이 0장이라 지금은 영향 없음, 사용자에게 고칠지 물었고 답 전에 합치기로 바뀜) · 화면 언어 목록에서 km 을 빼고 태국어 넣기 · 한글 독음 · 여자판 대사 · 장면 그림(160편 가운데 18편만) · 낱말 그림 · 글자 메뉴 · 필수 10편 음성 · 아이폰 PrivacyInfo.

**자주 쓰는 명령**
- 검사: `flutter analyze` · `flutter test`(약 1분) · 화면 문구 `python3 ~/talkverse-uk/tools/i18n_server_diff.py`(0 이어야 함)
- 회화·화면 문구 올리기: `python3 tools/script_publish.py`(미리 보기) → `--publish`. 「빠짐」이 1 이상이면 uk 에 먼저. AI 이름이 든 파일은 거절된다.
- 뜻풀이 번역 올리기: `data/i18n/content_tr/<코드>/*.json` 고침 → `python3 tools/i18n/pack_content.py`(미리 보기) → `--upload`
- 낱말: `data/cliff/km_words_final.tsv` 고침 → `python3 tools/cliff/to_app.py`. 뜻을 바꾸면 19개 언어 `cliff.json` 에 새 열쇠를 더하고 옛 열쇠는 남김.
- 회화: `data/newconv/review/*.txt` 고침 → `/usr/bin/python3 tools/newconv/to_app.py` → `tools/i18n/notes_tr.py` → 뜻풀이 올리기. 필수 10편은 `assets/data/dialogues/R1/essential/` 을 직접.
- 빌드(뒤에서 돌림): `~/talkverse/READY/build_turn.sh km flutter build apk --release` → `~/bin/zealot-upload build/app/outputs/flutter-apk/app-release.apk "크메르어유니버스" -c "<한 줄>"` → `BUILD_DONE.tsv` 에 한 줄. 아이폰 `~/talkverse/READY/build_turn.sh km bash tools/ios_release.sh`(먼저 성공 판정을 고칠 것).
- 올리기 전에는 서버 지금 판을 받아 두고, 올린 뒤 되읽어 견준다. 이전 판들은 `~/logs/rc/km_resume_20261225/` · `km_resume_20261226_notes/` · `km_resume_20261226_wordfix4/`.

**사용자가 정해 둔 것**
- 서버 km 자리 올리기는 묻지 않아도 됨(12-08). 서버 파일 지우기는 안 함.
- 빌드는 시킬 때만, Zealot 과 TestFlight 까지만. 심사 제출은 안 함.
- 코드·번역·검수는 Opus 5.6, 새 기능·메뉴 기획과 필수 회화 원고는 Fable.
- 절벽 순위는 구어를 더 친 것(balanced). 거친 말은 단어 카드에서 뺌, 틀린 것은 모두 고침. 이름 조각·활용형은 그대로 둠.
- 필수 1편 전화번호는 끝자리를 말하지 않음. 문화 점검은 「상+중」을 고침, 장소는 이름만 바꿈.
- 결정이 필요하면 고르는 방식으로 묻고 알림을 보냄.
- 서명 키를 새로 만들지 않음. 공개 저장소라 비밀 값·개인 정보·책 본문·말뭉치를 넣지 않음.

## ✅ 12-26 단어장 이상 낱말 넷째 회 (uk READY/WORDFIX4_20261226)
- 지적 1개: ឆ្នោត 「복권」 → 「투표용지, 표, 복권」 + 19개 언어(서버에 올림, 옛 열쇠 「복권」도 같은 번역으로 남김). 한국어 뜻은 다음 빌드부터. 뺀 낱말 없음. 원어민 확인 없음.
- 서버 이전 판 `~/logs/rc/km_resume_20261226_wordfix4/i18n_content_before/`.

## ✅ 12-26 회화 그림이 대사보다 앞서가지 않게 (uk READY/CUT_SPLIT_20261226) — 다음 빌드부터
- 두 줄에 한 컷씩 넘기던 것을 대사 줄 수로 고르게 나눔(`ArtService.cutNo`·`pickCut`). 어긋나던 것은 12줄·4컷인 l2_lv 10편(01~05·07·11~14). 그림 있는 18편 모두 4컷이 다 있음. 시험 `test/scene_cut_test.dart`.

## ✅ 12-26 WORDCHECK2 마·바·아·자 확인 (uk)
- 마·바 없음: 회화 2,063문장에 낱말 칩도 「새 단어」도 0개. 자 없음: 열려 있는 화면에 뜻으로 찾는 칸이 없음(찾기를 만들면 화면에 보이는 뜻에서도 찾게).
- 아: 닫힌 낱말 칩(`lemma_chips.dart`)에 먼저 자르고 옮기는 코드가 1곳 있어 `shortGloss` 로 고침 — 지금 화면에는 안 나옴, 다음 빌드부터.
- 기다리는 일: 다음 빌드(사용자가 말할 때만) · 26편 다시 녹음(PC 가 다시 열린 뒤, 끝나면 `tools/script_hold.txt` 에서 빼고 올리기) · 크메르어 짧은 문장 49개(Fable) · APK 12·IPA PC 백업.

## ✅ 12-26 회화 표현 메모(💡)를 그 표현이 있는 줄로 옮김 (uk 공지)
- 새 회화 표현 메모 450개 가운데 30개(29편)가 다른 줄에 달려 있었음(대부분 마지막 줄) → 맞는 줄로. l2_lv_09 는 표현도 대사대로 អូនគ្រាន់តែសួរ។ 로 바꿈. 필수 회화 메모는 이상 없음.
- `tools/newconv/to_app.py`: 못 찾으면 마지막 줄에 다는 코드를 없애고, 하나라도 못 찾으면 아무것도 쓰지 않고 멈춤. 시험 `test/dialogue_note_test.dart`.
- ⚠ 녹음 기다리는 편 3개(l2_lv_05 · l2_lv_21 · l3_fr_01, 메모 4개)는 서버에 아직 옛 자리 — 다시 녹음해 `tools/script_hold.txt` 에서 뺄 때 함께 올라감.
- 올리기 전 판 `~/logs/rc/km_resume_20261226_notes/`.

## ✅ 12-26 단어표 이상 1개 + 엉뚱한 뜻 오류 확인 (uk READY/WORDCHECK2_20261226)
- ដើម 뜻 「원래, 처음, 나무」 → 「원래, 처음, 밑동, ~그루(나무 세는 말)」(나무는 ដើមឈើ), 19개 언어도 맞춤. 옛 열쇠 남김.
- 나(화면 문구가 먼저 나옴): 뜻풀이 묶음을 받기 전이나 못 받았을 때만 남아 있던 틈(금 → Fri)을 막음 — 절벽 단어 타일의 뜻은 `cliffMeaning` + 화면 문구 표를 거치지 않는 `raw.Text`. 다음 빌드부터.
- 가 없음. 다·라는 회화 원고에 낱말 칩(lemmas)이 하나도 없고 단어장이 닫혀 있어(kKmWords=false) 해당 없음 — **칩을 채우거나 단어장을 열 때 다시 볼 것.**
- 시험 2개 더함(test/cliff_words_test.dart): 19개 언어에서 단어표 번역이 그대로 나오는지, 실제 타일에 화면 문구가 섞이지 않는지.

## ✅ 12-26 낱말 뜻을 19개 화면 언어에서 모두 확인 (uk 공지 MEANING_ALL_LANGS) — 서버 뜻풀이 묶음에 올림
- 보이는 낱말 1,431개 × 19개 언어를 Opus 5.6 이 언어마다 통째로 읽음. 고친 번역 1,106곳(낱말 250개) — 뽑힌 것 576곳에, 같은 낱말의 다른 언어 번역과 고친 한국어 뜻에 맞춘 것을 더함. 원어민 확인 없음.
- 한국어 뜻 24개 고침: 그 가운데 7개는 다른 낱말·회화 문장과 열쇠가 같아 가른 것(ចាំបាច់ · ទាំងនោះ/ពួកវា · បូក/ថែម · សង · យ៉ាងហោចណាស់). 옛 열쇠는 남김.
- 고친 목록과 도구 `~/logs/rc/km_resume_20261225/meaning_all/`(changed.tsv), 서버 이전 판 `../i18n_content_before_meaning/`.
- 라오어앱의 「예시」 줄 문제(문자 화면)는 이 앱에 그 화면이 없어 해당 없음.

## ✅ 12-26 글자가 같은 뜻 가르기 (uk 공지 HOMOGRAPH) — 서버 뜻풀이 묶음에 올림
- 화면 문구와 글자가 같은 낱말 뜻 11개(금·이름·친구·여성·속도·길이·문화·사랑·단계·가운데·예)는 묶음에서 빠져 화면 문구 번역이 나왔다(មាស → Fri). `pack_content.py` 가 이제 `cliff.json` 의 것은 싣는다 — 절벽 화면은 이 묶음을 먼저, 화면 문구는 제 표를 먼저 보므로 한국어 뜻을 고치지 않고 갈라지고 깔린 앱에도 통한다.
- 한국어 뜻을 가른 것 2개: ខ្សែ 「끈, 줄, 전선」(បន្ទាត់ 「줄, 선」과), ត្រឹម 「~까지만(한도)」(រហូត 「~까지」와). 번역 없는 낱말 0개.
- 서버 이전 판 `~/logs/rc/km_resume_20261225/i18n_content_before_homograph/`.

## ✅ 12-26 단어표 고치기 + 거친 말 빼기 (uk 공지 WORDTABLE_FIX) — 뜻 번역은 서버에 올림, 한국어 뜻·숨김은 다음 빌드부터
- 뜻 14개 고침(គឺជា យ៉ាង ស្រុក រូប ស៊ី រង ចៅ ទៅនឹង ពូ កញ្ចក់ រី បុរី នីមួយ មីង) + 19개 언어 번역. 옛 한국어 뜻 열쇠도 `cliff.json` 에 남겨 깔린 앱이 고친 번역을 받는다(열쇠를 지우지 말 것).
- 목록에서 더 뺌 10개(`kHiddenCliffWords`): 거친 말 អា·អញ, 철자만 다른 겹침 8개(្ដ 쪽). 보이는 낱말 1,431개, 순위·구간 끝은 그대로.
- 안 고침: ផ្ដល់(្ដ 는 사전 표준 철자이고 겹치는 짝이 없음).
- `data/cliff/tr/*.tsv` 는 12-08 판이라 `tools/cliff/tr_merge.py` 를 다시 돌리면 고친 번역이 지워진다 — 돌리지 말고 `cliff.json` 을 직접 고친다.
- 시험 `test/cliff_words_test.dart`. 서버 이전 판 `~/logs/rc/km_resume_20261225/i18n_content_before_1226/`.

## ✅ 12-25 첫 실행 내려받기: 한 번만 묻고 설정에서 이어 받기 (uk 23:00 공지, 서버 rev 42) — **빌드 12 에는 없음, 다음 빌드부터**
- 「나중에」·「그만 받기」는 받기를 정말 멈추고, 같은 그림 판은 켤 때 다시 묻지 않는다(판이 바뀌면 다시 물음). 프로필 → 설정 「그림·음성 내려받기」에서 남은 개수·크기를 보고 이어 받기·멈추기.
- 크기 계산을 서버 실측으로: 음성 30KB · 장면 584 46KB / 1168 248KB. 휴대폰 처음 받기 1,992개 약 82MB 로 나오던 것이 약 60MB(실제 58.6).
- 새 문구 11개 × 20개 언어 = 그리스어앱(el a93c5d9d) 번역을 그대로 가져옴.
- **화면 문구 묶음 `i18n/` 은 이제 hold 가 아님**: `tools/script_publish.py` 가 서버 묶음에 더하기만 한다(옛 빌드 11 의 문구를 빼지 않음). 서버 이전 판 `~/logs/rc/km_resume_20261225/i18n_server_rev41/`.
- 시험 `test/sync_ask_test.dart`. 실제 기기 확인은 안 함.

## ✅ 12-25 앱 켜기: 시작 화면을 먼저 그림 (uk 20:45 공지) — **빌드 12 에는 없음, 다음 빌드부터**
- 단독 앱은 main 에서 `BootScreen`(ខ្មែរ + 도는 표시)을 먼저 그리고, `embedInit` 은 기기 안 준비만 기다린다. 서버 원고(3초까지)와 그림 목록(5초까지, 전 10초)은 함께 뒤에서 — 통합 앱도 같은 길(`embedApp` 이 시작 화면을 그림). 느린 망에서 전에는 최대 16초, 지금은 최대 5초.
- 늦게 끝난 원고는 회화 목록·화면 문구를 다시 읽는다. 그림 목록이 5초를 넘으면 내려받기 화면은 다음에 켤 때 나온다.
- 시험 `test/startup_test.dart`(통합 앱 쪽 포함). 실제 기기에서 시간은 재지 않음.

## ✅ 12-25 계정 이전 뒤 이어서 한 일 (빌드 12 · 번역 · rev 40)
- **빌드 12** = 커밋 f907f59, https://apps.talkverse.uk/Qqm4o/1544 (서명 키 그대로). 기기 실행 확인·PC 백업은 아직(PC 재개 뒤).
- **번역**: 문화 고침 문장 307개 + 절벽 뜻 12개 × 19개 언어(Opus 5.6) → `content_tr/<코드>/culture.json`·`cliff.json`, 서버에 올림. 한국어 소리를 그대로 적은 5문장(마시써요·어머님·벙 등)은 그 언어 글자로 바꿈.
- **서버 rev 40**: 고친 회화 50편. 되돌릴 사본(rev 39) = `~/logs/rc/km_resume_20261225/server_backup_rev39/`.
- **필수 1편 전화번호(rev 41, 사용자 결정 「끝자리를 말하지 않게」)**: 8·9·11·12번 줄을 Fable 이 다시 씀 — 일곱 자리에서 믹서 소리로 끊기고 남은 두 자리는 메시지로. 제미나이 검수 2줄 반영, 19개 언어 번역 바꿈. 녹음이 없는 편이라 재녹음 없음. 빌드 12 묶음에는 옛 대사지만 앱이 서버에서 받는다. 이전 서버 판 `~/logs/rc/km_resume_20261225/tv01/server_rev40/`.
- **아이폰**: TestFlight 2612251829(0.1.0) = 안드로이드 12 와 같은 커밋 f907f59, 12-25 18:31 업로드 성공(애플 처리 뒤 표시, 심사 제출 안 함). IPA `~/logs/rc/km_resume_20261225/ios/` — PC 재개 뒤 APK 와 함께 백업.
- **남은 것**: ① 녹음된 줄이 바뀐 26편 — `~/talkverse/READY/rerecord/km.tsv` 다시 녹음 뒤 `tools/script_hold.txt` 에서 빼고 올림 ② (끝남 — 화면 문구 묶음은 rev 42 에 올림) ③ 자주 쓰는 문장 49개 크메르어로 새로 만들기(Fable, 12-29 뒤) ④ 빌드 12 에서 tv_06 이름표 「아이」 확인.

## ★ 12-25 태국어 자료 정리(lo 8f9fd10·cbc724b·bd96313 와 같은 방식)
- 태국어 자료(글자·성조·L0 문장·문법·시험·옛 스토리 L1~L3·단어장·바로 문장)와 그것만 쓰던 숨은 화면·서비스·시험·talkverse_pitch 를 앱에서 뺌. 묶음 assets 10.0MB → 2.7MB. 태국 글꼴 Kanit·BaiJamjuree 와 홈 태국 탑 그림(scene_home.jpg)도 뺌 — 넓은 화면 오른쪽 첫 칸은 「ខ្មែរ」 문양.
- 남긴 것: 회화(R1~R3·필수), 커리큘럼, 절벽 단어, 이용권·계정, 화면 문구, 음성 재생, 서버 원고 받기. 글꼴은 NotoSansKhmer 하나로 고정(글꼴 고르기 뺌).
- 필수 회화 폴더 assets/data/dialogues/R1/essential/ 이 pubspec 에 빠져 있어 넣음(전에는 서버에서 받기 전엔 안 보였음).
- 화면 문구 사전에서 지운 화면 문구 481개를 빼고(502개 남음), 새 문구 3개(맞춤 회화 보기 「프놈펜」·독음 끔 「크메르 글자만」·독음 안내)는 Opus 5.6 번역.
- 문법 한 장(episode_grammar_intro)의 낱말 찾기가 태국 글자 범위로 되어 있어 크메르 글자 범위로 고침.
- 서버 파일은 지우지 않음(올림 도구는 회화·화면 문구만 셈 — 바뀜 0).

## ★ 12-25 필수 회화 10편 — 검수·번역 뒤 서버 올림 (uk 전달, 사용자 승인)
- 원고 = Fable 판 tv_01~10 `data/newdlg/TV/`(a9373da). 제미나이 검수는 M6 9226 창을 `~/talkverse/READY/gemini_turn.py` 로(프롬프트·답 읽기는 Opus 5.6 `claude -p --model claude-opus-5-6`), 번역도 Opus 5.6. 검수·번역 끝나면 서버 사본·rev 기록 뒤 01~05 교체 + 06~10 새로 올림(빌드 없음).
- **빌드 뒤 tv_06 이름표 확인**: 새 화자 「아이(ក្មេង)」는 `assets/data/dialogues/speakers.json`(앱 묶음)에 넣었다 — 빌드 11 에서는 이름표가 크메르 글자 「ក្មេង」로 보인다(uk 판단으로 빌드 기다리지 않고 올림). 다음 일괄 빌드 뒤 한국어 「아이」로 나오는지 볼 것.
- vi 화면 문구 2개(필수 뱃지) Opus 5.6 번역 → rev 37(48978fb).
- **12-25 올림 끝 — rev 38**: 제미나이 검수(답 `data/newdlg/TV/gemini_review_20261225_a/b.txt`, 반영 29줄) + 19개 언어 번역(Opus 5.6, `content_tr/<코드>/essential.json`, 뜻풀이 묶음 다시 올림) 뒤 tv_01~05 Fable 판으로 교체, tv_06~10 새로. 되돌릴 사본 = `data/newdlg/TV/server_backup_rev37/`(올리기 전 서버 tv_01~05·index rev 37). 편 파일의 검수 표시는 공개 원고 AI 이름 검사에 걸려 빼고 여기에만 적음.

## ★ 12-14 토크버스 필수 회화 (uk 전달, 사용자 지시 — `~/talkverse/READY/TV_ESSENTIAL_ROLLOUT_20261214.md`)
- **앱 코드(65a0dab, 빌드는 아직 — pubspec 0.1.0+12 로 올려 둠)**: 사용자 지시(NOTICES 12-14 12:20)로 빌드는 사용자가 말할 때 일괄로 — 잠금 기다리던 빌드는 풀었다. 화면 컷(`integration_test/essential_shot_test.dart`)도 그때. 편 파일·서버 원고의 `series` 가 있으면 `Dialogue.essential` → 회화 홈·회화 탭 맨 위 줄 `EssentialRow`(「★ 필수」 뱃지·「토크버스 필수 회화」). 편 id 를 코드에 박지 않음 — 서버 원고에서 series 를 빼면 내려가고 레벨 목록으로 돌아간다(test/essential_test.dart). 레벨 수·주제 목록·오늘의 컷에서는 필수 편을 뺀다. 뱃지 두 문구는 vi 번역 그대로(vi 묶음에 vi 화면 언어는 없어 km 의 vi 칸만 비어 있음 — 번역 정지 중).
- **원고**: `assets/data/dialogues/R1/essential/tv_01~05.json`(사본 `data/newdlg/TV/`), 무료, 서버 원고 rev 36. **지금 것은 Opus 판** — 사용자 지시(NOTICES 12-14 11:00)로 원고는 Fable 하위 에이전트가 다시 쓴다. 12-14 Fable 호출은 한도(429)로 실패 → uk 답(12-14 12:00): **Opus 판은 서버에 그대로 두고, 12-19 13:00 Fable 이 풀리면 같은 에이전트를 이어 돌려 다시 쓴 뒤 서버 원고만 올림(빌드 없음).** 에이전트 출력 자리 `/private/tmp/…/scratchpad/tv_fable/`(재부팅이면 사라짐 — 새 Fable 에이전트로 같은 지시를 다시 주면 됨: 절차 1번·speakers.json 이름·ko/zh/vi 본보기·12세·금지 소재, Opus 판은 보여 주지 않음).
- **검수 못 함**: M4 에 km 제미나이 크롬 프로필(`~/chrome-gemini-km`, 9272)이 없어짐 — 다시 만들면 구글 로그인은 사용자. 검수는 Opus 하위 에이전트로(NOTICES 12-14 10:40), 도구 `tools/gemini_send.py` 는 vi eadf1a5d 의 ANS 줄로 고침.
- **그림 요청서**: 안 보냄 — 검수된 Fable 판이 나온 뒤 `~/talkverse/READY/km_tv_scene_request_<날짜>.md`(첫 줄 「Fable 작성 원고」). km 은 장면 그림이 꺼져 있다(kKmSceneArt=false).
- 20개 언어 번역 정지(NOTICES 12-14) — 필수 5편 제목·뜻은 한국어만. 「번역 남음」.

## ★ 12-13 외부 앱 리뷰 수정 (uk 전달, 사용자 지시) — 빌드 11 https://apps.talkverse.uk/Qqm4o/1375 (PC 백업 끝, iOS 안 올림)
- 지시 `RELAY_from_uk_20261213.md`(리뷰 `~/talkverse/READY/app_review_26_20261213.md` 3·4·5장 km 줄, high·mid 전부).
- **고침**: 구매·복원 예외와 복원 20초 제한 · 기한 지난 구독은 「복원됨」 아님 · 안드로이드 구독 기한(스토어가 돌려준 구독은 오늘+3일, 켤 때 조용히 복원) · 다른 구독으로 바꿀 때 기존 구독 넘김(ChangeSubscriptionParam) · 영수증 400 만 버림 · 종합 이용권 공용 칸은 합쳐 씀 · 결제창 X·빈 묶음 숨김·해지 안내 「설정 →」 · 「N% 열람하면 환불 안 됨」→「환불은 스토어 정책」 · 이메일 로그인은 「심사용 데모 계정으로 로그인」 · usage_log 공용 원본(로그인 때만, 로그아웃·탈퇴 때 clear) · 로그인·탈퇴 요청 15초 제한 · 탈퇴 창에 「구독은 스토어에서 따로 해지」 · 내려받기 화면은 묻고 받기(「나중에」는 정말 멈춤) · 시작 대기(원고 6초·그림 목록 10초)·main 예외 · 앱이 뒤로 가면 소리 멈춤 · 좌우 시스템 여백·경첩 비키기(ko 방식) · 홈 불꽃=실제 연속 일수, 눌러도 아무 일 없던 사람 동그라미 뺌, 프로필 이름=학습자 이름 · 진행 탭을 새 회화 150편·공부한 날로 · 회화 화면의 태국어 묶음(어말조사·문장 플래시카드·실전 구어) 가림 · GitHub 태국어 저장소 내용 갱신 끔(받아 둔 것 지움) · 원고 받기는 staging 에 다 받은 뒤 한꺼번에 · 기기에 크메르어 음성이 없으면 안내 줄(lo 방식) · Noto Sans Khmer 글꼴을 넣어 기본으로, 크메르어 줄 높이 1.65·굵기 700 이하 · 안드로이드 설치 권한·자체 업데이트 코드·FileProvider·마이크 권한 뺌 · 방침 링크를 태국어앱 주소 → 공용 talkverse.uk/privacy/ · 심사 메모·스토어 글을 km 사실로 다시 씀.
- **해당 없음 1**: 뒤로 가기 처리(마이크 화면은 꺼져 있고 회화는 뒤로 가도 잃는 것 없음). Gradle 은 M6 Flutter 3.50.1 이 8.14 를 거절해 **Gradle 9.3.1·AGP 9.1.1·Kotlin 2.4.0** 으로 올렸다(lo 와 같은 꼴, kotlin-android·kotlinOptions 뺌).
- **남김 4**: iOS PrivacyInfo.xcprivacy · iOS 권한 창 다국어(InfoPlist.strings, pbxproj 편집 필요 — iOS 는 이번에 안 올림. iOS 를 낼 때 speech_to_text·record 묶음을 빼면 마이크 설명도 없앨 수 있음) · 릴리스 서명 키(키 파일 없음, 새로 만들지 않음 — 사용자 결정) · km 전용 개인정보처리방침 페이지(talkverse.uk/talkverse/km/privacy 404 — uk).
- **L0 상황 지도: 해당 없음** — km 의 L0 과정은 태국어 자료라 메뉴가 꺼져 있다(kKmBasics=false). 그림 지도 auth.talkverse.uk/art/map/km/l0_town.jpg 는 서버에 있으니 크메르어 L0 문장이 생기면 ko l0_map.dart 방식으로 넣는다.
- 새 화면 문구 6개 20개 언어(2개는 ko 번역 그대로) → 서버 원고 rev 35. 시험 실패 5개는 옛 그대로.

## ★ 현재 상태 (2026-12-10 세션 닫음, uk 전달 사용자 지시)
- **빌드 10(0.1.0+10) https://apps.talkverse.uk/Qqm4o/1327 — PC 백업은 미룸(NOTICES 14:05). 12-10 uk 영어 네 곳 확인 중 사용자 지시로 멈춤)**: 영어 화면 「1 episodes」→「1 episode」(trf) · 화면 언어를 바꾸면 탭 화면·퀵메뉴를 새로 그림(NOTICES 16:40, _screens getter·언어 열쇠). 언어감각·어근·글자 메뉴는 km 에 없음, 「프로+OPI」 상품은 kKmSpeaking 꺼져 숨겨져 있음. **남은 것: 영어 화면 컷을 실제로 찍어 한글 남은 곳 찾기** — `integration_test/en_check_test.dart`(HANGUL: 줄을 찍음)를 `python3 tools/pane_shots.py <UDID> ~/talkverse/READY/shots/km/en_check integration_test/en_check_test.dart` 로, 줄 서기 `wait_turn.sh km` 뒤. READY/km.md 에 결과 한 줄.
- 그 전 **빌드 9(0.1.0+9)** https://apps.talkverse.uk/Qqm4o/1230 (12-10 uk 점검 뒤: 화면 언어 바꿔도 내려받기 화면 다시 안 나옴 · 스토어 확인 10초 제한 · 홈 타일 이름 글자 줄여 한 줄로). 그 전 빌드 8 https://apps.talkverse.uk/Qqm4o/1218 — 크메르어 회화 150편·절벽 낱말 1,445·화면 문구 20개 언어·뜻풀이 19개 언어. uk 화면 판정 「km 화면 통과(3차)」. PC 백업·BUILD_DONE 적음. iOS 는 빌드 1 뒤로 안 올림.
- **서버 원고 rev 34**(`script/km`, 회화+화면 문구) · 뜻풀이 묶음 `script/km/i18n_content/<코드>.json` 19개. TR_DONE·MENU_DONE 적음(메뉴 표와 다른 것은 「빈도 … 단원」 머리 등 자기 문구 몇 줄뿐).
- 12-10 점검(uk): 화면에 나오는 한국어 내용 4,040문장이 19개 언어 원고에 모두 있음 · 화면 문구 20개 언어 빠짐 0 · 문법·언어감각·글자/발음·코스 본문은 메뉴가 꺼져 화면에 안 나옴(켤 때 번역 필요) · 로그인 동의 문구·약관·방침 링크 있음 · 탭 이름 tr(const 아님) · 한글 독음 키 없음(rd 비어 있음).
- 작업 폴더 깨끗, flutter clean 함, 시뮬레이터 꺼짐.
- **남은 것**: ① 회화 장면 그림·낱말 그림 없음(`kKmSceneArt=false`) ② 한글 독음(rd) 없음 ③ 여자판(បាទ→ចាស) 없음 ④ iOS 빌드 8 미업로드(`bash tools/ios_release.sh`, 빌드 번호 올림) ⑤ 글자 메뉴 — 태국어 틀 + 크메르 자료(READY/km.md 12-08 22:05 검토 메모) ⑥ 크메르 글꼴 ⑦ 번역 원어민 확인(특히 my·lo·mn·kk 화자 표기·공손체) ⑧ 기존 테스트 실패 5개(curriculum_stage·curriculum_width·opi·tone_drill×2, 라오어앱과 같음) ⑨ (사용자) TestFlight 내부 테스트 그룹에 본인 추가.
- **다시 열면**: `screen -dmS rc-km-lab ~/logs/rc/start_km_lab.sh` → `~/talkverse/CHANGES.md`·`VI_STANDARD.md`·이 파일 순서로 읽고 위 남은 것 중 사용자가 고른 것부터.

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
- (12-08 밤 풀림) 사용자가 km 창에서 「서버 접근 영구 허용」 — `tools/script_publish.py`·`tools/i18n/pack_content.py` 는 km 자리로 올린다. `tools/tts/pack.py` 는 맨 위 sys.exit 그대로(크메르어 음성이 아직 없음).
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
- **L3 100편 × 14줄 확정(12-08 밤)** = 여행 tr · 생활 lf · 연애·가족 lv(L2 의 សុខា 이야기를 결혼 뒤로 이음) · 친구·문화 fr · 일·공부 wk, 각 20편. 1,400줄 가운데 114줄을 검수로 고쳤다(fr 26 · lf 24 · lv 20 · tr 21 · wk 23). `data/newconv/review/l3_<묶음>.txt`. **회화 합계 150편(L1 20 · L2 30 · L3 100) 전부 Gemini 검수 반영.** 묶음·편 수는 사용자에게 묻지 못하고 라오어앱과 같은 다섯 묶음으로 정했다(uk 가 전한 사용자 지시 「회화도 덜끝났지 빨리해」「제미나이 검수까지」, NOTICES 12-08 20:45).
  - 받은 고침은 `data/newconv/gemini/fix/<묶음>.json`, 반영 `tools/newconv/apply_review.py <묶음>`(밑글 + 고침 → 확정본, 표현이 대사에 들어 있는지·금지 철자 검사).
  - 검수 답 머리의 모델 표시는 전부 「자동 모드」다(Pro 고정이 아님).
  - 원어민이 봐야 할 곳(검수 모델이 말하지 않았거나 제안을 다듬어 받은 줄): fr_18 승려 높임말·공양 순서, fr_06 បង្គាផ្អាប់, fr_15 축구 말, lf_05:10 ផ្លាស្ទិចបាំងភ្លៀង, lf_03·19 「앱」= កម្មវិធី, lf_07·18 부품·수도 외래어, lv_19:8 ឆ្នូតពីរ, lv_15 한국어 소리 표기, tr_06:6 카레 국수 고기, tr_15 ញ៉ាំថ្នាំ, tr_09 ប្តូរជើងហោះហើរ, wk_02 បាន 설명, wk_04 កែ/កែវ, wk_10·15 직장 용어. wk_06·20 에는 ហូប 이 남아 있다(wk_09 는 ញ៉ាំ 으로 고침).
  - 검수용 크롬(M4 9272)은 검수가 끝나 껐다. 다시 쓸 때는 M4 에서 프로필 `~/chrome-gemini-km` 으로 켜고 터널을 다시 건다.
- **뜻풀이 번역(12-08 밤, uk 가 전한 사용자 지시로 12-14 를 기다리지 않고 시작)**: 새 회화의 제목·장면·대사 뜻·표현 풀이를 화면 언어 19개(한국어·크메르어 제외)로, Sonnet 하위 에이전트 2개. 도구 `tools/i18n/newconv_work.py split|status|merge`, 지침 `data/i18n/NEWCONV_BRIEF.md`, 결과 `data/i18n/content_tr/<코드>/newconv.json`(한국어 → 번역). **19개 언어 전부 끝(12-08 21시쯤) — 언어마다 3,085항목, 빠짐·한글 남김·자리표 어긋남 0.** 카자흐어·우즈베크어·몽골어·미얀마어·라오어의 L3 여행·일 묶음은 담당이 말투를 공손체로 통일해 옮겼다(편한 말 장면도 공손체일 수 있음). 원어민 확인 없음. TR_DONE.tsv 는 적지 않았다 — 번역이 든 빌드가 아직 없다(묶음 넣기 = 서버 올리기 도구). **서버에는 올리지 않았다**(올리기 도구는 사용자가 막아 둠 — uk 도 「그 창에서 풀어 줄 때까지 하지 마라」). `content_tr` 의 dialogues·vocab·wordsets 는 라오어앱에서 딸려 온 태국어 내용 번역이라 km 것이 아니다.
  - 작업 폴더 `build/tr_work/` 는 12-08 저녁 한 번 통째로 지워졌다(원인 모름). 조각이 끝날 때마다 merge 해 `data/` 에 남기고, merge 는 앞서 합친 것을 지우지 않게 고쳤다.
- uk 가 12-08 밤 사용자 지시로 서버 km 자리를 만들었다(로그인 앱 등록·상품 lang_km·이용권 4종). 원고·그림·음성 자리는 올리면 생긴다 — 올리기는 km 창 사용자 말이 있어야.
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

## 12-08 밤 — 회화를 앱 자료로 · 태국어 메뉴 뺌 · 빌드 2 (uk 가 전한 다음 단계, 라오어와 같은 길)
- **회화 150편이 앱에 들어감**: `/usr/bin/python3 tools/newconv/to_app.py` — 확정본 → `assets/data/dialogues/R1/friends`(L1 20) · `R2/love`(L2 30) · `R3/{travel,life,love,friends,work}`(L3 각 20). 태국어 편 301개와 `curriculum_th.json` 은 지움, 옛 스토리 `L1~L3.json` 은 비움, 커리큘럼 기본값 `assets/curriculum_km.json`(3단계). 무료 16편(L1 앞 10 + L2 첫 편 + L3 주제별 첫 편). `rd`(한글 독음)·`lemmas` 빈 칸, 표현은 그 턴의 note. 확정본을 고치면 이 도구를 다시 돌린다.
- **서버 주소 th → km**(읽기만): 원고·그림·음성·커리큘럼·뜻풀이 묶음. 서버에 km 자료가 없으면 묶음 자료로 돈다(코드로만 확인 — 기기에서 켜 보지 않음). 저장 열쇠 `curriculum_plan_km`, 원고 폴더 `script_km`. 기기 음성 `km-KH`. 개인정보 주소는 `talkverse/th/privacy` 그대로.
- **메뉴 스위치 `lib/core/khmer_scope.dart`**: kKmStory·Basics·Grammar·Words·Speaking·Extras + kKmFont·Reading·GenderHint·About, 전부 false. 남은 것 = 커리큘럼 카드 + 회화 + 진행·프로필. 내용이 크메르어로 바뀌는 메뉴부터 켠다.
- 화면 문구 9개의 「태국어…」→「크메르어…」. 20개 언어 쪽은 기존 번역에서 언어 이름만 바꿔 넣은 것(새로 옮긴 것 아님). `pack_ui.py` 는 로컬 묶음만 쓴다.
- 테스트 남은 실패 5개(라오어앱과 같음): curriculum_stage · curriculum_width · opi 권한 · tone_drill 기록 키 · tone_drill 자료.
- **빌드 2(0.1.0+2, 565473e) Zealot https://apps.talkverse.uk/Qqm4o/1126** — PC `D:\OneDrive\app project\km\km-0.1.0-2.apk`·`km-latest.apk`, BUILD_DONE 적음. iOS 는 올리지 않음. 실제 기기·시뮬레이터에서 켜 보지 않았다 — 볼 곳: 퀵메뉴에 회화 하나만 남은 모양, 홈 인사말·엠블럼의 크메르 글자, 남은 태국 글자 장식(`thai_decor`)·「방콕」류 문구, 진행 화면의 낱말·성조 통계 칸, 기기에 km-KH 음성이 없을 때.
- 새 회화의 20개 언어 뜻풀이(`content_tr/<코드>/newconv.json`)는 저장소에만 있다 — 앱 묶음·서버에는 안 들어감(`pack_content.py` 는 서버로 올리는 도구라 돌리지 않음). 한국어 화면이 아니면 회화 뜻이 한국어로 보인다.
- uk 가 말한 남은 일: 절벽 낱말 한국어 뜻(크메르어 빈도표가 아직 없다 — 빈도표부터), 글자 메뉴를 태국어 화면 틀에 크메르 문자 자료만 바꿔 쓸 수 있는지 검토 → READY/km.md, 화면 찍기 줄.

## 12-08 밤 — 절벽 v1 빈도표 (uk: 빈도표부터, 낱말 메뉴는 그 뒤)
- 실행: `~/venvs/km/bin/python -W ignore tools/cliff/cliff_km.py ~/corpus/km/raw data/cliff`(빈도표, 약 3분) → `… cliff_km.py conv data/cliff`(새 회화 커버율). 낱말 가르기 = khmer-nltk(CRF, `~/venvs/km`). 말뭉치는 저장소 밖 `~/corpus/km/raw`(약 80MB, 공개 단일어 묶음 — 자막·강연·예문 = 구어 418만 낱말 19.3%, 웹 1,751만 낱말). 원문은 저장소에 넣지 않는다.
- 산출 `data/cliff/`: `km_top2500_{plain,balanced,spoken,web}.csv`, `km_cliff_summary.json`, `km_conv_coverage.json`.
- 상위 1,500 커버율: plain 82.61%(구간 끝 235·330·630·1,239) · balanced 85.49%(156·224·452·952). 새 회화의 상위 1,500 커버율(plain): L1 88.4% · L2 89.0% · L3 86.3%.
- **정할 것(사용자)**: 기준을 plain(라오어와 같음, 웹·뉴스 말이 위쪽에 많음)으로 할지 balanced(구어를 더 침 — 회화 앱에 더 맞아 보임)로 할지. 정해질 때까지 한국어 뜻은 두 표 상위 1,500 의 합집합에 단다.
- 믿기 어려운 점: 자막 구어는 번역 자막이라 실제 입말 말끝(ចាស·អ្ហ៎)이 낮게 나옴, 글자 하나짜리 낱말은 조각으로 보고 뺌, 1,500 근처에 조각(ឌី·អនុ·ការណ៍)·지명이 섞임 — 뜻을 달 때 거른다. 이름 뒤 낱말이 붙는 분절 오류(ដារ៉ាញ៉ាំ)가 있다.
- **절벽 낱말 한국어 뜻(12-08 밤)**: `data/cliff/km_top_ko.tsv`(번호·크메르어·품사·뜻·비고·plain 순위·balanced 순위, 1,637낱말 = 두 표 상위 1,500 합집합 — 하위 에이전트가 닮, 검수 전). 비고: 고유 33 · 외래 33 · 조각 16 · 불확실 11. 표본 60줄을 눈으로 봤을 때 뜻은 맞았다. 20개 언어로 옮기거나 낱말 메뉴를 열기 전에 조각·불확실을 거르고 검수 모델에 한 번 보일 것. 지침 `data/cliff/GLOSS_KO_BRIEF.md`, 작업 폴더 `data/cliff/work/`(gitignore).

## 12-08 밤 늦게 — 서버 올리기 풀림 · 절벽 낱말 메뉴 · 빌드 3

- **사용자 결정(km 창)**: 「서버 접근 영구 허용」, 절벽 순위 기준 = **balanced**(구어를 더 침).
- **서버 km 자리**: `script_publish.py --first` 로 회화 150편 + 화면 문구 20개를 올리고 목록을 rev 29 로 찍음(앱 묶음과 같은 rev 라 깔린 앱은 다시 받지 않는다 — 다음에 고치면 `--publish` 로 rev 30). 문법·L0 문장·말하기 시험은 태국어 자료라 올리기 목록에서 뺐다. 턴 번호 잠금 기준표(`data/review/turn_lock_th.json`)를 크메르어 150편·1,920턴으로 새로 찍음.
- **뜻풀이 묶음**: `pack_content.py --upload` — 19개 언어, 언어마다 4,284문장(새 회화 3,085항목 + 커리큘럼 단계 설명 3줄 + 절벽 낱말 뜻). `content_tr` 의 dialogues·vocab·wordsets(태국어 내용 번역)는 묶음에서 뺀다(SKIP). 앱은 켤 때 서버에서 받으므로 빌드 2 에도 적용된다. TR_DONE 적음.
- **절벽 낱말**: balanced 상위 1,500 → Gemini 검수(자동 모드, 5묶음, 답 `data/cliff/gemini/raw/`) → `tools/cliff/apply_review.py`(받지 않은 줄은 KEEP·OVERRIDE 에 까닭과 함께) → `data/cliff/km_words_final.tsv` **1,445낱말**(뜻 고침 85 · 토막·이름 뺌 38 · 겹치는 철자 뺌 16 · 표준 철자로 바꿈 8) → `tools/cliff/to_app.py` → `assets/data/wordsets/km_cliff_words.json`. 구간 끝 156·223·450·933·1,445(`cliff_service.dart` 의 kWordCliffs·kWordCap 와 맞춤, 누적 55·60·70·80·85.5%). 한글 독음(rd)·회화 낱말 목록(conv)은 비어 있다.
- **낱말 뜻 번역**: `data/cliff/tr/<코드>.tsv`(Sonnet) → `tools/cliff/tr_merge.py` → `content_tr/<코드>/cliff.json`. 처음에는 한국어 동음이의어를 잘못 고른 줄이 여러 언어에 있었다(병→유리병, 거리→길거리, 천→1000, 배→복부, 시장→시장(市長), 끌다→끌어당기다, 이→벌레). 영어 번역(크메르어를 보고 옮긴 것)을 기준으로 14개 언어를 전부 대조해 고쳤고, 한국어 뜻도 헷갈리지 않게 고쳐 적음(apply_review.py 의 KO_FIX). 다만 프랑스어·독일어·이탈리아어·포르투갈어의 501~1,445줄은 스페인어에서 걸린 번호만 봤다. 일본어·중국어·베트남어·인도네시아어·영어는 대조하지 않음(걸린 번호 확인에서는 맞았음). 원어민 확인 없음.
- **메뉴**: `kKmCliffWords = true` — 메뉴 「단어 → 절벽 단어」만 열림. 단어장(`kKmWords`)은 태국어 자료라 닫힌 채.
- **빌드 3(0.1.0+3) Zealot https://apps.talkverse.uk/Qqm4o/1153** — PC `km-0.1.0-3.apk`·`km-latest.apk`. 기기에서 켜 보지 않음. iOS 는 올리지 않음.
- **글자 메뉴 검토**는 `~/talkverse/READY/km.md` 12-08 22:05 줄(태국어 틀을 쓰되 자음 2계열·모음 두 소리·다리 글자·성조 뺌 네 군데는 코드 고침).
- 남은 것: 화면 찍기(줄 대기), 낱말 한글 독음, 낱말 카드 그림(없음), 회화 한글 독음·여자판, 글자 메뉴, 크메르 글꼴, iOS 빌드 3.

## 12-08 23시 — 화면 컷 1차 · 빌드 4

- 컷 23장 + sheet_1~3 + README: `~/talkverse/READY/shots/km/`. 찍는 법: `~/talkverse/READY/shots/wait_turn.sh km` 로 차례 → `xcrun simctl boot <UDID>`(iPhone 18 Pro 7F936BF0-…) → `xcrun simctl uninstall <UDID> com.talkverse.km` → `python3 tools/pane_shots.py <UDID> ~/talkverse/READY/shots/km integration_test/first_run_shots_test.dart` → `… integration_test/review_shots_test.dart` → 시뮬레이터 끄고 `wait_turn.sh km done` → PNG 를 JPG(긴 변 1,600)로. 모아 보기는 `/usr/bin/python3`(PIL 있음).
- 컷에서 보고 고친 것(빌드 4): 장면 글의 `{name}` 채움(`Dialogue.sceneShown`), 태국 글자 엠블럼 เรียน → រៀន(프로필·커리큘럼·회화)·진행 탭 부제 → វឌ្ឍនភាព, 진행 탭의 언어감각·L0 줄과 배지 8개를 스위치(kKmGrammar·kKmBasics)에 묶음.
- **빌드 4(0.1.0+4) Zealot https://apps.talkverse.uk/Qqm4o/1162** — PC `km-0.1.0-4.apk`·`km-latest.apk`.
- 남은 화면 문제: 이용권 혜택 글(문법 3스텝·언어감각 S6·L2~L4·글자·발음·프로+OPI — 이 앱에 없음, 공용 문구라 uk 와 맞출 것), 회화 홈 단계 머리의 「R1·R2·R3」, 회화 홈의 빈 그림 칸·편 이모지가 모두 같음, 영어 화면에서 편 앱바 제목·낱말 메모가 한국어로 보인 것(찍기 테스트가 옛 편 객체를 쓴 탓일 수 있음 — 2차 컷에서 확인), 낱말 카드 그림·독음 없음. 2차 컷은 다시 줄을 서서.

## 12-08 23시 반 — 이용권 고침·화면 컷 2차·빌드 5·6

- uk 규칙(소수언어 이용권): 혜택 줄은 이 앱에 있는 메뉴만, 무료 줄 하나, 시험 상품은 시험 메뉴가 있을 때만(`kKmSpeaking`), 갱신 문구 기간별(매월·3개월마다·매년). 새 문구 5개 20개 언어.
- 영어 등 화면에서 한국어로 남던 것: 편 머리 제목·낱말 메모 — `UiLang.content()` 를 거치게(회화 화면·회화 카드·문장 카드·재생 칸). 낱말 메모는 앱 자료를 만들 때 이어 붙인 글이라 번역 원고에 통째로는 없다 → `tools/i18n/notes_tr.py` 가 조각 번역을 이어 붙여 `content_tr/<코드>/notes.json` 을 만든다(436개, 19개 언어 빠짐 0). **회화를 다시 앱 자료로 만들면 이 도구 → pack_content --upload 를 다시 돌릴 것.**
- 언어를 바꾸면 뜻풀이를 받은 뒤 홈을 다시 그림(`UiLang.contentRev`, main_screen 의 ValueListenableBuilder).
- 화면 컷 2차 `~/talkverse/READY/shots/km/`(README). 빌드 5 https://apps.talkverse.uk/Qqm4o/1163 · **빌드 6(0.1.0+6) https://apps.talkverse.uk/Qqm4o/1189**.
- 서버 목록 rev 30(화면 문구 20개 다시 올림).

## 12-09 — uk 2차 리뷰 고침 · 빌드 7

- 빈칸 기호: `LearnerPrefs.fill` — 이름이 없으면 크메르어 줄 អាឡិច/ស្តេឡា, 한국어 화면 알렉스/스텔라(조사 이/가·을/를·은/는·과/와·이에요/예요 맞춤), 다른 화면 언어 Alex/Stella(조사는 그대로 둬야 뜻풀이 이름 틀이 맞는다). {country}{city}{lang} 은 한국·서울·한국어.
- 편 이모지: `tools/newconv/pick_emoji.py` → `data/newconv/emoji.json`(to_app.py 가 읽음). 술잔은 표지로 쓰지 않는다.
- 화자 꼬리표: `data/i18n/speaker_names.tsv`(크메르어·한국어·영어 66명) → `assets/data/dialogues/speakers.json`, 다른 화면 언어는 `content_tr/<코드>/speakers.json`(뜻풀이 묶음). 새 화자가 생기면 표에 더할 것.
- 장면 그림 없음 → `kKmSceneArt = false` 로 회화 홈 「오늘의 컷」 그림 칸을 뺌.
- 절벽 단어 낱말 뜻은 화면 문구 표를 거치지 않고 뜻풀이 묶음만 본다(NOTICES 12-09 05:20).
- 서버 rev 31. **빌드 7(0.1.0+7) https://apps.talkverse.uk/Qqm4o/1192**.
- 12-10: uk 3차 화면 통과. 프로필 「1일째 · 입문」 → **빌드 8(0.1.0+8) https://apps.talkverse.uk/Qqm4o/1218**, 서버 rev 34.
- 12-23 16:15 문법 세션(2060 VoxCPM2, 사용자 「모두 진행해」 12-21): 앱 회화 전편(tv 5편 빼고) 첫 음성 — 음성 도구 새로(tools/tts, cfg.py), whisper 가 크메르어를 못 읽어 QA 는 Meta MMS(mms_asr.py, ~/.venvs/mms). 학습자 턴 បាទ 는 여성판에도 그대로(여성형 없음) — 150/150편 서버에 올림(후처리 2단계), 마지막 QA 나쁨 4조각(가장 나은 판 씀). 작업 폴더 ~/tts_work/km/run_1221
