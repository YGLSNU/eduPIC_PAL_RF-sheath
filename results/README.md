# eduPIC · 플라즈마 시뮬레이션

[전체](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath) · [60 MHz](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/tree/results/20mTorr-60MHz-topRF) · [13.56 MHz](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/tree/results/20mTorr-topRF) · [75 mTorr](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/tree/results/75mTorr) · [코드](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/tree/simulation/20mTorr-topRF)

상부 RF 시뮬레이션 코드와 실행 관리 도구를 보관하는 브랜치입니다.

**[그래프별 복사 · Excel 다운로드용 보고서](https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/main/reports/eduPIC-report.zip)**　ZIP을 풀고 `eduPIC.html`을 열어 주세요.

## 주요 결과

| 실행일 (KST) | 연구 조건과 보고서 | 상태 |
|---|---|---|
| 2026-12-22 | [BRH · 60 MHz · 10–20 mm · 1 mm 간격 · 250 V](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/blob/results/20mTorr-60MHz-topRF/results/261222_BRH_gap10-20_step1_V250/README.md) | 계산 중 |
| 2026-11-26 | [PSR · 60 MHz · 15 mm · 1–64차 고조파 · 150 V](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/blob/results/20mTorr-60MHz-topRF/results/261126_PSR_gap15_f60_V150/README.md) | 측정 상한·기준 미충족 |
| 2026-11-24 | [BRH · 13.56 MHz · 20–80 mm · 5 mm 간격 · 250 V](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/blob/results/20mTorr-topRF/results/261124_BRH_gap20-80_step5/README.md) | 측정 상한·기준 미충족 |

<details>
<summary>이전 계산과 검증 기록 (8개)</summary>

| 실행일 (KST) | 연구 조건과 보고서 | 상태 |
|---|---|---|
| 2026-12-18 | [BRH · 60 MHz · 10·15·20 mm · 250 V](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/blob/results/20mTorr-60MHz-topRF/results/261218_BRH_gap10_step5_V250/README.md) | 측정 종료 |
| 2026-11-23 | [Bounce resonance heating · gap 스캔 · 25–120 mm](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/blob/results/20mTorr-topRF/results/261123_BRH_gap25-120/README.md) | 체크포인트 중단 |
| 2026-11-20 | [소멸 원인·압력 대조 진단](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/blob/results/20mTorr-topRF/results/261120_loss-check/README.md) | 과도구간 진단 |
| 2026-11-20 | [gap40 mm 전압 비교](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/blob/results/20mTorr-topRF/results/261120_gap40_V100-500/README.md) | 통계 기준 충족 |
| 2026-11-19 | [gap25 mm 전압 비교](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/blob/results/20mTorr-topRF/results/261119_gap25_V100-300/README.md) | 전자 소멸 |
| 2026-11-18 | [수렴 상태 이후 5 RF 측정](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/blob/results/75mTorr/results/261118_measure5/README.md) | 측정 종료 |
| 2026-11-18 | [통계 기준에 따른 추가 측정](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/blob/results/75mTorr/results/261118_measure120/README.md) | 통계 기준 충족 |
| 2026-11-17 | [기본 조건 초기 실행](https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/blob/results/75mTorr/results/261117_initial/README.md) | 미완료 |

</details>

[결과 등록 안내](../docs/RESULTS_GUIDE.md) · [점검 이력](../docs/RESULT_AUDIT.md) · [브랜치 이력](../docs/MIGRATION.md) · [원본 코드와 논문](../docs/UPSTREAM.md)
