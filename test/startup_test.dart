import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:khmer_universe/core/ui_lang.dart';
import 'package:khmer_universe/embed.dart';
import 'package:khmer_universe/screens/ui_lang_select_screen.dart';
import 'package:khmer_universe/services/script_sync.dart';
import 'package:khmer_universe/widgets/boot_screen.dart';
import 'package:shared_preferences/shared_preferences.dart';

/// 켤 때 서버가 느려도 시작 화면은 바로 그려지고, 정한 시간 안에 다음 화면으로 넘어간다(uk 12-25 20:45).
void main() {
  testWidgets('시작 화면은 아무 준비 없이(MaterialApp 없이) 그려진다', (t) async {
    await t.pumpWidget(const BootScreen());
    expect(find.text('ខ្មែរ'), findsOneWidget);
    expect(find.byType(CircularProgressIndicator), findsOneWidget);
    expect(t.takeException(), isNull);
  });

  testWidgets('시작 일이 끝나기 전에는 시작 화면, 끝나면 다음 화면', (t) async {
    UiLang.chosen = false;
    final st = ValueNotifier<bool?>(null);
    await t.pumpWidget(ThaiUniverseApp(startup: st));
    expect(find.byType(BootScreen), findsOneWidget);
    st.value = false;
    await t.pump();
    expect(find.byType(BootScreen), findsNothing);
    expect(find.byType(UiLangSelectScreen), findsOneWidget);
  });

  testWidgets('서버가 답하지 않아도 5초면 끝나고, 늦게 온 원고도 문구를 다시 읽는다', (t) async {
    final script = Completer<bool>();
    var reloaded = 0;
    bool? out;
    startupWork(script: () => script.future, onScript: () async => reloaded++, art: () => Completer<bool>().future).then((v) => out = v);
    await t.pump(const Duration(milliseconds: 4900));
    expect(out, isNull);
    await t.pump(const Duration(milliseconds: 200));
    expect(out, isFalse);
    expect(reloaded, 0);
    script.complete(true);
    await t.pump();
    expect(reloaded, 1);
  });

  testWidgets('원고만 느리면 3초, 실패해도 끝난다', (t) async {
    bool? out;
    startupWork(script: () => Completer<bool>().future, onScript: () async {}, art: () async => true).then((v) => out = v);
    await t.pump(const Duration(milliseconds: 2900));
    expect(out, isNull);
    await t.pump(const Duration(milliseconds: 200));
    expect(out, isTrue);
    bool? bad;
    startupWork(script: () async => throw 'x', onScript: () async {}, art: () async => throw 'y').then((v) => bad = v);
    await t.pump();
    expect(bad, isFalse);
  });

  // embedInit 은 한 프로세스에서 한 번만 돈다 — 통합 앱(embedded: true) 쪽을 실제로 돌린다.
  testWidgets('통합 앱: 서버가 멈춰 있어도 embedInit 은 바로 끝나고 embedApp 이 시작 화면을 그린다', (t) async {
    final dir = Directory.systemTemp.createTempSync('startup');
    final m = TestDefaultBinaryMessengerBinding.instance.defaultBinaryMessenger;
    m.setMockMethodCallHandler(const MethodChannel('plugins.flutter.io/path_provider'), (_) async => dir.path);
    m.setMockMethodCallHandler(const MethodChannel('plugins.it_nomads.com/flutter_secure_storage'), (_) async => null);
    // 시험에서는 이 패키지의 에셋이 접두 없이 묶인다 — 통합 앱의 packages/khmer_universe/ 키를 그 파일로 잇는다
    final asked = <String>[];
    m.setMockMessageHandler('flutter/assets', (msg) async {
      final key = Uri.decodeFull(utf8.decode(msg!.buffer.asUint8List(msg.offsetInBytes, msg.lengthInBytes)));
      asked.add(key);
      final f = File(key.replaceFirst('packages/khmer_universe/', ''));
      return f.existsSync() ? ByteData.sublistView(f.readAsBytesSync()) : null;
    });
    SharedPreferences.setMockInitialValues({'km_db_version': 7});
    final old = ScriptSync.instance;
    final hang = Completer<String?>();
    ScriptSync.instance = ScriptSync.forTest(dir: Directory('${dir.path}/s'), fetch: (_) => hang.future, baseline: {'rev': 1, 'files': {}});
    addTearDown(() {
      ScriptSync.instance = old;
      embedded = false;
      m.setMockMessageHandler('flutter/assets', null);
      dir.deleteSync(recursive: true);
    });
    final sw = Stopwatch()..start();
    await t.runAsync(() => embedInit().timeout(const Duration(seconds: 2)));
    expect(sw.elapsed, lessThan(const Duration(seconds: 2)));
    expect(embedded, isTrue);
    expect(asked.any((k) => k.startsWith('packages/khmer_universe/')), isTrue);
    await t.pumpWidget(embedApp(onSwitchLanguage: () {}));
    expect(find.byType(BootScreen), findsOneWidget);
    // 원고 서버는 끝까지 답하지 않는다 — 그래도 3초 뒤 열린다
    await t.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 5500)));
    await t.pump();
    expect(find.byType(BootScreen), findsNothing);
    expect(find.byType(UiLangSelectScreen), findsOneWidget);
  });
}
