# RESEARCH_STATE — SGLC × SlideSLAM (2026-12-01)

## 목표 및 범위
- 장기 투고 목표: IEEE Robotics and Automation Letters (RA-L). 투고 일정과 논문 채택은 미확정.
- 연구 질문: 불완전한 객체 관측과 반복 구조에서 semantic/geometric object relationship을 사용하여 object-map matching의 정확도·연산/메모리 효율을 함께 개선할 수 있는가?
- 개발 기반: SlideSLAM의 sparse object map → SlideGraph/CLIPPER. 비교·방법론 참고: SGLC global scan descriptor. **양자를 동일한 입력의 동등 baseline으로 간주하지 않는다.**
- 이 문서의 정보원은 GitHub에 공개된 AISL 연구 기록 및 Notion 일지. **MacBook Codex의 미커밋 최신 소스·Ubuntu 원자료를 직접 확인하지 못했음.**

## Track A — SGLC / KRoC 2027
- KRoC 2027 논문 제출 완료; 심사/채택은 미확정.
- 231D=객체 수 3D + 6 relation histograms ×30D + background 48D. Car–Car 30D 블록 제거 후 L2 renormalization과 FP16 적용 → 201D.
- 같은 FP16 저장 방식 기준 462→402 B/scan (−12.99%).
- SemanticKITTI Seq05·07 GT-positive queries 453개: Hit@1 396/453 (87.42%) → 406/453 (89.62%); Hit@5 438/453 (96.69%) 유지.
- Stop1/Stop2 FirstGT 365→375, 368→379 (분모 453). 검증 Calls 1,216→1,280 및 1,762→1,878, 누적 Graph time 10.58→11.22s 및 15.46→16.67s (증가).
- Seq06 cross-window: positive 1,190쌍, negative 240,128쌍; Pair AP 0.96589→0.97992, Max F1 0.90568→0.92839.
- 주의: Seq06은 Car–Car 관계 선택에도 사용되어 독립 미사용 시험이 아님. Car–Car의 보편적 불필요함, 전체 SLAM 가속, 실제 peak RSS 절감은 미입증.

## Track B — SlideSLAM / Mac Codex
- 공식 코드 재현 및 실제 SlideGraph→CLIPPER 실행 확인; seq05/07 native backend 지도와 실제 정합 결과가 있음.
- 2026-11-09 seq05 두 쌍/seq07 두 쌍의 native 입력에서 실제 후단 승인 4/4 (각 방향/반복으로 32 호출). Seq05 XY 변환 오차 0.822/0.360m, Seq07 0.156/0.221m; 원 논문 전체 SLAM 재현 아님.
- 기존 거리 하한 후보 배제는 원래 descriptor 후보·선택·승인을 보존하는 일부 조건에서 resident 요청시간 감소: 비중복 seq06 A→B 3.553→1.656 ms, B→A 3.554→1.553 ms. Peak RSS 절감 근거 없음.
- 상대 높이 0.5m hard gate는 참 후보를 제거(21→18, 20→19)했으므로 안전한 기본 방법으로 채택하지 않음. 단순 direct descriptor selection은 기존 개발 seq06 승인 손실.
- Seq05 ROS backend input replay pose 198개 기준 일치. Seq07 replay는 115/118/117 출력 불일치 및 마지막 timestamp 누락 이슈. 기록된 backend 입력 재생이지 end-to-end SLAM은 아님.
- 기존 repo의 SlideSLAM/CLIPPER 코드·실행 스크립트·bag·GT 일부는 연구실 Ubuntu 로컬에 남아 있어 GitHub만으로 전 실험 재현 불가.


## 2026-12-02 Codex Step 2 — Relative Geometry audit (user-supplied summary; raw files not yet inspected)
- Milestone 2④ sparse object map interface audit. **Decision B: conditionally usable**, not complete Milestone 2 or RA-L method validation.
- Six Seq05/07 maps: **7,037 same-timestamp jointly observed object pairs** with verified ID, track, pose lineage. XY/3D distance variation, observation gap, track changes, pose transformation analyzed; same rigid pose 3D distance invariance checked.
- Prior Step 1: final cuboid 474/474, frontend observation 34,897/34,897, backend pose timestamp 1,023/1,023 linked; 126 final cuboids have multiple frontend tracks. Input-vs-backend same-time pose difference up to 0.295m (not a covariance estimate).
- Main blocker: frontend accumulated observations and multi-track joins may induce repeated shared measurement dependence. Sample of 7,037 object pairs is not necessarily 7,037 statistically independent examples. Distance spread/MAD is **not calibrated uncertainty/covariance**.
- No GT/CLIPPER/new matching method run in this step; no performance gain established. Cylinder lineage not covered.
- Grounded local output names, not present in public repository: `stage2_relative_geometry_20261202_001/RESULTS.md`, `RESULT.json`, `PAIR_METRICS.jsonl`, and updated `CODEX_HANDOFF.md` / `STATUS.md`.
- **Next decision gate (Step 3):** identify *new scan* distinct measurement contributions vs accumulated frontend fit; map observation source/time/track → final cuboid revision and backend pose history; check train-on-earlier-observation / evaluate-on-later-distinct-scan without GT leakage. Stratify single vs multi-track, measure effective independent scans and map/pose correlated effects.
- If truly independent co-observation evidence exists: assess whether robust spread/support or track ambiguity predicts *future* relation error and correspondence quality. Else deprioritize covariance-based gate. Keep SlideGraph and CLIPPER unmodified during audit.

## 2026-12-02 웹 GPT — 통계 평가 프로토콜 사전 고정
- [Step 3 leakage-controlled prospective stability protocol](experiments/step3_statistical_protocol_20261202.md) 신규 작성.
- 핵심 평가: 이전 raw-scan 관측 기반 relation stability → **이후 신규 스캔**의 XY 거리 차를 예측하는가. 단순 covariance 추정/SlideSLAM 성능과 혼동 금지.
- 최종 backend map row가 미래 관측을 포함해 만든 값이면 과거 예측 특징에서 배제. Row ID는 평가 후 계보 추적 라벨로만 제한.
- 7,037개 관계쌍은 iid sample 아님. Seq05/07 두 sequence만으로 좁은 confidence interval이나 범용 일반화 주장 불가.
- H1/H2 (예측력/track ambiguity 추가 정보) 통과 후에만 H3/H4 (CLIPPER 정확도/처리 비용)로 넘어감. P0~P4 대조와 M0~M4 대조 규약은 별도 문서 참조.
- Codex Step 3 원시 자료와 분리 결과는 아직 확보하지 못했으므로 결과/효과를 단정하지 않음.

## 통합 원칙
1. 데이터 계층 통합부터: object class, center, observation count/source, optional covariance, time, map frame, provenance. 원시 LiDAR/배경 특징과 단순 object map을 혼동하지 않음.
2. 공통 평가 규약: 데이터 분할/GT·positive/negative·frame exclusion·paired outputs·latency 범위·peak RSS·재현 해시를 사전 고정.
3. 방법/코드 결합은 독립 offline ablation 뒤 진행. SGLC 201D를 SlideGraph에 그대로 주입하지 않음.
4. KRoC 제출 성과와 RA-L의 신규 기여를 구분. 기존 비용 절감 실험을 독립적인 새 이론으로 포장하지 않음.

## 2026-12-01 후보 결정 (provisional, NOT proven)
- 우선 구현·검증: **observation-uncertainty calibrated semantic/geometric relation consistency**. 객체 중심/관측 반복의 불확실성을 이용해 matching 후보쌍 간 거리를 표준화하고 CLIPPER 입력 대응의 신뢰도를 평가하는 아이디어.
- 백업: 기존 lossless distance lower bound pruning 최적화 (신규성 낮음); SGLC 관계 블록 선택의 object-map 적용 (입력 불일치 위험).
- 우선 검증의 의미: 오프라인 가능성 실험 시작. 실제 신규성, 정확도 이득, latency 이득을 아직 주장하지 않음.

## 첫 실행 게이트
- [ ] Codex의 현재 working tree 상태, SlideSLAM source SHA, 환경/명령, raw logs와 현재 branch를 확인해 이 문서와 대조.
- [ ] Seq07 backend replay 누락 원인과 baseline invariance를 점검.
- [ ] per-object covariance 또는 신뢰도 산출의 source/누락/상관관계 검증. 측정 없으면 임의 값으로 실제 성능 주장 금지.
- [ ] 동일 원본 candidate pair에 대해 fixed threshold vs normalized uncertainty gate를 비교. 무손실 gate, hard height gate, uniform weighting도 대조.
- [ ] 미사용 시퀀스의 TP/FP, matching precision/recall, transform error, latency, RSS; 실패 사례 분석.
- [ ] 새 기여의 선행연구 차별점 및 KRoC 중복성 별도 문헌 조사.
- [ ] 개선이 불안정하면 신규 후보 채택 보류.

## 출처
- [SGLC / KRoC 결과 및 SlideSLAM 11월 후속 연구일지](../../README.ko.md)
- [SlideGraph→CLIPPER 2026-11-06~16 근거](experiments/stage2_slidegraph_clipper_20261106_16.md)
- [Notion 석사 개인 연구](https://app.notion.com/p/388c388e8d7181259571f054730a8512)
