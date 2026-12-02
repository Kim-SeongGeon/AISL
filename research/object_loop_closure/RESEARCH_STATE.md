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

## 2026-12-02 Codex Step 3 — independent scan audit (user-reported; raw local artifacts not inspected)
- 판정 **C**: 현재 기록만으로 신규 scan의 독립 관측을 신뢰성 있게 분리할 수 없음.
- Step2 동일 시각 관계 7,037쌍 중 두 track 모두 같은 scan에서 2회 이상 갱신된 쌍은 1,363개. 이 값은 **독립적인 1,363개 추정값/표본**을 뜻하지 않음.
- Frontend center는 이전 점을 포함한 누적 fit이며 원본 point ID와 scan provenance가 보존되지 않음. 최종 cuboid revision과 특정 graph pose/track revision을 결정적으로 연결할 기록도 부족.
- Median/MAD, calibration, covariance는 모두 **미확인**. CLIPPER / GT 기반 예측력 / false loop 개선 실험 미수행.
- 원본 source·실험 결과 및 기존 미커밋 파일 6개 보존.
- Mac 로컬 원자료 `stage2_independent_scan_revision_20261202_001/RESULTS.md` 등은 웹 환경에서 읽지 못했으며 아래는 사용자가 전달한 Codex 요약에만 근거함.

### 변경된 우선순위 / 중단 기준
1. 기존 covariance/observation-based relationship gate는 **주력 알고리즘 개발 보류**. synthetic toy 결과를 실제 방법론 성능으로 해석하지 않음.
2. 단발 제한 계측의 가능성만 판단: **별도 worktree/branch 및 별도 결과 경로에서**, point-level scan provenance 및 *new scan only* fit 추적이 실제 구현 가능한지 소규모 재생으로 확인. 기존 6개 미커밋 파일은 건드리지 않음. 확인 뒤 증거가 없다면 본 방향 중단.
3. 병행 주력은 SlideGraph→CLIPPER의 반복 구조·고후보 false match/false accept 및 품질-비용 문제를 진단하는 **새 가설 탐색**. 이미 검증된 exact distance lower-bound pruning은 효율 baseline으로만 재사용. 새 알고리즘/RA-L novelty는 아직 미확정.
4. 다음 단계에서 real labels/held-out scenes/negative loop cases을 확보하고, stock solver와 동일 후보의 정확도 및 전·후단 비용을 독립적으로 검증하기 전에는 속도·정확도 향상 주장 금지.

## 2026-12-02 웹 병행 Step 4 — 실패 유형 및 신규성 대조 기준
- [Step 4 failure taxonomy and novelty gate](experiments/step4_failure_taxonomy_and_novelty_20261202.md) 신규 작성. Codex Step 4 실측 결과는 아직 확인하지 못한 상태.
- 2025-12 sequential SPRT loop validation, 2026 IJRR density map self-similarity pruning, 2026 GLoC graph/clique verification 등을 대조하여 단순 반복 검증·self-similarity filtering·가중 clique alone의 novelty 위험 명시.
- 실제 hard-negative accepted / true-positive rejected / high-scoring repeated-object ambiguity의 **검증된 사례 존재 여부**부터 판단. Raw triangle match count ≠ unique correspondence ≠ independent competing pose hypotheses.
- 구분할 실패 라벨: F0 candidate 0, F1 low compatible graph, F2 duplicated raw rows, F3 accepted but pose wrong, F4 accepted true negative, F5 rejected true positive, F6 runtime/memory, F7 repeated semantic geometry, F8 competing alignment hypotheses, F9 evidence unavailable.
- 새 제안 후보 D(ambiguity-aware selection), E(relation distinctiveness), F(budgeted verification)는 **조건부 연구 문제**일 뿐 알고리즘 선택/성능 주장이 아님. 소수 고정 사례만으로 통계 일반화 금지.

## 2026-12-02 Codex Step 4 — duplicate-support bottleneck (user-supplied summary)
- Track A **B**: 15s replay with 99 new-scan point records, 87 new-scan-only center calculations; raw point IDs, physical identity, covariance unverified. Uncertainty gate remains non-primary.
- Track B representative: triangle-derived raw candidate **531 rows vs 133 unique tentative correspondence keys**, score **7.19ms** and solve **1.52ms**; these times refer to labeled portions of one scenario, not complete SLAM or broad average. Mean ~3.99 raw rows per unique key; extra-row share ~75.0%; no speed gain measured for compression.
- Dedup may change CLIPPER weighted compatibility, objective and accepted transform; unique tuple preservation does not imply exact optimizer/acceptance equivalence.
- **SGRO 2026 already merges duplicate triangle correspondences before consistency graph**. Plain hash-dedup is not stand-alone RA-L novelty.
- Next **read-only source audit / separate isolated offline comparison**: verify exact 531→133 path and matrix shape, per-key support, solver baseline score/selection and post-hoc transformation parity, real profiling; no C++ integration until validity checked.
- [Detailed feasibility, risk and experiment gates](experiments/step4_duplicate_support_decision_20261202.md); Mac-local `STEP4_FEASIBILITY.md` / `MATCHING_FAILURE_AUDIT.md` unavailable in web environment; original dirty 6 files preserved.
- Lead method remains **unselected**. Exact objective-preserving quotient compression, support-aware distinctiveness or changed problem formulation need separate novelty proof and held-out hard-negative evidence.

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
