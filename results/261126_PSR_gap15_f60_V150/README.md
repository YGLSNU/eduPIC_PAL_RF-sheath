# 261126_PSR_gap15_f60_V150 · PSR·VI harmonics · gap15 mm · 60MHz · 150V

[전체 실행 목록](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath) · [이 조건군](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/tree/results/20mTorr-60MHz-topRF)

**측정 상한·기준 미충족** · 실행일 2026-11-26 (한국 시각) · 변경 조건: **PSR/VI · 15 mm · 60 MHz · 150 V peak** · 보고서 갱신 2026-12-17T17:22:40+09:00

누적 RF 4,022, 측정 1,000 RF. 측정 1,000 RF 상한에서 종료했습니다. 지정한 수렴 조건이 모두 충족되지는 않았습니다. 전자 순전력은 165.624 W/m², 2–64차 복소 평균 전류의 THD는 5.924%입니다. 고조파와 위상별 쉬스 응답은 확인했으며 PSR 발생과 그에 따른 순가열 증가는 미확정입니다.

## 실행 조건

| 항목 | 값 |
|---|---|
| 기체 / 압력 / 온도 | Ar / 20 mTorr / 350 K |
| 인가 파형 / 주파수 | 정현파 / 60 MHz |
| 전압 / gap | 150 V peak / 15 mm |
| 전극 연결 | 상부 x=L RF / 하부 x=0 접지 |
| 면적 / 형상 | 1D3V 동일면적 정전 PIC/MCC; A_sim=1cm², A_eff 미제공; 회로/self-bias/측벽 없음 |
| 표면 / 충돌 모델 | 흡수벽, SEE/재료반사 없음; Ar optical-depth electron MCC, Ar+ elastic MCC; binary Coulomb 없음 |
| 격자 / 시간간격 / 입자 가중치 | 481점 / RF당 4000 전자 step / 56000 |
| 코드 | 독립 C/eduPIC_psr_vi.cc · 원래 Ar PIC/MCC + 보존 전류/전력/적분 쉬스/고조파 진단; 이온 매step 갱신 · RF 3643부터 동일 소스와 옵션으로 재빌드한 실행 파일을 씁니다. 이전과 다른 실행 파일 해시는 아래 재시작 검증 기록에 보존했습니다. |
| 소스 이력 | source SHA256 df8ae1989d58191a70524779fa61e90b28425d93e5078fb510b3f1b9b9c4fd0b; diagnostic header 9dd45770792f8e5149a77dbe2cd3820b63ca5cd7bc8f806e8fd31601a8e28844 |
| 초기·재시작 상태 | Fresh preionized spatially paired uniform electron/ion positions, Maxwellian electron3eV/ion350K; not a breakdown threshold test. Changed-condition transients excluded. |
| 측정 구간 | 누적 RF 1–4022. RF 3022에서 초기 안정성 기준을 충족했습니다. 통계는 RF 3023–4022의 50개 20 RF 블록입니다. 마지막 블록의 공간 분포·EEPF·벽 진단은 RF 4003–4022입니다. 이력에는 안정화 구간도 포함합니다. |

상태와 그래프는 마지막 저장 자료이며 실시간 CPU 실행 화면은 아닙니다.

[PSR 해석과 1–64차 전체 표](PSR_review.md) · [분석·부호·한계·실행 방법](METHOD.md) · [독립 실행 코드](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/tree/simulation/psr-vi/scripts/psr_vi)

## 핵심 수치

| 물리량 | 값 |
|---|---|
| 저장 RF | 4022 |
| 측정 RF | 1000 |
| 단자 전류 정의 | RF→plasma (-x); continuum/path charge deposition + displacement; surface-charge/Ramo cross-check |
| PSR 판정 | 미확정; peak·LC 추정·선택대역 전력은 단독 증거가 아님 |
| 실험 비교 | 데이터 미제공; 전류밀도/정규화만 제공 |

## 자료 범위

| 진단 | 제공 상태 | 저장·해석 범위 |
|---|---|---|
| 수렴·입자 수지 | 자료 있음 | 실제 저장 RF의 입자 수·체적 평균 밀도. 과도구간을 포함합니다. |
| 밀도 공간분포 | 자료 있음 | 실제 저장된 RF 구간; 아래 그림 설명 참조 |
| RF heating | 자료 있음 | 마지막 검증 블록: 순간 jeE를 먼저 계산한 뒤 위상 평균. 음의 기여를 보존하고 쉬스 경계를 표시합니다. |
| 전위·전기장 | 자료 있음 | 실제 저장된 RF 구간; 아래 그림 설명 참조 |
| 평균 에너지·이온화 | 자료 있음 | 실제 저장된 RF 구간; 아래 그림 설명 참조 |
| 에너지 분포 | 자료 있음 | 실제 저장된 RF 구간; 아래 그림 설명 참조 |
| 전극 flux·손실 | 자료 있음 | 실제 저장된 RF 구간; 아래 그림 설명 참조 |
| 전력 전달·손실 | 자료 있음 | 실제 저장된 RF 구간; 아래 그림 설명 참조 |

## 차수별 전류·쉬스·전력 해석

[1–64차 전체 표와 PSR 해석](PSR_review.md) · [CSV](data/orders_current_voltage_power.csv)

상부 RF 전극에서 플라즈마로 흐르는 전류밀도가 양입니다. 복소 평균한 전류밀도의 기본파 진폭은 **123.322 A/m²**, 3차는 **6.100 A/m²**, 7차는 **2.453 A/m²**입니다. 2차는 0.0332 A/m²이고 변동 지표는 0.0175 A/m²입니다. 단자 전류에서 개별적으로 식별된 짝수차는 없습니다. 잡음 아래의 성분까지 0으로 두지 않았습니다.

각 블록에서 구한 2차 전압 진폭의 평균은 상부 쉬스 7.919 V, 하부 쉬스 7.918 V입니다. 두 전압의 최단 위상차는 평균 179.933°이고, 두 복소 전압을 더한 뒤 크기를 구하면 평균 0.0160 V만 남습니다. 각 쉬스는 짝수차에 응답하지만 두 전압이 거의 반대 위상으로 상쇄됩니다. 상부·벌크·하부를 더하면 인가 전압이 되는 부호 규약입니다.

![RF 3023–4022. 단자 전류는 복소 평균의 크기이고 영역별 전압은 블록 진폭의 평균입니다. 식별된 차수의 수렴 지표와 국소 전력의 상쇄를 함께 봅니다.](figures/PSR_review.png)

RF 3023–4022. 단자 전류는 복소 평균의 크기이고 영역별 전압은 블록 진폭의 평균입니다. 식별된 차수의 수렴 지표와 국소 전력의 상쇄를 함께 봅니다.

## 수렴·입자 수지

실제 저장 RF의 입자 수·체적 평균 밀도. 과도구간을 포함합니다.

![실제 저장 RF의 입자 수·체적 평균 밀도. 과도구간을 포함합니다.](figures/convergence.png)

실제 저장 RF의 입자 수·체적 평균 밀도. 과도구간을 포함합니다.

![주기별 전자·이온 field-kick 전력. 배경 안정화 입자 수와 함께 확인하며 과도구간은 정상 통계에서 제외합니다.](figures/power_history.png)

주기별 전자·이온 field-kick 전력. 배경 안정화 입자 수와 함께 확인하며 과도구간은 정상 통계에서 제외합니다.

## 밀도 공간분포



![Last validated native block RF 4003–4022; native energy distributions are this block only](figures/density.png)

Last validated native block RF 4003–4022; native energy distributions are this block only

## RF heating

마지막 검증 블록: 순간 jeE를 먼저 계산한 뒤 위상 평균. 음의 기여를 보존하고 쉬스 경계를 표시합니다.

![마지막 검증 블록: 순간 jeE를 먼저 계산한 뒤 위상 평균. 음의 기여를 보존하고 쉬스 경계를 표시합니다.](figures/PSR_power.png)

마지막 검증 블록: 순간 jeE를 먼저 계산한 뒤 위상 평균. 음의 기여를 보존하고 쉬스 경계를 표시합니다.

## 전위·전기장



![Last validated native block RF 4003–4022; native energy distributions are this block only](figures/fields.png)

Last validated native block RF 4003–4022; native energy distributions are this block only

## 평균 에너지·이온화



![Last validated native block RF 4003–4022; native energy distributions are this block only](figures/ionization.png)

Last validated native block RF 4003–4022; native energy distributions are this block only

## 에너지 분포



![Last validated native block RF 4003–4022; native energy distributions are this block only; 정규화된 서로 다른 블록 EEPF는 임의로 합치지 않습니다.](figures/distributions.png)

Last validated native block RF 4003–4022; native energy distributions are this block only; 정규화된 서로 다른 블록 EEPF는 임의로 합치지 않습니다.

## 전극 flux·손실



![Last validated native block RF 4003–4022; native energy distributions are this block only](figures/walls.png)

Last validated native block RF 4003–4022; native energy distributions are this block only

## 전력 전달·손실



![Last validated native block RF 4003–4022; native energy distributions are this block only; 이산 field work와 벽 운동에너지 유출. 전체 전력 폐합은 아닙니다.](figures/power.png)

Last validated native block RF 4003–4022; native energy distributions are this block only; 이산 field work와 벽 운동에너지 유출. 전체 전력 폐합은 아닙니다.

## VI 고조파

단자 양의 방향은 상부RF→플라즈마. 마지막 블록과 전체 RF가중 복소 평균을 구분합니다. 진폭·위상·차수별 전력·블록 변동은 CSV 참조. 오차 막대는 2.3SE 변동 지표이며 총 오차나 수렴 보장이 아닙니다. 한 블록에서는 변동 지표가 없습니다. 이상적 정현파에서 V(n>1)=0은 경계조건입니다.

![단자 양의 방향은 상부RF→플라즈마. 마지막 블록과 전체 RF가중 복소 평균을 구분합니다. 진폭·위상·차수별 전력·블록 변동은 CSV 참조. 오차 막대는 2.3SE 변동 지표이며 총 오차나 수렴 보장이 아닙니다. 한 블록에서는 변동 지표가 없습니다. 이상적 정현파에서 V(n>1)=0은 경계조건입니다.](figures/VI_waveforms.png)

단자 양의 방향은 상부RF→플라즈마. 마지막 블록과 전체 RF가중 복소 평균을 구분합니다. 진폭·위상·차수별 전력·블록 변동은 CSV 참조. 오차 막대는 2.3SE 변동 지표이며 총 오차나 수렴 보장이 아닙니다. 한 블록에서는 변동 지표가 없습니다. 이상적 정현파에서 V(n>1)=0은 경계조건입니다.

![단자 양의 방향은 상부RF→플라즈마. 마지막 블록과 전체 RF가중 복소 평균을 구분합니다. 진폭·위상·차수별 전력·블록 변동은 CSV 참조. 오차 막대는 2.3SE 변동 지표이며 총 오차나 수렴 보장이 아닙니다. 한 블록에서는 변동 지표가 없습니다. 이상적 정현파에서 V(n>1)=0은 경계조건입니다.](figures/harmonics.png)

단자 양의 방향은 상부RF→플라즈마. 마지막 블록과 전체 RF가중 복소 평균을 구분합니다. 진폭·위상·차수별 전력·블록 변동은 CSV 참조. 오차 막대는 2.3SE 변동 지표이며 총 오차나 수렴 보장이 아닙니다. 한 블록에서는 변동 지표가 없습니다. 이상적 정현파에서 V(n>1)=0은 경계조건입니다.

![단자 양의 방향은 상부RF→플라즈마. 마지막 블록과 전체 RF가중 복소 평균을 구분합니다. 진폭·위상·차수별 전력·블록 변동은 CSV 참조. 오차 막대는 2.3SE 변동 지표이며 총 오차나 수렴 보장이 아닙니다. 한 블록에서는 변동 지표가 없습니다. 이상적 정현파에서 V(n>1)=0은 경계조건입니다.](figures/harmonic_block_statistics.png)

단자 양의 방향은 상부RF→플라즈마. 마지막 블록과 전체 RF가중 복소 평균을 구분합니다. 진폭·위상·차수별 전력·블록 변동은 CSV 참조. 오차 막대는 2.3SE 변동 지표이며 총 오차나 수렴 보장이 아닙니다. 한 블록에서는 변동 지표가 없습니다. 이상적 정현파에서 V(n>1)=0은 경계조건입니다.

## 쉬스 비선형성

공간 쉬스 전하/면적과 전압강하의 RF위상 궤적. 전극 표면전하와 구분합니다. 적분 경계가 유효하지 않은 시점은 NaN; 정적 다항식은 근사이며 hysteresis를 포함할 수 있습니다.

![공간 쉬스 전하/면적과 전압강하의 RF위상 궤적. 전극 표면전하와 구분합니다. 적분 경계가 유효하지 않은 시점은 NaN; 정적 다항식은 근사이며 hysteresis를 포함할 수 있습니다.](figures/sheath_QV.png)

공간 쉬스 전하/면적과 전압강하의 RF위상 궤적. 전극 표면전하와 구분합니다. 적분 경계가 유효하지 않은 시점은 NaN; 정적 다항식은 근사이며 hysteresis를 포함할 수 있습니다.

## PSR·전자 전력흡수

원전류와 고주파 재구성, bulk전압, 순간 전자 가열. 고조파 peak·필터 ringing·근사 LC주파수만으로 PSR을 확정하거나 PSR 가열 증가분으로 명명하지 않습니다. 기본 전력그림의 legacy <j><E>와 새 순간 jeE는 구분합니다.

![원전류와 고주파 재구성, bulk전압, 순간 전자 가열. 고조파 peak·필터 ringing·근사 LC주파수만으로 PSR을 확정하거나 PSR 가열 증가분으로 명명하지 않습니다. 기본 전력그림의 legacy <j><E>와 새 순간 jeE는 구분합니다.](figures/PSR_synchronized.png)

원전류와 고주파 재구성, bulk전압, 순간 전자 가열. 고조파 peak·필터 ringing·근사 LC주파수만으로 PSR을 확정하거나 PSR 가열 증가분으로 명명하지 않습니다. 기본 전력그림의 legacy <j><E>와 새 순간 jeE는 구분합니다.

![원전류와 고주파 재구성, bulk전압, 순간 전자 가열. 고조파 peak·필터 ringing·근사 LC주파수만으로 PSR을 확정하거나 PSR 가열 증가분으로 명명하지 않습니다. 기본 전력그림의 legacy <j><E>와 새 순간 jeE는 구분합니다.](figures/PSR_power.png)

원전류와 고주파 재구성, bulk전압, 순간 전자 가열. 고조파 peak·필터 ringing·근사 LC주파수만으로 PSR을 확정하거나 PSR 가열 증가분으로 명명하지 않습니다. 기본 전력그림의 legacy <j><E>와 새 순간 jeE는 구분합니다.

## 실험 비교

**자료 없음:** 실험 VI 파일·기준면·면적·위상/DC 정보가 제공되지 않았습니다. 빈 비교 CSV와 입력 템플릿을 제공합니다.

## 수치 검증·민감도

다중 고조파 진공 해석해와 동일한 과도 체크포인트의 dt·격자·입자 수·stride 검증. 오른쪽 차이는 기본파 전류로 정규화한 값이며 약한 고차 자체의 상대오차율이 아닙니다. 짧은 과도 시험의 전자 순전력은 149.41–158.19 W/m²로 달랐고 확률 충돌 변동을 포함합니다. 정상 수렴이나 PSR 발생을 증명하는 결과가 아닙니다.

![다중 고조파 진공 해석해와 동일한 과도 체크포인트의 dt·격자·입자 수·stride 검증. 오른쪽 차이는 기본파 전류로 정규화한 값이며 약한 고차 자체의 상대오차율이 아닙니다. 짧은 과도 시험의 전자 순전력은 149.41–158.19 W/m²로 달랐고 확률 충돌 변동을 포함합니다. 정상 수렴이나 PSR 발생을 증명하는 결과가 아닙니다.](figures/resolution_checks.png)

다중 고조파 진공 해석해와 동일한 과도 체크포인트의 dt·격자·입자 수·stride 검증. 오른쪽 차이는 기본파 전류로 정규화한 값이며 약한 고차 자체의 상대오차율이 아닙니다. 짧은 과도 시험의 전자 순전력은 149.41–158.19 W/m²로 달랐고 확률 충돌 변동을 포함합니다. 정상 수렴이나 PSR 발생을 증명하는 결과가 아닙니다.

## 읽는 기준

- 위상 그림의 가로축은 RF 위상 t/T, 세로축은 위치 x입니다. 전극 방향은 위 조건표를 따릅니다. 위상 0은 cos 인가 전압의 양의 최댓값입니다.
- PSR RF heating은 검증된 순간 전자 전력밀도 j_e E의 위상 평균입니다. 양·음의 기여는 매 step에서 나눈 뒤 평균하며, 양수는 전기장에서 전자로 전달되는 전력입니다. legacy <j><E>와 구분하고 전자 순전력은 이산 field-kick work와 교차 검증합니다. 이 값 자체는 PSR에 의한 가열 증가분이나 온도 상승률을 뜻하지 않습니다.
- 통계 중단 기준은 전체 물리·격자 오차나 모든 픽셀의 오차를 보증하지 않습니다. 소멸·미완료·짧은 진단을 정상 방전 측정과 구분합니다.
- 전력 표시는 W/m² 또는 W/m³입니다. 실제 전극 면적·회로 없이 발생기 총 W와 동일시하지 않습니다.

## 파일과 재시작

| 자료 | 다운로드 | 크기 |
|---|---|---:|
| 차수별 전류·전압·전력 종합 CSV | [orders_current_voltage_power.csv](data/orders_current_voltage_power.csv) | 21.7 KiB |
| 블록별 양쪽 쉬스와 벌크 전압 | [sheath_voltage_blocks.csv](data/sheath_voltage_blocks.csv) | 726.8 KiB |
| PSR 전력 결산 및 통계 판정 | [PSR_review.json](data/PSR_review.json) | 1.6 KiB |
| RF 3642 저장점 및 재빌드 검증 | [restart_validation.json](data/restart_validation.json) | 2.1 KiB |
| RF 3023–3642 원시 신호 재분석 검증 | [recovery_reanalysis.json](data/recovery_reanalysis.json) | 5.6 KiB |
| 추가 분석 재현 스크립트 | [psr_review.py](psr_review.py) | 9.6 KiB |
| 진단·위상·소스·조건 메타데이터 | [run_metadata.json](run_metadata.json) | 4.0 KiB |
| config.json | [config.json](config.json) | 3.4 KiB |
| status.json | [status.json](status.json) | 10.4 KiB |
| criteria.json | [criteria.json](criteria.json) | 131 B |
| implementation_validated.json | [implementation_validated.json](implementation_validated.json) | 1.6 KiB |
| 연속·분할 PIC 자료의 고조파 통합 검증 | [block_statistics_native_verified.json](block_statistics_native_verified.json) | 552 B |
| experiment_template.csv | [experiment_template.csv](experiment_template.csv) | 82 B |
| experiment_metadata.template.json | [experiment_metadata.template.json](experiment_metadata.template.json) | 608 B |
| METHOD.md | [METHOD.md](METHOD.md) | 11.0 KiB |
| 별도 수치 검증(과도구간, 정상 통계 제외) resolution_validation.json | [resolution_validation.json](data/resolution_validation.json) | 12.3 KiB |
| 별도 수치 검증(과도구간, 정상 통계 제외) vacuum_dt_convergence.csv | [vacuum_dt_convergence.csv](data/vacuum_dt_convergence.csv) | 1.2 KiB |
| 별도 수치 검증(과도구간, 정상 통계 제외) plasma_sensitivity.csv | [plasma_sensitivity.csv](data/plasma_sensitivity.csv) | 25.5 KiB |
| 별도 수치 검증(과도구간, 정상 통계 제외) validation_reproduction.zip | [validation_reproduction.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/data/validation_reproduction.zip) | 23.27 MiB |
| 입자 수 이력 | [history.csv](data/history.csv) | 73.2 KiB |
| RF별 입자·흡수전력 이력 | [RF_particle_power_history.csv](data/RF_particle_power_history.csv) | 928.8 KiB |
| 마지막 검증 블록 harmonic_spectra.csv | [harmonic_spectra.csv](data/harmonic_spectra.csv) | 17.0 KiB |
| 마지막 검증 블록 harmonic_power.csv | [harmonic_power.csv](data/harmonic_power.csv) | 8.5 KiB |
| 마지막 검증 블록 harmonic_power_spatial.csv.gz | [harmonic_power_spatial.csv.gz](data/harmonic_power_spatial.csv.gz) | 699.1 KiB |
| 마지막 검증 블록 harmonic_fields_spatial.csv.gz | [harmonic_fields_spatial.csv.gz](data/harmonic_fields_spatial.csv.gz) | 1.81 MiB |
| 마지막 검증 블록 sheath_estimates.csv.gz | [sheath_estimates.csv.gz](data/sheath_estimates.csv.gz) | 6.63 MiB |
| 마지막 검증 블록 sheath_harmonics.csv | [sheath_harmonics.csv](data/sheath_harmonics.csv) | 27.4 KiB |
| 마지막 검증 블록 sheath_QV_fits.json | [sheath_QV_fits.json](data/sheath_QV_fits.json) | 2.2 KiB |
| 마지막 검증 블록 current_spectrum_Hz.csv.gz | [current_spectrum_Hz.csv.gz](data/current_spectrum_Hz.csv.gz) | 479.3 KiB |
| 마지막 검증 블록 analysis.json | [analysis.json](data/analysis.json) | 1.5 KiB |
| 마지막 검증 블록 bulk_harmonics.csv | [bulk_harmonics.csv](data/bulk_harmonics.csv) | 8.3 KiB |
| 마지막 검증 블록 power_regions.json | [power_regions.json](data/power_regions.json) | 285 B |
| 블록별 평균·변동 block_harmonic_spectra.csv | [block_harmonic_spectra.csv](data/block_harmonic_spectra.csv) | 804.9 KiB |
| 블록별 평균·변동 block_harmonic_power.csv | [block_harmonic_power.csv](data/block_harmonic_power.csv) | 416.9 KiB |
| 블록별 평균·변동 harmonic_power_block_statistics.csv | [harmonic_power_block_statistics.csv](data/harmonic_power_block_statistics.csv) | 32.4 KiB |
| 블록별 평균·변동 harmonic_block_statistics.csv | [harmonic_block_statistics.csv](data/harmonic_block_statistics.csv) | 16.6 KiB |
| 블록별 평균·변동 harmonic_statistics_method.json | [harmonic_statistics_method.json](data/harmonic_statistics_method.json) | 1.2 KiB |
| PSR·순가열 판단 범위 | [PSR_summary.json](data/PSR_summary.json) | 488 B |
| RF block RF003023-003042 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003023-003042_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003023-003042/261126_PSR_gap15_f60_V150_RF003023-003042_p01.zip) | 12.62 MiB |
| RF block RF003023-003042 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003023-003042_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003023-003042/261126_PSR_gap15_f60_V150_RF003023-003042_p02.zip) | 48.00 MiB |
| RF block RF003023-003042 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003023-003042_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003023-003042/261126_PSR_gap15_f60_V150_RF003023-003042_p03.zip) | 48.00 MiB |
| RF block RF003023-003042 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003023-003042_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003023-003042/261126_PSR_gap15_f60_V150_RF003023-003042_p04.zip) | 20.10 MiB |
| RF block RF003043-003062 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003043-003062_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003043-003062/261126_PSR_gap15_f60_V150_RF003043-003062_p01.zip) | 12.62 MiB |
| RF block RF003043-003062 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003043-003062_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003043-003062/261126_PSR_gap15_f60_V150_RF003043-003062_p02.zip) | 48.00 MiB |
| RF block RF003043-003062 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003043-003062_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003043-003062/261126_PSR_gap15_f60_V150_RF003043-003062_p03.zip) | 48.00 MiB |
| RF block RF003043-003062 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003043-003062_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003043-003062/261126_PSR_gap15_f60_V150_RF003043-003062_p04.zip) | 20.18 MiB |
| RF block RF003063-003082 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003063-003082_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003063-003082/261126_PSR_gap15_f60_V150_RF003063-003082_p01.zip) | 12.62 MiB |
| RF block RF003063-003082 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003063-003082_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003063-003082/261126_PSR_gap15_f60_V150_RF003063-003082_p02.zip) | 48.00 MiB |
| RF block RF003063-003082 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003063-003082_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003063-003082/261126_PSR_gap15_f60_V150_RF003063-003082_p03.zip) | 48.00 MiB |
| RF block RF003063-003082 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003063-003082_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003063-003082/261126_PSR_gap15_f60_V150_RF003063-003082_p04.zip) | 20.12 MiB |
| RF block RF003083-003102 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003083-003102_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003083-003102/261126_PSR_gap15_f60_V150_RF003083-003102_p01.zip) | 12.62 MiB |
| RF block RF003083-003102 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003083-003102_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003083-003102/261126_PSR_gap15_f60_V150_RF003083-003102_p02.zip) | 48.00 MiB |
| RF block RF003083-003102 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003083-003102_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003083-003102/261126_PSR_gap15_f60_V150_RF003083-003102_p03.zip) | 48.00 MiB |
| RF block RF003083-003102 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003083-003102_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003083-003102/261126_PSR_gap15_f60_V150_RF003083-003102_p04.zip) | 20.17 MiB |
| RF block RF003103-003122 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003103-003122_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003103-003122/261126_PSR_gap15_f60_V150_RF003103-003122_p01.zip) | 12.62 MiB |
| RF block RF003103-003122 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003103-003122_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003103-003122/261126_PSR_gap15_f60_V150_RF003103-003122_p02.zip) | 48.00 MiB |
| RF block RF003103-003122 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003103-003122_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003103-003122/261126_PSR_gap15_f60_V150_RF003103-003122_p03.zip) | 48.00 MiB |
| RF block RF003103-003122 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003103-003122_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003103-003122/261126_PSR_gap15_f60_V150_RF003103-003122_p04.zip) | 20.24 MiB |
| RF block RF003123-003142 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003123-003142_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003123-003142/261126_PSR_gap15_f60_V150_RF003123-003142_p01.zip) | 12.62 MiB |
| RF block RF003123-003142 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003123-003142_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003123-003142/261126_PSR_gap15_f60_V150_RF003123-003142_p02.zip) | 48.00 MiB |
| RF block RF003123-003142 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003123-003142_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003123-003142/261126_PSR_gap15_f60_V150_RF003123-003142_p03.zip) | 48.00 MiB |
| RF block RF003123-003142 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003123-003142_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003123-003142/261126_PSR_gap15_f60_V150_RF003123-003142_p04.zip) | 20.17 MiB |
| RF block RF003143-003162 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003143-003162_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003143-003162/261126_PSR_gap15_f60_V150_RF003143-003162_p01.zip) | 12.62 MiB |
| RF block RF003143-003162 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003143-003162_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003143-003162/261126_PSR_gap15_f60_V150_RF003143-003162_p02.zip) | 48.00 MiB |
| RF block RF003143-003162 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003143-003162_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003143-003162/261126_PSR_gap15_f60_V150_RF003143-003162_p03.zip) | 48.00 MiB |
| RF block RF003143-003162 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003143-003162_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003143-003162/261126_PSR_gap15_f60_V150_RF003143-003162_p04.zip) | 20.19 MiB |
| RF block RF003163-003182 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003163-003182_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003163-003182/261126_PSR_gap15_f60_V150_RF003163-003182_p01.zip) | 12.62 MiB |
| RF block RF003163-003182 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003163-003182_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003163-003182/261126_PSR_gap15_f60_V150_RF003163-003182_p02.zip) | 48.00 MiB |
| RF block RF003163-003182 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003163-003182_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003163-003182/261126_PSR_gap15_f60_V150_RF003163-003182_p03.zip) | 48.00 MiB |
| RF block RF003163-003182 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003163-003182_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003163-003182/261126_PSR_gap15_f60_V150_RF003163-003182_p04.zip) | 20.19 MiB |
| RF block RF003183-003202 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003183-003202_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003183-003202/261126_PSR_gap15_f60_V150_RF003183-003202_p01.zip) | 12.62 MiB |
| RF block RF003183-003202 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003183-003202_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003183-003202/261126_PSR_gap15_f60_V150_RF003183-003202_p02.zip) | 48.00 MiB |
| RF block RF003183-003202 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003183-003202_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003183-003202/261126_PSR_gap15_f60_V150_RF003183-003202_p03.zip) | 48.00 MiB |
| RF block RF003183-003202 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003183-003202_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003183-003202/261126_PSR_gap15_f60_V150_RF003183-003202_p04.zip) | 20.26 MiB |
| RF block RF003203-003222 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003203-003222_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003203-003222/261126_PSR_gap15_f60_V150_RF003203-003222_p01.zip) | 12.62 MiB |
| RF block RF003203-003222 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003203-003222_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003203-003222/261126_PSR_gap15_f60_V150_RF003203-003222_p02.zip) | 48.00 MiB |
| RF block RF003203-003222 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003203-003222_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003203-003222/261126_PSR_gap15_f60_V150_RF003203-003222_p03.zip) | 48.00 MiB |
| RF block RF003203-003222 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003203-003222_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003203-003222/261126_PSR_gap15_f60_V150_RF003203-003222_p04.zip) | 20.27 MiB |
| RF block RF003223-003242 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003223-003242_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003223-003242/261126_PSR_gap15_f60_V150_RF003223-003242_p01.zip) | 12.62 MiB |
| RF block RF003223-003242 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003223-003242_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003223-003242/261126_PSR_gap15_f60_V150_RF003223-003242_p02.zip) | 48.00 MiB |
| RF block RF003223-003242 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003223-003242_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003223-003242/261126_PSR_gap15_f60_V150_RF003223-003242_p03.zip) | 48.00 MiB |
| RF block RF003223-003242 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003223-003242_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003223-003242/261126_PSR_gap15_f60_V150_RF003223-003242_p04.zip) | 20.13 MiB |
| RF block RF003243-003262 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003243-003262_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003243-003262/261126_PSR_gap15_f60_V150_RF003243-003262_p01.zip) | 12.63 MiB |
| RF block RF003243-003262 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003243-003262_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003243-003262/261126_PSR_gap15_f60_V150_RF003243-003262_p02.zip) | 48.00 MiB |
| RF block RF003243-003262 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003243-003262_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003243-003262/261126_PSR_gap15_f60_V150_RF003243-003262_p03.zip) | 48.00 MiB |
| RF block RF003243-003262 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003243-003262_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003243-003262/261126_PSR_gap15_f60_V150_RF003243-003262_p04.zip) | 20.17 MiB |
| RF block RF003263-003282 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003263-003282_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003263-003282/261126_PSR_gap15_f60_V150_RF003263-003282_p01.zip) | 12.63 MiB |
| RF block RF003263-003282 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003263-003282_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003263-003282/261126_PSR_gap15_f60_V150_RF003263-003282_p02.zip) | 48.00 MiB |
| RF block RF003263-003282 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003263-003282_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003263-003282/261126_PSR_gap15_f60_V150_RF003263-003282_p03.zip) | 48.00 MiB |
| RF block RF003263-003282 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003263-003282_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003263-003282/261126_PSR_gap15_f60_V150_RF003263-003282_p04.zip) | 20.20 MiB |
| RF block RF003283-003302 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003283-003302_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003283-003302/261126_PSR_gap15_f60_V150_RF003283-003302_p01.zip) | 12.63 MiB |
| RF block RF003283-003302 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003283-003302_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003283-003302/261126_PSR_gap15_f60_V150_RF003283-003302_p02.zip) | 48.00 MiB |
| RF block RF003283-003302 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003283-003302_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003283-003302/261126_PSR_gap15_f60_V150_RF003283-003302_p03.zip) | 48.00 MiB |
| RF block RF003283-003302 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003283-003302_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003283-003302/261126_PSR_gap15_f60_V150_RF003283-003302_p04.zip) | 20.30 MiB |
| RF block RF003303-003322 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003303-003322_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003303-003322/261126_PSR_gap15_f60_V150_RF003303-003322_p01.zip) | 12.62 MiB |
| RF block RF003303-003322 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003303-003322_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003303-003322/261126_PSR_gap15_f60_V150_RF003303-003322_p02.zip) | 48.00 MiB |
| RF block RF003303-003322 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003303-003322_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003303-003322/261126_PSR_gap15_f60_V150_RF003303-003322_p03.zip) | 48.00 MiB |
| RF block RF003303-003322 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003303-003322_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003303-003322/261126_PSR_gap15_f60_V150_RF003303-003322_p04.zip) | 20.12 MiB |
| RF block RF003323-003342 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003323-003342_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003323-003342/261126_PSR_gap15_f60_V150_RF003323-003342_p01.zip) | 12.63 MiB |
| RF block RF003323-003342 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003323-003342_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003323-003342/261126_PSR_gap15_f60_V150_RF003323-003342_p02.zip) | 48.00 MiB |
| RF block RF003323-003342 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003323-003342_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003323-003342/261126_PSR_gap15_f60_V150_RF003323-003342_p03.zip) | 48.00 MiB |
| RF block RF003323-003342 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003323-003342_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003323-003342/261126_PSR_gap15_f60_V150_RF003323-003342_p04.zip) | 20.18 MiB |
| RF block RF003343-003362 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003343-003362_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003343-003362/261126_PSR_gap15_f60_V150_RF003343-003362_p01.zip) | 12.62 MiB |
| RF block RF003343-003362 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003343-003362_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003343-003362/261126_PSR_gap15_f60_V150_RF003343-003362_p02.zip) | 48.00 MiB |
| RF block RF003343-003362 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003343-003362_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003343-003362/261126_PSR_gap15_f60_V150_RF003343-003362_p03.zip) | 48.00 MiB |
| RF block RF003343-003362 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003343-003362_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003343-003362/261126_PSR_gap15_f60_V150_RF003343-003362_p04.zip) | 20.06 MiB |
| RF block RF003363-003382 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003363-003382_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003363-003382/261126_PSR_gap15_f60_V150_RF003363-003382_p01.zip) | 12.62 MiB |
| RF block RF003363-003382 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003363-003382_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003363-003382/261126_PSR_gap15_f60_V150_RF003363-003382_p02.zip) | 48.00 MiB |
| RF block RF003363-003382 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003363-003382_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003363-003382/261126_PSR_gap15_f60_V150_RF003363-003382_p03.zip) | 48.00 MiB |
| RF block RF003363-003382 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003363-003382_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003363-003382/261126_PSR_gap15_f60_V150_RF003363-003382_p04.zip) | 20.20 MiB |
| RF block RF003383-003402 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003383-003402_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003383-003402/261126_PSR_gap15_f60_V150_RF003383-003402_p01.zip) | 12.62 MiB |
| RF block RF003383-003402 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003383-003402_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003383-003402/261126_PSR_gap15_f60_V150_RF003383-003402_p02.zip) | 48.00 MiB |
| RF block RF003383-003402 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003383-003402_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003383-003402/261126_PSR_gap15_f60_V150_RF003383-003402_p03.zip) | 48.00 MiB |
| RF block RF003383-003402 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003383-003402_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003383-003402/261126_PSR_gap15_f60_V150_RF003383-003402_p04.zip) | 20.07 MiB |
| RF block RF003403-003422 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003403-003422_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003403-003422/261126_PSR_gap15_f60_V150_RF003403-003422_p01.zip) | 12.62 MiB |
| RF block RF003403-003422 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003403-003422_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003403-003422/261126_PSR_gap15_f60_V150_RF003403-003422_p02.zip) | 48.00 MiB |
| RF block RF003403-003422 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003403-003422_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003403-003422/261126_PSR_gap15_f60_V150_RF003403-003422_p03.zip) | 48.00 MiB |
| RF block RF003403-003422 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003403-003422_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003403-003422/261126_PSR_gap15_f60_V150_RF003403-003422_p04.zip) | 20.19 MiB |
| RF block RF003423-003442 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003423-003442_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003423-003442/261126_PSR_gap15_f60_V150_RF003423-003442_p01.zip) | 12.62 MiB |
| RF block RF003423-003442 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003423-003442_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003423-003442/261126_PSR_gap15_f60_V150_RF003423-003442_p02.zip) | 48.00 MiB |
| RF block RF003423-003442 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003423-003442_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003423-003442/261126_PSR_gap15_f60_V150_RF003423-003442_p03.zip) | 48.00 MiB |
| RF block RF003423-003442 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003423-003442_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003423-003442/261126_PSR_gap15_f60_V150_RF003423-003442_p04.zip) | 20.15 MiB |
| RF block RF003443-003462 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003443-003462_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003443-003462/261126_PSR_gap15_f60_V150_RF003443-003462_p01.zip) | 12.63 MiB |
| RF block RF003443-003462 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003443-003462_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003443-003462/261126_PSR_gap15_f60_V150_RF003443-003462_p02.zip) | 48.00 MiB |
| RF block RF003443-003462 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003443-003462_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003443-003462/261126_PSR_gap15_f60_V150_RF003443-003462_p03.zip) | 48.00 MiB |
| RF block RF003443-003462 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003443-003462_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003443-003462/261126_PSR_gap15_f60_V150_RF003443-003462_p04.zip) | 20.18 MiB |
| RF block RF003463-003482 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003463-003482_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003463-003482/261126_PSR_gap15_f60_V150_RF003463-003482_p01.zip) | 12.62 MiB |
| RF block RF003463-003482 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003463-003482_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003463-003482/261126_PSR_gap15_f60_V150_RF003463-003482_p02.zip) | 48.00 MiB |
| RF block RF003463-003482 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003463-003482_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003463-003482/261126_PSR_gap15_f60_V150_RF003463-003482_p03.zip) | 48.00 MiB |
| RF block RF003463-003482 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003463-003482_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003463-003482/261126_PSR_gap15_f60_V150_RF003463-003482_p04.zip) | 20.19 MiB |
| RF block RF003483-003502 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003483-003502_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003483-003502/261126_PSR_gap15_f60_V150_RF003483-003502_p01.zip) | 12.63 MiB |
| RF block RF003483-003502 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003483-003502_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003483-003502/261126_PSR_gap15_f60_V150_RF003483-003502_p02.zip) | 48.00 MiB |
| RF block RF003483-003502 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003483-003502_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003483-003502/261126_PSR_gap15_f60_V150_RF003483-003502_p03.zip) | 48.00 MiB |
| RF block RF003483-003502 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003483-003502_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003483-003502/261126_PSR_gap15_f60_V150_RF003483-003502_p04.zip) | 20.21 MiB |
| RF block RF003503-003522 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003503-003522_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003503-003522/261126_PSR_gap15_f60_V150_RF003503-003522_p01.zip) | 12.63 MiB |
| RF block RF003503-003522 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003503-003522_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003503-003522/261126_PSR_gap15_f60_V150_RF003503-003522_p02.zip) | 48.00 MiB |
| RF block RF003503-003522 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003503-003522_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003503-003522/261126_PSR_gap15_f60_V150_RF003503-003522_p03.zip) | 48.00 MiB |
| RF block RF003503-003522 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003503-003522_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003503-003522/261126_PSR_gap15_f60_V150_RF003503-003522_p04.zip) | 20.22 MiB |
| RF block RF003523-003542 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003523-003542_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003523-003542/261126_PSR_gap15_f60_V150_RF003523-003542_p01.zip) | 12.63 MiB |
| RF block RF003523-003542 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003523-003542_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003523-003542/261126_PSR_gap15_f60_V150_RF003523-003542_p02.zip) | 48.00 MiB |
| RF block RF003523-003542 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003523-003542_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003523-003542/261126_PSR_gap15_f60_V150_RF003523-003542_p03.zip) | 48.00 MiB |
| RF block RF003523-003542 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003523-003542_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003523-003542/261126_PSR_gap15_f60_V150_RF003523-003542_p04.zip) | 20.18 MiB |
| RF block RF003543-003562 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003543-003562_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003543-003562/261126_PSR_gap15_f60_V150_RF003543-003562_p01.zip) | 12.62 MiB |
| RF block RF003543-003562 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003543-003562_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003543-003562/261126_PSR_gap15_f60_V150_RF003543-003562_p02.zip) | 48.00 MiB |
| RF block RF003543-003562 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003543-003562_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003543-003562/261126_PSR_gap15_f60_V150_RF003543-003562_p03.zip) | 48.00 MiB |
| RF block RF003543-003562 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003543-003562_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003543-003562/261126_PSR_gap15_f60_V150_RF003543-003562_p04.zip) | 20.17 MiB |
| RF block RF003563-003582 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003563-003582_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003563-003582/261126_PSR_gap15_f60_V150_RF003563-003582_p01.zip) | 12.62 MiB |
| RF block RF003563-003582 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003563-003582_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003563-003582/261126_PSR_gap15_f60_V150_RF003563-003582_p02.zip) | 48.00 MiB |
| RF block RF003563-003582 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003563-003582_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003563-003582/261126_PSR_gap15_f60_V150_RF003563-003582_p03.zip) | 48.00 MiB |
| RF block RF003563-003582 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003563-003582_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003563-003582/261126_PSR_gap15_f60_V150_RF003563-003582_p04.zip) | 20.20 MiB |
| RF block RF003583-003602 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003583-003602_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003583-003602/261126_PSR_gap15_f60_V150_RF003583-003602_p01.zip) | 12.63 MiB |
| RF block RF003583-003602 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003583-003602_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003583-003602/261126_PSR_gap15_f60_V150_RF003583-003602_p02.zip) | 48.00 MiB |
| RF block RF003583-003602 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003583-003602_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003583-003602/261126_PSR_gap15_f60_V150_RF003583-003602_p03.zip) | 48.00 MiB |
| RF block RF003583-003602 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003583-003602_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003583-003602/261126_PSR_gap15_f60_V150_RF003583-003602_p04.zip) | 20.16 MiB |
| RF block RF003603-003622 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003603-003622_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003603-003622/261126_PSR_gap15_f60_V150_RF003603-003622_p01.zip) | 12.62 MiB |
| RF block RF003603-003622 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003603-003622_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003603-003622/261126_PSR_gap15_f60_V150_RF003603-003622_p02.zip) | 48.00 MiB |
| RF block RF003603-003622 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003603-003622_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003603-003622/261126_PSR_gap15_f60_V150_RF003603-003622_p03.zip) | 48.00 MiB |
| RF block RF003603-003622 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003603-003622_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003603-003622/261126_PSR_gap15_f60_V150_RF003603-003622_p04.zip) | 20.20 MiB |
| RF block RF003623-003642 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003623-003642_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003623-003642/261126_PSR_gap15_f60_V150_RF003623-003642_p01.zip) | 12.62 MiB |
| RF block RF003623-003642 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003623-003642_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003623-003642/261126_PSR_gap15_f60_V150_RF003623-003642_p02.zip) | 48.00 MiB |
| RF block RF003623-003642 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003623-003642_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003623-003642/261126_PSR_gap15_f60_V150_RF003623-003642_p03.zip) | 48.00 MiB |
| RF block RF003623-003642 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003623-003642_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003623-003642/261126_PSR_gap15_f60_V150_RF003623-003642_p04.zip) | 20.19 MiB |
| RF block RF003643-003662 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003643-003662_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003643-003662/261126_PSR_gap15_f60_V150_RF003643-003662_p01.zip) | 5.88 MiB |
| RF block RF003643-003662 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003643-003662_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003643-003662/261126_PSR_gap15_f60_V150_RF003643-003662_p02.zip) | 48.00 MiB |
| RF block RF003643-003662 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003643-003662_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003643-003662/261126_PSR_gap15_f60_V150_RF003643-003662_p03.zip) | 48.00 MiB |
| RF block RF003643-003662 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003643-003662_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003643-003662/261126_PSR_gap15_f60_V150_RF003643-003662_p04.zip) | 26.91 MiB |
| RF block RF003663-003682 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003663-003682_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003663-003682/261126_PSR_gap15_f60_V150_RF003663-003682_p01.zip) | 5.94 MiB |
| RF block RF003663-003682 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003663-003682_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003663-003682/261126_PSR_gap15_f60_V150_RF003663-003682_p02.zip) | 48.00 MiB |
| RF block RF003663-003682 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003663-003682_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003663-003682/261126_PSR_gap15_f60_V150_RF003663-003682_p03.zip) | 48.00 MiB |
| RF block RF003663-003682 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003663-003682_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003663-003682/261126_PSR_gap15_f60_V150_RF003663-003682_p04.zip) | 27.09 MiB |
| RF block RF003683-003702 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003683-003702_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003683-003702/261126_PSR_gap15_f60_V150_RF003683-003702_p01.zip) | 5.94 MiB |
| RF block RF003683-003702 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003683-003702_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003683-003702/261126_PSR_gap15_f60_V150_RF003683-003702_p02.zip) | 48.00 MiB |
| RF block RF003683-003702 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003683-003702_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003683-003702/261126_PSR_gap15_f60_V150_RF003683-003702_p03.zip) | 48.00 MiB |
| RF block RF003683-003702 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003683-003702_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003683-003702/261126_PSR_gap15_f60_V150_RF003683-003702_p04.zip) | 27.00 MiB |
| RF block RF003703-003722 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003703-003722_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003703-003722/261126_PSR_gap15_f60_V150_RF003703-003722_p01.zip) | 5.94 MiB |
| RF block RF003703-003722 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003703-003722_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003703-003722/261126_PSR_gap15_f60_V150_RF003703-003722_p02.zip) | 48.00 MiB |
| RF block RF003703-003722 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003703-003722_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003703-003722/261126_PSR_gap15_f60_V150_RF003703-003722_p03.zip) | 48.00 MiB |
| RF block RF003703-003722 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003703-003722_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003703-003722/261126_PSR_gap15_f60_V150_RF003703-003722_p04.zip) | 26.99 MiB |
| RF block RF003723-003742 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003723-003742_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003723-003742/261126_PSR_gap15_f60_V150_RF003723-003742_p01.zip) | 5.95 MiB |
| RF block RF003723-003742 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003723-003742_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003723-003742/261126_PSR_gap15_f60_V150_RF003723-003742_p02.zip) | 48.00 MiB |
| RF block RF003723-003742 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003723-003742_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003723-003742/261126_PSR_gap15_f60_V150_RF003723-003742_p03.zip) | 48.00 MiB |
| RF block RF003723-003742 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003723-003742_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003723-003742/261126_PSR_gap15_f60_V150_RF003723-003742_p04.zip) | 26.98 MiB |
| RF block RF003743-003762 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003743-003762_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003743-003762/261126_PSR_gap15_f60_V150_RF003743-003762_p01.zip) | 5.94 MiB |
| RF block RF003743-003762 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003743-003762_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003743-003762/261126_PSR_gap15_f60_V150_RF003743-003762_p02.zip) | 48.00 MiB |
| RF block RF003743-003762 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003743-003762_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003743-003762/261126_PSR_gap15_f60_V150_RF003743-003762_p03.zip) | 48.00 MiB |
| RF block RF003743-003762 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003743-003762_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003743-003762/261126_PSR_gap15_f60_V150_RF003743-003762_p04.zip) | 27.08 MiB |
| RF block RF003763-003782 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003763-003782_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003763-003782/261126_PSR_gap15_f60_V150_RF003763-003782_p01.zip) | 5.94 MiB |
| RF block RF003763-003782 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003763-003782_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003763-003782/261126_PSR_gap15_f60_V150_RF003763-003782_p02.zip) | 48.00 MiB |
| RF block RF003763-003782 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003763-003782_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003763-003782/261126_PSR_gap15_f60_V150_RF003763-003782_p03.zip) | 48.00 MiB |
| RF block RF003763-003782 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003763-003782_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003763-003782/261126_PSR_gap15_f60_V150_RF003763-003782_p04.zip) | 26.91 MiB |
| RF block RF003783-003802 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003783-003802_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003783-003802/261126_PSR_gap15_f60_V150_RF003783-003802_p01.zip) | 5.94 MiB |
| RF block RF003783-003802 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003783-003802_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003783-003802/261126_PSR_gap15_f60_V150_RF003783-003802_p02.zip) | 48.00 MiB |
| RF block RF003783-003802 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003783-003802_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003783-003802/261126_PSR_gap15_f60_V150_RF003783-003802_p03.zip) | 48.00 MiB |
| RF block RF003783-003802 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003783-003802_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003783-003802/261126_PSR_gap15_f60_V150_RF003783-003802_p04.zip) | 26.97 MiB |
| RF block RF003803-003822 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003803-003822_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003803-003822/261126_PSR_gap15_f60_V150_RF003803-003822_p01.zip) | 5.95 MiB |
| RF block RF003803-003822 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003803-003822_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003803-003822/261126_PSR_gap15_f60_V150_RF003803-003822_p02.zip) | 48.00 MiB |
| RF block RF003803-003822 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003803-003822_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003803-003822/261126_PSR_gap15_f60_V150_RF003803-003822_p03.zip) | 48.00 MiB |
| RF block RF003803-003822 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003803-003822_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003803-003822/261126_PSR_gap15_f60_V150_RF003803-003822_p04.zip) | 27.01 MiB |
| RF block RF003823-003842 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003823-003842_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003823-003842/261126_PSR_gap15_f60_V150_RF003823-003842_p01.zip) | 5.94 MiB |
| RF block RF003823-003842 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003823-003842_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003823-003842/261126_PSR_gap15_f60_V150_RF003823-003842_p02.zip) | 48.00 MiB |
| RF block RF003823-003842 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003823-003842_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003823-003842/261126_PSR_gap15_f60_V150_RF003823-003842_p03.zip) | 48.00 MiB |
| RF block RF003823-003842 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003823-003842_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003823-003842/261126_PSR_gap15_f60_V150_RF003823-003842_p04.zip) | 26.97 MiB |
| RF block RF003843-003862 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003843-003862_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003843-003862/261126_PSR_gap15_f60_V150_RF003843-003862_p01.zip) | 5.95 MiB |
| RF block RF003843-003862 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003843-003862_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003843-003862/261126_PSR_gap15_f60_V150_RF003843-003862_p02.zip) | 48.00 MiB |
| RF block RF003843-003862 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003843-003862_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003843-003862/261126_PSR_gap15_f60_V150_RF003843-003862_p03.zip) | 48.00 MiB |
| RF block RF003843-003862 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003843-003862_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003843-003862/261126_PSR_gap15_f60_V150_RF003843-003862_p04.zip) | 27.04 MiB |
| RF block RF003863-003882 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003863-003882_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003863-003882/261126_PSR_gap15_f60_V150_RF003863-003882_p01.zip) | 5.94 MiB |
| RF block RF003863-003882 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003863-003882_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003863-003882/261126_PSR_gap15_f60_V150_RF003863-003882_p02.zip) | 48.00 MiB |
| RF block RF003863-003882 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003863-003882_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003863-003882/261126_PSR_gap15_f60_V150_RF003863-003882_p03.zip) | 48.00 MiB |
| RF block RF003863-003882 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003863-003882_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003863-003882/261126_PSR_gap15_f60_V150_RF003863-003882_p04.zip) | 26.94 MiB |
| RF block RF003883-003902 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003883-003902_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003883-003902/261126_PSR_gap15_f60_V150_RF003883-003902_p01.zip) | 5.94 MiB |
| RF block RF003883-003902 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003883-003902_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003883-003902/261126_PSR_gap15_f60_V150_RF003883-003902_p02.zip) | 48.00 MiB |
| RF block RF003883-003902 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003883-003902_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003883-003902/261126_PSR_gap15_f60_V150_RF003883-003902_p03.zip) | 48.00 MiB |
| RF block RF003883-003902 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003883-003902_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003883-003902/261126_PSR_gap15_f60_V150_RF003883-003902_p04.zip) | 27.07 MiB |
| RF block RF003903-003922 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003903-003922_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003903-003922/261126_PSR_gap15_f60_V150_RF003903-003922_p01.zip) | 5.94 MiB |
| RF block RF003903-003922 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003903-003922_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003903-003922/261126_PSR_gap15_f60_V150_RF003903-003922_p02.zip) | 48.00 MiB |
| RF block RF003903-003922 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003903-003922_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003903-003922/261126_PSR_gap15_f60_V150_RF003903-003922_p03.zip) | 48.00 MiB |
| RF block RF003903-003922 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003903-003922_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003903-003922/261126_PSR_gap15_f60_V150_RF003903-003922_p04.zip) | 27.01 MiB |
| RF block RF003923-003942 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003923-003942_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003923-003942/261126_PSR_gap15_f60_V150_RF003923-003942_p01.zip) | 5.94 MiB |
| RF block RF003923-003942 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003923-003942_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003923-003942/261126_PSR_gap15_f60_V150_RF003923-003942_p02.zip) | 48.00 MiB |
| RF block RF003923-003942 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003923-003942_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003923-003942/261126_PSR_gap15_f60_V150_RF003923-003942_p03.zip) | 48.00 MiB |
| RF block RF003923-003942 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003923-003942_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003923-003942/261126_PSR_gap15_f60_V150_RF003923-003942_p04.zip) | 26.99 MiB |
| RF block RF003943-003962 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003943-003962_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003943-003962/261126_PSR_gap15_f60_V150_RF003943-003962_p01.zip) | 5.95 MiB |
| RF block RF003943-003962 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003943-003962_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003943-003962/261126_PSR_gap15_f60_V150_RF003943-003962_p02.zip) | 48.00 MiB |
| RF block RF003943-003962 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003943-003962_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003943-003962/261126_PSR_gap15_f60_V150_RF003943-003962_p03.zip) | 48.00 MiB |
| RF block RF003943-003962 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003943-003962_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003943-003962/261126_PSR_gap15_f60_V150_RF003943-003962_p04.zip) | 27.00 MiB |
| RF block RF003963-003982 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003963-003982_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003963-003982/261126_PSR_gap15_f60_V150_RF003963-003982_p01.zip) | 5.94 MiB |
| RF block RF003963-003982 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003963-003982_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003963-003982/261126_PSR_gap15_f60_V150_RF003963-003982_p02.zip) | 48.00 MiB |
| RF block RF003963-003982 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003963-003982_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003963-003982/261126_PSR_gap15_f60_V150_RF003963-003982_p03.zip) | 48.00 MiB |
| RF block RF003963-003982 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003963-003982_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003963-003982/261126_PSR_gap15_f60_V150_RF003963-003982_p04.zip) | 27.08 MiB |
| RF block RF003983-004002 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003983-004002_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003983-004002/261126_PSR_gap15_f60_V150_RF003983-004002_p01.zip) | 5.94 MiB |
| RF block RF003983-004002 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003983-004002_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003983-004002/261126_PSR_gap15_f60_V150_RF003983-004002_p02.zip) | 48.00 MiB |
| RF block RF003983-004002 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003983-004002_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003983-004002/261126_PSR_gap15_f60_V150_RF003983-004002_p03.zip) | 48.00 MiB |
| RF block RF003983-004002 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF003983-004002_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF003983-004002/261126_PSR_gap15_f60_V150_RF003983-004002_p04.zip) | 26.98 MiB |
| RF block RF004003-004022 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF004003-004022_p01.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF004003-004022/261126_PSR_gap15_f60_V150_RF004003-004022_p01.zip) | 5.95 MiB |
| RF block RF004003-004022 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF004003-004022_p02.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF004003-004022/261126_PSR_gap15_f60_V150_RF004003-004022_p02.zip) | 48.00 MiB |
| RF block RF004003-004022 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF004003-004022_p03.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF004003-004022/261126_PSR_gap15_f60_V150_RF004003-004022_p03.zip) | 48.00 MiB |
| RF block RF004003-004022 원자료·phase필드·전력(분할 ZIP 모두 받기) | [261126_PSR_gap15_f60_V150_RF004003-004022_p04.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/blocks/RF004003-004022/261126_PSR_gap15_f60_V150_RF004003-004022_p04.zip) | 26.97 MiB |
| 실험 비교 CSV(현재 빈 상태) | [comparison.csv](data/comparison.csv) | 126 B |
| 실험 비교 미확인 입력 | [experiment_status.json](data/experiment_status.json) | 321 B |
| 재시작 입자·난수·전류 상태 RF4022 | [261126_PSR_gap15_f60_V150_restart.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/261126_PSR_gap15_f60_V150_restart.zip) | 22.46 MiB |
| 사용 소스·분석·설정·검증·라이선스 | [261126_PSR_gap15_f60_V150_source.zip](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/raw/refs/heads/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/261126_PSR_gap15_f60_V150_source.zip) | 126.6 KiB |

[전체 파일 목록·SHA256](files.json)
