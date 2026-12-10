// 영어 화면 네 곳 확인(uk 12-10 READY/EN_SCREEN_CHECK.md) — km 은 언어감각·어근·글자 메뉴가 꺼져 있어 커리큘럼·회화·낱말·이용권·탭을 본다.
// 한국어로 켠 뒤 앱을 끄지 않고 영어로 바꿔 홈이 다시 그려지는지도 본다(NOTICES 12-10 16:40).
// 실행: python3 tools/pane_shots.py <아이폰 UDID> <출력폴더> integration_test/en_check_test.dart
// 컷마다 화면에 남은 한글을 `HANGUL:<컷>:<글>` 로 찍는다(로그에서 grep).
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:integration_test/integration_test.dart';
import 'package:khmer_universe/core/ui_lang.dart';
import 'package:khmer_universe/embed.dart';
import 'package:khmer_universe/screens/curriculum_screen.dart';
import 'package:khmer_universe/screens/dialogue_screen.dart';
import 'package:khmer_universe/screens/login_screen.dart';
import 'package:khmer_universe/screens/paywall_screen.dart';
import 'package:khmer_universe/screens/ui_lang_select_screen.dart';
import 'package:khmer_universe/screens/word_freq_screen.dart';
import 'package:khmer_universe/services/dialogue_service.dart';

void main() {
  final binding = IntegrationTestWidgetsFlutterBinding.ensureInitialized();
  binding.framePolicy = LiveTestWidgetsFlutterBindingFramePolicy.fullyLive;

  Future<void> wait(WidgetTester t, int ms) async {
    final end = DateTime.now().add(Duration(milliseconds: ms));
    while (DateTime.now().isBefore(end)) {
      await t.pump(const Duration(milliseconds: 100));
      await Future<void>.delayed(const Duration(milliseconds: 100));
    }
  }

  final hangul = RegExp(r'[가-힣]');
  void scan(String name) {
    final seen = <String>{};
    for (final e in find.byType(RichText).evaluate()) {
      final s = (e.widget as RichText).text.toPlainText();
      if (hangul.hasMatch(s) && seen.add(s)) {
        // ignore: avoid_print
        print('HANGUL:$name:${s.replaceAll('\n', ' ')}');
      }
    }
  }

  var n = 0;
  Future<void> shot(WidgetTester t, String name) async {
    await wait(t, 1500);
    if (UiLang.code != 'ko') scan(name);
    n++;
    // ignore: avoid_print
    print('SHOT:${n.toString().padLeft(2, '0')}_${name}_${UiLang.code}');
    await wait(t, 2500);
  }

  NavigatorState nav(WidgetTester t) => t.state<NavigatorState>(find.byType(Navigator).first);

  Future<void> open(WidgetTester t, String name, Widget Function() page, {int ms = 2500}) async {
    nav(t).push(MaterialPageRoute<void>(builder: (_) => page()));
    await wait(t, ms);
    await shot(t, name);
    nav(t).pop();
    await wait(t, 800);
  }

  Future<void> paywall(WidgetTester t) async {
    PaywallScreen.show(nav(t).context);
    await wait(t, 8000);
    await shot(t, 'paywall_top');
    final sc = find.descendant(of: find.byType(PaywallScreen), matching: find.byType(Scrollable));
    if (sc.evaluate().isNotEmpty) {
      await t.drag(sc.first, const Offset(0, -1400));
      await wait(t, 800);
    }
    await shot(t, 'paywall_bottom');
    nav(t).pop();
    await wait(t, 800);
  }

  Future<void> tab(WidgetTester t, int i) async {
    await t.tap(find.byType(NavigationDestination).at(i));
    await wait(t, 1200);
  }

  testWidgets('en check', timeout: const Timeout(Duration(minutes: 25)), (t) async {
    await embedInit(standalone: true);
    await DialogueService.instance.ensureLoaded();
    final ds = DialogueService.instance;
    final free = ds.byId('l1_ch_01')!;
    final locked = ds.all.firstWhere((d) => !d.free && d.region == 'R3');
    await t.pumpWidget(embedApp());
    await wait(t, 6000);
    // 새로 깔린 상태면 화면 언어 고르기가 먼저 뜬다 — 한국어 그대로 OK
    for (var i = 0; i < 60 && find.byType(NavigationDestination).evaluate().isEmpty; i++) {
      final ok = find.descendant(of: find.byType(UiLangSelectScreen), matching: find.byType(FilledButton));
      if (ok.evaluate().isNotEmpty) await t.tap(ok.first);
      await wait(t, 1000);
    }
    await wait(t, 2000);
    final tabs = find.byType(NavigationDestination).evaluate().length;

    await shot(t, 'home');
    // 앱을 끄지 않고 영어로
    await UiLang.set('en');
    await wait(t, 10000); // 뜻풀이 묶음 받기
    await shot(t, 'home');
    for (var i = 1; i < tabs; i++) {
      await tab(t, i);
      await shot(t, 'tab$i');
    }
    await tab(t, 0);
    await open(t, 'curriculum', () => const CurriculumScreen());
    await open(t, 'dialogue_home', () => const DialogueHomeScreen());
    await open(t, 'dialogue_list_r1', () => DialogueListScreen(region: 'R1', island: free.island));
    await open(t, 'episode_free', () => DialogueScreen(dialogue: free), ms: 4000);
    await open(t, 'episode_locked', () => DialogueScreen(dialogue: locked));
    await open(t, 'words_cliff', () => const WordFreqScreen(), ms: 3500);
    await paywall(t);
    await open(t, 'login', () => const LoginScreen());
    await UiLang.set('ko');
  });
}
