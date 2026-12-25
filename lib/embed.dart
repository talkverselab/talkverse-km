import 'screens/ui_lang_select_screen.dart';
import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';

import 'core/embed_env.dart';
import 'core/l10n.dart';
import 'core/thai_font.dart';
import 'core/theme.dart';
import 'data/db/app_database.dart';
import 'data/db/seed_loader.dart';
import 'data/entitlement.dart';
import 'data/purchase.dart';
import 'screens/main_screen.dart';
import 'core/platform.dart';
import 'screens/sync_screen.dart';
import 'services/auth_service.dart';
import 'services/cliff_service.dart';
import 'services/content_store.dart';
import 'services/content_sync.dart';
import 'services/script_sync.dart';
import 'services/dev_notes.dart';
import 'services/ko_reading.dart';
import 'services/learner_prefs.dart';
import 'services/update_service.dart';
import 'widgets/boot_screen.dart';
import 'widgets/dev_note_overlay.dart';
import 'services/usage.dart';

export 'core/embed_env.dart' show embedded;

/// 통합 앱(Talkverse) 연결점 — 2026-11-09 ~/talkverse/talkverse-app/EMBED_GUIDE.md.
/// 단독 앱 `main()` 도 이 두 함수를 쓴다: `await embedInit(standalone: true)` → `runApp(embedApp())`.
/// 통합 앱: `await embedInit()` → 이 언어 화면을 열 때 `embedApp(onSwitchLanguage: …)`.

late final AppDatabase appDb;
bool _inited = false;

/// 켤 때 서버를 타는 일의 결과 — null 이면 하는 중(시작 화면), 끝나면 내려받기 화면을 띄울지.
ValueNotifier<bool?> _startup = ValueNotifier(null);

/// 「다른 언어 배우기」 — 통합 앱이 넘긴 콜백(없으면 메뉴를 안 보인다).
VoidCallback? switchLanguage;

/// 초기화 전부(runApp 제외). 여러 번 불러도 한 번만 한다.
Future<void> embedInit({bool standalone = false}) async {
  if (_inited) return;
  _inited = true;
  embedded = !standalone;
  WidgetsFlutterBinding.ensureInitialized();
  final startup = _startup = ValueNotifier<bool?>(null);
  appDb = AppDatabase();
  // 기기 안에서 끝나는 준비만 기다린다. 하나가 실패해도 나머지와 앱은 이어진다.
  await _safe('seed', () => SeedLoader(appDb).seedIfNeeded());
  await _safe('koReading', KoReadingPrefs.load);
  await _safe('appLang', AppLangPrefs.load);
  await _safe('learner', LearnerPrefs.load);
  await _safe('contentStore', ContentStore.instance.init);
  CliffService.instance.ensureLoaded(); // 절벽구간 배지 — 기다리지 않음
  await _safe('devNotes', DevNotes.instance.load);
  await _safe('auth', AuthService.instance.init); // 실패해도 앱은 뜬다(오프라인)
  await _safe('services', () async {
    Usage.init(); // 화면 열람 기록(기다리지 않음)
    Purchase.ownStream = standalone; // 통합 앱이면 결제 스트림은 공용 결제가 넘겨준다
    Entitlement.configure(); // 스토어 상품(기다리지 않음) — 가격표 ~/talkverse/PRICING.md
    if (standalone) UpdateService.instance.loadCurrent(); // 앱 버전 표시(단독 앱만)
  });
  // 서버를 타는 일은 기다리지 않는다 — 시작 화면(BootScreen)을 먼저 그리고 끝나면 다음 화면으로(2026-12-25, ko 8c71c99).
  startupWork(
    script: ScriptSync.instance.refresh,
    onScript: UiLang.reloadBundle,
    art: () => ContentSync.instance.init(large: _isTablet(), female: LearnerPrefs.isFemale),
  ).then((v) => startup.value = v);
  // 콘텐츠만 바뀐 수정은 APK 없이 받는다 — 받으면 화면들이 revision 을 듣고 다시 읽는다.
  ContentStore.instance.refresh();
  DevNotes.instance.flushQueue();
}

Future<void> _safe(String what, Future<void> Function() f) async {
  try {
    await f();
  } catch (e) {
    debugPrint('embedInit: $what 실패 $e');
  }
}

/// 그림 목록을 기다리는 한도 — 넘으면 내려받기 화면 없이 열고 다음에 켤 때 다시 본다.
const artWait = Duration(seconds: 5);

/// 서버를 타는 시작 일 둘을 함께 한다. 돌려주는 값 = 내려받기 화면을 띄울지. 실패하거나 늦어도 반드시 끝난다.
/// - [script] 회화 원고는 켤 때마다 무조건 서버 판을 확인해 받는다(2026-11-18). [ScriptSync.startupWait] 까지만 기다리고
///   나머지는 뒤에서 이어진다 — 늦게 끝나도 [onScript](화면 문구 다시 읽기)는 돌고, 회화 목록은 DialogueService 가 다시 읽는다.
/// - [art] 그림·음성 목록: 버전이 다르면 내려받기 화면.
@visibleForTesting
Future<bool> startupWork({required Future<bool> Function() script, required Future<void> Function() onScript, required Future<bool> Function() art}) async {
  Future<void> scripts() async {
    if (await script()) await onScript();
  }

  final s = _safe('script', scripts).timeout(ScriptSync.startupWait, onTimeout: () {});
  var sync = false;
  await _safe('art', () async => sync = await art().timeout(artWait));
  await s;
  return sync;
}

/// 짧은 변 600 이상(태블릿·폴드 펼침)이면 큰 장면 컷(1168)을 받는다.
bool _isTablet() {
  try {
    final v = WidgetsBinding.instance.platformDispatcher.views.first;
    final s = v.physicalSize / v.devicePixelRatio;
    return s.shortestSide >= 600;
  } catch (_) {
    return false;
  }
}

/// runApp 에 넘기는 위젯(통합 앱은 이 언어 화면으로). [onSwitchLanguage] 가 있으면 프로필 설정 맨 위에 「다른 언어 배우기」.
Widget embedApp({VoidCallback? onSwitchLanguage}) {
  switchLanguage = onSwitchLanguage;
  return ThaiUniverseApp(startup: _startup);
}

class ThaiUniverseApp extends StatelessWidget {
  /// null = 켤 때 할 일을 하는 중, 그 뒤는 내려받기 화면을 띄울지.
  final ValueListenable<bool?> startup;
  const ThaiUniverseApp({super.key, required this.startup});

  @override
  Widget build(BuildContext context) {
    // 표시 언어가 바뀌면 key 가 바뀌어 앱 전체가 새로 그려진다 (홈으로 돌아감).
    return ValueListenableBuilder<String>(
      valueListenable: UiLang.notifier,
      builder: (context, lang, _) => MaterialApp(
          key: ValueKey(lang),
          title: tr('크메르어유니버스'),
          debugShowCheckedModeBanner: false,
          navigatorKey: DevNotes.instance.navigatorKey,
          navigatorObservers: [DevNotes.instance.observer],
          theme: AppTheme.light(fontFamily: ThaiFontPrefs.family),
          darkTheme: AppTheme.dark(),
          themeMode: ThemeMode.light,
          // 아이폰 Dynamic Type·갤럭시 글자 크기 설정이 커도 타일이 깨지지 않게 1.2배까지만
          builder: (context, child) {
            final mq = MediaQuery.of(context);
            return MediaQuery(
              data: mq.copyWith(textScaler: mq.textScaler.clamp(maxScaleFactor: 1.2)),
              // 듀오 옆 상태 표시줄 등 좌우 시스템 여백·경첩을 앱 틀 한 곳에서 비킨다(외부 리뷰 12-13, ko 4525dd6)
              child: Builder(builder: (c) => avoidDisplayFeatures(c, DevNoteOverlay(child: child ?? const SizedBox.shrink()))),
            );
          },
          // 첫 실행 순서 = 내려받기 → 화면 언어 → 홈(12-08 정한 순서, uk 12-25). 내려받기 화면은 기기 언어로 짐작한 말로 보인다(UiLang.init).
          home: ValueListenableBuilder<bool?>(
            valueListenable: startup,
            builder: (_, sync, _) => sync == null
                ? const BootScreen()
                : sync && !SyncScreen.passed
                    ? const SyncScreen(next: _FirstLang(child: MainScreen()))
                    : const _FirstLang(child: MainScreen()),
          ),
        ),
    );
  }
}

/// 처음 켰을 때 화면 언어를 한 번 묻는다(사용자 지시 2026-12-03). 고른 뒤에는 그대로 [child].
class _FirstLang extends StatefulWidget {
  final Widget child;
  const _FirstLang({required this.child});

  @override
  State<_FirstLang> createState() => _FirstLangState();
}

class _FirstLangState extends State<_FirstLang> {
  @override
  Widget build(BuildContext context) =>
      UiLang.chosen ? widget.child : UiLangSelectScreen(onDone: () => setState(() {}));
}
