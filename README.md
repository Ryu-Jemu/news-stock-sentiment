# news-stock-sentiment

- **한 줄 요약**: 2024 전산통계학 팀 실습 및 사후 감사 아카이브 · 네이버 금융 뉴스 수집·영업일 주가 대조 및 사전학습 KcELECTRA 직호출 한계 분석
- **수행 시기 / 형태**: `2024.09 – 2024.12` 학부 5인 팀 프로젝트(`2026.02` 코드 정리 및 사후 감사)
- **본인 담당**: 네이버 금융 뉴스 크롤링 · `KcELECTRA` 추론 집계 · 종가 시계열 대조 파이프라인 3종 구현(단변량 ARIMA 모형 및 통계 보고서 파트는 팀원 분담)
- **핵심 스택**: `Python` · `KcELECTRA` · `pandas`

## 핵심 기능
- **종목 키워드 뉴스 수집(`Naver_Crawling.py`)**: SM엔터테인먼트 아티스트 키워드 5종 기반 기사 `104건`(고유 `35일`) 본문 수집 및 텍스트 클렌징(저작권 보호 목적 원문 CSV 미포함)
- **사전학습 모델 추론 파이프라인(`Sentiment_Analysis.py`)**: `beomi/KcELECTRA-base-v2022` 토크나이저(`max_length=128`)·시퀀스 분류 파이프라인 실행 및 일자별 평균 테이블 집계
- **영업일 주가 시계열 대조(`Comparing_Actual_Stock-price.py`)**: `FinanceDataReader` 일별 종가 시계열과 일자별 집계 테이블의 날짜 정규화 결합 및 추이 시각화

## 핵심 트러블슈팅 및 검증
- **비영업일 뉴스 일자와 영업일 주가 테이블 결합 정규화**
  - **원인**: 주말·공휴일 포함 뉴스 발행 일자 문자열과 영업일 기준 주가 데이터프레임의 날짜 포맷·인덱스 불일치로 시계열 대조 오류 발생
  - **해결**: `pandas` 날짜 타입 파싱 정규화 및 영업일 기준 병합 파이프라인 구성
  - **검증 및 설계 경계**: 사후 코드 감사에서 식별한 금융 감성 추가 파인튜닝 없는 베이스 체크포인트(`beomi/KcELECTRA-base-v2022`) 직호출(무작위 초기화 분류 헤드), 동일 일자 중복 결합·출력 인덱스 정렬 한계, 장 마감 시각 미분리 및 독립 홀드아웃 미적용 범위를 보존해 정량 예측 정확도 주장을 배제(후속 `lora-nlp-finetuning` 도메인 미세조정 실습 동기로 연결)

## 빠른 실행
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python Naver_Crawling.py && python Sentiment_Analysis.py && python Comparing_Actual_Stock-price.py
```

## 디렉터리 구조
```text
├── Naver_Crawling.py                 # 키워드·페이지 기반 네이버 뉴스 본문 수집·클렌징
├── Sentiment_Analysis.py             # KcELECTRA-base-v2022 추론 및 일자별 집계 스크립트
├── Comparing_Actual_Stock-price.py   # FinanceDataReader 영업일 종가 시계열 병합·시각화
└── requirements.txt                  # 실행 필수 패키지 명세
```
