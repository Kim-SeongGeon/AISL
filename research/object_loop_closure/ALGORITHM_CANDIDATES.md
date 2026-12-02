# ALGORITHM_CANDIDATES — RA-L novelty gate (2026-12-01)

> **2026-12-02 상태 변경:** 아래 '후보 A 첫 검증 선택'은 12월 1일 시점의 기록이다. Codex Step 3 결과 C: 누적 fit의 원시 point ID/scan 출처와 backend revision 기록이 없어 독립 관측 관계 MAD·covariance를 검증할 수 없음. 따라서 A의 **주력 개발은 보류**. 별도 환경에서의 제한적 신규 scan 계측 가능성만 조사하고, 주력은 SlideGraph→CLIPPER의 hard-negative/false-loop 실패 원인과 검증비용을 정량 파악한 뒤 차별화된 연구 문제를 재선정한다. Existing distance lower bound는 efficiency baseline이며 그 자체로 RA-L 신규 기여가 아니다. 자세한 상태는 [RESEARCH_STATE.md](RESEARCH_STATE.md) 참조. 아직 대체 알고리즘을 선정하거나 검증한 것은 아니다.

## 문제 정의
SlideGraph의 관계 대응 생성에서 같은 semantic class/유사한 객체 배치가 반복되거나 관측된 객체 중심의 불확실성이 클 경우, fixed geometric tolerance는 참 대응을 제거하거나 우연히 가까운 거짓 대응을 허용할 수 있다. 관측 불확실성을 과장/추정만 하여 threshold를 넓히면 false positives가 늘 수 있음.

## 후보 비교
| 후보 | 핵심 | 기존 자산 | 신규성 리스크 | 권장 |
| --- | --- | --- | --- | --- |
| A: uncertainty-normalized relation consistency | 원본 객체 관측/center covariance로 거리 보존 잔차를 표준화하고 confidence-aware matching | SlideSLAM track/scan 감사 및 CLIPPER | 불확실성 정합·가중 graph matching 선행연구 많음 | **첫 feasibility 실험 선택** |
| B: exact distance lower-bound pruning | 기존 비교를 수학적으로 안전하게 생략 | 11/10~15 1,000+ paired calls | 기존 optimization 응용에 가까움; 새 과학적 기여 작음 | 속도 baseline |
| C: SGLC adaptive relation pruning to object maps | Car–Car 201D 근거를 object-map 관계 선택으로 확장 | KRoC ablation | 입력 차이; KRoC 중복/검증 편향 위험 | 장기 아이디어 |

## A의 수학적 최소 원형
- 지도 A 객체 i,k의 중심 a_i,a_k 및 중심 covariance Σ_ai,Σ_ak; 지도 B 객체 j,l의 중심 b_j,b_l 및 Σ_bj,Σ_bl.
- 관계 길이 잔차: r = ||a_i-a_k|| - ||b_j-b_l||. 이 값은 각 지도에 대한 개별 강체 회전/이동에 불변.
- u_A=(a_i-a_k)/||a_i-a_k||, u_B=(b_j-b_l)/||b_j-b_l|| (거리 0 근처는 skip).
- 독립 근사에서 분산 v ≈ u_Aᵀ(Σ_ai+Σ_ak)u_A + u_Bᵀ(Σ_bj+Σ_bl)u_B + σ_floor². σ_floor는 검증 자료만으로 calibration.
- 표준화 잔차 z=|r|/sqrt(v); 동일 class 후보 쌍 (i↔j),(k↔l)의 pairwise relation test z≤τ.
- 주의: 공통 pose/correlated tracks에는 분산 합산 독립 가정이 틀릴 수 있음. 가능하면 relative covariance/Jacobian과 cross-covariance를 사용. covariance가 없으면 명시적으로 fixed-distance baseline으로 복귀하고 임의 생성 금지.
- CLIPPER는 해당 compatibility의 downstream 소비자이며, 임의 edge weight를 쓰려면 기존 CLIPPER binary/weighted API 의미를 실제 코드로 검증해야 함.

## Python reference prototype
- [offline uncertainty-normalized relation compatibility](prototypes/uncertainty_relation_gate.py)
- [synthetic unit tests](prototypes/test_uncertainty_relation_gate.py)
- 구현 범위는 **두 대응 후보의 관계 호환성 판정 함수**뿐. 새 검색 pipeline, runtime acceleration, real data 성능이 아님.

## Ablation (same splits/paired inputs)
1. Original SlideGraph fixed relation tolerances.
2. Existing exact distance lower-bound pruning.
3. Proposed normalized uncertainty gate + fixed candidate generation.
4. Uniform inflated tolerance (uncertainty 활용과 단순 문턱 확대를 구분).
5. Oracle-free per-object count/variance ablation; confidence absent fallback; noisy center and partial visibility stress.
- 임계값은 개발 데이터에만 고정, Seq 05/07/06 재사용 여부를 기록. 최종 독립 test에서 threshold 조정 금지.
- 정확도: true correspondences preserved, false candidate pairs admitted, F1, accepted false loops, transform XY/3D/yaw errors.
- 효율성: graph construction, correspondence compatibility, CLIPPER solve, resident request + subprocess wall, peak RSS. 노드 수/후보 수/관측 품질별 분포.
- 시스템: eventual end-to-end loop closure and trajectory ATE/RPE. Pose GT/candidate IDs never used in matching.

## Go/No-Go
- Go only if actual observable covariance exists or an honest proxy calibrated on development data is justified, and there is improvement under held-out scenes with no unacceptable false loop increase, acceptable computational overhead, and differentiation from prior methods.
- No-Go if only artificial Gaussian noise gains, enlarged gate falsely passes negatives, or improvement comes from changing baselines/inputs.
