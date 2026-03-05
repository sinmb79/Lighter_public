# Lighter Trading System (Public Edition)

민감정보를 제거한 공개용 트레이딩 프레임워크입니다.

## 포함 기능
- 레짐 분류
- 리스크 게이트
- 점수표 기반 진입 판단
- 실행 품질 게이트
- 보호주문(TP/SL) 예시
- 일일 리뷰(EV/PF/MDD)

## 보안 원칙
- API 키/계좌번호/토큰/실거래 원본로그는 **삭제** 후 사용
- 마스킹 업로드 금지(복원 가능성 때문에 위험)
- `config/local.json`, `.env`, `logs/`는 커밋 금지

## 빠른 시작 (Windows)
1. `config/config.example.json` 복사 → `config/local.json`
2. 본인 연결정보 직접 입력
3. `python -m src.main`

## 구성
- `src/engine/` : core logic
- `src/main.py` : 런타임 진입
- `docs/` : 운영/세팅 가이드(한글)
- `config/config.example.json` : 사용자 입력 템플릿
