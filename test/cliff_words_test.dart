import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart' show MaterialApp;
import 'package:flutter_test/flutter_test.dart';
import 'package:khmer_universe/core/l10n.dart';
import 'package:khmer_universe/core/ui_lang.dart';
import 'package:khmer_universe/screens/word_freq_screen.dart';
import 'package:khmer_universe/widgets/lemma_chips.dart';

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
  test('낱말 뜻 「금」은 gold, 화면 글자 「금」은 Fri 그대로', () {
    UiLang.debugSet('en', {'금': 'Fri'}, content: json.encode({'s': {'금': 'gold'}, 't': []}));
    expect(UiLang.content('금'), 'gold');
    expect(tr('금'), 'Fri');
    expect(showText('금'), 'Fri');
    UiLang.debugSet('ko', {});
  });
  test('19개 화면 언어: 보이는 낱말마다 단어표 번역이 그대로 나온다(화면 문구·한글이 섞이지 않는다)', () {
    final rows = (json.decode(File('assets/data/wordsets/km_cliff_words.json').readAsStringSync())['words'] as List).cast<Map<String, dynamic>>().where((m) => !kHiddenCliffWords.contains(m['w']));
    final dirs = Directory('data/i18n/content_tr').listSync().whereType<Directory>().toList();
    expect(dirs.length, 19);
    final bad = <String>[];
    for (final d in dirs) {
      final code = d.path.split('/').last;
      final own = (json.decode(File('${d.path}/cliff.json').readAsStringSync()) as Map).cast<String, String>();
      final ui = (json.decode(File('assets/data/i18n/$code.json').readAsStringSync())['s'] as Map).cast<String, String>();
      UiLang.debugSet(code, ui, content: json.encode({'s': own, 't': []}));
      for (final m in rows) {
        final got = cliffMeaning(m['ko'] as String);
        if (got != own[m['ko']] || RegExp('[가-힣]').hasMatch(got)) bad.add('$code ${m['w']} $got');
      }
    }
    UiLang.debugSet('ko', {});
    expect(bad, isEmpty);
  });
  testWidgets('뜻풀이 묶음을 받기 전에도 타일의 뜻 자리에 글자가 같은 화면 문구가 나오지 않는다', (t) async {
    final kos = [for (final m in (json.decode(File('assets/data/wordsets/km_cliff_words.json').readAsStringSync())['words'] as List)) m['ko'] as String];
    // 모든 뜻과 글자가 같은 화면 문구가 있다고 치고 그린다.
    UiLang.debugSet('en', {for (final k in kos) k: 'UI-PHRASE'});
    addTearDown(() => UiLang.debugSet('ko', {}));
    await t.pumpWidget(const MaterialApp(home: WordFreqScreen()));
    for (var i = 0; i < 20 && find.text(kos.first).evaluate().isEmpty && find.text('UI-PHRASE').evaluate().isEmpty; i++) {
      await t.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 100)));
      await t.pump();
    }
    expect(find.text(kos.first), findsWidgets); // 타일이 실제로 그려졌다
    expect(find.text('UI-PHRASE'), findsNothing);
  });
  test('칩의 짧은 뜻은 옮긴 뒤에 자른다', () {
    UiLang.debugSet('en', {}, content: json.encode({'s': {'원래, 처음': 'origin, beginning'}, 't': []}));
    addTearDown(() => UiLang.debugSet('ko', {}));
    expect(shortGloss('원래, 처음'), 'origin');
    UiLang.debugSet('ko', {});
    expect(shortGloss('원래, 처음'), '원래');
  });
}
