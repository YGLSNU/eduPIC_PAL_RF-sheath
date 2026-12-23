# BRH · gap 80 mm · 250 V

[연구 목록](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath) · [실행 요약](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/blob/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/README.md) · [원자료](#파일과-재시작)

**측정 상한 · 미충족**　Ar 20 mTorr · 350 K · 13.56 MHz · 상부 RF 250 V peak · 하부 접지
　· 실행일 2026-11-23 (KST) · 기존 측정 재사용

Measurement RF 2201–3200 (1000 RF); pre-resume aggregate restored; uncertainty assessed separately after resume

**[그래프별 복사 · Excel 다운로드용 보고서](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/main/reports/eduPIC-report.zip)**　ZIP을 풀고 `eduPIC.html`을 열어 주세요.

[BRH 진단·판정 기준](../METHOD.md) · [이번 세부 gap 스캔](../README.md) · [원래 실행·원자료](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/blob/results/20mTorr-topRF/results/261123_BRH_gap25-120/80mm/README.md)

## BRH 왕복·위상·에너지 진단

검출된 상부 기준 왕복 130133개, 고유 UID 18226개. 위상 반복 후보 0개(고유 UID 0개). 검출 왕복 중 후보 비율 0.000%. 전체 전자의 BRH 밀도 분율이 아닙니다. 탐색 진단. 반복 위상와 signed work를 gap 간 비교하고 격자·seed·정의 민감도를 확인하기 전 BRH 확정으로 해석하지 않습니다.

[Excel 다운로드](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/80mm/BRH_80mm.xlsx)  ·  `FlightHist` · `PhasePair` · `FlightWork` · `GroupWork` · `TurnPair` · `Streak` · `Path_x` · `Path_K` · `Path_W`

![BRH 왕복·위상·에너지 진단](figures/brh_returns.png)

RF 2201–3200 (1000 RF); exploratory diagnostics; 에너지 부호와 독립적으로 정한 반복 위상 후보. 충돌/경계 검출 조건은 METHOD 참조.

![BRH 왕복·위상·에너지 진단](figures/phase_persistence.png)

RF 2201–3200 (1000 RF); exploratory diagnostics; 실제 전기장 회전 시각의 위상 재현성과 연속 왕복 횟수. 기준면 재도착 위상과 구분합니다.

![BRH 왕복·위상·에너지 진단](figures/trajectories.png)

첫 측정 블록의 처음5RF, 해시 추출 UID 중 기록이 긴 최대12개 궤적 예시. 집단 전체의 BRH 증거로 단독 사용하지 않습니다.

## 핵심 수치

| 항목 | 값 |
|---|---:|
| 저장 체크포인트 | RF 3200 |
| 정상 측정 누적 | 1000 RF |
| 현재 단계 | measurement |
| 진행 상태 갱신 | 2026-11-26T23:04:51.894355+09:00 |

<details>
<summary>방전과 전자 분포</summary>

## 밀도 공간분포

[Excel 다운로드](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/80mm/BRH_80mm.xlsx)  ·  `Density`

![밀도 공간분포](figures/density.png)

Measurement RF 2201–3200 (1000 RF); pre-resume aggregate restored; uncertainty assessed separately after resume

## RF heating

[Excel 다운로드](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/80mm/BRH_80mm.xlsx)  ·  `Heat_e` · `Heat_i` · `Grid`

![RF heating](figures/heating.png)

Measurement RF 2201–3200 (1000 RF); pre-resume aggregate restored; uncertainty assessed separately after resume

## 전위·전기장

[Excel 다운로드](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/80mm/BRH_80mm.xlsx)  ·  `Potential` · `E_Field` · `Grid`

![전위·전기장](figures/fields.png)

Measurement RF 2201–3200 (1000 RF); pre-resume aggregate restored; uncertainty assessed separately after resume

## 평균 에너지·이온화

[Excel 다운로드](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/80mm/BRH_80mm.xlsx)  ·  `MeanEnergy` · `Ionization` · `Grid`

![평균 에너지·이온화](figures/ionization.png)

Measurement RF 2201–3200 (1000 RF); pre-resume aggregate restored; uncertainty assessed separately after resume

## 에너지 분포

[Excel 다운로드](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/80mm/BRH_80mm.xlsx)  ·  `EEPF` · `IonEnergy`

![에너지 분포](figures/distributions.png)

Last native block RF 3181–3200 only (20 RF); pooled EEDF uses raw new histogram counts; 정규화된 서로 다른 블록 EEPF는 임의로 합치지 않습니다.

## 위치별 EEPF·Ex 및 위상별 EEDF

[Excel 다운로드](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/80mm/BRH_80mm.xlsx)  ·  `EEPF_x` · `Axial_x` · `EnergyBins` · `EEDF_log` · `EEDF_linear`

![위치별 EEPF·Ex 및 위상별 EEDF](figures/eepf_positions.png)

RF 2201–3200 (1000 RF); exploratory diagnostics; 전체 E와 Ex를 구분합니다. 각 위치에서 E<500eV 사건으로 정규화.

![위치별 EEPF·Ex 및 위상별 EEDF](figures/phase_eedf.png)

RF 2201–3200 (1000 RF); exploratory diagnostics; 중앙10%의 위상별 EEDF.

## 순간 전기장 일 지도

[Excel 다운로드](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/80mm/BRH_80mm.xlsx)  ·  `KickWork`

![순간 전기장 일 지도](figures/instantaneous_work.png)

RF 2201–3200 (1000 RF); exploratory diagnostics; 순간 kick 에너지의 평균. 표준 heating의 <j>×<E>와 다릅니다.


</details>

<details>
<summary>수렴과 전력·입자 수지</summary>

## 수렴·입자 수지

[Excel 다운로드](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/80mm/BRH_80mm.xlsx)  ·  `Particles` · `MeanDensity`

![수렴·입자 수지](figures/convergence.png)

저장된 이력 RF1–3200. 체적 평균은 입자 수에서 계산한 값이며 공간분포와 다릅니다.

## 전극 flux·손실

[Excel 다운로드](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/80mm/BRH_80mm.xlsx)  ·  `WallFlux`

![전극 flux·손실](figures/walls.png)

Measurement RF 2201–3200 (1000 RF); pre-resume aggregate restored; uncertainty assessed separately after resume

## 전력 전달·손실

[Excel 다운로드](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/80mm/BRH_80mm.xlsx)  ·  `Power`

![전력 전달·손실](figures/power.png)

Measurement RF 2201–3200 (1000 RF); pre-resume aggregate restored; uncertainty assessed separately after resume; 이산 field work와 벽 운동에너지 유출. 전체 전력 폐합은 아닙니다.


</details>

<details>
<summary>실행 조건 · 수치 기준 · 출처</summary>

| 항목 | 값 |
|---|---|
| 기체 / 압력 / 온도 | Ar / 20 mTorr / 350 K |
| 인가 파형 / 주파수 | 정현파 / 13.56 MHz |
| 전압 / gap | 250 V peak / 80 mm |
| 전극 연결 | 상부 x=L RF / 하부 x=0 접지 |
| 면적 / 형상 | 1D3V 동일 면적 평판, 환산 면적 1 cm²; 실제 지름·측벽 제외 |
| 표면 / 충돌 모델 | 흡수 벽, SEE·물질 반사 없음; ground-state Ar optical-depth MCC (탄성·여기·이온화); binary Coulomb 충돌 없음 |
| 격자 / 시간간격 / 입자 가중치 | 1281점 / RF당 8000 전자 step / 112000 |
| 코드 | 40mm 기준 C/eduPIC.cc 계열을 C++11로 컴파일; 8k step/RF, 동일 optical-depth MCC, 수동 BRH 입자 진단 |
| 소스 이력 | control SHA256 734ca36277917791d6e48860de1d6b084194a8649fec382170da8f2fd26412a1; 진단 소스·헤더 SHA는 검증 기록/ZIP 참조 |
| 초기·재시작 상태 | 40mm·250V RF2001 저장 입자에서 분포 재표본·x 변환·시간 stagger 변환. gap별 초기 물리 밀도와 가중치 고정. 과도구간은 정상 측정에서 제외. |
| 측정 구간 | Measurement RF 2201–3200 (1000 RF); pre-resume aggregate restored; uncertainty assessed separately after resume |

**[80 mm 그래프 데이터 다운로드 (.xlsx)](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/80mm/BRH_80mm.xlsx)** · [파일 목록과 사용법](../origin/README.md)

기존 동일 조건 실행을 재사용합니다. 새 독립 seed 반복 계산이 아닙니다. Measurement cap reached; background/BRH criteria not all satisfied. Retain checkpoint for extension. GitHub의 입자·UID·MCC optical depth·RNG 상태와 누적 원시 counts를 복원했습니다. 이전 개별 20RF native 행렬은 백업되지 않아 누적 평균/사건 통계는 합치되 블록 불확실도는 재개 후 구간에서 별도 평가합니다. 검출된 상부 기준 왕복 130133개, 고유 UID 18226개. 위상 반복 후보 0개(고유 UID 0개). 검출 왕복 중 후보 비율 0.000%. 전체 전자의 BRH 밀도 분율이 아닙니다. 탐색 진단. 반복 위상와 signed work를 gap 간 비교하고 격자·seed·정의 민감도를 확인하기 전 BRH 확정으로 해석하지 않습니다.

보고서 갱신 2026-12-21T15:30:04+09:00

## 자료 범위

| 진단 | 제공 상태 | 저장·해석 범위 |
|---|---|---|
| 수렴·입자 수지 | 자료 있음 | 실제 저장된 RF 구간; 아래 그림 설명 참조 |
| 밀도 공간분포 | 자료 있음 | 실제 저장된 RF 구간; 아래 그림 설명 참조 |
| RF heating | 자료 있음 | 실제 저장된 RF 구간; 아래 그림 설명 참조 |
| 전위·전기장 | 자료 있음 | 실제 저장된 RF 구간; 아래 그림 설명 참조 |
| 평균 에너지·이온화 | 자료 있음 | 실제 저장된 RF 구간; 아래 그림 설명 참조 |
| 에너지 분포 | 자료 있음 | 실제 저장된 RF 구간; 아래 그림 설명 참조 |
| 전극 flux·손실 | 자료 있음 | 실제 저장된 RF 구간; 아래 그림 설명 참조 |
| 전력 전달·손실 | 자료 있음 | 실제 저장된 RF 구간; 아래 그림 설명 참조 |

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
| 80 mm 그래프 데이터 · Excel (.xlsx) | [BRH_80mm.xlsx](BRH_80mm.xlsx) | 18.32 MiB |
| 저장된 실행 상태·실제 RF·종료 사유 | [status.json](status.json) | 14.1 KiB |
| 표준 진단 원시 수치·이력: Measurement RF 2201–3200 (1000 RF); pre-resume aggregate restored; uncertainty assessed separately after resume | [261123_80mm_core.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/80mm/261123_80mm_core.zip) | 15.02 MiB |
| 입자 수 이력 CSV | [history.csv](history.csv) | 58.3 KiB |
| 재시작 입자·동반 상태 (저장 RF 3200; 보고서의 최신 RF와 다를 수 있음) | [261123_80mm_restart.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/80mm/261123_80mm_restart.zip) | 12.67 MiB |
| 재시작 파일 provenance | [restart_manifest.json](restart_manifest.json) | 188 B |
| BRH 사건·원시 energy counts·probe·일 지도 (1/4; 분할 시 모두 받기) | [261123_80mm_BRH_data_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/80mm/261123_80mm_BRH_data_p01.zip) | 44.48 MiB |
| BRH 사건·원시 energy counts·probe·일 지도 (2/4; 분할 시 모두 받기) | [261123_80mm_BRH_data_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/80mm/261123_80mm_BRH_data_p02.zip) | 48.00 MiB |
| BRH 사건·원시 energy counts·probe·일 지도 (3/4; 분할 시 모두 받기) | [261123_80mm_BRH_data_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/80mm/261123_80mm_BRH_data_p03.zip) | 41.68 MiB |
| BRH 사건·원시 energy counts·probe·일 지도 (4/4; 분할 시 모두 받기) | [261123_80mm_BRH_data_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/80mm/261123_80mm_BRH_data_p04.zip) | 33.97 MiB |
| BRH 수치·표본 수·해석 범위 | [measurement_summary.json](measurement_summary.json) | 12.6 KiB |
| 위치별 EEPF CSV (raw count 포함) | [position_eepf.csv](data/position_eepf.csv) | 294.2 KiB |

[전체 파일 목록·SHA256](files.json)

</details>
