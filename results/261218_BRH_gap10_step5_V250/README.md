# BRH · 60 MHz · 10·15·20 mm

[연구 목록](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath) · [간극별 결과](#조건별-결과) · [원자료](#파일과-재시작)

**측정 종료**　Ar 20 mTorr · 350 K · 60 MHz · 상부 RF 250 V peak · 하부 접지
　· 실행일 2026-12-18 (KST)

60 MHz, 250 V에서 20 mm까지 종료된 조건을 정리했습니다. 15 mm 이후 20 mm에서 관측값이 처음 낮아져 스캔을 종료했습니다. 첫 측정점이 가장 높은 경계 사례입니다. 전자 소멸은 측정값이 없어 분율과 왕복 수를 비워 둡니다. 측정 상한 종료와 통계 기준 충족은 따로 표시합니다.

**[그래프별 복사 · Excel 다운로드용 보고서](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/main/reports/eduPIC-report.zip)**　ZIP을 풀고 `eduPIC.html`을 열어 주세요.

[물리 분석](research_report/README.md) · [빔·왕복](beam_review/README.md) · [간극 비교](comparison/README.md) · [측정 기준](METHOD.md)

## 무충돌 연속 왕복과 전자 가열

기존 13.56 MHz 결과와 같은 방식으로 약 1 RF의 무충돌 연속 왕복 구간을 셉니다. 첫 감소를 확인한 간극에서 중단합니다. 순가열 최대점은 별도 검증이 필요합니다.

[무충돌 구간 수와 전력](collisionfree_review/README.md)

![무충돌 연속 왕복과 전자 가열](collisionfree_review/collisionfree_gap_review.png)

빈 점은 배경 통계 기준 미충족을 표시합니다. 시간으로 정규화한 추적 구간 수는 전체 전자의 가열 분율과 구분합니다.

## 조건별 결과

| Gap mm | 상태 | 종료 RF | 측정 RF | 평균 전자 밀도 m⁻³ | 보고서 |
|---:|---|---:|---:|---:|---|
| 10 | 전자 소멸 | 106 | 0 | — | [그림·다운로드](10mm/README.md) |
| 15 | 통계 기준 충족 | 3120 | 220 | 2.591e+16 | [그림·다운로드](15mm/README.md) |
| 20 | 통계 기준 충족 | 3371 | 220 | 2.692e+16 | [그림·다운로드](20mm/README.md) |

<details>
<summary>방전과 전자 분포</summary>

## 밀도 공간분포

gap별 상세 보고서의 실제 측정 구간을 따릅니다. 아직 미측정인 조건은 사유를 표시합니다.

[조건별 결과에서 간극 선택](#조건별-결과) · [10 mm](10mm/README.md) · [15 mm](15mm/README.md) · [20 mm](20mm/README.md)

## RF heating

gap별 상세 보고서의 실제 측정 구간을 따릅니다. 아직 미측정인 조건은 사유를 표시합니다.

[조건별 결과에서 간극 선택](#조건별-결과) · [10 mm](10mm/README.md) · [15 mm](15mm/README.md) · [20 mm](20mm/README.md)

## 전위·전기장

gap별 상세 보고서의 실제 측정 구간을 따릅니다. 아직 미측정인 조건은 사유를 표시합니다.

[조건별 결과에서 간극 선택](#조건별-결과) · [10 mm](10mm/README.md) · [15 mm](15mm/README.md) · [20 mm](20mm/README.md)

## 평균 에너지·이온화

gap별 상세 보고서의 실제 측정 구간을 따릅니다. 아직 미측정인 조건은 사유를 표시합니다.

[조건별 결과에서 간극 선택](#조건별-결과) · [10 mm](10mm/README.md) · [15 mm](15mm/README.md) · [20 mm](20mm/README.md)

## 에너지 분포

gap별 상세 보고서의 실제 측정 구간을 따릅니다. 아직 미측정인 조건은 사유를 표시합니다.

[조건별 결과에서 간극 선택](#조건별-결과) · [10 mm](10mm/README.md) · [15 mm](15mm/README.md) · [20 mm](20mm/README.md)


</details>

<details>
<summary>수렴과 전력·입자 수지</summary>

## 수렴·입자 수지

![수렴·입자 수지](figures/progress.png)

체적 평균 밀도·입자 수의 진행 이력. 안정화 과도구간 포함.

## 전극 flux·손실

gap별 상세 보고서의 실제 측정 구간을 따릅니다. 아직 미측정인 조건은 사유를 표시합니다.

[조건별 결과에서 간극 선택](#조건별-결과) · [10 mm](10mm/README.md) · [15 mm](15mm/README.md) · [20 mm](20mm/README.md)

## 전력 전달·손실

gap별 상세 보고서의 실제 측정 구간을 따릅니다. 아직 미측정인 조건은 사유를 표시합니다.

[조건별 결과에서 간극 선택](#조건별-결과) · [10 mm](10mm/README.md) · [15 mm](15mm/README.md) · [20 mm](20mm/README.md)


</details>

<details>
<summary>왕복·에너지 상세 분석</summary>

## Gap별 결과 요약

[전자 밀도·에너지 환산 온도·쉬스 출구 에너지·흡수 전력·이온화율 및 전자 UID별 반복 횟수·에너지 변화](comparison/README.md). 측정이 추가되면 함께 갱신됩니다.

## BRH 왕복·위상·에너지 진단

왕복 진단의 자료·그림·사건 통계는 조건별 상세 보고서에서 제공합니다.

[10 mm](10mm/README.md#brh-왕복위상에너지-진단) · [15 mm](15mm/README.md#brh-왕복위상에너지-진단) · [20 mm](20mm/README.md#brh-왕복위상에너지-진단)

## 기본1T 반복 후보·EEDF의 gap 비교

600RF 배경 안정화 뒤 수집한 측정 구간만 비교하며, 별도20RF pilot은 제외합니다. 단일gap이나 통계 중단 기준 전 자료만으로 BRH를 확정하지 않습니다. error bar는20/40RF 블록 불확실도 지표이며, 막대가 없는 점은 아직 블록 추정이 없습니다.

![기본1T 반복 후보·EEDF의 gap 비교](figures/brh_gap_compare.png)

검출 왕복 사건 중 기본1T 후보의 비율과 signed field work. 전체 전자의 BRH 밀도 분율이 아닙니다. 검은×는 전체 검출 왕복의 평균입니다.

![기본1T 반복 후보·EEDF의 gap 비교](figures/eepf_gap_compare.png)

각gap의 실제 측정 RF를 범례에 표시했습니다. 중앙10%, E<500eV로 정규화한 원시 counts 기반 비교입니다.

| Gap mm | 상태 | 측정 RF | 왕복 / 1T후보 | 후보 UID | 후보 % | 후보 field work eV/왕복 |
|---:|---|---|---:|---:|---:|---:|
| 15 | criteria_met | 2901–3120 (220RF) | 168779 / 3113 | 2392 | 1.844 | 3.584 |
| 20 | criteria_met | 3152–3371 (220RF) | 132046 / 450 | 401 | 0.341 | 13.75 |



</details>

<details>
<summary>실행 조건 · 수치 기준 · 출처</summary>

| 항목 | 값 |
|---|---|
| 기체 / 압력 / 온도 | Ar / 20 mTorr / 350 K |
| 인가 파형 / 주파수 | 정현파 / 60 MHz |
| 전압 / gap | 250 V peak / [10, 15, 20] mm |
| 전극 연결 | 상부 x=L RF / 하부 x=0 접지 |
| 면적 / 형상 | 1D3V 동일 면적 평판, 환산 면적 1 cm²; 실제 지름·측벽 제외 |
| 표면 / 충돌 모델 | 흡수 벽, SEE·물질 반사 없음; ground-state Ar optical-depth MCC (탄성·여기·이온화); binary Coulomb 충돌 없음 |
| 격자 / 시간간격 / 입자 가중치 | 10 mm (161), 15 mm (721), 20 mm (961)점 / RF당 8000 전자 step / 112000 |
| 코드 | 60 MHz BRH · 40mm 기준 C/eduPIC.cc 계열을 C++11로 컴파일; 8k step/RF, 동일 optical-depth MCC, 수동 BRH 입자 진단 |
| 소스 이력 | control SHA256 051d6e833c7c5b08d1ab1ebd42999d427ab8fad776e4eb5145dcc532972826b8; 진단 소스·헤더 SHA는 검증 기록/ZIP 참조 |
| 초기·재시작 상태 | 13.56 MHz의 40 mm·250 V 기준 입자에서 분포 재표본·x 변환·시간 stagger 변환. gap별 초기 물리 밀도와 가중치 고정. 과도구간은 정상 측정에서 제외. |
| 측정 구간 | 안정화: 마지막600RF의 3×200RF 평균 변화<1%, fitted drift<2%. 정상 진단: 최소200RF, 20RF블록. 평균량/밀도3%, heating5% 및 BRH 통계 별도. 상한1000RF에서 미충족은 미수렴으로 표시. |



보고서 갱신 2026-12-22T18:10:53+09:00

## 자료 범위

| 진단 | 제공 상태 | 저장·해석 범위 |
|---|---|---|
| 수렴·입자 수지 | 자료 있음 | 실제 저장된 RF 구간; 아래 그림 설명 참조 |
| 밀도 공간분포 | 부분 자료 | gap별 상세 보고서의 실제 측정 구간을 따릅니다. 아직 미측정인 조건은 사유를 표시합니다. |
| RF heating | 부분 자료 | gap별 상세 보고서의 실제 측정 구간을 따릅니다. 아직 미측정인 조건은 사유를 표시합니다. |
| 전위·전기장 | 부분 자료 | gap별 상세 보고서의 실제 측정 구간을 따릅니다. 아직 미측정인 조건은 사유를 표시합니다. |
| 평균 에너지·이온화 | 부분 자료 | gap별 상세 보고서의 실제 측정 구간을 따릅니다. 아직 미측정인 조건은 사유를 표시합니다. |
| 에너지 분포 | 부분 자료 | gap별 상세 보고서의 실제 측정 구간을 따릅니다. 아직 미측정인 조건은 사유를 표시합니다. |
| 전극 flux·손실 | 부분 자료 | gap별 상세 보고서의 실제 측정 구간을 따릅니다. 아직 미측정인 조건은 사유를 표시합니다. |
| 전력 전달·손실 | 부분 자료 | gap별 상세 보고서의 실제 측정 구간을 따릅니다. 아직 미측정인 조건은 사유를 표시합니다. |

## 읽는 기준

- 위상 그림의 가로축은 RF 위상 t/T, 세로축은 위치 x입니다. 전극 방향은 위 조건표를 따릅니다. 위상 0은 cos 인가 전압의 양의 최댓값입니다.
- Heating은 위상 평균 j × 위상 평균 E입니다. 양수는 전기장에서 입자로, 음수는 반대 방향의 전달입니다. 순간 jE의 평균·온도 상승률과 구분합니다.
- 통계 중단 기준은 전체 물리·격자 오차나 모든 픽셀의 오차를 보증하지 않습니다. 소멸·미완료·짧은 진단을 정상 방전 측정과 구분합니다.
- 전력 표시는 W/m² 또는 W/m³입니다. 실제 전극 면적·회로 없이 발생기 총 W와 동일시하지 않습니다.

</details>

## 파일과 재시작

<details>
<summary>수치 자료와 체크포인트 (11개)</summary>

| 자료 | 다운로드 | 크기 |
|---|---|---:|
| 조건별 진행 요약 CSV | [summary.csv](summary.csv) | 662 B |
| 공통 설정 | [config.json](config.json) | 2.4 KiB |
| 수렴·중단 기준 | [criteria.json](criteria.json) | 2.3 KiB |
| 수동 진단·재시작 검증 | [diagnostics_validated.json](diagnostics_validated.json) | 1.3 KiB |
| 새 gap에서 진단 비간섭·수치 안정성 확인 | [new_gap_validation.json](new_gap_validation.json) | 1.5 KiB |
| gap별 BRH 사건·에너지·불확실도 요약 CSV | [brh_gap_summary.csv](brh_gap_summary.csv) | 509 B |
| 실행 소스·진단·설정·원본40mm 기준 입자 | [261218_BRH_source.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261218_BRH_gap10_step5_V250/261218_BRH_source.zip) | 2.90 MiB |
| 간극별 무충돌 왕복·전력·전자 밀도 | [collisionfree_gap_summary.csv](collisionfree_review/collisionfree_gap_summary.csv) | 2.5 KiB |
| 자동 종료 판정과 조건별 기록 | [scan.json](scan.json) | 3.6 KiB |
| 전자 밀도·에너지·전력·이온화율 | [scan.csv](research_report/scan.csv) | 1.7 KiB |
| 무충돌 왕복 통계 | [gap.csv](beam_review/data/gap.csv) | 1.4 KiB |

[전체 파일 목록·SHA256](files.json)

</details>
