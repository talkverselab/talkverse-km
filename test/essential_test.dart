import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:khmer_universe/services/dialogue_service.dart';

/// 토크버스 필수 회화: 서버 원고의 `series` 가 있는 편만 맨 위 줄(「★ 필수」)에 — 편 id 를 코드에 박지 않는다(uk 12-14).
void main() {
  final files = Directory('assets/data/dialogues/R1/essential').listSync().whereType<File>().toList();

  test('필수 10편은 series 가 있어 essential 이다', () {
    expect(files.length, 10);
    for (final f in files) {
      final d = Dialogue.fromJson(json.decode(f.readAsStringSync()) as Map<String, dynamic>);
      expect(d.series, '토크버스 필수 회화');
      expect(d.essential, isTrue);
      expect(d.free, isTrue);
      expect(d.turns.length, inInclusiveRange(12, 16));
    }
  });

  test('서버 원고에서 series 를 빼면 필수가 아니다(맨 위 줄에서 내려감)', () {
    final j = json.decode(files.first.readAsStringSync()) as Map<String, dynamic>..remove('series');
    final d = Dialogue.fromJson(j);
    expect(d.essential, isFalse);
  });
}
