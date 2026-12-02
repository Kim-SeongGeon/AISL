# RA-L 선행연구·신규성 위험 1차 검토 (2026-12-01)

> 범위: GitHub 연구 상태 문서와 공개 초록·공식 프로젝트/코드 설명 대조. 논문 전체 구현이나 MacBook 로컬/Ubuntu 미동기화 코드 검증은 포함하지 않음. 문헌 전수조사 완료가 아님.

## 1. 확인한 연구 출처
1. CLIPPER — P. C. Lusk et al., ICRA 2021, pairwise geometric consistency/maximum clique, **weighted compatibility graph** 사용 가능. https://github.com/mit-acl/clipper
2. SlideSLAM — X. Liu et al., *Sparse, Lightweight, Decentralized Metric-Semantic SLAM for Multi-Robot Navigation*, sparse object-map 기반 loop closure/merging. https://xurobotics.github.io/slideslam/
3. SGLC — N. Wang et al., IEEE RA-L 2024, semantic graph + background scan descriptor. https://arxiv.org/abs/2407.08106
4. **Open-Set Semantic Uncertainty Aware Metric-Semantic Graph Matching**, ICRA 2025. 저자 초록에서는 객체별 불확실성과 기하 관계를 결합해 object-level loop closure를 다룸. https://arxiv.org/abs/2409.11555 및 https://ieeexplore.ieee.org/document/11128388/
5. **A Semantic-Geometric Graph Descriptor for Robust LiDAR Place Recognition and Loop Closure Detection**, IEEE T-ITS, 2026-08-28 온라인 발표. 의미/기하 graph descriptor 및 계층적 matching. https://ieeexplore.ieee.org/abstract/document/11670325
6. **SGRO: Semantic–Geometric Consistency Loop-Closure Detection and Robust Observation-Factor Modeling for Multi-Robot Distributed Object-Level Semantic SLAM** (2026). 해당 출처는 SlideSLAM을 baseline으로 표기하며 semantic-geometric consistency + observation factor를 다룸. https://www.fujipress.jp/jaciii/jc/jacii003000062138/
7. **SURE: Semantic- and Uncertainty-Aware Registration Network for Robust Outdoor LiDAR Alignment**, Information Sciences, 2026-11-05. semantic reliability와 correspondence uncertainty를 정합 과정에 활용. https://www.sciencedirect.com/science/article/pii/S0020025526007176

## 2. 현재 알고리즘 A의 신규성 평가
- `|d_A-d_B| / sigma_rel <= tau`만으로는 **novelty 매우 낮음**: normalized geometric residual/uncertainty-aware matching, weighted compatibility graph 자체는 기초적·관련 연구 존재.
- 특히 SGRO는 **SlideSLAM 직접 비교 연구**이므로 원문 구현/실험 조건을 반드시 대조할 것. 공개 요약 수준에서 방법과 실험 설정의 차이까지 완전히 판정할 수 없음.
- covariance는 최종 7D object map에 없음. per-track raw observation/hit은 존재하지만 shared pose correlation 및 map update를 분리하기 전에 독립 공분산으로 해석 불가.
- 현재 prototype `uncertainty_relation_gate.py`의 **`z<=tau` 단일 조건**은 큰 covariance면 거리 차가 큰 가짜 후보도 수락할 수 있음. 추후 conservative cap(물리 거리 상한), calibration/abstention 등의 통제가 필요하지만 그것만으로 신규성 확보가 되지는 않음.
- 기존 SlideGraph 2D XY 거리와 prototype 3D XYZ 거리 정의가 다름. 비교 전 **XY-only baseline 및 입력 단위**를 확정해야 함. z 차원 확장은 별도 ablation.

## 3. 검토할 연구 질문 (가설; 확정된 기여 아님)
'서로 다른 시점에서 부분 관측된 객체 관계의 안정성을 **실제 원시 관측 이력과 map/pose 갱신 출처**로 추정하고, 확실한 대응을 우선 검증하면서 애매한 대응을 보류하여 false acceptance를 억제하고 계산 비용을 관리할 수 있는가?'

이는 원시 관측 lineage가 연결되고 안정성 proxy를 독립적으로 검증할 수 있을 때만 시험.

## 4. 실험 순서와 표준 대조
**Gate 0 — 자료 계보**: Source observation-ID → native track → final 7D map row의 결정적 연계, timestamp/frame, backend pose update, map row revision. 연결 불확실 사례는 'unknown'으로 유지.

**Gate 1 — 평가 고정**: 기존 candidate set/CLIPPER solver/원본 승인 기준을 고정. benchmark split에서 동일 pair, GT와 non-overlap negative, source SHA, 원본 score를 보존. Seq05/06/07의 기존 실험과 완전히 독립인지 명시.

**Gate 2 — candidate-level offline**: (a) 원본 고정 거리, (b) 원본 무손실 distance lower-bound (동등 후보 기준), (c) uniform relaxed threshold, (d) observation-based calibrated confidence/abstention, (e) covariance-based if source valid. 동일 GT의 true/false candidate pair, accepted false loop, relative pose XY/yaw/3D, recall/precision/F1, runtime/peak RSS 측정. GT는 평가 후에만.

**Gate 3 — 시스템**: 동일 loop closure constraints 및 trajectory ATE/RPE, 전체 latency/memory; 성공 시에만 'SlideSLAM 통합 효율 개선' 주장.

## 5. Go/No-Go (논문 기여 확정과 별개)
- Feasible: 실측 source로 관측 신뢰도 산출이 가능하고, 개발 데이터로 정한 규칙이 독립 test에서 낮은 false-acceptance와 적정 recall을 보일 것.
- Review-needed: confidence 추가 구현에 따른 wall-time과 RSS 비용을 측정하고 baseline의 정확한 scoring/solver semantics 확인.
- No-go: 관측 lineage가 연결 안 됨; covariance 임의 도입; 단순 임계값 완화와 같은 결과; 독립 입력에서 개선 미재현; SGRO 및 ICRA 2025 대비 명확한 차별점 없음.

## 6. 다음 Codex 인수인계
1. 읽기 전용 lineage 및 pose-consistency 확인을 먼저 수행.
2. 결과가 나오기 전에는 C++ SlideGraph/CLIPPER 변경 금지.
3. 2D XY 기하 잔차 정의와 최종 지도 frame, object covariance 유효성을 검증.
4. 확인된 기초 통계(원본 후보 수/참 대응/거짓 승인/요청 비용)를 단일 JSON/CSV manifest로 export하고 결과 provenance 기록.
5. 문서 `CODEX_HANDOFF.md`에 검증 완료/불가능/미확인 구분.

## 출처 및 관련 로컬 상태
- [RESEARCH_STATE.md](../RESEARCH_STATE.md)
- [ALGORITHM_CANDIDATES.md](../ALGORITHM_CANDIDATES.md)
- [SlideGraph→CLIPPER 11/06~16](stage2_slidegraph_clipper_20261106_16.md)


## 7. 2026-12-02 — 본문 확인을 통한 정밀 신규성 점검

### 7.1 ICRA 2025 — Singh & Leonard
원문(HTML): https://arxiv.org/abs/2409.11555
- 메인 불확실성은 **open-set visual semantic embedding의 불확실성**으로, latent DINO feature의 uncertainty를 추정·추적함.
- Node affinity: uncertainty-weighted cosine similarity, Mahalanobis, Bhattacharyya; edge affinity는 두 객체 간 거리 차이를 이용한 Gaussian 점수 `exp(-(d1-d2)^2/sigma)`.
- 그래프 matching과 Hungarian hard assignment, KITTI에서 20-object subgraph 대 605-object full map의 예제를 포함함.
- 이 연구를 **객체 중심점 위치의 cross-covariance를 정확히 모델링한 연구**라고 적으면 안 됨. 그러나 object-level uncertainty + geometry graph matching은 선점된 아이디어임.

### 7.2 SGRO — Yang et al. JACIII 30(6), 2138–2148 (published 2026-11-20)
원문(full HTML): https://www.fujipress.jp/jaciii/jc/jacii003000062138/?full=1
- SlideSLAM이 직접 baseline이며, 두 로봇 RGB-D Gazebo indoor simulation에서 비교함.
- Frontend triangulation vertex descriptor: semantic category, size magnitude `rho=||size||`, vertex-to-triangle-center distance; matching threshold로 1차 대응쌍 확보.
- Candidate-pair consistency: object pair 간 거리 차 `Delta d=|d_ij(A)-d_kl(B)|`와 Gaussian score `exp(-Delta d²/sigma²)` → consistency graph 및 최적 subset.
- Relative planar pose solve 이후 inlier support `n` 및 normalized overlap `q=n/min(N_i,N_j)` 평가.
- **Tentative → stable → refinement**의 반복 변환 확인: translation/yaw agreement, 최소 반복 확인 횟수, inlier/quality improvement. 따라서 '같은 loop를 반복해서 확인한다'는 것 자체도 신규성이 낮음.
- Backend에서 cuboid/ellipsoid shape-specific factors와 크기 log residual, principal-axis separability 기반 rotation weight를 사용함.
- 실험 외삽 주의: indoor simulated dual robot 위주이고 outdoor/real robot, dynamic objects, large scale/generalization은 원문에서도 한계로 밝힘. 이것이 우리 연구의 실험 차별화 기회일 수 있으나 **새 방법론의 독립적인 기여를 대신하지는 못함**.

### 7.3 SGGD — IEEE T-ITS 27(11), 2026-08-28 online
https://ieeexplore.ieee.org/abstract/document/11670325
- triangle의 invariant geometry와 semantics를 통합한 descriptor, hierarchical matching, geometric consistency+node type+semantic similarity, coarse-to-fine pose estimation.
- 단순히 'triangle + semantics + geometry' 사용만으로 novelty 주장 불가.

### 7.4 이 검토에 따른 변경 사항
- **미채택**: Covariance-normalized residual only; 반복 변환 확인만 추가; 클래스·크기·삼각형 descriptor 조합만 새로 만듦.
- **검토 가설**: 실제 LiDAR 객체의 동일 시점 공동 관측으로 구한 관계거리 안정성(지원 횟수, robust spread, track lineage ambiguity)이 false matching과 직접 연관되는지 확인.
- 단, 관계거리의 시간 안정성 및 이를 confidence weighting에 사용하는 일반 아이디어도 선행연구가 있을 수 있음. *신규성 검증 완료가 아님.*
- 단순히 저신뢰 관계를 무시하는 규칙이 hard gate로 참 후보를 제거할 위험도 함께 평가.
- **조건부 차별점**: 'uncertainty를 쓰는 매칭'이 아니라 *원래 SlideGraph의 신뢰할 수 없는 track merge/partial observation을 실제 관측 근거로 식별하고 대응선택과 latency·false-loop를 함께 최적화하는 구체적 알고리즘*, 또는 전혀 다른 신규 기여가 요구됨.

### 7.5 실험 사전 등록: Codex Step 2 결과 수령 후
1. **Observability**: 6 native map에서 474 최종 cuboid/34,897 observations/1,023 poses 연결. 126 cuboid에 복수 track 연결. 이는 user-provided Codex audit; 공개 GitHub 원자료 미동기화로 여기서 재계산 못함.
2. **초기 관측 편향 검사**: 동일 프레임 공통 좌표계에서 둘의 거리 `d^t_ij`; 각 object에 독립 최종 map row를 지정한 결과와 섞지 않음. 미확인 correspondence는 unknown.
3. **특징 후보**: `support_ij`(jointly observed distinct frames), `median(d_ij)`, `MAD(d_ij)`, `track_ambiguity`, `pose_revision_flag`. 본래 2D XY matching과 동일한 기준으로 시작. 포인트 분포 scatter≠center uncertainty.
4. **진단통계**: (a) 관계별 temporal spread vs future held-out correspondence error; (b) same vs multi-track; (c) shared-pose-compensated vs backend-map relation; (d) high/low support; (e) nonoverlap false pairs, hard negatives.
5. **계산 비용**: relation feature 생성, 저장 bytes, candidate pruning, CLIPPER solve, total resident request, peak RSS. 사후 GT는 원본 출력 봉인 뒤에만.
6. **선택 기준**: 참 대응 보존/false acceptance/transform error가 개선되더라도 score 계산 비용이 크면 결과 별도 표기. 독립 데이터를 확보하지 못하면 RA-L 일반화 주장 중단.

### 7.6 질문과 응답으로 구분할 사항
- Q: 실제 pose 변화 0.295m를 object covariance에 바로 쓰는가? A: 아니오. 같은 timestamp input vs backend output의 차이는 곧바로 확률 오차가 아님.
- Q: 같은 프레임의 객체쌍 상대 거리는 pose 영향이 없는가? A: **동일한 강체변환이 실제로 둘에게 적용된 경우에 한해** norm 불변. 서로 다른 frame의 물체 중심 추정/track 업데이트는 별도 원인.
- Q: 474/474 lineage면 physical object GT가 확보된 것인가? A: 아니오. backend ID 계보이지 동일 물리 객체의 독립 진실값이 아님.
- Q: SGLC 201D와 SlideGraph 결합을 한꺼번에 연구하는가? A: 아니오. Seq05/06/07 사용 편향과 scan-level vs map-level 표현 차이가 존재해 별도 비교.
