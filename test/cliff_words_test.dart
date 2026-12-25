import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:khmer_universe/screens/word_freq_screen.dart';

void main() {
  final words = [
    for (final m in (json.decode(File('assets/data/wordsets/km_cliff_words.json').readAsStringSync())['words'] as List).cast<Map<String, dynamic>>()) m['w'] as String,
  ];
  test('숨긴 낱말은 자료에 있는 글자와 똑같다', () {
    expect(kHiddenCliffWords.where((w) => !words.contains(w)), isEmpty);
  });
  test('보이는 낱말에 철자만 다른 겹침(្ដ · ្ត)이 없다', () {
    final seen = <String>{};
    final dup = [
      for (final w in words)
        if (!kHiddenCliffWords.contains(w) && !seen.add(w.replaceAll('\u17D2\u178A', '\u17D2\u178F'))) w,
    ];
    expect(dup, isEmpty);
  });
}
