import 'package:flutter_test/flutter_test.dart';
import 'package:khmer_universe/services/dialogue_audio.dart';

void main() {
  test('녹음 글 ↔ 원고 대조 — 부호·띄어쓰기·이름 자리 무시, 대사가 바뀌면 안 맞음', () {
    expect(audioFitsScript('សួស្តី! ខ្ញុំឈ្មោះ អាឡិច។', 'សួស្តី! ខ្ញុំឈ្មោះ {name}។'), isTrue);
    expect(audioFitsScript('សួស្តី ស្តេឡា! ខ្ញុំឈ្មោះសុខា។ បងមកពីណា?', 'សួស្តី {name}! ខ្ញុំឈ្មោះសុខា។ បងមកពីណា?'), isTrue);
    expect(audioFitsScript('ខ្ញុំមកពីកូរ៉េ ។', 'ខ្ញុំមកពី\u200bកូរ៉េ។'), isTrue);
    expect(audioFitsScript('បាទ (ញញឹម) អរគុណ។', 'បាទ អរគុណ។'), isTrue);
    expect(audioFitsScript('ខ្ញុំមកពីកូរ៉េ។', 'ខ្ញុំមកពីជប៉ុន។'), isFalse);
  });
}
