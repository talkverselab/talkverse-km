# 심사 메모 · 앱 개인정보 답 — 크메르어유니버스 (2026-12-13, 외부 리뷰 뒤 다시 씀)

> 태국어앱 문서를 그대로 쓰던 것을 km 사실에 맞춰 다시 썼다. 숫자는 2026-12-13 저장소 실측.
> 데모 계정 비밀번호는 Doppler `TALKVERSE_REVIEW_ACCOUNT` 에만 있다 — 이 문서에 적지 말 것.
> 지금 열려 있는 기능: 회화 150편(L1~L3)·절벽 단어 1,445·커리큘럼·진행·배지. 마이크를 쓰는 기능(문장 말하기·성조연습)·문법·L0·글자 메뉴는 꺼져 있다 — 안드로이드는 마이크 권한도 뺐다. iOS 빌드의 마이크·음성 인식 설명은 묶음(speech_to_text·record)이 들어 있어 남아 있으므로, iOS 를 낼 때는 그 묶음을 빼거나 아래 [마이크] 문단을 「쓰지 않음」으로 고칠 것.

## App Store Connect "심사 정보 → 메모"

```
[Sign-in] Optional. Every learning feature works without an account; sign-in is only for restoring purchases, sharing the pass across devices and syncing study progress.
- Where: Profile tab → Account → Sign in (Sign in with Apple, or "Sign in with review demo account" for review/testing).
- Demo account: review@talkverse.uk / password: <paste from Doppler>
- Account deletion: Profile tab → Account → Delete account (confirmation) → personal data is deleted server-side and all sessions are revoked. Subscriptions must be cancelled separately in the App Store (the dialog says so).
[IAP] Auto-renewable subscriptions lang_km_1m · lang_km_3m · lang_km_1y, non-consumable lang_km_life (for as long as the service runs), bundle all_1y (subscription) · all_life. Profile tab → Account → [View passes] → choose → [Buy], or [Restore purchases]. The sheet has a close (X) button and shows period, auto-renewal, how to cancel, Terms and Privacy Policy. Works with a Sandbox account; sign-in is not required.
Free: the first episodes of the conversation course and all cliff words. Paid: all 150 conversation episodes and curriculum stage 2 and up.
[Audio] Khmer lines are read by the device's text-to-speech voice. If the device has no Khmer voice, the app shows a one-line note instead of playing another language's voice.

[로그인] 선택입니다. 모든 학습 기능은 로그인 없이 쓸 수 있고, 로그인은 구매 복원·기기 간 이용권 공유·학습 진도 동기화에만 쓰입니다. 로그인 화면: 프로필 → 계정 → 로그인(Apple 로그인, 「심사용 데모 계정으로 로그인」).
[인앱 구입] 자동 갱신 구독 lang_km_1m·lang_km_3m·lang_km_1y, 비소모성 lang_km_life, 종합 all_1y·all_life. 프로필 → 계정 → [이용권 보기].
```

## App Store "앱 개인정보 보호" 답
- 데이터 수집: **예**(로그인한 사용자만). 모두 "사용자와 연결됨", 추적 아님.
  - 연락처 정보 → 이메일 주소·이름(계정 관리)
  - 식별자 → 사용자 ID(Talkverse 계정 ID)
  - 구매 → 구매 내역(이용권 복원)
  - **사용 데이터 → 제품 상호작용**(로그인한 사용자가 연 유료 화면 기록 — 환불 판단에 사용, 하루 한 번만, 로그인 전 기록은 쌓지 않음)
  - 사용자 콘텐츠 → 기타(학습 진도 동기화·개발자 메모, 로그인한 사용자만)
- 수집하지 않음: 위치·건강·금융(카드 정보는 Apple/Google 이 처리)·광고·진단·검색 기록. 추적(ATT) 없음.

## Google Play 데이터 보안 답
- 수집: 예 — 이메일 주소·이름(계정 관리, 선택), 사용자 ID, 구매 내역, **앱 활동(앱 상호작용: 연 유료 화면, 로그인 시)**, 학습 진도. 전송 암호화 예.
- 사용자가 삭제 요청 가능: 예 — 앱 안 "계정 삭제" + 웹 https://talkverse.uk/account/delete
- 공유: 없음(결제 처리는 Google Play). 광고 없음.
- 권한: 인터넷만. 마이크·설치 권한 없음.

## 개인정보처리방침
- 앱의 링크는 공용 방침 https://talkverse.uk/privacy/ — km 전용 페이지(talkverse/km/privacy)는 아직 없다(uk 에 요청). 방침에 「로그인한 경우 연 유료 화면 기록(환불 판단용)」이 들어 있는지 uk 에 확인.

## 사용자가 할 일(한 번만)
1. App Store Connect·Play Console 상품 등록: 구독 `lang_km_1m`·`_3m`·`_1y`, 비소모성 `lang_km_life`, 종합 `all_1y`·`all_life` — 가격은 `~/talkverse/PRICING.md` 앱 할인가.
2. 데모 계정 review@talkverse.uk 에 이용권 `km` 부여 — talkverse.uk 세션에 요청.
