# news-stock-sentiment

> 네이버 금융 뉴스 수집·한국어 감성지수 산출 및 일별 주가 종가 추이 비교 분석

- **수행 시기 / 형태**: `2024.09 – 2024.12` (코드 정리 `2026.02`) · 전산통계학 5인 팀 프로젝트 (본인 담당: 네이버 뉴스 수집·`KcELECTRA` 감성 점수 집계·`FinanceDataReader` 종가 시계열 대조 코드 3종 구현)
- **핵심 스택**: `Python` · `KcELECTRA` · `pandas`

## 핵심 기능
- **종목 키워드 뉴스 수집 및 정제(`Naver_Crawling.py`)**: 종목·이슈 키워드 기반 네이버 뉴스 본문 수집 및 클렌징(제3자 뉴스 본문 원문 CSV는 저작권 준수를 위해 저장소 미포함)
- **일별 감성 지표 집계(`Sentiment_Analysis.py`)**: HuggingFace `KcELECTRA` 토크나이저·분류 파이프라인으로 기사별 점수를 산출해 일별 평균 감성 테이블 생성
- **실제 주가 시계열 대조(`Comparing_Actual_Stock-price.py`)**: `FinanceDataReader` 일별 종가 시계열과 감성 지표 추이를 병합해 변동 방향 시각 비교

## 핵심 트러블슈팅 및 검증
- **휴장일 발행 뉴스와 영업일 주가 시계열 간 날짜 축 불일치 해결**
  - **원인**: 주말·공휴일 발행 기사의 일별 감성 집계와 영업일만 존재하는 주가 종가 테이블 병합 시 날짜 키 어긋남 및 결측 발생
  - **해결**: 날짜 파싱 정규화 및 영업일 기준 시계열 병합을 적용해 누락 구간 해소
- **사전학습 체크포인트 직호출 및 탐색적 비교 한계 명시**
  - **검증**: 금융 감성 데이터셋 추가 파인튜닝 없이 사전학습 `KcELECTRA` 체크포인트를 호출함에 따른 분류 헤드 초기화 한계와 장 마감 시각 분리·독립 홀드아웃 예측 검정 미적용 범위를 명확히 구분해 기술

## 빠른 실행
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python Naver_Crawling.py && python Sentiment_Analysis.py && python Comparing_Actual_Stock-price.py
```

## 디렉터리 구조
```text
├── Naver_Crawling.py                 # 키워드·페이지 기반 네이버 뉴스 본문 크롤링·정제
├── Sentiment_Analysis.py             # KcELECTRA 기사별 추론 및 일별 평균 감성 지표 집계
├── Comparing_Actual_Stock-price.py   # FinanceDataReader 영업일 종가 시계열 병합·시각화
└── requirements.txt                  # 실행 필수 패키지 명세
```
