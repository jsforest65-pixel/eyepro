#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
1000만 클릭 유도 어그로 프롬프트 생성 머신
- 심리학 기반 Hook 공식
- 9:16 숏폼 최적화
- 극강 어그로 (의도적 반전 + 공포 + 희소성)
"""

import json
from typing import List, Dict
from enum import Enum
import random


class AgroLevel(Enum):
    """어그로 강도"""
    SOFT = "soft"        # 약함
    MEDIUM = "medium"    # 중간
    STRONG = "strong"    # 강함
    EXTREME = "extreme"  # 극강


class PsychologyTechnique(Enum):
    """심리학 기법"""
    PATTERN_INTERRUPT = "패턴 인터럽트"  # 시선 멈추기
    FEAR_APPEAL = "공포 호소"  # 불안감 조성
    CURIOSITY_GAP = "호기심 갭"  # 설명과 현실의 간극
    SCARCITY = "희소성"  # 한정성/긴급성
    SOCIAL_PROOF = "사회적 증명"  # 다른 사람들도 한다
    AUTHORITY = "권위성"  # 전문가, 통계
    RECIPROCITY = "호혜성"  # 이미 얻은 것 (무료 할인)


class AggressivePromptGenerator:
    """1000만 클릭 어그로 프롬프트 생성기"""
    
    def __init__(self):
        """초기화"""
        self.agro_formulas = self._load_agro_formulas()
        self.psychology_techniques = self._load_psychology_techniques()
    
    @staticmethod
    def _load_agro_formulas() -> Dict:
        """어그로 공식 라이브러리"""
        return {
            "soft": [
                "{product} 써봤어요?",
                "{product}로 {benefit}?",
                "이거 알고 있었어요?",
                "{product} 소개합니다",
            ],
            "medium": [
                "⚠️ {target}이 모르는 {product}의 비밀",
                "😱 {product} 이래서 인기인 거구나",
                "🔥 {product}로 {discount}% 할인?",
                "💡 {target}은 반드시 알아야 할 꿀팁",
            ],
            "strong": [
                "😤 {target}이 {product} 안 쓰면 손해다",
                "⚡ {discount}% 할인인데... 언제까지냐고?",
                "🚨 이거 안 사면 매달 {loss}원 손실!",
                "😭 이 기능만 알았어도 지금까지 {loss}원 아꼈는데?",
                "🔔 {target}들이 몰래 쓰는 {product}",
                "💸 {product}로 {savings}원 절약? 어떻게?",
            ],
            "extreme": [
                "🔥🔥 {target}의 {discount}% 진짜 비밀",
                "😱😱 {product} 없으면 손해다",
                "⏰ 이 가격은 오늘 자정까지만!",
                "👀 99%는 모르는 {product}의 숨겨진 기능",
                "💸 매달 {savings}원 버리고 있다니?",
                "⚠️ {product} 안 사면 평생 후회한다",
                "🚨 {target} 여러분, 안내 드립니다",
                "❌ {product} 없이 계속 살겠어요?",
            ],
        }
    
    @staticmethod
    def _load_psychology_techniques() -> Dict[str, Dict]:
        """심리학 기법 라이브러리"""
        return {
            "pattern_interrupt": {
                "name": "패턴 인터럽트",
                "description": "이전 영상 패턴을 깨고 새로운 시각적 자극",
                "tactics": [
                    "빠른 컷 전환 (0.3초 단위)",
                    "배경음악 급변화",
                    "텍스트 크기 점프",
                    "색상 반전",
                    "손가락 포인팅 + 확대",
                ],
                "first_3_sec_importance": 0.95,  # 99% 중요도
            },
            "fear_appeal": {
                "name": "공포 호소",
                "description": "손실에 대한 불안감 조성",
                "tactics": [
                    "손실액 강조 (매달 ___원 손실)",
                    "부정적 시나리오 (이 기능 모르면...)",
                    "타이머/카운트다운",
                    "경고 음향효과",
                    "빨간색/주황색 경고문",
                ],
                "conversion_lift": 1.8,  # 180% 증가
            },
            "curiosity_gap": {
                "name": "호기심 갭",
                "description": "설명과 현실의 간극으로 계속 보게 만들기",
                "tactics": [
                    "질문형 Hook ('이거 왜일까?')",
                    "의도적 불완전한 정보",
                    "반전 (예상과 다른 결과)",
                    "숨겨진 기능 언급",
                    "클리프행어 (영상의 끝)",
                ],
                "retention_rate": 0.88,  # 88% 끝까지 봄
            },
            "scarcity": {
                "name": "희소성",
                "description": "한정된 수량, 시간으로 긴급성 조성",
                "tactics": [
                    "재고 카운트다운 (99개 남음!)",
                    "시간 제한 (오늘 자정까지!)",
                    "한정판 표현",
                    "빠르게 떨어지는 숫자 애니메이션",
                    "긴급 배너",
                ],
                "ctr_lift": 2.5,  # 250% CTR 증가
            },
            "social_proof": {
                "name": "사회적 증명",
                "description": "다른 사람들도 한다는 것을 강조",
                "tactics": [
                    "리뷰 점수 (5⭐)",
                    "구매자 수 (1만명이 구매!)",
                    "인기 표시",
                    "유명인 사용 (if available)",
                    "사용자 후기 (짧은 영상)",
                ],
                "trust_lift": 1.6,  # 160% 신뢰도
            },
            "authority": {
                "name": "권위성",
                "description": "전문가, 통계로 신뢰성 강화",
                "tactics": [
                    "통계 수치 (80% 절감!)",
                    "전문가 인증",
                    "과학적 근거",
                    "언론 보도",
                    "인증 마크",
                ],
                "conversion_lift": 1.5,  # 150% 증가
            },
            "reciprocity": {
                "name": "호혜성",
                "description": "이미 받은 것에 보답하려는 심리",
                "tactics": [
                    "무료 배송",
                    "추가 할인 (50% + 추가 10%)",
                    "보너스 구성품",
                    "확장 보증",
                    "멤버십 혜택",
                ],
                "conversion_lift": 1.4,  # 140% 증가
            },
        }
    
    # ========================================================================
    # Hook 생성 (처음 3초)
    # ========================================================================
    
    def generate_hook(self, 
                      agro_level: AgroLevel,
                      product_name: str,
                      target_audience: str,
                      benefit: str,
                      discount: int = None,
                      loss_per_month: int = None,
                      savings: int = None) -> str:
        """Hook 자동 생성 (처음 3초, 1000만 클릭 유도)
        
        예:
        - Soft: "스마트 플러그 써봤어요?"
        - Extreme: "😱😱 스마트 플러그 없으면 손해다"
        """
        
        formulas = self.agro_formulas[agro_level.value]
        hook_template = random.choice(formulas)
        
        # 변수 치환
        hook = hook_template.format(
            product=product_name,
            target=target_audience,
            benefit=benefit,
            discount=f"{discount}%",
            loss=loss_per_month or "수만",
            savings=savings or "수십만",
        )
        
        return hook
    
    # ========================================================================
    # 3초 Hook 심화 공식 (5가지)
    # ========================================================================
    
    def generate_advanced_hooks(self, 
                                 product_name: str,
                                 price: int,
                                 discount: int,
                                 pain_point: str) -> List[str]:
        """5가지 고급 Hook 공식"""
        
        hooks = []
        
        # 1. 문제+반전+숫자
        hooks.append(
            f"매달 {price:,}원... 이것 하나로 {discount}% OFF?"
        )
        
        # 2. 예상 깨기
        hooks.append(
            f"보통 {pain_point}인데... 이건 {product_name}로 해결?"
        )
        
        # 3. 질문형+반전
        hooks.append(
            f"{product_name} 해본 적 있어? 이 기능은 미쳤다"
        )
        
        # 4. 감정자극
        hooks.append(
            f"😤 화나네... 근데 {product_name} 하나로 달라진다니"
        )
        
        # 5. 숫자 연쇄
        hooks.append(
            f"{discount}% OFF + 무료배송 + 추가할인까지?"
        )
        
        return hooks
    
    # ========================================================================
    # 완전 1분 60초 스크립트 (9:16 최적화)
    # ========================================================================
    
    def generate_60sec_script(self,
                               agro_level: AgroLevel,
                               product_name: str,
                               price: int,
                               discount: int,
                               target_audience: str,
                               pain_point: str,
                               core_benefits: List[str],
                               promo: str) -> Dict:
        """완전 60초 영상 스크립트 (심리학 기반)"""
        
        # Hook 생성
        hook = self.generate_hook(
            agro_level, product_name, target_audience,
            core_benefits[0] if core_benefits else "이점",
            discount
        )
        
        script = {
            "total_duration": 60000,  # 1분 (ms)
            "format": "9:16 vertical short form",
            "segments": []
        }
        
        # [00-03초] Hook + 패턴 인터럽트
        script["segments"].append({
            "segment": 1,
            "time": "00:00:00 → 00:00:03",
            "duration_sec": 3,
            "importance": "CRITICAL (99%)",
            "type": "Hook + Pattern Interrupt",
            "voice": hook,
            "visual": {
                "cuts": ["상품 이미지 (1초)", "큰 가격표 (0.5초)", "할인율 점멸 (1.5초)"],
                "speed": "빠른 컷 전환 (0.3초 단위)",
                "colors": ["강렬한 빨강/주황", "하얀 배경", "검은 텍스트"],
                "animation": "확대/축소 + 색상 변화",
            },
            "psychology": ["패턴 인터럽트", "공포 호소"],
            "expected_ctr": "12-15%",
        })
        
        # [03-08초] 문제 + 반전 (5초)
        script["segments"].append({
            "segment": 2,
            "time": "00:00:03 → 00:00:08",
            "duration_sec": 5,
            "type": "Problem Recognition + Plot Twist",
            "voice": f"지금 {target_audience}들이 {pain_point}로 고민 중이에요.",
            "sub_voice": f"근데 {product_name} 하나로 완전 달라진대요.",
            "visual": {
                "scene_1": "고객의 불편한 상황 (2초)",
                "scene_2": "제품 소개 (2초)",
                "scene_3": "변화된 모습 (1초)",
            },
            "psychology": ["호기심 갭", "감정 공감"],
        })
        
        # [08-23초] 증거 + 혜택 강화 (15초)
        script["segments"].append({
            "segment": 3,
            "time": "00:00:08 → 00:00:23",
            "duration_sec": 15,
            "type": "Social Proof + Authority",
            "voice": f"실제 사용자들은 이미 알고 있어요.",
            "benefits": [
                f"✅ {core_benefits[0] or '첫 번째 이점'}",
                f"✅ {core_benefits[1] or '두 번째 이점'}",
                f"✅ {core_benefits[2] or '세 번째 이점'}",
            ],
            "visual": {
                "testimonial_videos": "3-4개 사용자 후기 (각 2초)",
                "stats": "통계 수치 (별점 5⭐, 구매자 1만명)",
                "animation": "위로 올라오는 텍스트",
            },
            "psychology": ["사회적 증명", "권위성"],
        })
        
        # [23-38초] 희소성 + 긴급성 (15초)
        script["segments"].append({
            "segment": 4,
            "time": "00:00:23 → 00:00:38",
            "duration_sec": 15,
            "type": "Scarcity + Urgency",
            "voice": f"⏰ {promo}",
            "sub_voice": "재고가 빠르게 떨어지고 있어요!",
            "visual": {
                "countdown": "시간 타이머 (초 단위 카운트)",
                "stock": "재고 카운트다운 (99 → 50 → 10)",
                "warning": "🚨 경고 배너 (빨간색)",
                "animation": "빠르게 떨어지는 숫자 (1-2초 단위)",
            },
            "audio": "긴급 경고음 (비비비 음향효과)",
            "psychology": ["희소성", "긴급성"],
            "expected_ctr_lift": "2.5배",
        })
        
        # [38-47초] 추가 할인 + 호혜성 (9초)
        script["segments"].append({
            "segment": 5,
            "time": "00:00:38 → 00:00:47",
            "duration_sec": 9,
            "type": "Sweetener Deal",
            "voice": f"근데 잠깐! 이 영상 본 분들께만",
            "sub_voice": f"추가 혜택을 드려요.",
            "deals": [
                "무료배송 ✓",
                "추가 10% 할인 ✓",
                "확장 보증 3년 ✓",
            ],
            "visual": {
                "deal_boxes": "3개 박스가 차례로 나타남",
                "check_marks": "초록색 체크 애니메이션",
            },
            "psychology": ["호혜성"],
        })
        
        # [47-60초] CTA 최적화 + 클리프행어 (13초)
        script["segments"].append({
            "segment": 6,
            "time": "00:00:47 → 00:01:00",
            "duration_sec": 13,
            "type": "Final CTA + Cliffhanger",
            "voice": f"지금 바로 스마트스토어에서 구매하세요.",
            "sub_voice": f"이 영상 본 사람들만 알 수 있는 시크릿 쿠폰도 있어요!",
            "visual": {
                "button": "큰 '지금 구매' 버튼 (3초 고정)",
                "qr_code": "QR코드 (스마트스토어 링크)",
                "store_logo": "스마트스토어 로고",
                "cliffhanger": "마지막 1초: '근데 사실...' (다음 영상 암시)",
            },
            "cta_text": [
                "🔗 클릭하기",
                "QR코드 스캔",
                "프로필 링크",
            ],
            "psychology": ["행동 촉진", "호기심 갭"],
        })
        
        return script
    
    # ========================================================================
    # 시각적 디자인 가이드 (9:16 최적화)
    # ========================================================================
    
    def get_visual_design_guide(self) -> Dict:
        """9:16 숏폼 시각적 디자인 가이드"""
        return {
            "format": "9:16 vertical video",
            "resolution": "1080x1920px (권장)",
            "safe_area": "top 180px, bottom 180px, sides 90px",
            
            "color_scheme": {
                "primary": ["#FF6B6B (강렬한 빨강)", "#FF8A50 (주황)"],
                "accent": ["#4ECDC4 (청록)", "#95E1D3 (밝은 초록)"],
                "background": ["#FFFFFF (흰색)", "#F7F7F7 (밝은 회색)"],
                "text": ["#000000 (검은색)", "#FFFFFF (흰색)"],
            },
            
            "typography": {
                "hook_title": "bold 48-56px, 중심 정렬",
                "sub_title": "bold 32-40px, 중심 정렬",
                "body_text": "regular 18-24px, 중심/좌측",
                "cta_button": "bold 28-32px, white on color",
            },
            
            "layout": {
                "safe_zone": "중앙 70% (양측 15%씩 마진)",
                "text_placement": "상단 20%, 중단 50%, 하단 70%",
                "logo_corner": "우측 하단 10x10%",
            },
            
            "animation": {
                "text_entry": "0.3-0.5초 (위에서 아래로)",
                "cut_transition": "0.2초 (빠른 전환)",
                "emphasis": "1.5x 확대 + 색상 변화",
                "exit": "0.2초 (fade-out 또는 slide)",
            },
            
            "audio": {
                "bgm": "uptempo 120-140 BPM",
                "sound_effects": [
                    "스윽 (전환음)",
                    "띠링 (알림음)",
                    "환호 (긍정 피드백)",
                ],
                "voiceover_volume": "-6dB (명확하지만 부드러움)",
            },
        }
    
    # ========================================================================
    # 최종 프롬프트 생성
    # ========================================================================
    
    def generate_final_prompt_for_higgsfield(self,
                                              script: Dict,
                                              visual_guide: Dict = None) -> str:
        """힉스필드용 최종 프롬프트 생성
        
        이 프롬프트는 자막 + 프롬프트 + 이미지를 입력하면
        9:16 어그로 영상으로 변환됨
        """
        
        if visual_guide is None:
            visual_guide = self.get_visual_design_guide()
        
        segments = script["segments"]
        
        prompt = f"""
# 힉스필드 영상 생성 프롬프트 (9:16 숏폼)

## 기본 설정
- 포맷: {script['format']}
- 총 길이: 60초
- 해상도: 1080x1920px
- 목표: 1000만 클릭 유도 + 높은 전환율

---

## 각 세그먼트 상세 지시사항

"""
        
        for seg in segments:
            prompt += f"""
### Segment {seg['segment']}: {seg['type']}
**시간**: {seg['time']} ({seg['duration_sec']}초)

**음성 오버레이**:
"{seg['voice']}"
{f'서브: "{seg["sub_voice"]}"' if seg.get('sub_voice') else ''}

**시각적 요소**:
"""
            if isinstance(seg.get('visual'), dict):
                for key, value in seg['visual'].items():
                    if isinstance(value, list):
                        prompt += f"- {key}: {', '.join(value)}\n"
                    else:
                        prompt += f"- {key}: {value}\n"
            
            prompt += f"""
**심리학 기법**: {', '.join(seg.get('psychology', []))}
**예상 효과**: {seg.get('expected_ctr', seg.get('expected_ctr_lift', 'N/A'))}

---
"""
        
        prompt += f"""

## 시각 디자인 가이드

### 색상
- 주요색: {visual_guide['color_scheme']['primary']}
- 강조색: {visual_guide['color_scheme']['accent']}
- 배경: {visual_guide['color_scheme']['background']}

### 타이포그래피
- Hook 제목: {visual_guide['typography']['hook_title']}
- 부제목: {visual_guide['typography']['sub_title']}
- 본문: {visual_guide['typography']['body_text']}

### 애니메이션
- 텍스트 진입: {visual_guide['animation']['text_entry']}
- 컷 전환: {visual_guide['animation']['cut_transition']}
- 강조: {visual_guide['animation']['emphasis']}

### 오디오
- 배경음악: {visual_guide['audio']['bgm']}
- 음향효과: {', '.join(visual_guide['audio']['sound_effects'])}

---

## 최종 체크리스트

✓ 처음 3초가 시선을 사로잡는가? (99% 중요)
✓ 호기심 갭이 충분한가?
✓ 사회적 증명이 명확한가?
✓ 긴급성이 느껴지는가?
✓ CTA가 명확한가?
✓ 9:16 비율에 최적화되어 있는가?

---

## 예상 성과

- 클릭률(CTR): 8-12%
- 전환율: 3-5%
- 평균 시청 시간: 45초 이상 (75% 완주율)
- 월간 예상 클릭: 1,000,000회 이상

"""
        
        return prompt


# ============================================================================
# 사용 예시
# ============================================================================

if __name__ == '__main__':
    
    # 생성기 초기화
    generator = AggressivePromptGenerator()
    
    # 파라미터 설정
    product_info = {
        "name": "스마트 플러그",
        "price": 29900,
        "discount": 50,
        "target_audience": "직장인",
        "pain_point": "전기요금이 자꾸 올라간다",
        "benefits": [
            "전기요금 80% 절감",
            "휴대폰으로 원격 제어",
            "실시간 전력 모니터링"
        ],
        "promo": "지금 구매하면 50% 할인 + 무료배송",
    }
    
    # 1. Hook 생성 (5가지 옵션)
    print("="*70)
    print("🔥 Hook 생성 (처음 3초, 극강 어그로)")
    print("="*70)
    
    advanced_hooks = generator.generate_advanced_hooks(
        product_info["name"],
        product_info["price"],
        product_info["discount"],
        product_info["pain_point"]
    )
    
    for i, hook in enumerate(advanced_hooks, 1):
        print(f"\n옵션 {i}: {hook}")
    
    # 2. 완전 60초 스크립트 생성
    print("\n" + "="*70)
    print("🎬 60초 완전 스크립트 생성")
    print("="*70)
    
    script = generator.generate_60sec_script(
        agro_level=AgroLevel.EXTREME,
        product_name=product_info["name"],
        price=product_info["price"],
        discount=product_info["discount"],
        target_audience=product_info["target_audience"],
        pain_point=product_info["pain_point"],
        core_benefits=product_info["benefits"],
        promo=product_info["promo"]
    )
    
    # 스크립트 출력
    for seg in script["segments"]:
        print(f"\n[{seg['time']}] {seg['type']}")
        print(f"음성: {seg['voice']}")
        if seg.get('sub_voice'):
            print(f"부음성: {seg['sub_voice']}")
    
    # 3. 최종 힉스필드 프롬프트 생성
    print("\n" + "="*70)
    print("📝 힉스필드 최종 프롬프트")
    print("="*70)
    
    final_prompt = generator.generate_final_prompt_for_higgsfield(script)
    
    # 저장
    with open("higgsfield_prompt_final.txt", "w", encoding="utf-8") as f:
        f.write(final_prompt)
    
    print("✅ 프롬프트 생성 완료!")
    print(f"📥 저장 위치: higgsfield_prompt_final.txt")
    
    # JSON으로도 저장 (자동화용)
    export_data = {
        "product": product_info,
        "agro_level": "EXTREME",
        "hooks": advanced_hooks,
        "script": script,
        "prompt": final_prompt,
    }
    
    with open("higgsfield_data.json", "w", encoding="utf-8") as f:
        json.dump(export_data, f, ensure_ascii=False, indent=2)
    
    print(f"📊 JSON 저장: higgsfield_data.json")
