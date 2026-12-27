# 크메르어(km) → 한 벌 코드 합치기 답 (2026-12-27, 미얀마어 세션이 읽을 것)

기준: km `e1337ac` 와 `~/talkverse/my/app`(my 는 앱이 `my/app/` 아래에 있다). lib 파일 km 71 · my 88, 이름이 같은 것 46(내용까지 같은 것은 `usage_log.dart` 하나), km 에만 25, my 에만 42.
「확인」 = 두 코드를 견줘 본 것, 「판단」 = 내 생각. 실제 기기에서 확인한 것은 없다.

## 0. 먼저 볼 것 — 틀리면 깔린 앱이 망가지거나 학습 기록이 사라진다
1. **안드로이드 서명**: km 은 `android/key.properties` 가 없어 **M6 debug 키로 서명**돼 있다(빌드 1~12 모두). my 는 key.properties 가 있다. my 설정을 그대로 덮으면 서명이 바뀌어 덮어 설치가 안 되고, 지우고 다시 깔면 기록이 사라진다. 앱별로 갈라 둘 것. 정식 키를 새로 만드는 것은 사용자 결정.
2. **저장 열쇠 이름이 다르다**(둘 다 앞에 `<언어>_` 가 붙음). 이름을 맞추려면 처음 켤 때 한 번 옮겨야 한다.
   - 화면 언어: km `ui_lang` ↔ my `app_lang`. km 의 `app_lang` 은 옛 값(ko·en·ja·zh)이라 **그대로 읽으면 옛 언어로 돌아간다.**
   - 끝낸 회화: km `dialogue_done` — my 에는 같은 이름의 열쇠가 없다. 진행·달성률·정규과정이 이 기록에서 나온다.
   - 커리큘럼 판: km `curriculum_plan_km` ↔ my `curriculum_content`. 학습 상태 `curriculum_v1` 은 이름이 같지만 단계 적는 꼴(km 은 1~5 번호, 옛 R 값은 `stageKey()` 가 바꿔 읽음)을 견줘 볼 것.
   - 「나중에」: km `art_later_version_v1` ↔ my `art_later_v1`(안 옮기면 내려받기를 한 번 더 물을 뿐).
   - 이름이 같은 것: `learner_name` · `learner_gender` · `entitlement_v1` · `all_entitlement_v1` · `iap_*` · `ach_days` · `dialogue_last` · `custom_scripts_v1` · `show_ko_reading`(기본값은 다름: km 끔, my 켬).
3. **기기 폴더**: 서버 원고 km `Application Support/km/script_km` ↔ my `…/my/script`. 빌드 1 이 받아 둔 **태국어 원고가 `script/` 에 남아 있을 수 있어** 일부러 이름을 바꿨다 → km 은 `script_km` 을 유지. 그림 폴더는 단독 앱에서 `Application Support/art`(my 의 `migrateLegacyFiles` 가 언어 폴더로 옮겨 줌).
4. **DB 이름** km `thai_universe`(schema 1) ↔ my `my_burmese_universe`(schema 2, 동사 표 있음). km 의 DB 표(turns·words·user_progress)는 켤 때 비우고 화면에서 읽지 않는다 → 옮길 자료가 없으니 새 이름으로 시작해도 된다. 옛 이름을 그대로 열면 schema 가 어긋난다.
5. **구독 상품 표**: 아래 2절. `lang_km_*` 와 `all_*` 를 섞지 않게.

## 1. km 이 my 보다 나은 곳 (확인)
| 곳 | km 이 나은 까닭 |
|---|---|
| `services/content_sync.dart` + `dialogue_audio.dart` | **회화 음성도 기기에 내려받는다**(학습자 성별 판만, 그림과 같은 목록·버전). 받은 파일이 있으면 파일, 없으면 주소. my 는 늘 주소로 재생해 인터넷이 없으면 녹음이 안 나온다. |
| 〃 `audioFitsScript()` | 녹음 글이 지금 대사와 맞는지를 이름 자리 `{name}` 이 든 줄에서도 본다. my 는 `{…}` 를 지운 글끼리 같은지만 봐서, 이름이 녹음된 줄은 녹음 대신 기기 음성으로 갈 수 있다(이름 자리를 안 쓰는 my 자료에는 문제없음). |
| `widgets/episode_play_pane.dart` `NoVoiceNote` + `tts_service.dart` `voiceReady` | 기기에 그 언어 음성이 없으면 회화 재생 줄에 안내를 보이고 읽지 않는다(다른 언어 음성으로 읽지 않음). 크메르어는 아이폰에 음성이 없을 가능성이 높다. my 는 이 안내가 L0·성조연습에만 있다. |
| `services/dialogue_service.dart` `speakers.json` | 화자 이름표를 자료 파일(크메르어·한국어·영어)로 두고 다른 언어는 뜻풀이 묶음에서 찾는다. my 는 이름·성별이 코드에 있다. |
| `services/learner_prefs.dart` `fill()` | `{name}` 이 비면 기본 이름을 넣고 한국어 조사(이/가·을/를…)까지 맞춘다. km 회화 원고는 `{name}` 을 쓴다(my 는 고정 이름 「알렉스」) → **합친 코드에 꼭 남길 것.** |
| `core/tr_text.dart` + `raw.Text` / `word_freq_screen.dart` `cliffMeaning()` | `Text` 가 화면 언어를 따라가고, 낱말 뜻은 화면 문구 표를 거치지 않게 갈랐다(금 → Fri 막음). my 는 `trw()` + 묶음의 `__w` 칸으로 같은 일을 한다. **판단: 하나로 고른다면 my 방식(낱말 칸을 따로 둠)이 더 튼튼하다.** |
| `core/ui_lang.dart` | 뜻풀이 묶음을 서버에서 따로 받아(ETag) 앱 크기가 작다. my 는 `assets/data/i18n/content_*.json` 을 앱에 담는다. 바꾸면 인터넷 없는 첫 실행에서 뜻이 한국어로 나오는 약점이 있으니 고를 것. |
| `services/ko_reading.dart` | 독음 기본 끔·메뉴 숨김(km 은 독음이 비어 있음). |
| `data/purchase.dart` | 종합 이용권을 여러 앱이 같이 쓰는 칸에서 읽을 때 평생(0)과 더 늦은 기한을 남기며 합친다(my 는 나중에 읽은 값으로 덮음). 통합 앱의 결제 스트림 갈래는 `ownStream`. 시험 상품(`exam`)·`Account.examLangs` 도 있다. |
| `core/embed_env.dart` `tvBundle` | `rootBundle` 대신 쓰면 통합 앱 경로 접두가 저절로 붙는다. my 는 부르는 곳마다 `assetPath()`. |

**my 가 더 나은 곳(my 것을 쓸 것, 확인)**: 상품 불러오기 상태 `productsState`·`ensureProducts` · 내려받기를 빨리 눌렀다 멈출 때를 막는 `_stops`(km 에는 없음) · 켤 때 목록을 못 받으면 설정에서 다시 받기 `ensureListed` · 원고가 바뀌면 알리는 `ScriptSync.applied` · 옛 파일 옮기기 `migrateLegacyFiles` · 화면 방향 고정 · 자료 번호를 올려도 학습 기록을 지키는 seed_loader(km 은 기록 표를 지우지만 쓰지 않는 표) · `Account.has('all')` 확인(km 은 언어 코드만 본다 — 서버가 종합 이용권을 언어별로 풀어 주는지는 확인 안 함) · `cutNo` 는 두 앱이 같은 규칙.

**km 에서 따라오면 안 되는 것**: `services/art_service.dart` 의 `_byRank`(순위로 그림 찾기)와 `urlInText` 의 `text.contains`(글자 일부만 겹쳐도 붙임). uk 공지 12-26 의 고칠 것인데 km 은 **아직 안 고쳤다** → my 것을 쓰면 끝난다. 크메르어는 띄어쓰기가 없어 「쪼갠 낱말과 다 같을 때만」을 하려면 낱말 자르기 자료(지금 비어 있는 `lemmas`)가 있어야 한다.

### km 에만 있는 파일 25개
- **크메르어 값**: `core/khmer_scope.dart`(메뉴 스위치) · `core/backend.dart`(언어 코드 한 줄) · `core/thai_font.dart`(글꼴 NotoSansKhmer 고정)
- **번역**: `core/ui_lang.dart`(화면 언어·뜻풀이 묶음) · `core/tr_text.dart`
- **개발자 메모(검수용)**: `screens/dev_notes_screen.dart` · `services/dev_notes.dart` · `widgets/dev_note_overlay.dart` — 화면 캡처와 메모를 남기는 기능, my 에 없음
- **화면·부품**: `screens/conversation_screen.dart`(회화 허브) · `screens/account_screen.dart` · `widgets/achievement_section.dart`(진행 탭 달성률) · `widgets/boot_screen.dart`(my `start_screen` 과 같은 일) · `widgets/streak_chip.dart` · `widgets/word_art_thumb.dart` · `widgets/thai_decor.dart`(엠블럼, 이름만 태국)
- **낱말·회화 도움**: `services/cliff_service.dart`(구간 끝값) · `services/vocab_service.dart` · `widgets/episode_word_intro.dart` · `widgets/episode_grammar_intro.dart`(크메르 글자 범위로 찾음) · `widgets/lemma_text.dart` · `widgets/vocab_sheet.dart`
- **그 밖**: `services/auth_service.dart` · `services/update_service.dart`(버전 표시만) · `data/learn_api.dart` · `services/content_store.dart`(GitHub **태국어 저장소** 주소가 남아 있음. 갱신은 꺼 둠 — **가져가지 말 것**)

## 2. 한 벌로 맞추면 안 되는 값
| 항목 | km 값 |
|---|---|
| 언어 코드 · 저장 접두 | `km` · `km_` |
| pubspec 이름(통합 앱 에셋 경로) | `khmer_universe` |
| 번들 ID · applicationId | `com.talkverse.km` |
| 폰에 보이는 이름 · Zealot 이름 | 크메르어유니버스 |
| 로그인 client_id · 딥링크 | `km`(통합 앱은 `talkverse`) · `talkverse.km://auth`(AndroidManifest·Info.plist 에도) |
| 상품 | `lang_km_1m` 3,900 · `_3m` 9,000 · `_1y` 19,900 · `_life` 65,000 / 시험 `lang_km_exam_1m`·`_3m`·`_1y`(말하기 시험 메뉴가 없어 숨김) / 공통 `all_1y`·`all_life`. 스토어 등록은 안 된 것으로 적혀 있음(12-08 기록, 다시 확인 안 함) |
| 기기 음성 | `km-KH`(성별은 이름의 male/female) |
| 글꼴 | 크메르 글자 `NotoSansKhmer`(가변), 라틴 글자 `Sarabun` |
| 회화 원고의 대사 칸 | **`th`**(태국어앱에서 온 이름, 값은 크메르어). my 는 `my`. 160편과 서버 원고가 모두 `th` 라 칸 이름은 코드에서 앱별로 읽게 하고 자료는 바꾸지 말 것(깔린 앱이 같은 서버 원고를 읽는다) |
| 학습자 이름 | 원고의 `{name}` 자리. 빈 이름은 អាឡិច/ស្តេឡា |
| 회화 | 160편 2,063줄(L1 20 · L2 30 · L3 100 · 필수 10), 레벨 R1~R3, 무료 26편(필수 10 포함). 독음·낱말 칩·새 단어는 모두 비어 있음 |
| 낱말 | `assets/data/wordsets/km_cliff_words.json` 1,445개(보이는 것 1,431), 구간 끝 156·223·450·933·1,445, 누적 85.49%. 숨길 낱말 `kHiddenCliffWords` 14개 |
| 화면 언어 | 한국어 + 20개(위 번역 묶음). **고칠 것: km(배우는 말 자신)이 고르기 목록에 들어 있고 태국어(th)가 없다.** km 뜻풀이 묶음은 없어 km 을 고르면 뜻이 한국어로 나온다. my 는 자신을 빼고 th 를 넣었다. th 묶음은 아직 없음 |
| 글자 특징 | 성조 없음, 띄어쓰기로 낱말이 나뉘지 않음, 다리 글자(្)와 모음 부호 때문에 줄 높이가 큼. 낱말 가르기는 khmer-nltk(`~/venvs/km`) |

**크메르어에서 꺼 둘 메뉴**: 학습 탭·옛 이야기, L0 문장·상황 지도, 글자와 발음, 성조·성조연습, 문법, 언어감각, 단어장(주제별), 문장 카드·문장 말하기·OPI, 외래어·동사, 청크 검색, 앱 소개의 절벽 설명, 글꼴 고르기, 독음 켜기, 말투 안내. my 의 이 화면들은 자료가 미얀마어라 켜면 미얀마어가 보인다.
**켜 둘 것**: 커리큘럼, 회화(필수 줄 포함), 절벽 단어, 맞춤 회화, 진행, 프로필·이용권·내려받기 설정.
`kKmSceneArt=false` 는 회화 홈 「오늘의 컷」 그림 칸만 끈다. 그림이 있는 18편은 재생 화면에 이미 그림이 나온다.

## 3. 그림
- 지금 서버: 장면 그림 72장 = 18편 × 4컷(l1_ch 01·08·10·12·13·17·18·20, l2_lv 01~05·07·11~14). **낱말 그림 0장.** 여자판(`_f`) 없음. 음성 3,840개(150편 1,920줄 × 남녀, 필수 10편은 없음).
- 미리 정해 둔 「같이 쓰면 안 되는 목록」은 없었다. 아래는 이번에 낱말표와 편 제목을 보고 뽑은 **후보(판단)** 이다. 그림을 하나씩 견주지는 않았다.
- **낱말(나라 모습이 드러나 따로 그리거나 그림 없이)**: កម្ពុជា 캄보디아 · ខ្មែរ 크메르 · រៀល 리엘 · ប្រាសាទ 옛 석조 사원 · វត្ត 절 · ព្រះវិហារ 법당 · ព្រះ/ព្រះអង្គ/អង្គ 왕·부처·스님 존칭 · ស្តេច 왕 · រាជ 왕의 · សម្តេច 전하 · ព្រះរាជាណាចក្រ 왕국 · ព្រះសីហនុ 시하누크 · បុណ្យ 불교 행사 · ប៉ូលីស/នគរបាល 경찰 · ទាហាន/កងទ័ព/ទ័ព/យោធា 군인·군대(제복·깃발) · រៀបការ 결혼하다 · សាលា/សាលារៀន 학교(교복) · អាហារ 음식 · មី 국수 · ផ្សារ/ទីផ្សារ 시장. 간판이나 책에 글자가 보이는 그림, 돈·국기·전통 옷이 보이는 그림도 같다.
- 태국·베트남·중국 같은 나라 이름 낱말은 그 나라 모습이면 되므로 같이 써도 된다.
- 미얀마 그림에서 특히 조심할 것: 타나카 바른 얼굴, 론지, 미얀마식 금탑, 미얀마 글자. 몽골(게르·초원·겨울옷)과 필리핀(성당·지프니) 그림도 배경이 다르다.
- **장면**: 낱말과 달리 편마다 대사에 맞춰 그린 것이라 다른 언어와 바꿔 쓸 수 없다. 편 번호가 같아도 내용이 다르다 → 장면은 언어별로 유지.
- 낱말 그림은 **낱말이 정확히 맞을 때만** 붙일 것. 같이 쓰려면 한국어 뜻이 아니라 뜻 번호로 잇는 편이 안전하다(뜻이 여럿인 낱말이 많음).

## 4. 서버
| 무엇 | 자리 | 지금 |
|---|---|---|
| 원고(회화 160 + 화면 문구 20) | `https://auth.talkverse.uk/art/script/km/index.json` | rev 43, 파일 180 |
| 뜻풀이 묶음 | `…/art/script/km/i18n_content/<코드>.json` | 19개(de en es fil fr hi id it ja kk lo mn ms my nl pt uz vi zh-Hant), rev 목록에 안 들어감 |
| 그림·음성 목록 | `…/art/km/manifest` · `/scene/manifest` · `/audio/manifest` | 0 · 72 · 3,840 |
| 커리큘럼 | `https://talkverse.uk/api/curriculum/km` | rev 0, 빈 값 → 앱 묶음 `assets/curriculum_km.json` 을 씀 |
| 맞춤 회화 | `https://talkverse.uk/api/script/km` | 주소만 확인 |
| 이용권·열람 기록 | `auth.talkverse.uk` 의 공용 표, 언어 칸 `km` | — |

- **깔린 앱(빌드 12, TestFlight 2612251829)이 위 자리를 계속 읽는다.** 자리와 JSON 꼴(대사 칸 `th`, 묶음 꼴 `{"s":{},"t":[]}`)을 바꾸면 깔린 앱이 깨진다. 새 꼴은 새 자리에 두거나 새 코드가 옛 꼴을 읽게.
- 뜻풀이 묶음 꼴이 my 와 다르다: my 는 `i18n/content_<코드>.json`(한 단계 표 + `__w` 낱말 칸), km 은 `s`(문장) + `t`(이름 틀 `{0}`).
- 옛 번역 열쇠는 지우지 말 것(깔린 앱이 옛 한국어 뜻으로 찾는다). `tools/cliff/tr_merge.py` 는 돌리지 말 것(12-08 판으로 되돌아감).
- **서버에 옛 대사로 남겨 둔 26편**: `tools/script_hold.txt`. 녹음된 줄이 바뀌어 다시 녹음한 뒤에 올린다. 저장소와 서버가 다른 것이 정상이니 합치면서 한꺼번에 올리지 말 것(대사와 소리가 어긋남).
- rev 는 km 것만 올린다. 언어끼리 rev 를 맞추지 말 것.

## 5. 빌드 설정과 기다리는 일
- 지금 판: 안드로이드 `0.1.0+12` = 커밋 f907f59, https://apps.talkverse.uk/Qqm4o/1544 · 아이폰 TestFlight 빌드 `2612251829`(같은 커밋, 심사 제출 안 함). **다음 안드로이드는 `+13` 이상.** 아이폰 빌드 번호는 시각(yymmddHHMM)이라 저절로 커진다.
- 안드로이드 서명: 0절 1번. Gradle 9.3.1 · AGP 9.1.1 · Kotlin 2.4.0 · Java 17.
- 아이폰: 팀 `QP8QRMA9CC`, 자동 서명, Sign in with Apple 권한 있음, 암호화 질문 생략 켬. App Store Connect 앱 레코드 있음.
- `tools/ios_release.sh`: **다음에 올리기 전에** 성공 판정을 `** EXPORT SUCCEEDED **` 로만 하게 고칠 것(본보기 el `tools/ios_release.sh` 89e4a859). 지금은 "error" 글자만 있어도 성공으로 본다.
- `tools/zealot_push.sh` 는 **태국어앱 것 그대로**(앱 이름·저장소가 태국어)라 쓰지 말 것. 올리기는 `~/bin/zealot-upload <apk> "크메르어유니버스" -c "<한 줄>"`.
- 묶음에서 뺀 것: my 의 `speech_to_text`·`record`·`talkverse_pitch`·`sqflite`·`csv` 는 km 에 없다. 한 벌이 되면 km 에도 마이크·음성 인식 권한이 들어간다 → 쓰지 않는 앱에서 권한 문구를 어떻게 할지 정할 것(심사에서 묻는다).
- 아이폰 남은 것: `PrivacyInfo.xcprivacy` · 권한 창 다국어(`InfoPlist.strings`) — 12-13 기록, 그 뒤 하지 않음.
- 빌드 12 뒤에 고쳐 **아직 빌드에 안 든 것**: 시작 화면 먼저 그리기, 내려받기 한 번만 묻기와 설정에서 이어 받기, 절벽 단어 한국어 뜻 고침·숨김, 화면 문구가 낱말 뜻 자리에 나오던 틈, 회화 메모 자리, 회화 그림 고르게 나누기. 기다리는 일은 `HANDOFF.md` 맨 위.
