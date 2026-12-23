# BRH · 60 MHz · 10–20 mm · 1 mm 간격

[연구 목록](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath) · [간극별 결과](#조건별-결과) · [원자료](#파일과-재시작)

**계산 중**　Ar 20 mTorr · 350 K · 60 MHz · 상부 RF 250 V peak · 하부 접지
　· 실행일 2026-12-22 (KST)

계획 11개 중 8개 조건의 종료 기록입니다. 이전 실행에서 10, 15, 20 mm 기록을 가져왔습니다. 이번 실행에서 11, 12, 14, 16, 19 mm 계산을 마쳤습니다. 남은 간극은 13, 17, 18 mm입니다. 지금까지 배경 기준을 통과한 자료에서 무충돌 연속 왕복 빈도는 14 mm에서 가장 높습니다. 소멸한 방전은 결측으로 표시합니다. 탐색을 마쳐도 순가열 최대점을 확정할 수 없습니다.

**[그래프별 복사 · Excel 다운로드용 보고서](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/main/reports/eduPIC-report.zip)**　ZIP을 풀고 `eduPIC.html`을 열어 주세요.

[물리 분석](research_report/README.md) · [빔·왕복](beam_review/README.md) · [간극 비교](comparison/README.md) · [측정 기준](METHOD.md)

## 무충돌 연속 왕복과 전자 가열

기존 13.56 MHz 결과와 같은 방식으로 약 1 RF의 무충돌 연속 왕복 구간을 셉니다. 선정된 간극을 모두 측정하고 1,000 RF당 구간 수로 비교합니다. 순가열 최대점은 별도 검증이 필요합니다.

[무충돌 구간 수와 전력](collisionfree_review/README.md)

![무충돌 연속 왕복과 전자 가열](collisionfree_review/collisionfree_gap_review.png)

배경 통계 기준을 충족한 측정만 표시했습니다. 구간 수는 추적 표본에서 측정한 빈도이며 가열 전자 분율과 구분합니다.

## 조건별 결과

| Gap mm | 상태 | 종료 RF | 측정 RF | 평균 전자 밀도 m⁻³ | 보고서 |
|---:|---|---:|---:|---:|---|
| 10 | 전자 소멸 | 106 | 0 | — | [그림·다운로드](10mm/README.md) |
| 11 | 전자 소멸 | 472 | 0 | — | [그림·다운로드](11mm/README.md) |
| 12 | 탐색 완료 | 3020 | 120 | 2.032e+15 | [그림·다운로드](12mm/README.md) |
| 14 | 탐색 완료 | 682 | 80 | 2.469e+16 | [그림·다운로드](14mm/README.md) |
| 15 | 통계 기준 충족 | 3120 | 220 | 2.591e+16 | [그림·다운로드](15mm/README.md) |
| 16 | 탐색 완료 | 1300 | 100 | 2.519e+16 | [그림·다운로드](16mm/README.md) |
| 19 | 탐색 완료 | 682 | 80 | 2.615e+16 | [그림·다운로드](19mm/README.md) |
| 20 | 통계 기준 충족 | 3371 | 220 | 2.692e+16 | [그림·다운로드](20mm/README.md) |

<details>
<summary>방전과 전자 분포</summary>

## 밀도 공간분포

gap별 상세 보고서의 실제 측정 구간을 따릅니다. 아직 미측정인 조건은 사유를 표시합니다.

[조건별 결과에서 간극 선택](#조건별-결과) · [10 mm](10mm/README.md) · [11 mm](11mm/README.md) · [12 mm](12mm/README.md) · [14 mm](14mm/README.md) · [15 mm](15mm/README.md) · [16 mm](16mm/README.md) · [19 mm](19mm/README.md) · [20 mm](20mm/README.md)

## RF heating

gap별 상세 보고서의 실제 측정 구간을 따릅니다. 아직 미측정인 조건은 사유를 표시합니다.

[조건별 결과에서 간극 선택](#조건별-결과) · [10 mm](10mm/README.md) · [11 mm](11mm/README.md) · [12 mm](12mm/README.md) · [14 mm](14mm/README.md) · [15 mm](15mm/README.md) · [16 mm](16mm/README.md) · [19 mm](19mm/README.md) · [20 mm](20mm/README.md)

## 전위·전기장

gap별 상세 보고서의 실제 측정 구간을 따릅니다. 아직 미측정인 조건은 사유를 표시합니다.

[조건별 결과에서 간극 선택](#조건별-결과) · [10 mm](10mm/README.md) · [11 mm](11mm/README.md) · [12 mm](12mm/README.md) · [14 mm](14mm/README.md) · [15 mm](15mm/README.md) · [16 mm](16mm/README.md) · [19 mm](19mm/README.md) · [20 mm](20mm/README.md)

## 평균 에너지·이온화

gap별 상세 보고서의 실제 측정 구간을 따릅니다. 아직 미측정인 조건은 사유를 표시합니다.

[조건별 결과에서 간극 선택](#조건별-결과) · [10 mm](10mm/README.md) · [11 mm](11mm/README.md) · [12 mm](12mm/README.md) · [14 mm](14mm/README.md) · [15 mm](15mm/README.md) · [16 mm](16mm/README.md) · [19 mm](19mm/README.md) · [20 mm](20mm/README.md)

## 에너지 분포

gap별 상세 보고서의 실제 측정 구간을 따릅니다. 아직 미측정인 조건은 사유를 표시합니다.

[조건별 결과에서 간극 선택](#조건별-결과) · [10 mm](10mm/README.md) · [11 mm](11mm/README.md) · [12 mm](12mm/README.md) · [14 mm](14mm/README.md) · [15 mm](15mm/README.md) · [16 mm](16mm/README.md) · [19 mm](19mm/README.md) · [20 mm](20mm/README.md)


</details>

<details>
<summary>수렴과 전력·입자 수지</summary>

## 수렴·입자 수지

![수렴·입자 수지](figures/progress.png)

체적 평균 밀도·입자 수의 진행 이력. 안정화 과도구간 포함.

## 전극 flux·손실

gap별 상세 보고서의 실제 측정 구간을 따릅니다. 아직 미측정인 조건은 사유를 표시합니다.

[조건별 결과에서 간극 선택](#조건별-결과) · [10 mm](10mm/README.md) · [11 mm](11mm/README.md) · [12 mm](12mm/README.md) · [14 mm](14mm/README.md) · [15 mm](15mm/README.md) · [16 mm](16mm/README.md) · [19 mm](19mm/README.md) · [20 mm](20mm/README.md)

## 전력 전달·손실

gap별 상세 보고서의 실제 측정 구간을 따릅니다. 아직 미측정인 조건은 사유를 표시합니다.

[조건별 결과에서 간극 선택](#조건별-결과) · [10 mm](10mm/README.md) · [11 mm](11mm/README.md) · [12 mm](12mm/README.md) · [14 mm](14mm/README.md) · [15 mm](15mm/README.md) · [16 mm](16mm/README.md) · [19 mm](19mm/README.md) · [20 mm](20mm/README.md)


</details>

<details>
<summary>왕복·에너지 상세 분석</summary>

## Gap별 결과 요약

[전자 밀도·에너지 환산 온도·쉬스 출구 에너지·흡수 전력·이온화율 및 전자 UID별 반복 횟수·에너지 변화](comparison/README.md). 측정이 추가되면 함께 갱신됩니다.

## BRH 왕복·위상·에너지 진단

왕복 진단의 자료·그림·사건 통계는 조건별 상세 보고서에서 제공합니다.

[10 mm](10mm/README.md#brh-왕복위상에너지-진단) · [11 mm](11mm/README.md#brh-왕복위상에너지-진단) · [12 mm](12mm/README.md#brh-왕복위상에너지-진단) · [14 mm](14mm/README.md#brh-왕복위상에너지-진단) · [15 mm](15mm/README.md#brh-왕복위상에너지-진단) · [16 mm](16mm/README.md#brh-왕복위상에너지-진단) · [19 mm](19mm/README.md#brh-왕복위상에너지-진단) · [20 mm](20mm/README.md#brh-왕복위상에너지-진단)

## 기본1T 반복 후보·EEDF의 gap 비교

600RF 배경 안정화 뒤 수집한 측정 구간만 비교하며, 별도20RF pilot은 제외합니다. 단일gap이나 통계 중단 기준 전 자료만으로 BRH를 확정하지 않습니다. error bar는20/40RF 블록 불확실도 지표이며, 막대가 없는 점은 아직 블록 추정이 없습니다.

![기본1T 반복 후보·EEDF의 gap 비교](figures/brh_gap_compare.png)

검출 왕복 사건 중 기본1T 후보의 비율과 signed field work. 전체 전자의 BRH 밀도 분율이 아닙니다. 검은×는 전체 검출 왕복의 평균입니다.

![기본1T 반복 후보·EEDF의 gap 비교](figures/eepf_gap_compare.png)

각gap의 실제 측정 RF를 범례에 표시했습니다. 중앙10%, E<500eV로 정규화한 원시 counts 기반 비교입니다.

| Gap mm | 상태 | 측정 RF | 왕복 / 1T후보 | 후보 UID | 후보 % | 후보 field work eV/왕복 |
|---:|---|---|---:|---:|---:|---:|
| 12 | measurement_complete | 2901–3020 (120RF) | 10046 / 191 | 158 | 1.901 | 2.53 |
| 14 | measurement_complete | 603–682 (80RF) | 60803 / 1365 | 1064 | 2.245 | 2.273 |
| 15 | criteria_met | 2901–3120 (220RF) | 168779 / 3113 | 2392 | 1.844 | 3.584 |
| 16 | measurement_complete | 1201–1300 (100RF) | 69309 / 1022 | 846 | 1.475 | 5.58 |
| 19 | measurement_complete | 603–682 (80RF) | 46294 / 196 | 179 | 0.423 | 11.74 |
| 20 | criteria_met | 3152–3371 (220RF) | 132046 / 450 | 401 | 0.341 | 13.75 |



</details>

<details>
<summary>실행 조건 · 수치 기준 · 출처</summary>

| 항목 | 값 |
|---|---|
| 기체 / 압력 / 온도 | Ar / 20 mTorr / 350 K |
| 인가 파형 / 주파수 | 정현파 / 60 MHz |
| 전압 / gap | 250 V peak / [10, 11, 12, 14, 15, 16, 19, 20] mm |
| 전극 연결 | 상부 x=L RF / 하부 x=0 접지 |
| 면적 / 형상 | 1D3V 동일 면적 평판, 환산 면적 1 cm²; 실제 지름·측벽 제외 |
| 표면 / 충돌 모델 | 흡수 벽, SEE·물질 반사 없음; ground-state Ar optical-depth MCC (탄성·여기·이온화); binary Coulomb 충돌 없음 |
| 격자 / 시간간격 / 입자 가중치 | 10 mm (161), 11 mm (529), 12 mm (577), 14 mm (673), 15 mm (721), 16 mm (769), 19 mm (913), 20 mm (961)점 / RF당 8000 전자 step / 112000 |
| 코드 | 60 MHz BRH · 40mm 기준 C/eduPIC.cc 계열을 C++11로 컴파일; 8k step/RF, 동일 optical-depth MCC, 수동 BRH 입자 진단 |
| 소스 이력 | control SHA256 051d6e833c7c5b08d1ab1ebd42999d427ab8fad776e4eb5145dcc532972826b8; 진단 소스·헤더 SHA는 검증 기록/ZIP 참조 |
| 초기·재시작 상태 | 60 MHz에서 정상화한 인접 간극의 입자 상태를 변환한 뒤 안정화를 다시 확인합니다. 정밀 측정에서는 같은 간극의 탐색 결과를 이어갑니다. 기존 조건의 초기화 방식은 원 보고서에 기록했습니다. |
| 측정 구간 | 새 간극은 안정화 600 RF 이상, 20 RF 블록으로 80–160 RF 탐색 측정. 평균량과 밀도 3%, 가열 지도 8% 기준을 적용합니다. 이전 15·20 mm는 각각 220 RF로 측정했습니다. |



보고서 갱신 2026-12-24T02:01:11+09:00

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
<summary>수치 자료와 체크포인트 (12개)</summary>

| 자료 | 다운로드 | 크기 |
|---|---|---:|
| 조건별 진행 요약 CSV | [summary.csv](summary.csv) | 1.6 KiB |
| 공통 설정 | [config.json](config.json) | 3.2 KiB |
| 수렴·중단 기준 | [criteria.json](criteria.json) | 2.6 KiB |
| 수동 진단·재시작 검증 | [diagnostics_validated.json](diagnostics_validated.json) | 1.3 KiB |
| 새 gap에서 진단 비간섭·수치 안정성 확인 | [new_gap_validation.json](new_gap_validation.json) | 1.4 KiB |
| gap별 BRH 사건·에너지·불확실도 요약 CSV | [brh_gap_summary.csv](brh_gap_summary.csv) | 1.1 KiB |
| 실행 소스·진단·설정·기존 40 mm 기준 입자 | [261222_BRH_source.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261222_BRH_gap10-20_step1_V250/261222_BRH_source.zip) | 2.91 MiB |
| 간극별 무충돌 왕복·전력·전자 밀도 | [collisionfree_gap_summary.csv](collisionfree_review/collisionfree_gap_summary.csv) | 5.4 KiB |
| 완료 조건과 남은 간극 | [scan.json](scan.json) | 12.1 KiB |
| 전자 밀도·에너지·전력·이온화율 | [scan.csv](research_report/scan.csv) | 3.7 KiB |
| 무충돌 왕복 통계 | [gap.csv](beam_review/data/gap.csv) | 2.8 KiB |
| 그래프별 데이터와 좌표 | [plot-data.json](plot-data.json) | 1.20 MiB |

[전체 파일 목록·SHA256](files.json)

</details>
