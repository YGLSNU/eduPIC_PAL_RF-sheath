# 261218_BRH_gap10_step5_V250 · Gap별 플라즈마 파라미터·전자별 BRH 후보 요약

[전체 실행 목록](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath) · [이 조건군](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/tree/results/20mTorr-60MHz-topRF) · [실행 비교](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/blob/results/20mTorr-60MHz-topRF/results/261218_BRH_gap10_step5_V250/README.md)

**계산 중** · 실행일 2026-12-18 (한국 시각) · 변경 조건: **BRH · 250 V · 10 mm부터 5 mm 간격** · 보고서 갱신 2026-12-18T17:19:53+09:00

60 MHz, 250 V에서 10 mm까지 종료된 조건을 정리했습니다. 계산 중인 조건은 결과 표에서 제외합니다. 전자 소멸은 측정값이 없어 분율과 왕복 수를 비워 둡니다. 측정 상한 종료와 통계 기준 충족은 따로 표시합니다.

## 실행 조건

| 항목 | 값 |
|---|---|
| 기체 / 압력 / 온도 | Ar / 20 mTorr / 350 K |
| 인가 파형 / 주파수 | 정현파 / 60 MHz |
| 전압 / gap | 250 V peak / [10] mm |
| 전극 연결 | 상부 x=L RF / 하부 x=0 접지 |
| 면적 / 형상 | 1D3V 동일 면적 평판, 환산 면적 1 cm²; 실제 지름·측벽 제외 |
| 표면 / 충돌 모델 | 흡수 벽, SEE·물질 반사 없음; ground-state Ar optical-depth MCC (탄성·여기·이온화); binary Coulomb 충돌 없음 |
| 격자 / 시간간격 / 입자 가중치 | 10 mm (161)점 / RF당 8000 전자 step / 112000 |
| 코드 | 60 MHz BRH · 40mm 기준 C/eduPIC.cc 계열을 C++11로 컴파일; 8k step/RF, 동일 optical-depth MCC, 수동 BRH 입자 진단 |
| 소스 이력 | control SHA256 051d6e833c7c5b08d1ab1ebd42999d427ab8fad776e4eb5145dcc532972826b8; 진단 소스·헤더 SHA는 검증 기록/ZIP 참조 |
| 초기·재시작 상태 | 13.56 MHz의 40 mm·250 V 기준 입자에서 분포 재표본·x 변환·시간 stagger 변환. gap별 초기 물리 밀도와 가중치 고정. 과도구간은 정상 측정에서 제외. |
| 측정 구간 | 아래 gap별 RF 구간 표. 원래 측정 epoch만 사용; warmup·pilot·폐기된 epoch 제외. |

상태와 그래프는 마지막 저장 자료이며 실시간 CPU 실행 화면은 아닙니다.

[전체 gap 진행·개별 결과](../README.md) · [진단 정의·수렴 기준](../METHOD.md)

## 자료 범위

| 진단 | 제공 상태 | 저장·해석 범위 |
|---|---|---|
| 수렴·입자 수지 | 부분 자료 | 저장 자료 없음 |
| 밀도 공간분포 | 부분 자료 | 저장 자료 없음 |
| RF heating | 부분 자료 | 저장 자료 없음 |
| 전위·전기장 | 부분 자료 | 저장 자료 없음 |
| 평균 에너지·이온화 | 부분 자료 | 저장 자료 없음 |
| 에너지 분포 | 부분 자료 | 저장 자료 없음 |
| 전극 flux·손실 | 부분 자료 | 저장 자료 없음 |
| 전력 전달·손실 | 부분 자료 | 저장 자료 없음 |

## 수렴·입자 수지

| Gap mm | 상태 | 측정 RF 구간 | 배경 기준 | BRH 포함 전체 기준 |
|---:|---|---|---|---|
| [10](../10mm/README.md) | 전자 소멸 | 측정 전 / 정의 불가 | — | — |

배경 기준 충족과 BRH 통계 기준 충족은 별도입니다. 상한 종료를 수렴 완료로 표시하지 않습니다. 소멸·미측정 gap은 비교 그래프에서 0으로 채우지 않습니다.

## 밀도 공간분포

조건별 원자료·공간/위상 지도: [10 mm](../10mm/README.md)

## RF heating

조건별 원자료·공간/위상 지도: [10 mm](../10mm/README.md)

## 전위·전기장

조건별 원자료·공간/위상 지도: [10 mm](../10mm/README.md)

## 평균 에너지·이온화

조건별 원자료·공간/위상 지도: [10 mm](../10mm/README.md)

## 에너지 분포

조건별 원자료·공간/위상 지도: [10 mm](../10mm/README.md)

## 전극 flux·손실

조건별 원자료·공간/위상 지도: [10 mm](../10mm/README.md)

## 전력 전달·손실

조건별 원자료·공간/위상 지도: [10 mm](../10mm/README.md)

## 읽는 기준

- 위상 그림의 가로축은 RF 위상 t/T, 세로축은 위치 x입니다. 전극 방향은 위 조건표를 따릅니다. 위상 0은 cos 인가 전압의 양의 최댓값입니다.
- Heating은 위상 평균 j × 위상 평균 E입니다. 양수는 전기장에서 입자로, 음수는 반대 방향의 전달입니다. 순간 jE의 평균·온도 상승률과 구분합니다.
- 통계 중단 기준은 전체 물리·격자 오차나 모든 픽셀의 오차를 보증하지 않습니다. 소멸·미완료·짧은 진단을 정상 방전 측정과 구분합니다.
- 전력 표시는 W/m² 또는 W/m³입니다. 실제 전극 면적·회로 없이 발생기 총 W와 동일시하지 않습니다.

## 파일과 재시작

| 자료 | 다운로드 | 크기 |
|---|---|---:|
| gap별 파라미터 CSV | [gap_parameters.csv](data/gap_parameters.csv) | 157 B |
| 계획 gap 전체 상태 CSV | [gap_status.csv](data/gap_status.csv) | 121 B |
| 전자별 횟수·episode 에너지·선택 궤적 CSV 모음 | [261218_BRH_comparison.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261218_BRH_gap10_step5_V250/comparison/261218_BRH_comparison.zip) | 1.1 KiB |
| 원자료 구간·SHA·에너지 장부 검증 | [analysis_provenance.json](analysis_provenance.json) | 694 B |

[전체 파일 목록·SHA256](files.json)
