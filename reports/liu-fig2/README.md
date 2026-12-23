# 전자 왕복과 쉬스 운동 · Liu (2011) Fig. 2 형식

[4주기 그래프와 Origin용 복사 도구](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/main/reports/liu-fig2/BRH_viewer.zip)　·　[22쪽 PDF](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/main/reports/liu-fig2/Liu_Fig2_eduPIC.pdf)　·　[통합 Excel](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/main/reports/liu-fig2/BRH_summary.xlsx)　·　[전체 수치표 CSV](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/main/reports/liu-fig2/BRH_CSV.zip)

**2026-12-23 KST 게시분**　Ar 20 mTorr (2.67 Pa) · 350 K · 상부 250 V peak · 하부 접지. 기존 BRH 측정에서 15개 간극을 추출했습니다. 논문 캡션의 조건은 1.3 Pa와 22.5 mm입니다. 간극과 측정 길이가 달라 아래 비교에서 주파수 효과만 분리할 수는 없습니다.

ZIP을 풀고 `BRH_4RF.html`을 열면 간극과 쉬스 기준을 바꿀 수 있습니다. 패널 (a)에서 **전자 위치**, **쉬스 경계**, **이온화율 행렬** 중 필요한 표를 고른 뒤 복사 또는 Excel을 누르세요. 복사한 값은 Origin에 붙여넣을 수 있습니다. 오른쪽 아래 전체 Excel 링크는 인터넷 연결이 필요합니다.

## 같은 전자의 4주기 기록

![전기장 100 V/m 기준 비교](figures/comparison.png)

- **13.56 MHz · 50 mm**　UID 55341의 0.996 RF 왕복에는 탄성충돌이 12회 있었습니다. 전체 측정에서 확인한 무충돌 연속 63구간은 상세 궤적의 UID 및 저장 시각과 겹치지 않습니다.
- **60 MHz · 14 mm**　UID 56188이 충돌 없이 0.93525 RF와 1.05350 RF에 걸쳐 연속 왕복했습니다. 상부 출구의 운동에너지는 **4.787 → 3.409 → 2.305 eV**로 감소했습니다. 연두색은 두 왕복이 포함된 구간입니다.
- **60 MHz · 15 mm**　UID 131270의 두 왕복 중 첫 회만 상세 궤적 안에 들어옵니다. 두 번째 왕복은 전체 사건 기록에서 확인했습니다. [추가 궤적](figures/60MHz_15mm_alt.png)은 충돌을 포함하는 UID 191823입니다.

<details>
<summary>밀도비 경계로 같은 전자 비교</summary>

![밀도비 비교](figures/density.png)

논문의 전기장 기준을 그대로 적용할 때, 전극에 연결된 전기장 영역이 벌크까지 길게 이어질 수 있습니다. 60 MHz·14 mm의 중심부에서는 200개 위상 중 60개에서 |평균 E|가 100 V/m 이상입니다. 이때 첫 교차점이 움직이는 속도를 전자 반사면의 실제 속도로 해석하기 어렵습니다. 원시 전기장 경계와 밀도비 비교 경계를 모두 제공했습니다.

</details>

## 무충돌 연속 왕복과 가열

상부 기준면에서 출발해 양쪽 쉬스의 반사를 거쳐 상부 기준면을 다시 빠져나오기까지 0.90–1.10 RF가 걸리고, 탄성·여기·이온화 충돌이 없는 왕복이 연속 2회 이상이면 한 구간으로 셌습니다. ΔK는 첫 왕복을 포함한 구간 전체의 운동에너지 변화입니다.

| 조건 | 측정 길이 | 구간 수 | 1,000 RF당 구간 수 | ΔK > 0 | 평균 ΔK | 중앙값 |
|---|---:|---:|---:|---:|---:|---:|
| 13.56 MHz · 50 mm | 1,000 RF | 63 | 63.0 | 36 (57.1%) | +0.088 eV | +0.188 eV |
| 60 MHz · 14 mm | 80 RF | 484 | 6,050.0 | 369 (76.2%) | +1.563 eV | +1.435 eV |
| 60 MHz · 15 mm | 220 RF | 791 | 3,595.5 | 608 (76.9%) | +2.044 eV | +1.781 eV |

14 mm는 15 mm보다 단위 시간당(RF 기준) 구간 수가 많고, 15 mm는 구간당 평균 에너지 증가가 큽니다. **왕복 빈도, 구간당 에너지 변화 및 방전 전체의 순가열은 서로 다른 물리량입니다.** 같은 전자가 여러 구간에 포함될 수도 있어 구간의 증가 비율을 전체 전자의 비율로 읽으면 안 됩니다.

![에너지 변화 분포](figures/distribution.png)

### 쉬스 속도와 전기장의 일

무충돌 연속 왕복 중 각 반사 시점에 해당 전극의 경계가 팽창 중인지, 수축 중인지 분류했습니다. 14 mm에서 밀도비 기준을 쓰면 팽창 중 반사 1,698회의 전기장 일은 평균 +0.754 eV, 수축 중 430회는 −0.405 eV입니다. 같은 기록을 전기장 기준으로 분류하면 각각 +0.621과 +0.420 eV입니다. 팽창과 에너지 변화 사이의 관계가 경계 정의에 민감합니다.

![팽창 및 수축에 따른 비교](figures/motion.png)

전기장이 한 일은 전극에서 0.25 L에 해당하는 기준면의 진입부터 이탈까지 계산했습니다. 첫 상부 출구 직전의 반사는 제외했습니다. 해당 구간에는 쉬스 밖의 비행도 포함될 수 있습니다. 나머지 경로의 일은 전체 ΔK에서 이 합을 뺀 값입니다. 두 경계 모두 위상평균으로 구했으므로 개별 반사 순간의 경계 속도와 차이가 날 수 있습니다.

<details>
<summary>연속 궤적이 저장되지 않은 공명 후보를 확인하는 방법</summary>

![최장 연속 왕복의 이산 기록](figures/strict.png)

각 조건에서 연속 왕복이 가장 길고 시작 시각이 가장 빠른 사례입니다. 50 mm의 UID 5794는 3회 왕복하며 3.199 → 3.678 → 3.301 → 3.180 eV로 변했습니다. 14 mm의 UID 53719는 5회 왕복하며 3.851 → 6.187 eV로 변했습니다. 그림의 점은 반사 시각이나 기준면 출구의 측정 기록만 보여줍니다. 저장되지 않은 궤적을 보간해 채우지 않았습니다.

</details>

## 간극별 그림과 Excel

이온화율과 전기장은 원래 공간 격자에 위상 200칸을 유지했습니다. 아래 RF 번호는 해당 실행에서의 절대 주기 번호입니다.

| 주파수 | 간극 | 위상평균 RF | 궤적 RF | UID | 연속 구간 수 | 내려받기 |
|---|---:|---:|---:|---:|---:|---|
| 13.56 MHz | 30 mm | 1852–2851 | 1853–1856 | 6 | 0 | [그림](figures/13p56MHz_30mm.png) · [Excel](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/main/reports/liu-fig2/Excel/13p56MHz_30mm.xlsx) |
| 13.56 MHz | 35 mm | 1701–2700 | 1702–1705 | 18679 | 0 | [그림](figures/13p56MHz_35mm.png) · [Excel](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/main/reports/liu-fig2/Excel/13p56MHz_35mm.xlsx) |
| 13.56 MHz | 40 mm | 603–1602 | 604–607 | 22164 | 7 | [그림](figures/13p56MHz_40mm.png) · [Excel](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/main/reports/liu-fig2/Excel/13p56MHz_40mm.xlsx) |
| 13.56 MHz | 45 mm | 1101–2100 | 1102–1105 | 44119 | 33 | [그림](figures/13p56MHz_45mm.png) · [Excel](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/main/reports/liu-fig2/Excel/13p56MHz_45mm.xlsx) |
| 13.56 MHz | 50 mm | 1352–2351 | 1352–1355 | 55341 | 63 | [그림](figures/13p56MHz_50mm.png) · [Excel](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/main/reports/liu-fig2/Excel/13p56MHz_50mm.xlsx) |
| 13.56 MHz | 55 mm | 1452–2451 | 1452–1455 | 63355 | 22 | [그림](figures/13p56MHz_55mm.png) · [Excel](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/main/reports/liu-fig2/Excel/13p56MHz_55mm.xlsx) |
| 13.56 MHz | 60 mm | 1752–2751 | 1752–1755 | 3755 | 5 | [그림](figures/13p56MHz_60mm.png) · [Excel](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/main/reports/liu-fig2/Excel/13p56MHz_60mm.xlsx) |
| 13.56 MHz | 65 mm | 1801–2800 | 1801–1804 | 62723 | 1 | [그림](figures/13p56MHz_65mm.png) · [Excel](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/main/reports/liu-fig2/Excel/13p56MHz_65mm.xlsx) |
| 13.56 MHz | 70 mm | 2052–3051 | 2053–2056 | 2028 | 0 | [그림](figures/13p56MHz_70mm.png) · [Excel](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/main/reports/liu-fig2/Excel/13p56MHz_70mm.xlsx) |
| 13.56 MHz | 75 mm | 1801–2800 | 1801–1804 | 58054 | 0 | [그림](figures/13p56MHz_75mm.png) · [Excel](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/main/reports/liu-fig2/Excel/13p56MHz_75mm.xlsx) |
| 13.56 MHz | 80 mm | 2201–3200 | 2201–2204 | 83686 | 0 | [그림](figures/13p56MHz_80mm.png) · [Excel](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/main/reports/liu-fig2/Excel/13p56MHz_80mm.xlsx) |
| 60 MHz | 12 mm | 2901–3020 | 2901–2904 | 22164 | 9 | [그림](figures/60MHz_12mm.png) · [Excel](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/main/reports/liu-fig2/Excel/60MHz_12mm.xlsx) |
| 60 MHz | 14 mm | 603–682 | 604–607 | 56188 | 484 | [그림](figures/60MHz_14mm.png) · [Excel](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/main/reports/liu-fig2/Excel/60MHz_14mm.xlsx) |
| 60 MHz | 15 mm | 2901–3120 | 2902–2905 | 131270 | 791 | [그림](figures/60MHz_15mm.png) · [Excel](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/main/reports/liu-fig2/Excel/60MHz_15mm.xlsx) |
| 60 MHz | 20 mm | 3152–3371 | 3152–3155 | 451801 | 24 | [그림](figures/60MHz_20mm.png) · [Excel](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/main/reports/liu-fig2/Excel/60MHz_20mm.xlsx) |

13.56 MHz의 30–80 mm는 모두 1,000 RF 측정 상한에서 종료해 전체 수렴 기준을 충족하지 못했습니다. 60 MHz 12·14 mm는 각각 120·80 RF의 탐색 측정이며 12 mm는 9구간의 희소 표본입니다. 15·20 mm는 기존 기준을 통과한 220 RF 자료입니다. 소멸한 13.56 MHz 20·25 mm 및 60 MHz 10·11 mm, 미완료 조건과 별도 150 V PSR 계산은 제외했습니다.

<details>
<summary>데이터 구조와 검증</summary>

- **패널 (a)**　`Ionization`은 충돌 단면적, 전자 속도와 중성기체 밀도로 누적한 이온화율 기댓값(m⁻³ s⁻¹)입니다. 각 간극에서 전체 측정의 위상평균을 네 번 반복했습니다. 한 전자가 만든 이온화 사건의 위치가 아닙니다. 공간 원점은 접지면입니다.
- **패널 (b)**　`Phase`와 `Sheath4T`에서 E100은 전극부터 |평균 E| > 100 V/m가 처음 끝나는 선형 보간 위치, N80은 평균 ne / 평균 ni가 처음 0.8에 도달하는 위치입니다. N80은 기존 코드의 반사 판정에 쓰이는 국소 밀도비에서 착안한 보조 기준입니다. 상부 쉬스 두께 s = L − x, 팽창 속도는 ds/dt입니다. 200개 위상을 주기적으로 중앙차분했습니다. 그림은 평활 전 값입니다. 9점 3차 평활 후의 속도는 보조 열에 넣었습니다. 열 이름의 ms는 m/s를 뜻합니다.
- **패널 (c)**　`Track`의 `t_RF, x_mm`과 `t_K_RF, K_eV`를 각각 사용하세요. 원래 코드의 속도는 위치보다 0.5 PIC 시간 간격 앞섭니다. 총 운동에너지는 세 방향을 모두 포함합니다. 전자 한 개당 4주기 2,000점입니다. 시작 에너지 대비 전기장 일과 충돌 변화의 합을 대조한 최대 오차는 1.4 × 10⁻¹⁰ eV 미만입니다.
- **선정**　전자 UID 해시로 약 1/16은 사건, 약 1/1,024는 측정 초반 5주기의 상세 궤적을 저장했습니다. 첫 4주기와 마지막 4주기 중 결측 없는 창을 비교했습니다. 연속 무충돌 구간에 속하는 완전한 왕복의 수, 1 RF 근처의 왕복 수, 양측 교대 반사 수 등을 우선했습니다. 에너지 변화의 부호는 선택에 쓰지 않았습니다. 선택표는 `Selection`입니다. 15 mm의 별도 예시는 충돌을 포함한 교대 반사를 비교하기 위해 추가했습니다.
- **시간과 기록**　`Turns`, `Returns`의 RF는 선택 창 시작, `AllRuns`, `Strict`, `StrictContacts`의 RF는 측정 시작, `*_rel_RF`는 구간 첫 상부 출구 기준입니다. 15 mm의 구간 390은 최초 진입이 측정 전이어서 독립된 첫 출구 K를 빈칸으로 남겼습니다. ΔK는 왕복 장부에 남아 있습니다.
- **시트**　`AllRuns`는 구간별 총합, `Strict`는 구간 내 개별 왕복, `StrictContacts`는 양쪽 반사 기록입니다. 통합 Excel의 `WorkByMotion`, `RunBudget`, `Histogram`은 각각 팽창·수축 분류, 구간 에너지 수지, 분포 그림의 근거입니다. 모든 빈칸을 결측으로 취급하세요.
- **이력**　75·80 mm는 복구된 700·220 RF 집계와 이후 측정을 기간으로 가중한 전체 위상평균입니다. 각 주기를 별도 복구한 자료가 아닙니다. 측정 길이가 다른 간극은 각자의 평균만 사용했습니다.

</details>

[13.56 MHz 원본 보고서](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/blob/572f7bd8380b03916c8361aedf1d96dce74396c9/results/261124_BRH_gap20-80_step5/README.md) · [실행 조건](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/blob/572f7bd8380b03916c8361aedf1d96dce74396c9/results/261124_BRH_gap20-80_step5/run.json)　[60 MHz 원본 보고서](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/blob/7399941add79efbc7a94e2b32c8964d1cb79f23c/results/261222_BRH_gap10-20_step1_V250/README.md) · [실행 조건](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/blob/7399941add79efbc7a94e2b32c8964d1cb79f23c/results/261222_BRH_gap10-20_step1_V250/run.json)　

[계산 방법과 그림 생성 코드](code/README.md) · [입력 파일과 검증값](analysis.json) · [파일 SHA256](SHA256SUMS.txt)
