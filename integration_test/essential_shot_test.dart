// 토크버스 필수 회화(uk 12-14): 회화 목록 맨 위 줄에 필수 5편과 「★ 필수」 뱃지가 보이는지 한 장.
// 실행: python3 tools/pane_shots.py <아이폰 UDID> <출력폴더> integration_test/essential_shot_test.dart
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:integration_test/integration_test.dart';
import 'package:khmer_universe/core/ui_lang.dart';
import 'package:khmer_universe/embed.dart';
import 'package:khmer_universe/screens/dialogue_screen.dart';
import 'package:khmer_universe/screens/ui_lang_select_screen.dart';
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

  testWidgets('essential row', timeout: const Timeout(Duration(minutes: 8)), (t) async {
    await embedInit(standalone: true);
    await UiLang.set('ko');
    await DialogueService.instance.ensureLoaded();
    await t.pumpWidget(embedApp());
    await wait(t, 6000);
    for (var i = 0; i < 60 && find.byType(NavigationDestination).evaluate().isEmpty; i++) {
      final ok = find.descendant(of: find.byType(UiLangSelectScreen), matching: find.byType(FilledButton));
      if (ok.evaluate().isNotEmpty) await t.tap(ok.first);
      await wait(t, 1000);
    }
    t.state<NavigatorState>(find.byType(Navigator).first).push(MaterialPageRoute<void>(builder: (_) => const DialogueHomeScreen()));
    await wait(t, 3000);
    // ignore: avoid_print
    print('ESSENTIAL:${DialogueService.instance.essential.map((d) => d.id).join(',')}');
    // ignore: avoid_print
    print('SHOT:01_essential_row_ko');
    await wait(t, 3000);
  });
}
