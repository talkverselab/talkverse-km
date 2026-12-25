import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';

// 회화 표현 메모(💡)는 그 표현이 실제로 나오는 줄에 달려 있어야 한다(uk 12-26 — 못 찾으면 마지막 줄에 달던 오류).
String _norm(String s) => s.replaceAll(RegExp(r'[\s\u200b\u200c។៕៖?!,.«»"]'), '').replaceAll('\u17D2\u178A', '\u17D2\u178F');

bool _inLine(String km, String th) => km.replaceAll(RegExp(r'\([^)]*\)'), '').split('/').any((a) {
      final ps = [for (final x in a.split(RegExp(r'…|\.\.\.'))) if (_norm(x).isNotEmpty) RegExp.escape(_norm(x))];
      return ps.isNotEmpty && RegExp(ps.join('.*?')).hasMatch(_norm(th));
    });

void main() {
  test('새 회화 표현 메모는 그 표현이 있는 줄에 달려 있다', () {
    var n = 0;
    final bad = <String>[];
    for (final f in Directory('assets/data/dialogues').listSync(recursive: true).whereType<File>()) {
      if (!RegExp(r'/R\d/(?!essential/)[^/]+/[^/]+\.json$').hasMatch(f.path)) continue;
      final d = json.decode(f.readAsStringSync()) as Map<String, dynamic>;
      for (final t in (d['turns'] as List).cast<Map<String, dynamic>>()) {
        for (final l in (t['note'] as String).split('\n')) {
          if (!l.contains(' = ')) continue; // 「여자는 ចាស」 같은 안내 줄
          n++;
          if (!_inLine(l.split(' = ').first, t['th'] as String)) bad.add('${d['id']} ${t['num']} $l');
        }
      }
    }
    expect(n, greaterThan(400));
    expect(bad, isEmpty);
  });
}
