# BRH · gap 11 mm · 250 V

[연구 목록](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath) · [실행 요약](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/blob/results/20mTorr-60MHz-topRF/results/261222_BRH_gap10-20_step1_V250/README.md) · [원자료](#파일과-재시작)

**소멸**　Ar 20 mTorr · 350 K · 60 MHz · 상부 RF 250 V peak · 하부 접지
　· 실행일 2026-12-22 (KST)

RF 472에서 전자가 소멸했습니다. 정상 측정 구간이 없으므로 공진 지표를 산출하지 않았습니다. 아래의 분포와 전력은 소멸 전 과도 상태의 진단입니다.

**[그래프별 복사 · Excel 다운로드용 보고서](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/main/reports/eduPIC-report.zip)**　ZIP을 풀고 `eduPIC.html`을 열어 주세요.

[BRH 진단·판정 기준](../METHOD.md)

## 핵심 수치

| 항목 | 값 |
|---|---:|
| 저장 체크포인트 | RF 472 |
| 정상 측정 누적 | 0 RF |
| 현재 단계 | warmup |
| 안정성 확인 | {"passed": false, "available_RF": 449, "required_RF": 600} |
| 진행 상태 갱신 | 2026-12-23T08:00:50.713662+09:00 |
| 실제 격자 간격 | 20.83 µm |

<details>
<summary>방전과 전자 분포</summary>

## 밀도 공간분포

![밀도 공간분포](figures/density.png)

Warmup RF 400–400 (transient)

## RF heating

![RF heating](figures/heating.png)

Warmup RF 400–400 (transient)

## 전위·전기장

![전위·전기장](figures/fields.png)

Warmup RF 400–400 (transient)

## 평균 에너지·이온화

![평균 에너지·이온화](figures/ionization.png)

Warmup RF 400–400 (transient)

## 에너지 분포

![에너지 분포](figures/distributions.png)

Warmup RF 400–400 (transient); 정규화된 서로 다른 블록 EEPF는 임의로 합치지 않습니다.


</details>

<details>
<summary>수렴과 전력·입자 수지</summary>

## 수렴·입자 수지

![수렴·입자 수지](figures/convergence.png)

저장된 이력 RF1–472. 체적 평균은 입자 수에서 계산한 값이며 공간분포와 다릅니다.

## 전극 flux·손실

![전극 flux·손실](figures/walls.png)

Warmup RF 400–400 (transient)

## 전력 전달·손실

![전력 전달·손실](figures/power.png)

Warmup RF 400–400 (transient); 이산 field work와 벽 운동에너지 유출. 전체 전력 폐합은 아닙니다.


</details>

<details>
<summary>왕복·에너지 상세 분석</summary>

## BRH 왕복·위상·에너지 진단

자료 없음 · 과도 상태의 신호는 마지막 진단 RF에 해당합니다. 왕복 통계와 정상 상태 EEDF는 제외했습니다.


</details>

<details>
<summary>실행 조건 · 수치 기준 · 출처</summary>

| 항목 | 값 |
|---|---|
| 기체 / 압력 / 온도 | Ar / 20 mTorr / 350 K |
| 인가 파형 / 주파수 | 정현파 / 60 MHz |
| 전압 / gap | 250 V peak / 11 mm |
| 전극 연결 | 상부 x=L RF / 하부 x=0 접지 |
| 면적 / 형상 | 1D3V 동일 면적 평판, 환산 면적 1 cm²; 실제 지름·측벽 제외 |
| 표면 / 충돌 모델 | 흡수 벽, SEE·물질 반사 없음; ground-state Ar optical-depth MCC (탄성·여기·이온화); binary Coulomb 충돌 없음 |
| 격자 / 시간간격 / 입자 가중치 | 529점 / RF당 8000 전자 step / 112000 |
| 코드 | 60 MHz BRH · 40mm 기준 C/eduPIC.cc 계열을 C++11로 컴파일; 8k step/RF, 동일 optical-depth MCC, 수동 BRH 입자 진단 |
| 소스 이력 | control SHA256 051d6e833c7c5b08d1ab1ebd42999d427ab8fad776e4eb5145dcc532972826b8; 진단 소스·헤더 SHA는 검증 기록/ZIP 참조 |
| 초기·재시작 상태 | 60 MHz 12 mm RF 3020에서 양쪽 벽 부근을 보존하고 벌크를 변환했습니다. 초기 입자 SHA256 e36d2b483a89d386fd96bcf09512a3a61916129d3b6b276476714cdbc787e6fc. |
| 측정 구간 | Warmup RF 400–400 (transient) |



보고서 갱신 2026-12-23T08:01:01+09:00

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
<summary>수치 자료와 체크포인트 (7개)</summary>

| 자료 | 다운로드 | 크기 |
|---|---|---:|
| 저장된 실행 상태·실제 RF·종료 사유 | [status.json](status.json) | 2.0 KiB |
| 초기 입자 상태와 변환 기록 | [261222_11mm_initial.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261222_BRH_gap10-20_step1_V250/11mm/261222_11mm_initial.zip) | 1.24 MiB |
| 표준 진단 원시 수치·이력: Warmup RF 400–400 (transient) | [261222_11mm_core.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261222_BRH_gap10-20_step1_V250/11mm/261222_11mm_core.zip) | 4.64 MiB |
| 입자 수 이력 CSV | [history.csv](history.csv) | 6.7 KiB |
| 재시작 입자·동반 상태 (저장 RF 472; 보고서의 최신 RF와 다를 수 있음) | [261222_11mm_restart.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261222_BRH_gap10-20_step1_V250/11mm/261222_11mm_restart.zip) | 88.3 KiB |
| 재시작 파일 provenance | [restart_manifest.json](restart_manifest.json) | 189 B |
| 종료 상태와 측정값 | [completed_result.json](completed_result.json) | 290 B |

[전체 파일 목록·SHA256](files.json)

</details>
