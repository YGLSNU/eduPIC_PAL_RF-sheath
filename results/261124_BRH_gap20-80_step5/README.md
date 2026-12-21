# 261124_BRH_gap20-80_step5 · Bounce resonance heating · gap 스캔

[전체 실행 목록](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath) · [이 조건군](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/tree/results/20mTorr-topRF)

**측정 상한·기준 미충족** · 실행일 2026-11-24 (한국 시각) · 변경 조건: **BRH · gap20/25/30/35/40/45/50/55/60/65/70/75/80 mm** · 보고서 갱신 2026-12-21T15:30:04+09:00

승인된 20–80 mm(5 mm 간격) 스캔의 모든 조건이 종료되었습니다. 20·25 mm는 전자 소멸, 30–80 mm는 각각 측정 1,000 RF 상한·전체 수렴 기준 미충족입니다. 80 mm의 최종 저장점은 누적 3,200 RF, 측정 RF 2201–3200입니다. 종료된 조건을 재계산하지 않고 미완료 체크포인트에서 이어갔으며 기존 물리 소스·수렴 기준·측정 상한을 유지했습니다. 100·120 mm는 중단 상태를 유지하고, 승인되지 않은 47.5·52.5 mm는 실행하지 않았습니다. 복구 이전 개별 native 블록이 없어 복원한 누적 평균·원시 counts와 재개 후 블록의 변동 지표를 구분합니다. 기본 1T 후보 표는 충돌을 포함하므로 별도 무충돌 연속 왕복 분석과 대상을 구분합니다. 최종 무충돌 보조 분석:전체 승인 gap 종료 후 원자료 재검토. 무충돌 약1RF 왕복이 관측상 연속2회 이상인 구간 수 최대는 50 mm입니다. 이 관측 수와 전체 전자 순전력·선택된 왕복의 signed 일을 구분하며 BRH 가열 peak는 미확정입니다.

## 실행 조건

| 항목 | 값 |
|---|---|
| 기체 / 압력 / 온도 | Ar / 20 mTorr / 350 K |
| 인가 파형 / 주파수 | 정현파 / 13.56 MHz |
| 전압 / gap | 250 V peak / [20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80] mm |
| 전극 연결 | 상부 x=L RF / 하부 x=0 접지 |
| 면적 / 형상 | 1D3V 동일 면적 평판, 환산 면적 1 cm²; 실제 지름·측벽 제외 |
| 표면 / 충돌 모델 | 흡수 벽, SEE·물질 반사 없음; ground-state Ar optical-depth MCC (탄성·여기·이온화); binary Coulomb 충돌 없음 |
| 격자 / 시간간격 / 입자 가중치 | 321–1281 (dx ≤62.5 µm)점 / RF당 8000 전자 step / 112000 |
| 코드 | 40mm 기준 C/eduPIC.cc 계열을 C++11로 컴파일; 8k step/RF, 동일 optical-depth MCC, 수동 BRH 입자 진단 |
| 소스 이력 | control SHA256 734ca36277917791d6e48860de1d6b084194a8649fec382170da8f2fd26412a1; 진단 소스·헤더 SHA는 검증 기록/ZIP 참조 |
| 초기·재시작 상태 | 40mm·250V RF2001 저장 입자에서 분포 재표본·x 변환·시간 stagger 변환. gap별 초기 물리 밀도와 가중치 고정. 과도구간은 정상 측정에서 제외. |
| 측정 구간 | 안정화: 마지막600RF의 3×200RF 평균 변화<1%, fitted drift<2%. 정상 진단: 최소200RF, 20RF블록. 평균량/밀도3%, heating5% 및 BRH 통계 별도. 상한1000RF에서 미충족은 미수렴으로 표시. |

상태와 그래프는 마지막 저장 자료이며 실시간 CPU 실행 화면은 아닙니다.

[간극 비교·빔 분석 Excel 다운로드 (4.1 MB)](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/BRH_20-80mm.xlsx) · [간극별 Excel 13개와 사용법](origin/README.md) · [BRH 시뮬레이션 결과 보고서 · 13쪽](research_report/README.md) · [BRH 물리 분석 · 왕복 순번·초기 에너지·위상·충돌](beam_review/README.md) · [Gap별 파라미터·전자별 반복 가열 요약](comparison/README.md) · [BRH 진단·판정·재시작](METHOD.md) · [실행 코드와 명령](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/blob/simulation/20mTorr-topRF/scripts/brh_scan/README.md)

## 조건별 결과

| Gap mm | 상태 | 종료 RF | 측정 RF | 평균 전자 밀도 m⁻³ | 보고서 |
|---:|---|---:|---:|---:|---|
| 20 | 전자 소멸 | 95 | 0 | — | [그림·다운로드](20mm/README.md) |
| 25 | 전자 소멸 | 245 | 0 | — | [그림·다운로드](25mm/README.md) |
| 30 | 측정 상한·기준 미충족 | 2851 | 1000 | 2.798e+14 | [그림·다운로드](30mm/README.md) |
| 35 | 측정 상한·기준 미충족 | 2700 | 1000 | 8.339e+14 | [그림·다운로드](35mm/README.md) |
| 40 | 측정 상한·기준 미충족 | 1602 | 1000 | 1.286e+15 | [그림·다운로드](40mm/README.md) |
| 45 | 측정 상한·기준 미충족 | 2100 | 1000 | 1.559e+15 | [그림·다운로드](45mm/README.md) |
| 50 | 측정 상한·기준 미충족 | 2351 | 1000 | 1.720e+15 | [그림·다운로드](50mm/README.md) |
| 55 | 측정 상한·기준 미충족 | 2451 | 1000 | 1.816e+15 | [그림·다운로드](55mm/README.md) |
| 60 | 측정 상한·기준 미충족 | 2751 | 1000 | 1.892e+15 | [그림·다운로드](60mm/README.md) |
| 65 | 측정 상한·기준 미충족 | 2800 | 1000 | 1.943e+15 | [그림·다운로드](65mm/README.md) |
| 70 | 측정 상한·기준 미충족 | 3051 | 1000 | 2.002e+15 | [그림·다운로드](70mm/README.md) |
| 75 | 측정 상한·기준 미충족 | 2800 | 1000 | 2.058e+15 | [그림·다운로드](75mm/README.md) |
| 80 | 측정 상한·기준 미충족 | 3200 | 1000 | 2.127e+15 | [그림·다운로드](80mm/README.md) |

## 자료 범위

| 진단 | 제공 상태 | 저장·해석 범위 |
|---|---|---|
| 수렴·입자 수지 | 자료 있음 | 실제 저장된 RF 구간; 아래 그림 설명 참조 |
| 밀도 공간분포 | 부분 자료 | 30–80 mm는 각 1,000 RF 측정 자료가 있습니다. 아래는 50 mm 표시 예시이며 그림별 원래 평균 구간을 유지합니다. 20·25 mm는 소멸 종료로 정상 측정이 없습니다. |
| RF heating | 부분 자료 | 30–80 mm는 각 1,000 RF 측정 자료가 있습니다. 아래는 50 mm 표시 예시이며 그림별 원래 평균 구간을 유지합니다. 20·25 mm는 소멸 종료로 정상 측정이 없습니다. |
| 전위·전기장 | 부분 자료 | 30–80 mm는 각 1,000 RF 측정 자료가 있습니다. 아래는 50 mm 표시 예시이며 그림별 원래 평균 구간을 유지합니다. 20·25 mm는 소멸 종료로 정상 측정이 없습니다. |
| 평균 에너지·이온화 | 부분 자료 | 30–80 mm는 각 1,000 RF 측정 자료가 있습니다. 아래는 50 mm 표시 예시이며 그림별 원래 평균 구간을 유지합니다. 20·25 mm는 소멸 종료로 정상 측정이 없습니다. |
| 에너지 분포 | 부분 자료 | 30–80 mm는 각 1,000 RF 측정 자료가 있습니다. 아래는 50 mm 표시 예시이며 그림별 원래 평균 구간을 유지합니다. 20·25 mm는 소멸 종료로 정상 측정이 없습니다. |
| 전극 flux·손실 | 부분 자료 | 30–80 mm는 각 1,000 RF 측정 자료가 있습니다. 아래는 50 mm 표시 예시이며 그림별 원래 평균 구간을 유지합니다. 20·25 mm는 소멸 종료로 정상 측정이 없습니다. |
| 전력 전달·손실 | 부분 자료 | 30–80 mm는 각 1,000 RF 측정 자료가 있습니다. 아래는 50 mm 표시 예시이며 그림별 원래 평균 구간을 유지합니다. 20·25 mm는 소멸 종료로 정상 측정이 없습니다. |

## 그래프 데이터 · Excel

**[간극 비교·빔 분석 통합 Excel 다운로드](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/BRH_20-80mm.xlsx)** · [전체 파일 및 시트 찾기](origin/README.md)

`Index`에서 **복사 범위**를 클릭한 뒤 `Ctrl+C`로 복사하고 Origin에 `Ctrl+V`로 붙여넣으세요. 선·점·막대 그래프는 2행부터, 행렬은 B2부터 값이 시작됩니다.

**간극별 다운로드**

[20 mm](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/20mm/BRH_20mm.xlsx) · [25 mm](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/25mm/BRH_25mm.xlsx) · [30 mm](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/30mm/BRH_30mm.xlsx) · [35 mm](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/35mm/BRH_35mm.xlsx) · [40 mm](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/40mm/BRH_40mm.xlsx) · [45 mm](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/45mm/BRH_45mm.xlsx) · [50 mm](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/50mm/BRH_50mm.xlsx) · [55 mm](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/55mm/BRH_55mm.xlsx) · [60 mm](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/60mm/BRH_60mm.xlsx) · [65 mm](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/65mm/BRH_65mm.xlsx) · [70 mm](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/70mm/BRH_70mm.xlsx) · [75 mm](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/75mm/BRH_75mm.xlsx) · [80 mm](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/80mm/BRH_80mm.xlsx)

20 mm 파일은 소멸까지의 이력만, 25 mm 파일은 이력과 RF 200의 과도구간 진단을 제공합니다. 30–80 mm의 비교 분포는 측정 1,000 RF, 개별 중앙 EEPF와 이온 에너지 분포는 마지막 20 RF를 사용합니다.

## 전극 간격에 따른 전자 왕복 공명과 가열

[BRH 결과 보고서](research_report/README.md) · [PDF](research_report/BRH_report.pdf) · [편집용 Word](research_report/BRH_report.docx) · [보고서와 분석 자료](research_report/BRH_materials.zip)

20–80 mm 전 조건의 종료 상태와 수렴 판정, 전체 전자 전력과 이온화, 출사 에너지별 왕복 분율, 위상과 충돌에 따른 에너지 수지, 출사 상태를 맞춘 대조군 비교를 담았습니다. 50 mm에서 반복 왕복이 가장 빈번했으며 BRH 순가열 최대점은 미확정입니다.

## 반복 왕복과 전자 순가열

[물리 해석과 표 17개](beam_review/README.md) · [PDF 보고서](beam_review/BRH_gap20-80_beam.pdf)

50 mm에서 약 1 RF의 무충돌 연속 왕복 63개 구간을 검출했습니다. 처음 두 번 모두 가열된 구간은 15개, 전기장 일의 부호가 바뀐 구간은 36개입니다. 출사 상태를 맞춘 62쌍에서 두 번째 왕복의 평균 일과 대조 왕복의 차이는 −0.099 eV이며 재표집 범위에 0이 포함됩니다. 45·50 mm의 전체 전자 순전력은 27.620·27.586 W/m²로 차이가 블록 변동보다 작습니다. BRH 순가열 최대점은 미확정입니다.

[Excel 다운로드](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/BRH_20-80mm.xlsx)  ·  `Beam_gap` · `Reach_50` · `DeltaK_50` · `Reached_N` · `Beam_cells`

![각 1,000 RF 측정 구간. 무충돌 반복 관측 수와 전체 전자의 전기장 일, 면적당 전자 수 및 전자당 한 주기의 에너지를 비교했습니다.](beam_review/figures/gap.png)

각 1,000 RF 측정 구간. 무충돌 반복 관측 수와 전체 전자의 전기장 일, 면적당 전자 수 및 전자당 한 주기의 에너지를 비교했습니다.

![50 mm에서 첫 상부 출사 이후 단계별 도달률과 도달한 전자의 누적 운동에너지 변화. 이 그림은 충돌과 1T 밖의 왕복을 포함합니다.](beam_review/figures/beam.png)

50 mm에서 첫 상부 출사 이후 단계별 도달률과 도달한 전자의 누적 운동에너지 변화. 이 그림은 충돌과 1T 밖의 왕복을 포함합니다.

## Gap별 결과 요약

[전자 밀도·에너지 환산 온도·쉬스 출구 에너지·흡수 전력·이온화율 및 전자 UID별 반복 횟수·에너지 변화](comparison/README.md). 승인된 모든 조건의 종료 상태와 최종 확보 측정 구간을 정리했습니다.

## 수렴·입자 수지

[Excel 다운로드](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/BRH_20-80mm.xlsx)  ·  `RF_density` · `RF_ratio`

![체적 평균 밀도·입자 수의 진행 이력. 안정화 과도구간 포함.](figures/progress.png)

체적 평균 밀도·입자 수의 진행 이력. 안정화 과도구간 포함.

## 밀도 공간분포

50 mm의 기존 진단 그림을 바로 표시합니다. 가열 최대점을 뜻하는 선택이 아닙니다.

30–80 mm 항목별 상세: [30 mm](30mm/README.md#밀도-공간분포) · [35 mm](35mm/README.md#밀도-공간분포) · [40 mm](40mm/README.md#밀도-공간분포) · [45 mm](45mm/README.md#밀도-공간분포) · [50 mm](50mm/README.md#밀도-공간분포) · [55 mm](55mm/README.md#밀도-공간분포) · [60 mm](60mm/README.md#밀도-공간분포) · [65 mm](65mm/README.md#밀도-공간분포) · [70 mm](70mm/README.md#밀도-공간분포) · [75 mm](75mm/README.md#밀도-공간분포) · [80 mm](80mm/README.md#밀도-공간분포)

20·25 mm는 전자 소멸로 정상 측정이 없습니다. [20 mm 기록](20mm/README.md#밀도-공간분포) · [25 mm 기록](25mm/README.md#밀도-공간분포).

[Excel 다운로드](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/50mm/BRH_50mm.xlsx)  ·  `Density`

![50 mm 표시 예시 · Measurement RF 1352–2351 (1000 RF)](50mm/figures/density.png)

50 mm 표시 예시 · Measurement RF 1352–2351 (1000 RF)

## RF heating

50 mm의 기존 진단 그림을 바로 표시합니다. 가열 최대점을 뜻하는 선택이 아닙니다.

30–80 mm 항목별 상세: [30 mm](30mm/README.md#rf-heating) · [35 mm](35mm/README.md#rf-heating) · [40 mm](40mm/README.md#rf-heating) · [45 mm](45mm/README.md#rf-heating) · [50 mm](50mm/README.md#rf-heating) · [55 mm](55mm/README.md#rf-heating) · [60 mm](60mm/README.md#rf-heating) · [65 mm](65mm/README.md#rf-heating) · [70 mm](70mm/README.md#rf-heating) · [75 mm](75mm/README.md#rf-heating) · [80 mm](80mm/README.md#rf-heating)

20·25 mm는 전자 소멸로 정상 측정이 없습니다. [20 mm 기록](20mm/README.md#rf-heating) · [25 mm 기록](25mm/README.md#rf-heating).

[Excel 다운로드](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/50mm/BRH_50mm.xlsx)  ·  `Heat_e` · `Heat_i` · `Grid`

![50 mm 표시 예시 · Measurement RF 1352–2351 (1000 RF)](50mm/figures/heating.png)

50 mm 표시 예시 · Measurement RF 1352–2351 (1000 RF)

## 전위·전기장

50 mm의 기존 진단 그림을 바로 표시합니다. 가열 최대점을 뜻하는 선택이 아닙니다.

30–80 mm 항목별 상세: [30 mm](30mm/README.md#전위전기장) · [35 mm](35mm/README.md#전위전기장) · [40 mm](40mm/README.md#전위전기장) · [45 mm](45mm/README.md#전위전기장) · [50 mm](50mm/README.md#전위전기장) · [55 mm](55mm/README.md#전위전기장) · [60 mm](60mm/README.md#전위전기장) · [65 mm](65mm/README.md#전위전기장) · [70 mm](70mm/README.md#전위전기장) · [75 mm](75mm/README.md#전위전기장) · [80 mm](80mm/README.md#전위전기장)

20·25 mm는 전자 소멸로 정상 측정이 없습니다. [20 mm 기록](20mm/README.md#전위전기장) · [25 mm 기록](25mm/README.md#전위전기장).

[Excel 다운로드](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/50mm/BRH_50mm.xlsx)  ·  `Potential` · `E_Field` · `Grid`

![50 mm 표시 예시 · Measurement RF 1352–2351 (1000 RF)](50mm/figures/fields.png)

50 mm 표시 예시 · Measurement RF 1352–2351 (1000 RF)

## 평균 에너지·이온화

50 mm의 기존 진단 그림을 바로 표시합니다. 가열 최대점을 뜻하는 선택이 아닙니다.

30–80 mm 항목별 상세: [30 mm](30mm/README.md#평균-에너지이온화) · [35 mm](35mm/README.md#평균-에너지이온화) · [40 mm](40mm/README.md#평균-에너지이온화) · [45 mm](45mm/README.md#평균-에너지이온화) · [50 mm](50mm/README.md#평균-에너지이온화) · [55 mm](55mm/README.md#평균-에너지이온화) · [60 mm](60mm/README.md#평균-에너지이온화) · [65 mm](65mm/README.md#평균-에너지이온화) · [70 mm](70mm/README.md#평균-에너지이온화) · [75 mm](75mm/README.md#평균-에너지이온화) · [80 mm](80mm/README.md#평균-에너지이온화)

20·25 mm는 전자 소멸로 정상 측정이 없습니다. [20 mm 기록](20mm/README.md#평균-에너지이온화) · [25 mm 기록](25mm/README.md#평균-에너지이온화).

[Excel 다운로드](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/50mm/BRH_50mm.xlsx)  ·  `MeanEnergy` · `Ionization` · `Grid`

![50 mm 표시 예시 · Measurement RF 1352–2351 (1000 RF)](50mm/figures/ionization.png)

50 mm 표시 예시 · Measurement RF 1352–2351 (1000 RF)

## 에너지 분포

50 mm의 기존 진단 그림을 바로 표시합니다. 가열 최대점을 뜻하는 선택이 아닙니다.

30–80 mm 항목별 상세: [30 mm](30mm/README.md#에너지-분포) · [35 mm](35mm/README.md#에너지-분포) · [40 mm](40mm/README.md#에너지-분포) · [45 mm](45mm/README.md#에너지-분포) · [50 mm](50mm/README.md#에너지-분포) · [55 mm](55mm/README.md#에너지-분포) · [60 mm](60mm/README.md#에너지-분포) · [65 mm](65mm/README.md#에너지-분포) · [70 mm](70mm/README.md#에너지-분포) · [75 mm](75mm/README.md#에너지-분포) · [80 mm](80mm/README.md#에너지-분포)

20·25 mm는 전자 소멸로 정상 측정이 없습니다. [20 mm 기록](20mm/README.md#에너지-분포) · [25 mm 기록](25mm/README.md#에너지-분포).

[Excel 다운로드](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/50mm/BRH_50mm.xlsx)  ·  `EEPF` · `IonEnergy`

![50 mm 표시 예시 · Last native block RF 2332–2351 only (20 RF); pooled EEDF uses raw new histogram counts; 정규화된 서로 다른 블록 EEPF는 임의로 합치지 않습니다.](50mm/figures/distributions.png)

50 mm 표시 예시 · Last native block RF 2332–2351 only (20 RF); pooled EEDF uses raw new histogram counts; 정규화된 서로 다른 블록 EEPF는 임의로 합치지 않습니다.

## 전극 flux·손실

50 mm의 기존 진단 그림을 바로 표시합니다. 가열 최대점을 뜻하는 선택이 아닙니다.

30–80 mm 항목별 상세: [30 mm](30mm/README.md#전극-flux손실) · [35 mm](35mm/README.md#전극-flux손실) · [40 mm](40mm/README.md#전극-flux손실) · [45 mm](45mm/README.md#전극-flux손실) · [50 mm](50mm/README.md#전극-flux손실) · [55 mm](55mm/README.md#전극-flux손실) · [60 mm](60mm/README.md#전극-flux손실) · [65 mm](65mm/README.md#전극-flux손실) · [70 mm](70mm/README.md#전극-flux손실) · [75 mm](75mm/README.md#전극-flux손실) · [80 mm](80mm/README.md#전극-flux손실)

20·25 mm는 전자 소멸로 정상 측정이 없습니다. [20 mm 기록](20mm/README.md#전극-flux손실) · [25 mm 기록](25mm/README.md#전극-flux손실).

[Excel 다운로드](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/50mm/BRH_50mm.xlsx)  ·  `WallFlux`

![50 mm 표시 예시 · Measurement RF 1352–2351 (1000 RF)](50mm/figures/walls.png)

50 mm 표시 예시 · Measurement RF 1352–2351 (1000 RF)

## 전력 전달·손실

50 mm의 기존 진단 그림을 바로 표시합니다. 가열 최대점을 뜻하는 선택이 아닙니다.

30–80 mm 항목별 상세: [30 mm](30mm/README.md#전력-전달손실) · [35 mm](35mm/README.md#전력-전달손실) · [40 mm](40mm/README.md#전력-전달손실) · [45 mm](45mm/README.md#전력-전달손실) · [50 mm](50mm/README.md#전력-전달손실) · [55 mm](55mm/README.md#전력-전달손실) · [60 mm](60mm/README.md#전력-전달손실) · [65 mm](65mm/README.md#전력-전달손실) · [70 mm](70mm/README.md#전력-전달손실) · [75 mm](75mm/README.md#전력-전달손실) · [80 mm](80mm/README.md#전력-전달손실)

20·25 mm는 전자 소멸로 정상 측정이 없습니다. [20 mm 기록](20mm/README.md#전력-전달손실) · [25 mm 기록](25mm/README.md#전력-전달손실).

[Excel 다운로드](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/50mm/BRH_50mm.xlsx)  ·  `Power`

![50 mm 표시 예시 · Measurement RF 1352–2351 (1000 RF); 이산 field work와 벽 운동에너지 유출. 전체 전력 폐합은 아닙니다.](50mm/figures/power.png)

50 mm 표시 예시 · Measurement RF 1352–2351 (1000 RF); 이산 field work와 벽 운동에너지 유출. 전체 전력 폐합은 아닙니다.

## BRH 왕복·위상·에너지 진단

50 mm의 기존 왕복·반복 위상·궤적 그림을 표시합니다. 충돌을 포함한 기본 후보 진단이며 무충돌 보조 분석과 구분합니다.

30–80 mm 항목별 상세: [30 mm](30mm/README.md#brh-왕복위상에너지-진단) · [35 mm](35mm/README.md#brh-왕복위상에너지-진단) · [40 mm](40mm/README.md#brh-왕복위상에너지-진단) · [45 mm](45mm/README.md#brh-왕복위상에너지-진단) · [50 mm](50mm/README.md#brh-왕복위상에너지-진단) · [55 mm](55mm/README.md#brh-왕복위상에너지-진단) · [60 mm](60mm/README.md#brh-왕복위상에너지-진단) · [65 mm](65mm/README.md#brh-왕복위상에너지-진단) · [70 mm](70mm/README.md#brh-왕복위상에너지-진단) · [75 mm](75mm/README.md#brh-왕복위상에너지-진단) · [80 mm](80mm/README.md#brh-왕복위상에너지-진단)

20·25 mm는 전자 소멸로 정상 측정이 없습니다. [20 mm 기록](20mm/README.md#brh-왕복위상에너지-진단) · [25 mm 기록](25mm/README.md#brh-왕복위상에너지-진단).

[Excel 다운로드](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/50mm/BRH_50mm.xlsx)  ·  `FlightHist` · `PhasePair` · `FlightWork` · `GroupWork` · `TurnPair` · `Streak` · `Path_x` · `Path_K` · `Path_W`

![50 mm 표시 예시 · RF 1352–2351 (1000 RF); exploratory diagnostics; 에너지 부호와 독립적으로 정한 반복 위상 후보. 충돌/경계 검출 조건은 METHOD 참조.](50mm/figures/brh_returns.png)

50 mm 표시 예시 · RF 1352–2351 (1000 RF); exploratory diagnostics; 에너지 부호와 독립적으로 정한 반복 위상 후보. 충돌/경계 검출 조건은 METHOD 참조.

![50 mm 표시 예시 · RF 1352–2351 (1000 RF); exploratory diagnostics; 실제 전기장 회전 시각의 위상 재현성과 연속 왕복 횟수. 기준면 재도착 위상과 구분합니다.](50mm/figures/phase_persistence.png)

50 mm 표시 예시 · RF 1352–2351 (1000 RF); exploratory diagnostics; 실제 전기장 회전 시각의 위상 재현성과 연속 왕복 횟수. 기준면 재도착 위상과 구분합니다.

![50 mm 표시 예시 · 첫 측정 블록의 처음5RF, 해시 추출 UID 중 기록이 긴 최대12개 궤적 예시. 집단 전체의 BRH 증거로 단독 사용하지 않습니다.](50mm/figures/trajectories.png)

50 mm 표시 예시 · 첫 측정 블록의 처음5RF, 해시 추출 UID 중 기록이 긴 최대12개 궤적 예시. 집단 전체의 BRH 증거로 단독 사용하지 않습니다.

## 기본1T 반복 후보·EEDF의 gap 비교

600RF 배경 안정화 뒤 수집한 측정 구간만 비교하며, 별도20RF pilot은 제외합니다. 단일gap이나 통계 중단 기준 전 자료만으로 BRH를 확정하지 않습니다. error bar는20/40RF 블록 불확실도 지표이며, 막대가 없는 점은 아직 블록 추정이 없습니다.

[Excel 다운로드](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/BRH_20-80mm.xlsx)  ·  `Candidate` · `CandidateWork` · `CenterEEPF` · `CenterEx`

![검출 왕복 사건 중 기본1T 후보의 비율과 signed field work. 전체 전자의 BRH 밀도 분율이 아닙니다. 검은×는 전체 검출 왕복의 평균입니다.](figures/brh_gap_compare.png)

검출 왕복 사건 중 기본1T 후보의 비율과 signed field work. 전체 전자의 BRH 밀도 분율이 아닙니다. 검은×는 전체 검출 왕복의 평균입니다.

![각gap의 실제 측정 RF를 범례에 표시했습니다. 중앙10%, E<500eV로 정규화한 원시 counts 기반 비교입니다.](figures/eepf_gap_compare.png)

각gap의 실제 측정 RF를 범례에 표시했습니다. 중앙10%, E<500eV로 정규화한 원시 counts 기반 비교입니다.

| Gap mm | 상태 | 측정 RF | 왕복 / 1T후보 | 후보 UID | 후보 % | 후보 field work eV/왕복 |
|---:|---|---|---:|---:|---:|---:|
| 30 | measurement_limit_reached | 1852–2851 (1000RF) | 32281 / 395 | 352 | 1.224 | 5.052 |
| 35 | measurement_limit_reached | 1701–2700 (1000RF) | 97148 / 353 | 332 | 0.363 | 6.901 |
| 40 | measurement_limit_reached | 603–1602 (1000RF) | 212801 / 488 | 455 | 0.229 | 4.257 |
| 45 | measurement_limit_reached | 1101–2100 (1000RF) | 209753 / 397 | 377 | 0.189 | 2.119 |
| 50 | measurement_limit_reached | 1352–2351 (1000RF) | 200379 / 323 | 305 | 0.161 | 2.075 |
| 55 | measurement_limit_reached | 1452–2451 (1000RF) | 181297 / 155 | 146 | 0.085 | 1.273 |
| 60 | measurement_limit_reached | 1752–2751 (1000RF) | 168729 / 33 | 33 | 0.020 | 4.494 |
| 65 | measurement_limit_reached | 1801–2800 (1000RF) | 155793 / 9 | 9 | 0.006 | 2.015 |
| 70 | measurement_limit_reached | 2052–3051 (1000RF) | 145221 / 1 | 1 | 0.001 | 6.405 |
| 75 | measurement_limit_reached | 1801–2800 (1000RF) | 135918 / 1 | 1 | 0.001 | -4.764 |
| 80 | measurement_limit_reached | 2201–3200 (1000RF) | 130133 / 0 | 0 | 0.000 | — |


## 무충돌 연속 왕복과 순가열

전체 승인 gap 종료 후 원자료 재검토. 무충돌 약1RF 왕복이 관측상 연속2회 이상인 구간 수 최대는 50 mm입니다. 이 관측 수와 전체 전자 순전력·선택된 왕복의 signed 일을 구분하며 BRH 가열 peak는 미확정입니다. [정의·표·원자료·한계](collisionfree_review/README.md).

[Excel 다운로드](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/BRH_20-80mm.xlsx)  ·  `FreeRuns` · `FreeWork` · `RF_windows`

[정의·표·원자료·한계](collisionfree_review/README.md)

![전체 승인 gap 종료 후 원자료 재검토. 무충돌 약1RF 왕복이 관측상 연속2회 이상인 구간 수 최대는 50 mm입니다. 이 관측 수와 전체 전자 순전력·선택된 왕복의 signed 일을 구분하며 BRH 가열 peak는 미확정입니다.](collisionfree_review/collisionfree_gap_review.png)

전체 승인 gap 종료 후 원자료 재검토. 무충돌 약1RF 왕복이 관측상 연속2회 이상인 구간 수 최대는 50 mm입니다. 이 관측 수와 전체 전자 순전력·선택된 왕복의 signed 일을 구분하며 BRH 가열 peak는 미확정입니다.

## 읽는 기준

- 위상 그림의 가로축은 RF 위상 t/T, 세로축은 위치 x입니다. 전극 방향은 위 조건표를 따릅니다. 위상 0은 cos 인가 전압의 양의 최댓값입니다.
- Heating은 위상 평균 j × 위상 평균 E입니다. 양수는 전기장에서 입자로, 음수는 반대 방향의 전달입니다. 순간 jE의 평균·온도 상승률과 구분합니다.
- 통계 중단 기준은 전체 물리·격자 오차나 모든 픽셀의 오차를 보증하지 않습니다. 소멸·미완료·짧은 진단을 정상 방전 측정과 구분합니다.
- 전력 표시는 W/m² 또는 W/m³입니다. 실제 전극 면적·회로 없이 발생기 총 W와 동일시하지 않습니다.

## 파일과 재시작

| 자료 | 다운로드 | 크기 |
|---|---|---:|
| 간극 비교·빔 분석 데이터 · Excel (.xlsx) | [BRH_20-80mm.xlsx](BRH_20-80mm.xlsx) | 4.11 MiB |
| BRH 연구 결과 보고서 PDF | [BRH_report.pdf](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/research_report/BRH_report.pdf) | 1.85 MiB |
| 편집용 Word 결과 보고서 | [BRH_report.docx](research_report/BRH_report.docx) | 1.39 MiB |
| BRH 결과 보고서와 분석표 20개·그림·코드 | [BRH_materials.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/research_report/BRH_materials.zip) | 5.19 MiB |
| BRH 전자 에너지 및 왕복 분석 PDF | [BRH_gap20-80_beam.pdf](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/beam_review/BRH_gap20-80_beam.pdf) | 1.18 MiB |
| BRH 물리 분석과 그림·CSV·재현 스크립트 | [BRH_gap20-80_analysis.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/beam_review/BRH_gap20-80_analysis.zip) | 1.74 MiB |
| 조건별 진행 요약 CSV | [summary.csv](summary.csv) | 2.9 KiB |
| 공통 설정 | [config.json](config.json) | 10.7 KiB |
| 수렴·중단 기준 | [criteria.json](criteria.json) | 2.3 KiB |
| 수동 진단·재시작 검증 | [diagnostics_validated.json](diagnostics_validated.json) | 1.3 KiB |
| 측정 제어·통합·압축·상한 중단 실행 검증 | [measurement_engine_validated.json](measurement_engine_validated.json) | 1.5 KiB |
| 새 gap에서 진단 비간섭·수치 안정성 확인 | [new_gap_validation.json](new_gap_validation.json) | 1.5 KiB |
| 클라우드 복원·재개 이력 | [recovery_manifest.json](recovery_manifest.json) | 6.7 KiB |
| 현재 체크포인트 재시작 연속성 검증 | [recovery_validated.json](recovery_validated.json) | 2.0 KiB |
| 복원 누적 자료·새 측정 합산 검증 | [recovery_pool_validated.json](recovery_pool_validated.json) | 529 B |
| gap별 BRH 사건·에너지·불확실도 요약 CSV | [brh_gap_summary.csv](brh_gap_summary.csv) | 1.8 KiB |
| 실행 소스·진단·설정·원본40mm 기준 입자 | [261124_BRH_source.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/261124_BRH_source.zip) | 2.87 MiB |
| 무충돌 보조 분석 README.md | [README.md](collisionfree_review/README.md) | 3.9 KiB |
| 무충돌 보조 분석 collisionfree_gap_summary.csv | [collisionfree_gap_summary.csv](collisionfree_review/collisionfree_gap_summary.csv) | 3.5 KiB |
| 무충돌 보조 분석 analysis_provenance.json | [analysis_provenance.json](collisionfree_review/analysis_provenance.json) | 10.2 KiB |
| 무충돌 보조 분석 collisionfree_gap_review.png | [collisionfree_gap_review.png](collisionfree_review/collisionfree_gap_review.png) | 115.7 KiB |
| 무충돌 보조 분석 review_collisionfree.py | [review_collisionfree.py](collisionfree_review/review_collisionfree.py) | 15.7 KiB |
| 무충돌 보조 분석 30mm_collisionfree_returns.csv.gz | [30mm_collisionfree_returns.csv.gz](collisionfree_review/30mm_collisionfree_returns.csv.gz) | 8.2 KiB |
| 무충돌 보조 분석 35mm_collisionfree_returns.csv.gz | [35mm_collisionfree_returns.csv.gz](collisionfree_review/35mm_collisionfree_returns.csv.gz) | 2.0 KiB |
| 무충돌 보조 분석 40mm_collisionfree_returns.csv.gz | [40mm_collisionfree_returns.csv.gz](collisionfree_review/40mm_collisionfree_returns.csv.gz) | 40.7 KiB |
| 무충돌 보조 분석 45mm_collisionfree_returns.csv.gz | [45mm_collisionfree_returns.csv.gz](collisionfree_review/45mm_collisionfree_returns.csv.gz) | 103.3 KiB |
| 무충돌 보조 분석 50mm_collisionfree_returns.csv.gz | [50mm_collisionfree_returns.csv.gz](collisionfree_review/50mm_collisionfree_returns.csv.gz) | 152.5 KiB |
| 무충돌 보조 분석 55mm_collisionfree_returns.csv.gz | [55mm_collisionfree_returns.csv.gz](collisionfree_review/55mm_collisionfree_returns.csv.gz) | 105.8 KiB |
| 무충돌 보조 분석 60mm_collisionfree_returns.csv.gz | [60mm_collisionfree_returns.csv.gz](collisionfree_review/60mm_collisionfree_returns.csv.gz) | 44.0 KiB |
| 무충돌 보조 분석 65mm_collisionfree_returns.csv.gz | [65mm_collisionfree_returns.csv.gz](collisionfree_review/65mm_collisionfree_returns.csv.gz) | 11.1 KiB |
| 무충돌 보조 분석 70mm_collisionfree_returns.csv.gz | [70mm_collisionfree_returns.csv.gz](collisionfree_review/70mm_collisionfree_returns.csv.gz) | 2.6 KiB |
| 무충돌 보조 분석 75mm_collisionfree_returns.csv.gz | [75mm_collisionfree_returns.csv.gz](collisionfree_review/75mm_collisionfree_returns.csv.gz) | 525 B |
| 무충돌 보조 분석 80mm_collisionfree_returns.csv.gz | [80mm_collisionfree_returns.csv.gz](collisionfree_review/80mm_collisionfree_returns.csv.gz) | 221 B |

[전체 파일 목록·SHA256](files.json)
