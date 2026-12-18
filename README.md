# news-stock-sentiment

- **한 줄 요약**: 2024 전산통계학 팀 실습 및 사후 감사 아카이브 · 네이버 금융 뉴스 수집·영업일 주가 대조 및 사전학습 KcELECTRA 직호출 한계 분석
- **수행 시기 / 형태**: `2024.09 – 2024.12` 학부 5인 팀 프로젝트(`2026.02` 코드 정리 및 사후 감사)
- **핵심 스택**: `Python` · `KcELECTRA` · `pandas`

## 파이프라인 구조 및 사후 감사 요약

<img src="docs/images/news-stock-pipeline.svg" width="840" alt="네이버 금융 뉴스 수집·KcELECTRA 추론·영업일 종가 대조 파이프라인 구조" />

## 내 역할 및 수행 작업
- **역할**: 5인 팀 내 **뉴스 수집·모델 추론·주가 시계열 결합 코드 3종 전담 구현** 및 `2026.02` 사후 코드 감사 수행(단변량 ARIMA 시계열 모형 및 통계 보고서 작성은 팀원 분담)
- **수행 작업**
  - **종목 키워드 뉴스 크롤러(`Naver_Crawling.py`)**: SM엔터테인먼트 아티스트 키워드 5종 기반 기사 `104건`(고유 `35일`) 본문 수집 및 HTML·특수문자 클렌징 구현(저작권 보호 목적 원문 CSV 미포함)
  - **배치 추론 및 일자별 집계(`Sentiment_Analysis.py`)**: `beomi/KcELECTRA-base-v2022` 토크나이저(`max_length=128`) 기반 추론 실행 및 일자별 점수 집계 스크립트 작성
  - **영업일 주가 시계열 결합 시각화(`Comparing_Actual_Stock-price.py`)**: `FinanceDataReader` 일별 종가 로드, 날짜 정규화 결합 및 변동 추이 비교 플롯 구현

## 핵심 기능
- **수집 → 추론 → 시계열 대조 3단계 모듈 분리**: 크롤링·모델 추론·주가 결합을 독립 스크립트와 중간 CSV 스키마로 분리해 단계별 재실행 지원
- **비영업일 뉴스와 영업일 주가 시계열 결합**: 주말·공휴일 포함 뉴스 일자 테이블과 거래일 종가 시계열의 날짜 포맷 정규화 매핑

## 문제 해결 과정 및 성과
- **비영업일 뉴스 일자와 영업일 주가 테이블 결합 오류 해결 및 사후 모델 감사**
  - **문제 및 원인**: 주말·공휴일 기사 발행 일자 문자열과 영업일만 존재하는 주가 인덱스의 포맷 불일치로 시계열 병합 오류가 발생했으며, 사후 감사에서 금융 도메인 미세조정 없는 베이스 모델 직호출 한계 확인
  - **해결 과정**: `pandas` 날짜 타입 정규화 병합으로 시계열 대조 파이프라인을 완성하고, `2026.02` 사후 코드 감사를 통해 모델 체크포인트·병합 경계를 정밀 재검증
  - **검증 및 설계 경계**: 금융 감성 파인튜닝 없는 `beomi/KcELECTRA-base-v2022` 직호출(무작위 초기화 분류 헤드), 동일 일자 중복 결합·출력 인덱스 정렬 한계, 장 마감 시각 미분리 및 독립 홀드아웃 미적용 사실을 투명하게 기록해 정량 예측 정확도 주장을 배제하고 후속 **`lora-nlp-finetuning` 직접 도메인 미세조정 실습으로 성장 연결**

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
├── docs/images/                      # 3단계 파이프라인 구조 및 사후 감사 경계 도식
└── requirements.txt                  # 실행 필수 패키지 명세
```
