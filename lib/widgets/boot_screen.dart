import 'package:flutter/material.dart';

import '../core/thai_font.dart';
import '../core/theme.dart';

/// 켤 때 할 일을 기다리는 동안 바로 보이는 시작 화면(2026-12-25). 화면 언어를 아직 모를 수 있어 글자는 배우는 말 이름만.
/// MaterialApp 밖(단독 앱의 첫 runApp)과 안(embedApp 의 home) 두 곳에서 쓴다 — 테마 없이 그려진다.
class BootScreen extends StatelessWidget {
  const BootScreen({super.key});

  @override
  Widget build(BuildContext context) => Directionality(
        textDirection: TextDirection.ltr,
        child: ColoredBox(
          color: AppColors.cream,
          child: Center(
            child: Column(mainAxisSize: MainAxisSize.min, children: [
              Text('ខ្មែរ', style: TextStyle(inherit: false, fontFamily: ThaiFontPrefs.family, fontSize: 40, fontWeight: FontWeight.w800, color: AppColors.khram)),
              const SizedBox(height: 24),
              const SizedBox(width: 28, height: 28, child: CircularProgressIndicator(strokeWidth: 3, color: AppColors.kluayMai)),
            ]),
          ),
        ),
      );
}
