import 'package:package_info_plus/package_info_plus.dart';
import '../core/l10n.dart';

/// 앱 버전 표시만 한다. 앱 안 자체 업데이트(APK 내려받아 설치)는 Play 정책 때문에 뺐다(외부 리뷰 12-13) —
/// 업데이트는 스토어·Zealot 으로만.
class UpdateService {
  UpdateService._();
  static final UpdateService instance = UpdateService._();

  int _currentBuild = 0;
  String _currentVersion = '';

  int get currentBuild => _currentBuild;
  String get currentVersion => _currentVersion;

  String get currentText => _currentVersion.isEmpty
      ? tr('확인 중')
      : trf('{0} · 빌드 {1}', [_currentVersion, _currentBuild]);

  Future<void> loadCurrent() async {
    final info = await PackageInfo.fromPlatform();
    _currentVersion = info.version;
    _currentBuild = int.tryParse(info.buildNumber) ?? 0;
  }
}
