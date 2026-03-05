# Lighter 공개본 설정 가이드 (한글)

## 1) 민감정보 제거 원칙
- 저장소에는 비밀정보를 넣지 않습니다.
- 본인 정보는 로컬 파일에만 입력합니다.

## 2) 설정 절차
1. `config/config.example.json` 복사
2. `config/local.json` 생성
3. 본인 API/계정 정보 입력
4. paper 모드로 먼저 검증
5. 검증 후 live 모드 전환

## 3) 체크리스트
- [ ] local.json이 git 추적 안 되는지 확인
- [ ] logs에 개인 데이터가 없는지 확인
- [ ] 실행 전 위험 한도 확인
