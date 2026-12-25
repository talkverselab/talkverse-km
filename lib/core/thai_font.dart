import 'embed_env.dart';

/// 화면 글꼴 하나로 고정 — 크메르 글자 기본 글꼴 NotoSansKhmer(외부 리뷰 12-13), 라틴 글자·숫자는 AppTheme.fontFallback.
/// (태국어앱의 글꼴 고르기는 태국 글자용이라 뺐다, 2026-12-25.) 글꼴은 OFL(assets/fonts/OFL_*.txt).
class ThaiFontPrefs {
  ThaiFontPrefs._();
  static String? get family => fontFamilyOf('NotoSansKhmer'); // 통합 앱이면 packages/khmer_universe/ 접두
}
