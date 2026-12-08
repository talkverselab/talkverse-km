import 'package:flutter_test/flutter_test.dart';
import 'package:khmer_universe/screens/important_words_screen.dart';
import 'package:khmer_universe/screens/sense_course_screen.dart';
import 'package:khmer_universe/services/cliff_service.dart';
import 'package:khmer_universe/services/dialogue_service.dart';

void main() {
  test('화면 이름 — 구간 L0·L1~L3, 회화 L1~L4, 언어감각 S(내부 키는 그대로)', () {
    expect([for (var i = 1; i <= 5; i++) CliffService.labelOf('R$i')], ['L0', 'L1', 'L2', 'L3', 'L4']);
    expect(CliffService.rangeLabel('R1'), 'L0 · 1-156');
    expect(CliffService.regionOfRank(1), 'R1');
    expect([for (final s in ImportantWordsScreen.stages.take(5)) s.range], ['1-156', '157-223', '224-450', '451-933', '934-1445']);
    expect([for (var i = 1; i <= 4; i++) DialogueService.levelLabel('R$i')], ['L1', 'L2', 'L3', 'L4']);
    expect(DialogueService.levelLabel('R0'), 'L1');
    expect([SenseCourse.label('L1'), SenseCourse.label('L10')], ['S1', 'S10']);
  });
}
