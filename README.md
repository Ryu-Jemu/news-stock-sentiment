# news-stock-sentiment

> 네이버 금융 뉴스 수집·한국어 감성지수 산출 및 일별 주가 종가 추이 비교 분석

- **수행 시기 / 형태**: `2024.09 – 2024.12` (코드 정리 `2026.02`) · 전산통계학 팀 과제 연계 뉴스 수집·감성 분석 파이프라인
- **핵심 스택**: `Python` · `KcELECTRA` · `pandas`

## 핵심 기능
- **키워드 뉴스 수집 및 정제(`Naver_Crawling.py`)**: 종목·이슈 키워드 기반 네이버 뉴스 본문 수집 및 텍스트 클렌징(제3자 뉴스 본문 CSV는 저작권 준수를 위해 저장소 미포함)
- **한국어 감성 점수 일별 집계(`Sentiment_Analysis.py`)**: HuggingFace `KcELECTRA` 모델로 기사별 긍·부정 점수를 추론해 일별 평균 감성 지표(`sentiment_daily.csv`) 산출
- **실제 주가 시계열 대조(`Comparing_Actual_Stock-price.py`)**: `FinanceDataReader` 일별 종가와 감성 가중 변동 추이 시각화 비교

## 핵심 트러블슈팅 및 검증
- **휴장일 뉴스 발행일과 주가 거래일 시계열 불일치**
  - **원인**: 주말·공휴일 뉴스 감성 지표와 영업일 기준 주가 데이터의 날짜 축이 어긋나 병합 누락 발생
  - **해결**: 날짜 파싱 정규화 및 거래일 기준 시계열 정렬 병합을 적용하고, 단순 가중합 규칙의 예측 한계와 모델 라벨 매핑 검증 필요성을 명시

## 빠른 실행
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python Naver_Crawling.py
python Sentiment_Analysis.py
python Comparing_Actual_Stock-price.py
```

## 디렉터리 구조
```text
├── Naver_Crawling.py                 # 키워드·페이지 범위 기반 네이버 뉴스 본문 수집
├── Sentiment_Analysis.py             # KcELECTRA 감성 추론 및 일별 평균 감성 지표 산출
├── Comparing_Actual_Stock-price.py   # FinanceDataReader 실제 종가 대조 시각화
└── requirements.txt                  # 실행 필수 패키지 목록
```
