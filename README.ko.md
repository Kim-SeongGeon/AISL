# AISL의 여정

## 석사 개인 연구

[재현·실험 설정·평가 스크립트](./research/object_loop_closure/) · [학습·논문·연구 판단·랩미팅 기록 (Notion)](https://app.notion.com/p/388c388e8d7181259571f054730a8512)

[![KR](https://img.shields.io/badge/README-한국어-blue)](./README.ko.md)
[![EN](https://img.shields.io/badge/README-English-red)](./README.md)

<img src="https://capsule-render.vercel.app/api?type=waving&color=413fd9&height=150&section=header&text=&fontSize=32" />

## 🧠 AISL 프로젝트에 대해서

### 🎯 주요 목표

### 🧰 도구

### 🛠 기술 스택
**Languages**  
![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=Python&logoColor=white)

<p><br></p>

---

## 2026년 12월 1일 — KRoC 2027 제출 및 SGLC 후속 실험 정리

### 📝 진행 상태
- [x] SGLC 231D → 201D 의미 관계 특징 선택 및 정량 평가
- [x] SemanticKITTI 시퀀스 05·06·07 실험 근거 점검 및 KRoC 2027 논문 제출
- [x] SlideSLAM ROS backend/replay 입력 및 인터페이스 감사
- [ ] 독립 평가 시퀀스와 전체 SLAM 통합 정량 검증

### 📌 SGLC 경량 디스크립터: 주요 결과
- 원본 SGLC 231D: 객체 수 3D + 6종 관계 히스토그램 각 30D(합계 180D) + 배경 48D. 관계별 ablation 결과 해당 평가 조건에서 Car–Car 30D 제거를 선택함. 남은 201D 벡터는 L2 재정규화 및 FP16 저장을 적용했음.
- FP16 저장량 **462 B → 402 B (−12.99%)**. 기술자 표현·저장량 절감이지 전체 SLAM 메모리·실시간 처리 개선의 증거는 아님.
- Seq 05·07 GT-positive 453개: Hit@1 **396/453 (87.42%) → 406/453 (89.62%), +2.21%p**; Hit@5 **438/453 (96.69%)** 유지.
- Graph Verification FirstGT: Stop 1 **365/453 (80.57%) → 375/453 (82.78%)**; Stop 2 **368/453 (81.24%) → 379/453 (83.66%)**. Stop 1/2는 검증할 후보 최대 1/2개와 수락 시 조기 종료를 의미함.
- 누적 Calls 및 Graph time 증가: Stop 1 **1,216→1,280 / 10.58→11.22 s**, Stop 2 **1,762→1,878 / 15.46→16.67 s**. 검증비용 감소 주장은 하지 않음.
- Seq 06 Cross-window (Positive 1,190쌍 / Negative 240,128쌍): Pair AP **0.96589→0.97992 (+1.40%p)**, Maximum F1 **0.90568→0.92839 (+2.27%p)**.
- Random30 대조, 여섯 관계 제거 ablation, 동일 프로세스 반복 C++ 시간 측정, FP16 정확한 결과 패리티 등을 점검함. 시간 단축은 시퀀스/실행 조건에 따라 일관되지 않았으며, Seq 06은 관계 선택에도 활용돼 독립 미사용 테스트로 해석하지 않음.

### 📌 SlideSLAM 연계 감사 및 ROS backend 재생
- ROS Noetic의 SlideSLAM Docker 컨테이너에서 sloam / object_modeller / scan2shape_launch 패키지, launch, mount, ROS topic과 loop closure 인터페이스를 확인함. 아직 SGLC와 SlideSLAM을 결합한 전체 SLAM 성능을 검증한 것은 아님.
- Seq 05/07 backend, native_input, native_map bag 6개를 최종 경로에서 확인했음. 최초 MISSING 출력은 잘못된 루트/접근 경로 문제였음.
- Step 60 입력 replay에서 Seq 05 /robot_0/sloam/map_pose **198개**, Seq 07 **117개** 기록. 초기에 rosbag play가 pause/input 문제로 실패했으나 stdin 수정 후 재생 성공. 이 재생은 전체 SLAM이 아닌 **기록된 backend 입력 replay**임.
- Step 61 Seq 05의 198개 pose timestamp는 baseline/replay가 모두 일치하며 위치·회전 차이는 0. Step 63~66 Seq 07은 baseline 115, native map 118, replay 117 pose로 완전 일치하지 않았고, 마지막 입력 timestamp **1730779829.356992508**의 replay pose/timing 누락을 확인함. replay 대기 6→25초 변경으로도 해결되지 않았음.
- Step 67~76에서 KRoC 실험 근거 ZIP, 관계 블록·라벨 순서, Random30, Seq 06 평가 프로토콜/출처를 감사했음. 일부 기존 스크립트의 관계 라벨 순서 불일치와 독립 holdout 검증 미완료를 명시함.

### ✅ 결론
기술자 저장 효율성과 평가 범위 내 장소 인식 정확도는 개선됐으나, Graph Verification 비용, 전체 SLAM 실행시간, ATE/RPE, SGLC–SlideSLAM 완전 통합 성능은 개선이 입증되지 않았음. 기존 11월 6~16일 SlideGraph→CLIPPER 기록은 [마일스톤 2 실험 문서](./research/object_loop_closure/experiments/stage2_slidegraph_clipper_20261106_16.md) 참고.

<p><br></p>

---

## 2026년 11월 5일

### 📝 할 일 (2026-11-05)

- [X] Object Budget 적용 후 Sequence 05에서 발생한 수행시간 증가 현상 재검증
- [X] Budget 0 / 10000 / 24 / 32를 교차 순서로 반복 실행하고 Pair별 처리시간 비교
- [X] `loop_pairs_similarity()` 단계별 C++ Profiling 및 `load_cloud()` 세부 계측
- [X] Pair 100의 단독 실행과 이전 99개 Pair 처리 후 실행 비교
- [X] 마지막 성능 진단의 한계 정리 및 Semantic/Geometric Object Descriptor 경량화 연구로 방향 전환
- [ ] 독립적인 경량 Descriptor 프로토타입과 동일 차원·동일 연산 예산 Baseline 설계

### 📌 메모

#### Object Budget의 예상과 다른 실행시간 변화 분석

**1. 문제와 교차 반복 검증**

전날 실험에서 Object Budget-24의 평균 객체 수는 감소했지만 Sequence 05의 전체 처리시간은 증가했음. 객체가 실제로 제거되지 않은 Pair에서도 증가가 나타나 단순한 객체 개수 감소 효과로 설명하기 어려웠음. 실행 순서 편향을 줄이기 위해 Budget 0 / 10000 / 24 / 32를 서로 다른 순서로 4회씩 반복하고, 각 실행에서 동일한 200개 Pair를 비교했음.

| Budget | 평균 내부 처리시간(ms/pair) | 표준편차(ms) | Baseline 대비 |
|---|---:|---:|---:|
| 0 (Baseline) | 5.0581 | 0.0283 | 기준 |
| 10000 (객체 제거 없음) | 5.0527 | 0.0968 | 약 -0.1% |
| 24 | 6.9490 | 0.0845 | 약 +37.4% |
| 32 | 7.0002 | 0.0442 | 약 +38.4% |

Budget 24에서는 110/200 Pair, Budget 32에서는 43/200 Pair의 객체 개수가 실제로 변경되었음. 그런데 **객체 개수가 변경되지 않은 Pair**에서도 처리시간이 각각 평균 약 +1.96ms, +1.97ms 증가했음. Budget 10000에서는 이런 증가가 관찰되지 않았음.

**2. C++ 단계별 Profiling**

원본과 기존 Object Budget 실험물을 보존하기 위해 별도 `~/research/SGLC_objprofile`에서 계측 코드를 추가했음. LiDAR 로딩, 클러스터링, 객체 선택, Graph 생성, Descriptor 생성, Matching, Outlier Pruning, RANSAC, Background 검증, 종료 구간을 나누어 측정했음.

| 주요 구간 | Budget 0 (ms/pair) | Budget 24 (ms/pair) |
|---|---:|---:|
| Load | 1.3019 | 2.9126 |
| Clustering | 2.9622 | 2.9906 |
| Object Selection | 0.0005 | 0.0027 |
| Graph Construction | 0.0825 | 0.0602 |
| Matching | 0.0770 | 0.0547 |
| Outlier Pruning | 0.1056 | 0.0531 |
| RANSAC | 0.0085 | 0.0092 |
| Finish | 0.1081 | 0.3793 |
| **계측 구간 합계** | **5.2654** | **7.1113** |

Object Selection의 직접 비용은 매우 작았고 Graph·Matching·Pruning은 빨라졌음. 반면 **Load와 Finish 구간의 증가가 전체 시간 증가에 크게 기여**했음. Finish에는 결과 계산뿐 아니라 지역 객체 정리와 계측 경계의 영향이 섞일 수 있으므로 순수 메모리 해제시간으로 해석하지 않음.

**3. 독립 Pair와 연속 Pair 비교**

객체가 제거되지 않는 Pair 100(객체 수 8개·14개)을 별도 프로세스에서 실행한 결과 Budget 0과 24의 시간 차이는 거의 없었음. 반면 앞선 99개 Pair를 같은 프로세스에서 처리한 뒤 Pair 100을 실행하면 Budget 24의 Load·Finish 및 전체 시간이 증가했음. 같은 관찰은 200개 Pair의 위치별 분석에서도 나타났음.

마지막 Load 세부 계측에서는 연속 실행한 Pair 100에 대해 Budget 24의 전체 시간이 5.4261→8.3124ms로 증가했으며, 내부 측정상 LiDAR 파일 처리·Point 변환과 계측 외 잔여 구간 등이 영향을 받는 것으로 나타났음. 단, 로그 출력, 함수 반환, 메모리 할당 상태, 파일·CPU 캐시 등의 원인을 **분리하여 입증하지는 못했음**. 세부 계측값을 별도 Release 빌드의 최종 성능값으로 사용하지 않음.

**4. 실험 환경 및 산출물**

- 원본 SGLC: `~/research/SGLC`
- 객체 수 제한 실험: `~/research/SGLC_objbudget`
- 단계별 계측 전용: `~/research/SGLC_objprofile`
- 대표 분석 파일: `validation_objbudget/diagnostic_05/`, `stage_profile/stage_timing.csv`, `stage_profile/prefix_effect/`, `stage_profile/load_prefix_effect/`
- 위 경로는 **연구실 Ubuntu PC 로컬 경로**이며, 이번 README 기록만으로 코드·로그가 GitHub에 업로드된 것은 아님.

### ✅ 결론

Object Budget은 객체 기반 Graph·Matching 연산을 줄일 가능성을 보여주었지만 전체 실행시간 또는 Peak RSS 개선을 일반적으로 입증하지 못했음. 추가 지연은 반복 Pair 처리 시 Load·Finish 부근에서 관찰됐으나 직접 원인은 미확정임. 이 결과를 구현·평가상의 한계로 남기고, 다음 연구 단계에서는 **객체 개수 자체보다 Semantic/Geometric 정보를 적은 차원과 계산량으로 표현하는 Descriptor 설계**에 집중하기로 했음.

<p><br></p>

---

## 2026년 11월 4일

### 📝 할 일 (2026-11-04)

- [X] SemanticKITTI Sequence 05/07 공식 Pair 전체에서 Scan Descriptor 단독 성능 평가
- [X] Scan Descriptor 후보 검색 Recall@K, 거리 임계값 민감도 및 Graph/Background Ablation
- [X] Graph/Background 결합 가중치 변화와 동일 후보 검증 예산 실험
- [X] Object Budget 0/16/24/32 적용, 200 Pair 정확도 10회 반복 및 자원 사용량 5회 측정
- [X] 객체 수 감소와 실제 실행시간·메모리 개선을 분리하여 해석

### 📌 메모

#### SGLC Descriptor의 장소 구별력과 경량화 가능성 조사

**1. 공식 전체 Pair에서 Scan Descriptor 단독 평가**

231D Scan Descriptor를 각 프레임당 한 번 생성·저장한 뒤, 공식 Pair에 대해 Cosine Similarity 기반 분류 성능을 계산했음. 이는 SGLC 최종 기하학적 검증을 포함하지 않는 별도 평가임.

| 지표 | Sequence 05 | Sequence 07 |
|---|---:|---:|
| 전체 Scan | 2,761 | 1,101 |
| 전체 평가 Pair | 483,285 | 185,133 |
| Positive / Negative | 4,785 / 478,500 | 1,833 / 183,300 |
| Scan Descriptor | 231D (float32 924 bytes) | 231D (float32 924 bytes) |
| ROC-AUC | 0.979644 | 0.998779 |
| Average Precision (AP) | 0.764433 | 0.935759 |
| Maximum F1 | 0.731065 | 0.869540 |

Positive와 Negative가 각각 100개인 균형 표본에서는 AP/F1이 더 높았지만, Positive가 약 1%인 전체 공식 Pair에서는 감소했음. **균형 표본의 높은 F1을 실제 불균형 검색 환경에 일반화하지 않음**. Maximum F1은 평가 데이터에서 사후 선택한 임계값 기준임.

**2. 후보 검색 Recall과 거리 조건**

과거 프레임을 대상으로 최근 100프레임을 제외한 정확한 Descriptor 거리 순위를 계산했음. 공식 코드의 KD-tree 자체 처리속도를 재현한 것은 아님.

| 지표 | Sequence 05 | Sequence 07 |
|---|---:|---:|
| 시간 간격 조건을 만족하는 Positive Pair | 3,621 | 480 |
| 정답이 존재하는 Query | 425 | 28 |
| Pair Recall@50 (거리 조건 전) | 92.93% | 94.38% |
| Query Hit@50 (거리 조건 전) | 98.12% | 100.00% |
| Pair Recall@50 (Squared L2 < 0.15) | 58.96% | 93.96% |

`Pair Recall@K`는 정답 프레임 쌍 기준, `Query Hit@K`는 Query에서 정답 하나 이상을 찾았는지 기준임. 제곱 L2 거리 0.15는 **기하학적 검증을 실행하는 Descriptor 거리 조건**이며, 최종 Loop Closure 성공률과 다름. Sequence 05에서는 이 조건으로 많은 정답 Pair가 추가 제외되어 임계값별 Recall과 예상 검증 후보 수를 조사했음.

**3. Graph 183D와 Background 48D Ablation / 가중치 분석**

SGLC의 231D Scan Descriptor는 Graph(183D)와 Background(48D) 구성 요소를 결합함. 개별 L2 정규화 후 결합하는 구조이므로 총 제곱 노름 기여는 각각 약 50%로 관찰됐음.

| 구성 요소 | Seq.05 Max F1 | Seq.05 AP | Seq.07 Max F1 | Seq.07 AP |
|---|---:|---:|---:|---:|
| Full 231D | 0.7311 | 0.7644 | 0.8695 | 0.9358 |
| Graph Only 183D | 0.6532 | 0.6606 | **0.9162** | **0.9669** |
| Background Only 48D | 0.6327 | 0.6980 | 0.6138 | 0.6478 |

Seq.05는 Full의 Pair 분류가 유리했지만 Background Only의 Query Hit@1이 높았음. Seq.07은 Graph Only의 AP/F1이 높아도 실제 Top-1 Query 검색 성능까지 가장 좋지는 않았음. 따라서 **Pair 분류 지표와 후보 검색 지표를 함께 평가해야 함**을 확인했음.

Graph 결합 비율 `α`를 0~1로 변경했을 때 Seq.05에서는 Background 비중이 큰 `α≈0.2`, Seq.07에서는 `α≈0.6`이 일부 검색 지표에서 유리했음. 동일한 평균 검증 후보 수로 맞춘 사후 분석에서도 개선 사례가 있었으나, 각 평가 시퀀스의 분포를 이용해 임계값을 조정했으므로 **독립 테스트 일반화 성능으로 주장하지 않음**. 가중치 변경은 차원·저장 크기를 줄이지 않음.

**4. Object Budget 0 / 16 / 24 / 32 실험**

별도 Git Worktree `~/research/SGLC_objbudget`에서 Clustering 이후 객체 중심점이 가까운 순으로 최대 N개를 남기는 단순 대조군을 구현했음. Graph 및 Loop Pair 평가 경로에 적용했고, Node Descriptor·Matching·RANSAC의 원래 설계는 유지했음.

| 지표 | Seq.05 Baseline | Seq.05 Budget 24 | Seq.07 Baseline | Seq.07 Budget 24 |
|---|---:|---:|---:|---:|
| 평균 사용 객체 수 | 21.62 | 17.64 | 40.04 | 22.64 |
| 객체 수 감소율 | 기준 | 18.4% | 기준 | 43.5% |
| 200 Pair × 10회 평균 F1 | 0.962111 | 0.962111 | 1.000000 | 1.000000 |
| 200 Pair × 5회 평균 Wall Time(ms/pair) | 5.4226 | 7.2396 | 9.2461 | 7.6920 |
| Peak RSS(MiB) | 86.37 | 89.04 | 85.71 | 86.82 |

Budget 16은 Seq.07에서 평균 F1이 약 0.993944로 감소했고, Budget 24와 32는 해당 200 Pair 표본에서 평균 F1=1.0을 유지했음. **Budget 24는 Seq.05에서 약 33.5% 느려지고 Seq.07에서는 약 16.8% 빨라졌으며, 두 시퀀스 모두 Peak RSS 감소는 관찰되지 않았음.**

단순한 Node Descriptor 원소 데이터량 감소를 실제 전체 프로세스 메모리 감소로 해석하지 않음. Clustering 이후 객체 수를 줄이므로 Clustering 자체의 비용도 줄어들지 않음.

**5. 평가 범위와 재현 주의사항**

- 이번 실험은 공식 Pair 및 별도로 구성한 200 Pair 평가이며, 전체 온라인 SLAM 궤적·재방문 검출 성능 검증이 아님.
- 10회 F1 반복과 5회 시간 측정에서 RANSAC 무작위성을 완전히 통제하지 못했음.
- 시간 비교는 실행 환경과 프로세스 메모리 상태의 영향이 있을 수 있으며, 추가 진단을 11월 5일에 진행함.
- 연구실 Ubuntu PC의 `SGLC_profile`, `SGLC_objbudget`에 스크립트·설정·CSV·로그 보존. 저장소에 자동 반영된 것은 아님.

### ✅ 결론

SGLC Scan Descriptor의 Graph/Background 정보는 환경별로 다른 효과를 보였고, **객체 일부만 사용해도 특정 평가 표본의 정확도를 유지할 가능성**을 확인했음. 그러나 객체 수 제한만으로 전체 실행시간·Peak RSS 감소를 보장하지 못함. 새 경량 Descriptor에서는 차원·후보 검색·전체 처리비용을 각각 측정하고, 동일 차원 PCA 같은 강한 압축 Baseline과 비교할 필요가 있음.

<p><br></p>

---

## 2026년 11월 3일

### 📝 할 일 (2026-11-03)

- [X] SAGE/SGLC 관련 연구 중 실제 재현 대상으로 SGLC 선정
- [X] 연구실 Ubuntu PC에서 기존 SlideSLAM 작업 공간과 분리해 SGLC 설치·빌드 환경 점검
- [X] 컴파일·의존성 문제를 해결하며 SGLC 평가 실행 경로 구성
- [X] SemanticKITTI Sequence 05/07과 Semantic Prediction 기반 공식 Pair 평가 준비
- [X] 기존 구현과 개인 Profiling 작업 공간을 분리하고 출력·설정을 보존

### 📌 메모

#### SGLC 구현 환경 구축과 Baseline 재현 시작

**1. 연구의 출발점**

SlideSLAM은 이미 연구실 Ubuntu PC에서 빌드·실행했고 SemanticKITTI 재생, 객체 지도 추출, SlideGraph→CLIPPER 실행 및 사용 필드 분석을 수행했음. 그러나 이를 Sequence 05/07 전체 SLAM 정량 재현이나 Loop Closure 성능 검증 완료로 취급하지 않음.

SAGE 논문은 Semantic Graph Matching과 구조적 Descriptor 결합이라는 관련 연구로 분석하되, **이번 기간 실제 설치·실행·계측한 대상은 SGLC**임. SAGE의 독립 구현이나 정량 재현을 완료했다고 기록하지 않음.

**2. 실험 환경 정리**

- 연구실 Ubuntu PC에서 직접 실험 수행; 필요할 때 MacBook SSH 및 Tailscale로 원격 접속했음.
- 기존 SlideSLAM 작업 공간은 보존하고 SGLC 원본·Profiling용 디렉터리를 분리했음.
- CMake와 Ceres 2.1.0 기반 빌드 구성을 확인했고, 라이브러리·컴파일 오류 해결 후 `eval_lcd_seq`, Descriptor Profiling 등 평가 경로를 사용했음.
- 입력은 SemanticKITTI Sequence 05/07의 LiDAR 점군 및 대응하는 Semantic Prediction을 사용했음.
- 빌드 문제 해결 과정에서 생성한 임시 디렉터리·출력 파일은 재현 가능한 작업 공간과 구분해 정리했음.

**3. 재현과 분석 범위**

공식 평가 설정을 바탕으로 Pairwise Loop Closure 점수 계산 경로를 실행하고, 객체 형식, Semantic Graph 생성, Scan/Node Descriptor, 대응·RANSAC·배경 검증 경로를 분석했음. 이후 전체 공식 Pair와 분리된 Descriptor 평가 및 Profiling을 확장했음. 공식 Pair 직접 분류 평가 결과를 곧바로 온라인 SLAM 재현 결과로 해석하지 않음.

기록된 대표 최종 SGLC Pair 평가의 Maximum F1은 Seq.05 약 0.9780, Seq.07 약 0.9989였음. 두 값은 **실험의 Pair 평가 조건 및 임계값 선택에 종속적**이며 새 데이터셋이나 전체 SLAM 성능을 보증하지 않음.

**4. 작업 경로**

- `~/research/SGLC`: 기존 SGLC 소스 및 공식 평가 기반 작업
- `~/research/SGLC_profile`: Descriptor 추출·정량 분석·Profiling
- 이후 별도 생성한 `SGLC_objbudget`, `SGLC_objprofile`은 후속 실험 기록에 설명함.
- 대용량 SemanticKITTI 점군 및 Prediction 원본은 GitHub README나 코드 저장소에 직접 포함하지 않음.

### ✅ 결론

SGLC 평가 파이프라인을 실행할 수 있는 환경과 공식 Pair 기반 Baseline을 확보했음. 이후 연구에서는 최종 검출 정확도뿐 아니라 Descriptor 단독 구별력, 후보 검색 Recall, 저장 크기·생성시간·메모리를 구분해 평가하기로 했음.

<p><br></p>

---

## 2026년 10월 20일

### 📝 할 일 (2026-10-20)

- [X] SAGE 관련 논문 `Coupling Structural Descriptors With a Novel Semantic Graph Matching Approach for LiDAR Loop Detection` 학습
- [X] 논문의 Semantic Graph Matching 및 Structural Descriptor 결합 개념 정리
- [X] 공분산·기하학적 제약, Clique/Maximum Clique 등 수학적 배경 학습
- [ ] 논문 기법의 독립 구현·정량 실험으로 일반화 주장 검증

### 📌 메모

#### SAGE 논문 분석 — Semantic 정보와 구조적 관계의 역할

**1. 논문 분석 목적**

단순 객체 클래스 히스토그램과 달리, Semantic Object 간 관계를 활용해 장소를 구별하는 방법을 이해하고 경량 Descriptor 설계의 참고 대상으로 검토했음. Semantic Graph Matching의 기하학적 일관성 및 구조적 정보 결합이 어떤 역할을 하는지 학습했음.

**2. 핵심 개념 정리**

- **Semantic Graph**: 객체의 의미 정보와 공간적 연결 관계를 그래프 형태로 표현하는 접근.
- **Structural Descriptor**: 객체 간 기하학적 구성이나 국소 구조를 특징으로 사용하여 의미 정보만 사용할 때의 모호함을 보완하려는 접근.
- **공분산 표현**: 좌표 불확실성, 분산 및 상관관계를 행렬로 표현하는 수학적 도구를 학습했음. 논문 내 개별 수식의 정확한 사용 목적은 구현 단계에서 원문과 다시 대조할 필요가 있음.
- **Clique / Maximum Clique**: 후보 대응의 일관성 그래프에서 서로 양립 가능한 대응들의 완전 연결 부분집합을 구하고, 그중 가장 큰 Clique를 찾는 개념을 학습했음. 반드시 올바른 최종 대응이라는 보장은 별도 검증이 필요함.

**3. 연구 연결과 한계**

Semantic+Geometric 정보를 함께 사용하는 것이 유리할 수 있다는 아이디어는 얻었으나, 이 시점에는 **SAGE의 코드를 설치하거나 독립 성능 재현을 완료하지 않았음**. 실제 구현 실험과 정량 비교는 이후 SGLC를 Baseline으로 수행했음.

### ✅ 결론

의미 정보와 객체 간 공간적 일관성을 함께 활용하는 Descriptor의 필요성을 연구 가설로 설정했음. 다만 기존 SAGE/SGLC와 차별화하려면 정보 결합 자체보다 **정확도 유지 조건에서의 차원·계산시간·메모리 효율**을 입증해야 함.

<p><br></p>

---

## 2026년 10월 15일

### 📝 할 일 (2026-10-15)

- [X] 석사 개인 연구 마일스톤과 지도교수님 피드백을 기준으로 관련 논문 선정
- [X] SGLC와 SAGE를 포함한 Semantic/Geometric Object 기반 LiDAR 장소 인식 연구 비교
- [X] SlideSLAM의 실제 구현 완료 범위와 미완료 평가 구분
- [X] 2027년 한국로봇종합학술대회 제출과 AIM/CASE 2027 후속 연구 연계 방향 검토
- [ ] 선정 논문의 구현 재현 및 정확도·시간·메모리 Baseline 확보

### 📌 메모

#### 연구 방향 설정 — 경량 Semantic/Geometric Object Descriptor

**1. 연구 목표**

Semantic 및 기하학적 객체 정보를 효과적으로 인코딩하여 Loop Closure/Place Recognition 정확도를 유지하거나 높이면서, 실행시간과 메모리를 줄여 소형 로봇 환경에 적합하도록 하는 것이 목표임.

**2. 검증해야 할 전제**

- Semantic Object를 추가했을 때 Geometry-only 또는 단순 Baseline 대비 정확도 이점이 실제로 있는지.
- 정보가 늘어도 Descriptor 크기, 생성·검색시간, Matching·검증 비용을 통제할 수 있는지.
- 기존 SGLC/SAGE 등의 Semantic Graph 기법과 어떤 독립적인 차별점을 제시할 수 있는지.

**3. 연구 대상의 구분**

- **SlideSLAM**: Ubuntu 빌드·실행, SemanticKITTI 객체 지도 추출, SlideGraph→CLIPPER 경로 실행과 구조 분석까지 수행했음. 전체 05/07 SLAM 정량 재현은 미완료.
- **SGLC**: 이 시점에는 아직 설치·실험 전. 이후 실제 재현과 Profiling의 중심 Baseline으로 선정함.
- **SAGE**: 관련 논문 분석 대상으로 검토. SGLC와 동일한 코드 또는 동일한 실험 결과로 취급하지 않음.

**4. 논문 일정과 기여 범위**

단기적으로는 2027년 2월 한국로봇종합학술대회 제출을 위한 검증 가능한 초기 결과를 목표로, 장기적으로 AIM/CASE 2027 수준에서 여러 시퀀스와 실제 실행 자원까지 비교할 계획을 검토했음. 제안 방법의 신규성·일반화는 추가 실험으로 입증해야 함.

### ✅ 결론

기존 연구 구현·분석을 먼저 수행하고, 결과를 근거로 경량 Descriptor를 설계하기로 했음. **SAGE 논문 분석과 SGLC 실험 재현을 명확히 구분**하며, 동일 조건에서 정확도·생성시간·검색시간·메모리 사용량을 평가하는 원칙을 세웠음.

<p><br></p>

---

## 2026년 9월 16일

### 📝 할 일 (2026-09-16)

- [X] 9월 14일 실제 CLIPPER 연결을 30개 가상 지도 seed로 확장
- [X] 3조건 × 30개 seed × 거리 임계값 3개 = 270조합 실행
- [X] 전체 입력·선택 대응·지도·변환·평가 결과와 코드 보존
- [X] 전체 pose 재계산, 집계 대조, 이전 seed=42 결과 일치 검증

### 📌 메모

#### 실제 CLIPPER를 여러 가상 지도에서 반복 평가

**1. 이전 실험과의 연결**

9월 11일에는 class all-to-all 후보와 oracle 변환을, 9월 12일에는 학습용 consistency graph를 확인했음. 9월 14일에는 공식 CLIPPER를 연결해 seed=42의 9조합을 실행했음. 이번에는 같은 설정을 여러 지도에서 반복해 단일 지도에서 얻은 관찰이 유지되는지 확인했음. 실제 SlideGraph·장소 검색·SLAM 전체 평가는 아직 아님.

**2. 입력과 고정 설정**

- seed 42~71의 30개 지도 × clean / extra_5 / noise_020 × epsilon 0.05 / 0.20 / 0.50m.
- 기본 객체 10개. extra_5는 B에 객체 5개 추가, noise_020은 B 좌표에 표준편차 0.20m Gaussian 노이즈.
- 같은 지도에서 epsilon만 바꾸어 비교함. 270개는 설정 조합 수이며 독립 지도 270개라는 뜻이 아님.
- 후보는 class all-to-all. 공식 CLIPPER v0.2.4의 solve, 기본 DSD_HEU, ones 초기값, kernel sigma=0.20m 고정.
- 변환 방향 A→B, 참값 회전 30°·이동 (10, 5)m. 선택된 대응으로 2D 변환을 추정하고 정답 ID는 사후 평가에만 사용했음.
- 기존 코드·바이너리 해시 일치 확인 후 맥북에서 실행. Python 3.12.14, 실행 OS는 manifest에 기록된 macOS-27.0-arm64. 설치·재빌드 없이 수행했음.

**3. 결과: 평균이 좋아져도 모든 지도가 좋아지는 것은 아님!**

각 행은 30개 seed의 평균임. ±는 표본 표준편차이며 precision/recall은 지도별 값의 macro 평균임. recall은 객체 대응 recall로, 장소 검색 Recall@K와 다름.

| 조건 | epsilon(m) | 선택 수 | precision | recall | 이동 오차(m) | yaw 오차(°) | 오답 포함 지도 |
|---|---:|---:|---:|---:|---:|---:|---:|
| clean | 0.05 / 0.20 / 0.50 각각 | 10.000 ± 0.000 | 100% | 100% | <1e-9 | <1e-9 | 각각 0/30 |
| extra_5 | 0.05 / 0.20 / 0.50 각각 | 10.000 ± 0.000 | 100% | 100% | <1e-9 | <1e-9 | 각각 0/30 |
| noise_020 | 0.05 | 2.467 ± 0.629 | 91.67% | 23.00% | 0.474 ± 1.009 | 11.890 ± 29.045 | 3/30 |
| noise_020 | 0.20 | 4.367 ± 0.669 | 100% | 43.67% | 0.151 ± 0.080 | 1.628 ± 1.357 | 0/30 |
| noise_020 | 0.50 | 6.067 ± 0.691 | 100% | 60.67% | 0.122 ± 0.066 | 1.303 ± 1.226 | 0/30 |

무잡음·추가 객체의 180조합은 모두 정답 10쌍을 선택했음. 잡음 조건에서는 epsilon=0.05m일 때 아래 오대응이 발생했음. 앞선 seed=42의 precision 100%를 모든 지도에 일반화할 수 없음.

| seed | 선택 수 / 정답 수 | 이동 오차(m) | yaw 오차(°) |
|---|---:|---:|---:|
| 47 | 2 / 0 | 0.968 | 108.734 |
| 51 | 2 / 0 | 5.236 | 97.782 |
| 69 | 2 / 1 | 2.534 | 83.964 |

잡음 지도에서 epsilon 0.05→0.20으로 선택 수가 늘어난 30개 중 6개, 0.20→0.50으로 늘어난 29개 중 13개는 yaw 오차가 오히려 증가했음. 정답 대응이라도 좌표 노이즈가 남으며, 거리 일관성을 만족하는 대응 수와 회전 정확도는 별개임. 선택 집합의 포함 관계나 오차 감소는 보장되지 않음.

**4. 검증한 범위와 한계**

270개 고유 조합·9그룹 각 30행, 전 결과 pose 재계산·집계 평균 대조, seed=42의 이전 9개 선택 목록·pose 일치를 확인했음. 후보 부분집합·일대일 대응·pairwise consistency도 확인했음. solver 오류·대응 부족·퇴화는 0개이며 270개 모두 변환을 계산했음. **변환 계산 가능을 정합 성공률 100%로 해석하지 않음** 성공 기준 threshold는 아직 없음.

30개 가상 지도와 고정 초기값에 대한 결과. 별도 validation/test, 초기값별 평가, 객체 누락·class 오류·비겹침·실제 센서 지도는 미평가. 이번 결과만으로 epsilon=0.50m를 최적값으로 확정하지 않음.

**5. 코드·전체 결과·재현 기록**

- [반복 실험 코드](research/object_loop_closure/virtual_map/clipper_sweep.py)
- [상세 보고서 및 재현 주의사항](research/object_loop_closure/virtual_map/RESULTS_CLIPPER_SWEEP.md)
- [270조합 CSV](research/object_loop_closure/virtual_map/results_clipper_sweep_20260916/metrics.csv)
- [평균·표준편차·중앙값·최댓값 및 paired 비교](research/object_loop_closure/virtual_map/results_clipper_sweep_20260916/summary.json)
- [검증 기록](research/object_loop_closure/virtual_map/results_clipper_sweep_20260916/verification.json)
- [환경·고정 commit·코드 및 바이너리 해시](research/object_loop_closure/virtual_map/results_clipper_sweep_20260916/manifest.json)
- [270개 조합별 지도·선택·변환 및 solver 입력 전체](research/object_loop_closure/virtual_map/results_clipper_sweep_20260916/)
- [첫 CLIPPER 연결·의존성과 빌드 방법](research/object_loop_closure/virtual_map/RESULTS_CLIPPER.md)

AISL에서는 `research/object_loop_closure`를 작업 루트로 사용함. 현재 반복 스크립트는 기존 manifest의 바이너리 SHA256까지 검사하므로 다른 PC에서 재빌드한 바이너리는 실행 전 검사에서 중단될 수 있음. 별도의 검증된 기준 manifest를 사용하는 이식성 보완이 필요함. 원본 manifest를 덮어써서 검사를 통과시키지 않음. 바이너리·third_party 전체는 업로드 대상에서 제외했음.

### ✅ 결론

단일 지도 실험을 30개 지도로 확장해, 작은 거리 임계값에서 발생하는 오대응과 대응 수 증가가 회전 오차 감소를 보장하지 않는 현상을 확인했음. 다음은 오대응한 seed 47·51·69의 기하 배치를 분석하는 거임.

<p><br></p>

---

## 2026년 9월 14일

### 📝 할 일 (2026-09-14)

- [X] 공식 CLIPPER C++ 소스와 고정 버전 Eigen 확보
- [X] macOS arm64에서 빌드하고 기존 class all-to-all 후보 연결
- [X] CLIPPER가 선택한 대응으로 회전·이동 추정 및 정답과 비교
- [X] 3조건 × 허용오차 3개, 총 9조합의 입력·선택 결과·지표·실행 출처 저장
- [ ] 설정 고정 후 여러 지도 seed에서 반복 평가

### 📌 메모

#### 실제 CLIPPER 첫 연결 실험

실험일은 2026-09-14이며, 이 GitHub 정리는 2026-09-15에 수행하였음.

**1. 이전 실험과의 연결**

9월 11일에는 class all-to-all 후보 생성과 정답 대응을 이용한 oracle 변환을 확인했고, 9월 12일 일지에서는 학습용 이진 consistency graph를 정리하였음. 이번에는 실제 CLIPPER로 대응을 선택하고 그 선택 결과로 상대 변환을 계산하였음.

지도 A·B → 같은 class의 후보 → 공식 CLIPPER 가중치 계산 및 solve → 대응 선택 → 선택된 대응으로 2D least-squares 변환 → 정답과 비교.

정답 ID는 solver에 전달하지 않음. solver_input.txt에는 위치·후보 인덱스·epsilon·kernel sigma만 들어감. 정답은 선택 완료 뒤 채점에만 사용함. 이번 변환은 oracle이 아닌 자동 선택 결과이며 후보 생성은 여전히 SlideGraph가 아닌 class all-to-all임.

**2. 구현과 환경**

- macOS 26.6.2 arm64, Apple clang 21.0.0, Python 3.12.14.
- 공식 [CLIPPER v0.2.4 소스](https://github.com/mit-acl/clipper/tree/e514dc29c273837ffdfeebbefbdcb2a93d970969): commit e514dc29c273837ffdfeebbefbdcb2a93d970969.
- Eigen 3.4.0: commit 3147391d946bb4b6c68edd901f2add6ac1f31f8c.
- upstream 알고리즘 소스를 변경하지 않고 별도 C++ 입출력 어댑터로 scorePairwiseConsistency → solve → getSelectedAssociations를 호출함.
- 공식 CMake의 Intel 전용 옵션 및 OpenMP 연결을 그대로 사용하지 않고 C++14 -O2 serial 빌드를 구성함. Python bindings·PMC·SCS·MKL·BLAS는 미사용. 성능 벤치마크용 빌드는 아님.

**3. 설정**

- seed=42 단일 지도 시행. clean/extra_5/noise_020 × epsilon={0.05,0.20,0.50}m.
- clean/noise_020 후보 34개, extra_5 후보 51개. 정답 대응은 각 10개.
- A→B 회전 30°, 이동 (10,5)m. 잡음은 B 좌표에만 적용함.
- kernel sigma=0.20m를 모든 조합에 고정. 좌표 잡음 표준편차와 다른 설정이며 최적값으로 튜닝한 것은 아님.
- 거리 차이 delta < epsilon일 때 exp(-0.5×delta²/sigma²)를 계산하고 affinityeps=1e-4 초과 가중치를 사용함. 교육용 그래프의 delta <= epsilon 및 이진 edge와 구분함.
- 기본 Params와 DSD_HEU rounding, mindist=0. 초기 벡터는 모든 원소 1이며 rescale_u0=true. 정답과 무관한 고정 초기값으로 재현성을 확인함.

**4. 실행 결과**

아래는 seed=42 단일 시행 결과이며 평균·loop closure 성공률이 아님. 선택 precision은 9조합 모두 100%였음.

| 조건 | epsilon(m) | 후보→선택 | 정답 선택 | 대응 recall | 이동 오차(m) | yaw 오차(°) |
|---|---:|---:|---:|---:|---:|---:|
| clean | 0.05 | 34→10 | 10 | 100% | 0 | <1e-9 |
| clean | 0.20 | 34→10 | 10 | 100% | 0 | <1e-9 |
| clean | 0.50 | 34→10 | 10 | 100% | 0 | <1e-9 |
| extra_5 | 0.05 | 51→10 | 10 | 100% | 0 | <1e-9 |
| extra_5 | 0.20 | 51→10 | 10 | 100% | 0 | <1e-9 |
| extra_5 | 0.50 | 51→10 | 10 | 100% | 0 | <1e-9 |
| noise_020 | 0.05 | 34→4 | 4 | 40% | 0.274436 | 0.539733 |
| noise_020 | 0.20 | 34→5 | 5 | 50% | 0.285119 | 0.310655 |
| noise_020 | 0.50 | 34→6 | 6 | 60% | 0.249264 | 1.096126 |

잡음 조건에서도 선택된 오답은 없었지만 정답 일부를 놓쳤음. 남은 정답만으로 변환을 계산할 수 있었으며, 대응 수가 늘어도 회전 오차가 반드시 줄지는 않았음.

**5. 선택 결과 해석 — 9월 15일 사후 확인**

noise_020에서 epsilon=0.05일 때 A4↔B2, A9↔B0, A8↔B4, A5↔B9가 선택되었음. 0.20에서 A0↔B1, 0.50에서 A3↔B7이 추가되었음. 이 포함 관계는 이번 결과에서 관찰한 것이며 일반 보장은 아님.

정답 대응이라는 것은 같은 실제 물체를 연결했다는 뜻이지 좌표 잡음이 없다는 뜻은 아님. 선택된 물체의 배치와 잡음 방향이 함께 회전 추정에 영향을 주므로 선택 개수와 변환 오차를 별도로 평가해야 함.

**6. 검증과 한계**

- 독립적인 순서가 섞인 3-4-5 삼각형에서 정답 3쌍 선택 확인.
- 동일 입력 재호출 결과 일치, 후보 부분집합·일대일 대응·선택 집합 pairwise consistency 검사 통과.
- 무잡음 정답 10개 선택 및 이동·회전 오차 <1e-9 검사 통과.
- 업로드 전 코드·입력 SHA256과 9조합 저장 대응·변환 재계산 대조 통과. 기존 결과를 덮어쓰지 않았음.
- 공식 전체 테스트 스위트는 미실행. 여러 지도 seed·초기값 평가, 단계별 시간·메모리 및 정합 성공률은 미평가.
- 실제 SlideGraph·SLAM 재현이나 새 descriptor 개선을 입증한 결과는 아님.

**7. 코드와 결과**

- [C++ 어댑터](./research/object_loop_closure/virtual_map/clipper_driver.cpp)
- [Python 실행·평가 코드](./research/object_loop_closure/virtual_map/clipper_experiment.py)
- [빌드 스크립트](./research/object_loop_closure/virtual_map/build_clipper.sh)
- [상세 결과와 재현 방법](./research/object_loop_closure/virtual_map/RESULTS_CLIPPER.md)
- [전체 9조합 CSV](./research/object_loop_closure/virtual_map/results_clipper_macos_20260914/metrics.csv)
- [환경·버전·설정·해시 manifest](./research/object_loop_closure/virtual_map/results_clipper_macos_20260914/manifest.json)
- [각 조건 solver 입력 및 선택·변환 JSON](./research/object_loop_closure/virtual_map/results_clipper_macos_20260914/)

AISL checkout에서는 research/object_loop_closure를 작업 루트로 사용함. 의존성 확보 방법은 상세 문서에 기록했음.

```sh
cd research/object_loop_closure
sh virtual_map/build_clipper.sh
python3 -B virtual_map/clipper_experiment.py --output virtual_map/results_clipper_new
```

준비된 Python 3를 사용하고, macOS 검증 버전은 3.12.14임. 기존 output 재사용은 거부함. 바이너리와 third_party checkout 전체는 업로드하지 않고 고정 commit과 재빌드 방법을 제공함.

### ✅ 결론

- 공식 CLIPPER의 대응 선택부터 선택된 대응에 의한 상대 변환 계산까지 첫 연결을 완료하였음.
- 현재 소규모 실험은 맥북에서 진행 가능함.
- 다음은 설정을 고정하고 여러 지도 seed에서 대응 품질과 변환 오차를 함께 평가하는 것임. 실제 센서 데이터·ROS/SLAM·대규모 실험은 데스크탑 환경 확인 후 진행함.

<p><br></p>

---

## 2026년 9월 12일

### 📝 할 일 (2026-09-12)

- [X] 9월 11일 가상 실험을 macOS에서 재현하고 기존 210행 결과와 비교
- [X] 후보 간 거리 일관성을 검사하는 학습용 consistency graph 구현
- [X] 3조건 × 허용오차 3개, 총 9조합의 그래프 생성·채점·시각화
- [X] 코드, JSON/SVG, CSV, 실행 설정과 검증 기록 정리

### 📌 메모

#### Consistency graph 실험

**1. 목적과 이전 실험과의 연결**

9월 11일의 class all-to-all 후보를 그대로 사용하여, 두 후보가 객체 간 거리 관계를 함께 만족하는지 확인하였음. 노드는 객체 자체가 아니라 대응 가설 (A의 i ↔ B의 j)임. 이번 단계는 후보의 연결 관계를 관찰하는 학습용 이진 그래프이며 실제 CLIPPER 구현이 아님.

**2. 입력과 edge 판정**

- 기존 experiment.py의 지도 생성과 class 기반 후보 함수를 재사용함.
- A → B: 회전 30°, 이동 (10,5)m. A는 깨끗하고 B에만 추가 객체 또는 좌표 노이즈를 적용함.
- 후보 (i,j), (k,l)이 같은 A 객체 또는 같은 B 객체를 중복 사용하면 연결하지 않음.
- 나머지는 두 지도에서 객체 간 거리 차이의 절댓값이 epsilon 이하일 때 무방향 edge를 생성함.
- 정답 ID는 edge 판정에 전달하지 않음. 생성이 끝난 그래프의 채점·색상에만 사용함.
- 후보를 최종 선택하거나 제거하지 않으므로 후보 수 자체는 변하지 않음.

**3. 실험 조건과 환경**

macOS 26.6.2 arm64, Python 3.12.14, 표준 라이브러리만 사용. seed=42 단일 시행이며 평균 결과가 아님.

| 조건 | 추가 객체 | B 좌표 잡음 표준편차 | 후보 수 | epsilon |
|---|---:|---:|---:|---|
| clean | 0 | 0 m | 34 | 0.05 / 0.20 / 0.50 m |
| extra_5 | 5 | 0 m | 51 | 0.05 / 0.20 / 0.50 m |
| noise_020 | 0 | 0.20 m | 34 | 0.05 / 0.20 / 0.50 m |

정답 후보는 모두 10개이며 정답끼리 가능한 무순서 연결은 10×9/2=45개임. 노이즈 표준편차와 거리 차이 허용오차는 서로 다른 설정임.

**4. 실행 결과**

| 조건 | epsilon(m) | 정답–정답 /45 | 정답–오답 | 오답–오답 |
|---|---:|---:|---:|---:|
| clean | 0.05 | 45 | 4 | 12 |
| clean | 0.20 | 45 | 12 | 16 |
| clean | 0.50 | 45 | 32 | 34 |
| extra_5 | 0.05 | 45 | 5 | 12 |
| extra_5 | 0.20 | 45 | 21 | 30 |
| extra_5 | 0.50 | 45 | 48 | 75 |
| noise_020 | 0.05 | 10 | 3 | 5 |
| noise_020 | 0.20 | 27 | 11 | 10 |
| noise_020 | 0.50 | 38 | 27 | 35 |

- 무잡음에서는 정답–정답 연결 45개가 모두 유지되었음.
- noise_020에서 epsilon 증가에 따라 정답 연결이 10 → 27 → 38개로 회복되었음.
- 동시에 오답이 포함된 연결도 8 → 21 → 62개로 늘었음.
- 무잡음에서도 오답끼리의 연결이 존재하므로 연결 수만으로 정답을 확정할 수 없음.

**5. 검증**

- 기본 210회 재현: 후보 수·정답 후보 수·precision·recall 모두 기존 결과와 일치.
- oracle 오차 최대 차이: 이동 3.6603e-15 m, yaw 1.2723e-14°. 수치 비교 허용오차 1e-12 통과.
- 무잡음 정답 edge 45개, epsilon 증가에 따른 edge 포함 관계, 자기 연결·중복 edge·객체 중복 사용 차단 검사 통과.
- 독립적인 3-4-5 삼각형과 epsilon 경계·잘못된 epsilon 검사 통과.
- JSON 및 SVG XML 파싱 확인. 실제 SVG 렌더링 배치는 별도 시각 검수하지 않았음.
- oracle 검증은 자동 매칭 성공률이 아니며 시간·메모리·정합 성공률은 미측정임.

**6. 코드와 결과**

- [그래프 코드](./research/object_loop_closure/virtual_map/consistency_graph.py)
- [검증 코드](./research/object_loop_closure/virtual_map/verify_macos.py)
- [상세 결과 설명](./research/object_loop_closure/virtual_map/RESULTS_MACOS.md)
- [9조합 CSV](./research/object_loop_closure/virtual_map/results_graph_macos_20260911/metrics.csv)
- [실행 환경·설정·코드 SHA256](./research/object_loop_closure/virtual_map/results_graph_macos_20260911/manifest.json)
- [전체 그래프 JSON·SVG](./research/object_loop_closure/virtual_map/results_graph_macos_20260911/)
- [macOS 재현 CSV](./research/object_loop_closure/virtual_map/results_recheck_macos/metrics.csv)
- [재현 및 독립 예제 검증 기록](./research/object_loop_closure/virtual_map/results_recheck_macos/verification.json)

초록색은 정답 후보, 회색은 오답 후보임. 숫자는 후보 인덱스이며 실제 A/B 대응은 같은 폴더의 graph.json에서 확인함.

![noise_020, epsilon 0.05m](./research/object_loop_closure/virtual_map/results_graph_macos_20260911/noise_020_eps_0.05/graph.svg)
![noise_020, epsilon 0.50m](./research/object_loop_closure/virtual_map/results_graph_macos_20260911/noise_020_eps_0.50/graph.svg)

Python 3가 준비된 환경에서 저장소 루트 기준으로 실행함. 새 output을 지정해야 하며 기존 폴더 재사용은 오류로 중단함.

```sh
python3 -B research/object_loop_closure/virtual_map/consistency_graph.py --seed 42 --output research/object_loop_closure/virtual_map/results_graph_new
```

### ✅ 결론

- 거리 일관성 그래프를 생성·채점·시각화하는 실습을 완료하였음.
- 허용오차를 키우면 정답 연결과 오답 연결이 함께 증가하는 절충을 확인하였음.
- 새 descriptor의 성능 개선이나 실제 SlideGraph·CLIPPER 및 loop closure 성공을 입증한 결과는 아님.
- 다음은 그래프를 해석한 뒤 실제 CLIPPER의 입출력·지원 환경을 확인하는 단계임. 현재 소규모 실습은 맥북으로 진행하고 실제 데이터·ROS/SLAM·대규모 실험은 데스크탑 환경 확인 후 진행함.

<p><br></p>

---

## 2026년 9월 11일

### 📝 할 일 (2026-09-11)

- [X] Python으로 가상 object map 쌍 생성
- [X] 같은 semantic class끼리 연결하는 초기 대응 후보 생성 구현
- [X] 정답 대응을 이용한 2D 회전·이동 복원 검증
- [X] 추가 객체 및 위치 잡음 조건 7가지 × 30회, 총 210회 실행
- [X] 지도 시각화(SVG), 지도·정답 데이터(JSON), 평가 결과(CSV) 저장

### 📌 메모

#### 가상 object map 기초 실험

**1. 목적과 연구 범위**

- 지상 단일 로봇의 현재·과거 local object map을 비교하는 연구를 준비하기 위해, 입력과 정답을 직접 만들 수 있는 작은 실험을 구성하였음.
- 이번 실험은 센서나 ROS를 사용하는 실제 SLAM 실행이 아니라, 지도 생성·대응 후보 채점·좌표 변환 계산을 확인하는 Python 기초 실험암.
- 학습용으로 2D 위치를 사용했으며, 최종 연구의 지도 표현을 2D로 확정한 것은 아님.

**2. 지도 생성과 정답 설정**

- 과거 지도 A: 나무 4개, 기둥 3개, 자동차 3개로 총 10개 객체를 생성하였음. 위치는 x·y 각각 −5~5 m 범위에서 생성하였음.
- 현재 지도 B: A에 30° 회전과 (10, 5) m 평행이동을 적용하였음. 변환 방향은 A → B임.
- B의 객체 순서를 섞어 두 지도의 배열 인덱스가 정답 대응을 그대로 알려주지 않도록 하였음.
- 매칭 함수에는 객체 위치와 class만 전달함. 실제 객체의 동일성을 나타내는 정답 정보는 후보 채점 및 oracle 검증에 별도로 사용함.

$$
q_i = R(30^\circ)p_i + \begin{bmatrix}10\\5\end{bmatrix}
$$

**3. 구현한 처리 과정**

1. 가상 지도 A와 B 및 정답 대응을 생성함.
2. 같은 semantic class의 객체를 모두 연결하는 class all-to-all 방식으로 후보를 만듦.
3. 후보 수, 후보 precision, 정답 대응 보존율(recall)을 계산함.
4. 별도로 정답 대응을 이용해 2D least-squares 회전·이동을 복원하고 정답 변환과 비교함.
5. 조건별 첫 시행의 지도 그림·JSON과 전체 시행의 CSV를 저장함.

> 현재 후보 생성은 단순 기준 방법이며 SlideGraph 구현이 아님. CLIPPER도 아직 연결하지 않았음. 아래 oracle 변환 오차는 정답 대응을 알고 수행한 계산 점검 결과이므로, 자동 매칭 정확도나 loop closure 성공률로 해석하면 안 됨.

**4. 실험 조건**

| 조건 | B에만 추가한 객체 수 | B의 각 좌표에 적용한 Gaussian 노이즈 표준편차 |
|---|---:|---:|
| clean | 0 | 0 m |
| extra_2 | 2 | 0 m |
| extra_5 | 5 | 0 m |
| extra_10 | 10 | 0 m |
| noise_005 | 0 | 0.05 m |
| noise_010 | 0 | 0.10 m |
| noise_020 | 0 | 0.20 m |

- 각 조건은 seed 42~71로 30회 실행하여 총 210개 결과를 저장하였음.
- 조건 간 동일 seed에서는 같은 기본 지도를 사용함. 추가 객체와 위치 잡음은 우선 별도 조건으로 적용하였음.
- 위치 잡음은 객체마다 x·y 좌표에 독립적으로 더하며 class는 유지함.
- 원래 객체의 누락, 잘못된 class, 겹치지 않는 지도 쌍은 아직 포함하지 않았음.

**5. 측정 지표**

- 후보 수: 생성된 객체 인덱스 쌍의 총개수.
- 후보 precision: 후보 안의 정답 대응 수 / 전체 후보 수.
- 후보 recall: 후보에 포함된 정답 대응 수 / 전체 정답 대응 수.
- Oracle 위치 오차: 정답 대응으로 추정한 이동 벡터와 정답 이동 벡터 사이의 거리.
- Oracle yaw 오차: 정답 대응으로 추정한 회전각과 정답 회전각의 최단 각도 차이.
- 처리 시간, 메모리, 실제 정합 성공률 및 CLIPPER 이후 지표는 이번 버전에서 측정하지 않았음.

**6. 실행 결과**

아래는 **각 조건의 첫 시행(seed=42)** 결과임. 30회 평균 결과가 아니며, 전체 210회 원자료는 아래 링크의 CSV에 저장하였음.

| 조건 | 후보 수 | 후보 안의 정답 수 | Precision | Recall | Oracle 위치 오차(m) | Oracle yaw 오차(°) |
|---|---:|---:|---:|---:|---:|---:|
| clean | 34 | 10 | 29.41% | 100% | 0.000000 | 0.000000 |
| extra_2 | 41 | 10 | 24.39% | 100% | 0.000000 | 0.000000 |
| extra_5 | 51 | 10 | 19.61% | 100% | 0.000000 | 0.000000 |
| extra_10 | 68 | 10 | 14.71% | 100% | 0.000000 | ≈0 |
| noise_005 | 34 | 10 | 29.41% | 100% | 0.027161 | 0.079185 |
| noise_010 | 34 | 10 | 29.41% | 100% | 0.054335 | 0.157323 |
| noise_020 | 34 | 10 | 29.41% | 100% | 0.108719 | 0.310537 |

- 기본 후보 수는 4×4 + 3×3 + 3×3 = 34개이며, 실제 정답 대응은 10개임.
- 추가 객체가 늘면 오대응 후보가 증가하여 precision이 낮아졌음. Oracle 계산은 정답 대응만 사용하므로 추가 객체가 이 계산에 직접 들어가지는 않음.
- 위치 노이즈만으로 후보 수가 바뀌지 않는 이유는 현재 후보 생성이 위치를 사용하지 않고 class만 비교하기 때문임.
- 모든 시행에서 recall 100%를 확인했음. 이는 원래 객체 10개와 class를 보존하고 같은 class를 전부 연결하는 설정의 결과이며, 새 descriptor의 강건성을 입증하는 결과가 아님.
- 무잡음 조건의 모든 시행에서 oracle 위치·회전 오차가 각각 1e-9 m 및 1e-9° 미만인지 자동 검사하여 통과하였음.
- seed=42에서는 잡음 크기에 따라 oracle 오차도 증가했음. 전체 성능 경향을 판단하려면 반복 결과의 통계와 실제 매칭 결과를 추가로 분석해야 함.

**7. 작성한 로컬 파일과 실행 방법**

실험 코드와 결과 파일을 [virtual_map 실험 폴더](./research/object_loop_closure/virtual_map/)에 업로드하였음.

- [Python 코드](./research/object_loop_closure/virtual_map/experiment.py)
- [실행 설명](./research/object_loop_closure/virtual_map/README.md)
- [전체 210회 결과 CSV](./research/object_loop_closure/virtual_map/results/metrics.csv)
- [기본 지도 그림](./research/object_loop_closure/virtual_map/results/clean/maps.svg)
- [추가 객체 5개 그림](./research/object_loop_closure/virtual_map/results/extra_5/maps.svg)
- [위치 잡음 0.20 m 그림](./research/object_loop_closure/virtual_map/results/noise_020/maps.svg)

아래 실행 예의 `virtual_map/`은 로컬 작업 폴더 기준이며, 저장소에서는 `research/object_loop_closure/virtual_map/`에 해당함.

| 파일 | 역할 |
|---|---|
| `experiment.py` | 지도 생성, class 기반 후보 생성, 평가 및 oracle 변환 복원 |
| `run.ps1` | 현재 PC에 제공된 Python 환경으로 실행 |
| `README.md` | 실행 방법과 결과 해석 |
| `results/metrics.csv` | 210회 실험 결과 |
| `results/<조건>/maps.json` | 첫 시행의 지도, 정답 대응, 후보 및 지표 |
| `results/<조건>/maps.svg` | 과거 지도, 현재 지도, oracle 정렬 결과 |

Python 표준 라이브러리만 사용하며 추가 패키지가 필요 없음. Python 3이 설치된 환경에서는 실험 폴더에서 다음과 같이 실행함.

```bash
python experiment.py
python experiment.py --trials 1
```

현재 PC에서는 프로젝트 루트에서 다음 실행 스크립트를 사용함.

```powershell
.\virtual_map\run.ps1
```

### ✅ 결론

- 알려진 변환으로 가상 object map 쌍을 생성하고, 정답 대응 채점과 2D 변환 복원이 정상적으로 동작하는 기초 실험 환경을 마련하였음.
- 대응 후보를 많이 남기면 정답 보존율은 높일 수 있지만 오대응 후보도 늘어남. 따라서 새 방법은 후보 수 감소와 정답 대응 보존을 함께 평가해야 함.
- 실제 물체의 대응이 맞더라도 위치 노이즈 때문에 추정 변환에 오차가 생길 수 있음을 oracle 예제로 확인하였음.
- 현재 결과는 SlideSLAM 재현이나 SlideGraph·CLIPPER 성능 검증, 신규 descriptor의 개선 입증이 아님.
- 다음 단계는 기존 SlideGraph와 실제 CLIPPER를 연결하고, 동일 입력·후속 처리 조건에서 대응 품질, 정합 성공률, 변환 오차 및 단계별 처리 시간을 비교하는 것임.

<p><br></p>

---

## 2026년 9월 6일

### 📝 할 일 (2026-09-06)

- [ ]

### 📌 메모

- 연구 폴더에는 준비 자료와 테스트한 offline 평가 도구가 있음. SlideSLAM 재현이나 신규 descriptor 성능 검증 완료를 뜻하지 않음. 기존 학습·실습 기록은 아래에 보존했음.

### ✅ 결론

<p><br></p>

---

## 2026년 7월 21일

### 📝 할 일 (2026-07-21)

- [X] FAST-LIO 실습 마무리

### 📌 메모

- 지금까지 FAST-LIO 실습으로 얻은 결과로 다음 내용을 확인하였다.
  - LiDAR와 IMU가 모두 있어야 FAST-LIO가 정상 초기화 및 동작함
  - filter_size_surf 변화에 따른 처리 포인트 수, CPU 사용률, 지도 세밀함의 관계
  - filter_size_map 변화에 따른 ikd-Tree 크기와 정합 안정성의 관계
  - 8배속, 약 80Hz 입력까지 메시지 손실 없이 실시간 처리
  - 복귀 오차 평가 전 루프 클로저 조건과 GT(Ground Truth)를 검증해야 한다는 점
  - FAST-LIO는 Loop Closure를 포함하지 않는 Odometry 시스템이라는 한계
 
- **FAST-LIO 실습 종합 결론**
  - 본 실습에서는 Ubuntu 20.04와 ROS Noetic 환경에서 FAST-LIO를 빌드하고 Livox Avia 공개 rosbag을 이용해 LiDAR-Inertial Odometry와 3차원 지도 생성을 확인하였다. 단순 실행에 그치지 않고 센서 입력 조건, 현재 스캔 다운샘플링, 전역 지도 다운샘플링 및 rosbag 재생속도에 따른 변화를 비교하였다.
  - LiDAR와 IMU가 함께 입력될 때만 정상적인 초기화와 Odometry 추정이 가능했으며, 이를 통해 IMU의 상태 예측 및 motion compensation과 LiDAR의 scan-to-map 보정 역할을 확인하였다. filter_size_surf를 증가시키자 한 프레임에서 처리되는 포인트 수가 감소했지만, 과도한 다운샘플링에서는 벽과 기둥 같은 세부 구조가 손실되었다.
  - fitler_size_map을 증가시키자 ikd-Tree 포인트 수는 감소하였다. 그러나 CPU 사용률은 지도 포인트 수에 비례해 감소하지 않았고, 1.0m에서는 No Effective Points! 경고와 정합 안정성 저하가 나타났다. 해당 환경에서는 기본값인 0.5m가 지도 크기와 구조 보존 사이에서 가장 균형적인 설정이었다.
  - rosbag 재생속도 실험에서는 0.5배부터 8배까지 모든 조건에서 487개의 Odometry 메시지와 동일한 자세 추정 결과가 생성되었다. CPU 사용률은 증가했지만 메모리 사용량은 약 174~175 MiB로 일정했고 뚜렷한 종료 후 지연도 발생하지 않았다. 따라서 실험 환경에서는 최소 약 80Hz의 LiDAR 입력까지 처리 가능한 것으로 판단하였다.
  - 시작점 복귀 오차 측정을 위해 장시간 데이터를 분석했지만, 종료 위치와 자세가 시작 상태로 복귀하지 않아 해당 데이터를 drift 평가에 사용할 수 없음을 확인하였다. 이를 통해 Odometry의 시작-종료 거리만으로 누적 오차를 판단해서는 안 되며, 루프 클로저 경로 또는 Ground Truth가 선행되어야 한다는 점을 확인하였다.
  - FAST-LIO는 높은 계산 효율을 갖는 LiDAR-Inertial Odometry 시스템이지만, 장소 재인식과 Pose Graph Optimization을 포함하지 않는다. 따라서 장거리 주행에서 발생한 누적 오차를 전역적으로 보정하려면 Scan Context, Loop Closure 또는 별도의 SLAM 백엔드와 결합해야 한다.

### ✅ 결론

- 이번 실습을 통해 다음 내용들을 배웠다.
  - 파라미터는 작을수록 정밀하고 클수록 빠르다는 단순 관계로 해석할 수 없다.
  - 지도 포인트 감소가 전체 CPU 사용률 감소로 반드시 이어지지는 않는다.
  - 계산 효율성과 지도 품질 사이에는 환경별 절충이 필요하다.
  - 동일한 출력 메시지 수만으로 실시간성을 판단해서는 안 된다.
  - Drift 평가는 반드시 루프 클로저 조건이나 Ground Truth가 필요하다.
  - FAST-LIO의 강점은 빠른 지역 Odometry이고, 전역 일관성 보정은 별도 문제다.

## 2026년 7월 20일

### 📝 할 일 (2026-07-20)

- [X] FAST-LIO 실험

### 📌 메모

### FAST-LIO 실습

- 실험 4: 시작점 복귀 오차 측정 및 데이터 유효성 검증
  1. 실험 목적
    - FAST-LIO가 긴 경로를 이동한 뒤 시작점으로 돌아왔을 때 발생하는 누적 위치 오차를 확인한다.
    - 시작 위치와 종료 위치의 차이를 계산하고, 전체 주행거리 대비 drift 비율을 분석한다.
    - 단, 복귀 오차를 계산하려면 센서가 실제로 출발 위치와 동일한 위치 및 방향으로 돌아왔다는 조건이 필요하다.
  2. 사용 데이터
    ```
    HKU_MB_2020-09-20-13-34-51.bag
    ```
    - 이전 실험에서 사용한 **2020-09-16-quick-shack.bag**보다 실행 시간이 긴 데이터를 사용했다.
    - 데이터에는 다음 토픽이 포함되어 있다.
    ```
    /livox/lidar
    /livox/imu
    ```
    - bag 재생 후 FAST-LIO에서 발행되는 /Odometry 토픽을 CSV 형식으로 저장하였다.
    ```
    rostopic echo -p /Odometry > hku_mb_odom.csv
    ```
    
<img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/HKU_MB_2020-09-20-13-34-51bag_rviz.png" width="400"/>

  3. FAST-LIO 설정

  - 장시간 데이터를 실행할 때 불필요한 메모리 사용을 줄이기 위해 PCD 저장 기능을 비활성화하였다.
```
pcd_save:
  pcd_save_en: false
  interval: -1
```
   - 다운샘플링 파라미터는 기본값을 사용하였다.
```
<param name="filter_size_surf" type="double" value="0.5" />
<param name="filter_size_map" type="double" value="0.5" />
```
  
  4. 분석 방법

   - 첫 번째 Odometry 위치를 시작 위치 $\mathbf{p}_0$, 마지막 위치를 종료 위치 $\mathbf{p}_f$로 정의하였다.    

**XY 시작-종료 거리**
  
$$ E_{xy} = \sqrt{(x_f - x_0)^2 + (y_f - y_0)^2} $$

**3차원 시작-종료 거리**

$$ E_{3D} = \sqrt{(x_f - x_0)^2 + (y_f - y_0)^2 + (z_f - z_0)^2} $$

**Odometry 기반 누적 주행거리**

$$ L = \sum_{i=1}^{N-1} \sqrt{(x_{i+1} - x_i)^2 + (y_{i+1} - y_i)^2 + (z_{i+1} - z_i)^2} $$

시작점 복귀가 확인된 데이터라면 다음 식으로 drift 비율을 계산할 수 있다.

$$ D = \frac{E_{3D}}{L} \times 100 $$

그러나 실제 경로가 시작점으로 돌아오지 않았다면 $E_{3D}$에는 실제 이동에 따른 위치 차이와 FAST-LIO 누적 오차가 함께 포함되므로 drift 비율을 계산할 수 없다.

  5. CSV 데이터 검증

| 항목 | 결과 |
|---|---|
| Odometry 메시지 수 | 2,602개 |
| 기록 시간 | 260.10초 |
| 평균 출력 주기 | 약 10 Hz |
| 최대 프레임 간 이동량 | 약 0.102 m |
| 비정상적인 위치 점프 | 확인되지 않음 |

  - 총 2,602개의 Odometry가 연속적으로 기록되었으며, 프레임 사이에 비정상적으로 큰 위치 변화가 발견되지 않았다. 따라서, CSV 저장과 FAST-LIO 처리는 정상적으로 수행된 것으로 판단하였다.

  6. 시작 및 종료 위치

| 구분 | X(m) | Y(m) | Z(m) |
|---|---|---|---|
| 시작 위치 | -0.0052 | 0.0014 | 0.0122 |
| 종료 위치 | 59.2596 | 22.9559 | 2.2246 |
| 변화량 | +59.2648 | +22.9545 | +2.2123 |
  
  - 종료 위치는 시작 위치에서 XY 평면상 약 63.55 m 떨어져 있었다. 또한 종료 시점의 고도는 시작 시점보다 약 2.21 m 높았다.

  7. 위치 및 주행거리 분석

| 지표 | 측정값 | 해석 |
|---|---|---|
| XY 누적 이동거리 | 96.1665 m | Odometry 기반 추정값 |
| 3D 누적 이동거리 | 98.7626 m | Odometry 기반 추정값 |
| XY 시작-종료 거리 | 63.5548 m | 복귀 오차로 사용 불가 |
| 3D 시작-종료 거리 | 63.5933 m | 복귀 오차로 사용 불가 |
| 고도 변화량 | +2.2123 m | 시작 고도로 복귀하지 않음 |

  - 여기서 누적 이동거리는 GT(Ground Truth)가 아니라 FAST-LIO가 추정한 연속 위치 사이의 거리를 합산한 값이다.

  8. 시작 및 종료 자세 비교

| 자세 | 시작 | 종료 | 변화 |
|---|---|---|---|
| Roll | -0.0146° | -14.0471° | 약 -14.03° |
| Pitch | 0.0465° | 2.3240° | 약 +2.28° |
| Yaw | -0.0039° | -155.1641° | 약 -155.16° |

  - Quaternion을 이용해 계산한 시작 자세와 종료 자세 사이의 전체 회전 차이는 다음과 같다.

$$ E_R = 155.0646° $$

  - 종료 방향이 시작 방향과 약 155° 차이가 나기 때문에 위치뿐만 아니라 방향도 시작 상태로 복귀하지 않았다.

  9. Drift 계산 가능 여부

  - 측정값을 단순 대입하면 다음 값이 계산된다.

$$ \frac{63.5933}{98.7626} \times 100 = 64.3901% $$

  - 하지만 이 값은 FAST-LIO의 drift 비율이 아니다.
  - 실제 센서가 시작점으로 돌아오지 않았으므로 63.5933m에는 다음 두 요소가 함께 포함되어 있다.

$$ 시작-종료 거리 = 실제 경로의 위치 차이 + FAST-LIO 누적 오차 $$

  - GT가 없는 상태에서는 두 요소를 분리할 수 없다. 따라서 '64.3901%'를 FAST-LIO drift로 사용하지 않았다.

### ✅ 결론

- HKU_MB_2020-09-20-13-34-51.bag으로부터 총 2,602개의 Odometry 데이터를 정상적으로 취득하였다. Odometry 기반 3차원 누적 이동거리는 98.7626m였으며, 시작 위치와 종료 위치 사이의 거리는 63.5933m로 나타났다. 고도는 2.2123m 변화했고 시작 자세와 종료 자세 사이에는 약 155.0646°의 회전 차이가 존재했다. 이를 통해 해당 데이터가 시작 위치와 방향으로 복귀하는 루프 클로저 경로가 아님을 확인하였다. 따라서 시작-종료 거리를 FAST-LIO의 누적 오차로 해석하거나 drift 비율로 사용할 수 없다. 본 실험은 복귀 오차 측정 결과가 아니라, 누적 오차 평가 전에 rosbag의 루프 클로저 조건을 검증해야 한다는 점을 확인한 사전 데이터 검증 실험으로 정리하였다.

<p><br></p>

---

## 2026년 7월 19일

### 📝 할 일 (2026-07-19)

- [X] FAST-LIO 실험

### 📌 메모

### FAST-LIO 실습

- 실험 3: rosbag 재생속도에 따른 FAST-LIO 실시간 처리 한계
  - rosbag을 0.5x, 1x, 2x, 4x, 8x로 재생해 FAST-LIO가 언제부터 입력을 실시간으로 따라가지 못하는지 확인함.
  - 이번 실험은 FAST-LIO 계산 성능을 확인하는 것이므로 RViZ와 PCD 저장을 끄고 실행함.
 
| 재생속도 | 실제 처리시간 | Odometry 수 | 보존율 | 평균 CPU | 최대 RSS | 종료 후 지연 | 경고 |
|---|---|---|---|---|---|---|---|
| 0.5x | 약 97s | 487개 | 100% | 30.97% | 179,469 KiB / 175.25MiB | 0~1s 이내 | ROS 경고 로그 미측정 |
| 1.0x | 약 49s | 487개 | 100% | 52.43% | 179,560 KiB / 175.35MiB | 0~1s 이내 | ROS 경고 로그 미측정 |
| 2.0x | 약 25s | 487개 | 100% | 85.20% | 178,332 KiB / 174.15MiB | 0~1s 이내 | ROS 경고 로그 미측정 |
| 4.0x | 약 13s | 487개 | 100% | 104.23% | 178,716 KiB / 174.53 MiB | 0~1s 이내 | ROS 경고 로그 미측정 |
| 8.0x | 약 7s | 487개 | 100% | 154.71% | 178,860 KiB / 174.67 MiB | 0~1s 이내 | ROS 경고 로그 미측정 |

### ✅ 결론

- rosbag 재생속도를 0.5배에서 8배까지 증가시킨 결과, 평균 CPU 사용률은 30.97%에서 154.71%로 증가하였다. 반면 최대 RSS는 약 174~175 MiB로 거의 일정하게 유지되었다. 모든 조건에서 487개의 Odometry 메시지가 생성되었으며 전체 자세 추정 결과도 동일하였다. 또한 bag 종료 후 뚜렷한 처리 지연이 관찰되지 않았다. 따라서 현재 하드웨어와 설정에서는 약 80Hz에 해당하는 8배속 입력까지 실시간 처리가 가능한 것으로 판단된다. 다만 8배속에서도 처리 실패가 발생하지 않았으므로 FAST-LIO의 실제 처리 한계는 본 실험 범위보다 높으며, 정확한 한계점을 확인하려면 16배속 이상의 추가 실험이 필요하다.

<p><br></p>

---

## 2026년 7월 16일

### 📝 할 일 (2026-07-16)

- [X] FAST-LIO 실험

### 📌 메모

### FAST-LIO 실습

- 실험 2: 다운샘플링 크기가 속도와 지도 품질에 미치는 영향
  - 실험 2-A: 현재 스캔 다운샘플링
  - 1. 파라미터 의미
  - filter_size_surf: 새로 들어온 LiDAR 스캔을 voxel 단위로 다운샘플링
  - filter_size_map: 누적 전역 지도를 다운샘플링
  - 예를 들어 filter_size_surf: 0.5라면 약 0.5m 크기의 voxel 안에서 대표점을 사용한다.

| 설정 | 예상 결과 |
|---|---|
| 0.2 m | 포인트 많음, 세밀함, 계산량 증가 |
| 0.5 m | 기본 설정 |
| 1.0 m | 포인트 적음, 빠름, 구조 손실 가능 |

  - 실제 결과
  - filter_size_surf = 0.2
<img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/0.2m_rviz.png" width="400"/>

  - filter_size_surf = 0.5
<img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/0.5m_rviz.png" width="400"/>

  - filter_size_surf = 1.0
<img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/1.0m_rviz.png" width="400"/>

| filter_size_surf | 평균 포인트 수 | 평균 CPU | 지도 세밀함 | 벽·기둥 형태 | 처리 이상 |
|---|---|---|---|---|---|
| 0.2 m | 947.1개 | 62.09% | 높음 | 벽과 기둥 윤곽이 가장 연속적이고 세부 구조가 잘 나타남 | 정상. 일부 벽면이 두껍거나 겹쳐 보였으나, 조밀한 점군의 누적 표시 또는 미세한 정합 오차가 원인일 수 있어 추가 분석이 필요함 |
| 0.5 m | 332.3개 | 51.80% | 보통 | 주요 벽면과 기둥 형태를 구분할 수 있으며 윤곽도 비교적 유지됨 | 정상. 정보량과 연산 부하의 균형이 가장 양호함 | 
| 1.0 m | 122.3개 | 51.40% | 낮음 | 벽과 기둥의 윤곽이 끊기고 작은 구조가 많이 소실됨 | 동작 자체는 정상이나 과도한 다운샘플링으로 구조 정보 손실이 큼 |

  - 실험 2-B: 전역 지도 다운샘플링
    - 실험 2-A와의 차이

| 파라미터 | 적용 대상 | 직접 영향을 받는 값 |
|---|---|---|
| filter_size_surf | 새 LiDAR 스캔 | 한 프레임의 처리 포인트 수 |
| filter_size_map | ikd-Tree 전역 지도 | 지도 포인트 수와 최근접점 탐색 |

  - 실제 결과
  - filter_size_map = 0.2
<img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/map02_rviz.png" width="400"/>

  - filter_size_map = 0.5
<img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/map05_rviz.png" width="400"/>

  - filter_size_map = 1.0
<img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/map10_rviz.png" width="400"/>

| filter_size_map | 최종 map_valid | 최종 ikd-Tree 포인트 수 | 평균 CPU | 추정 궤적 | 벽·기둥 정합 | 처리 상태 |
|---|---|---|---|---|---|---|
| 0.2 m | 35,913 | 38,287 | 80.22% | 궤적 추정은 정상이나 기준 설정과 최종 위치 차이 존재 | 구조가 가장 조밀하고 연속적이나 일부 표면이 두껍게 중첩됨 | 정상 |
| 0.5 m | 4,400 | 5,485 | 81.10% | 안정적인 궤적과 구조 정합 유지 | 벽과 기둥 윤곽이 비교적 안정적으로 유지됨 | 정상, 균형이 가장 양호 |
| 1.0 m | 1,432 | 1,751 | 75.40% | 유효점 부족 경고와 함께 정합 안정성 저하 | 세부 구조가 감소하고 국부적 정합 안정성이 저하됨 | `No Effective Points!` 반복 발생 |

### ✅ 결론

- **filter_size_surf**가 증가하면서 평균 출력 포인트 수는 947.1개에서 122.3개로 크게 감소했다. CPU 사용률은 0.2m에서 가장 높았지만 0.5m와 1.0m의 차이는 거의 없었다. 따라서 이 데이터와 컴퓨터 환경에서 voxel 크기를 0.5m 이상으로 키워도 추가적인 CPU 절감 효과는 제한적인 반면, 지도 구조의 손실은 증가한 것으로 나타났다.
- **filter_size_map**을 0.2m에서 1.0m로 증가시키자 최종 ikd-Tree 포인트 수는 38,287개에서 1,751개로 약 95.4% 감소하였다. 그러나 CPU 사용률은 지도 포인트 수에 비례하여 감소하지 않았으며, 0.2m와 0.5m에서는 거의 유사한 수준을 보였다. 0.2m는 세부 구조를 많이 보존했지만 지도 크기가 크게 증가했고, 1.0m에서는 세부 구조 손실과 함께 No Effective Points! 경고가 반복되어 정합 안정성이 저하되었다. 본 실험 환경에서는 0.5m가 지도 크기와 정합 안정성 사이에서 가장 균형적인 설정으로 나타났다.

<p><br></p>

---


## 2026년 7월 15일

### 📝 할 일 (2026-07-15)

- [X] Kalman Filter 이론 공부
- [X] FAST-LIO 실험

### 📌 메모

### Kalman Filter 이론

- Kalman Filter란?
  - Kalman Filter(칼만 필터)를 이해하려면 우선 Bayes Filter(베이즈 필터)에 대한 이해가 있어야 한다.
  - Kalman Filter는 Bayes Filter의 한 종류이고, 모든 분포가 가우시안 확률 분포로 되어있고 모델이 Linear system인 경우 사용할 수 있는 Filter이다. Bayes Filter처럼 Recursive한 Filter로 이전의 예측 값을 현재 예측을 하는데 사용을 하게 된다. Bayes Filter와 마찬가지로 Prediction Step과 Correction Step으로 두 단계로 나누어지게 된다.
  - Kalman Filter는 trajectory estimation 분야에서 제안된 알고리즘이다. 이를 확장해서 현재는 Control, Navigation 등등 다양한 분야에서 Kalman Filter가 쓰이고 있다.
  - 예를 들어 Kalman Filter를 이해해보면, 아래의 그림처럼 검은색 점에 배의 현재 위치가 있고, 다음에 어디로 가야할지 예측하는 문제가 있다고 가정해보자.
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Kalman Filter example_1.png" width="400"/>

  - Prediction을 통해 검은색 (X) 표시가 되어있는 곳으로 갈 것이라 예측했다.
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Kalman Filter example_2.png" width="400"/>

  - 이때 등대를 통한 Observation을 했고, 그 결과 Correction 과정을 통해 초록색 선까지의 길이를 관찰한 결과 아래 그림과 같이 초록색 (X) 표시가 내가 있는 위치라고 알게 되었다. 이때, Kalman Filter 알고리즘을 활용해서 아래 그림과 같이 초록색 (X) 표시와 검은색 (X) 표시의 Weighted Sum 계산을 통해 위치가 빨간색 (X) 표시로 나타낼 수 있다.
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Kalman Filter example_3.png" width="400"/>

  - 즉, 한 번 더 정리를 하면 다음과 같다.
    1. 모든 확률 분포가 가우시안 분포를 가진다.
    2. 모델이 Linear하다.
  - 두 가지 가정 조건을 만족할 때 사용하는 Bayes Filter의 한 종류이다.
  - Bayes Filter와 틀이 비슷하다.

- Kalman Filter 가정 증명 및 설명
  - 앞서 설명한 거처럼, Kalman Filter를 사용할 때는 두 가지 가정이 따른다.
    1. 모든 확률 분포가 가우시안 분포를 가진다.
    2. 모델이 Linear하다.
 
  - Linear model이란 모델이 Linear한 함수를 활용해서 표현이 가능한 모델을 말한다.
  - 만약 Input이 가우시안 분포를 가진다면, Linear model의 Output도 가우시안 분포를 가지게 된다.
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Kalman Filter Proof of Assumptions_1.png" width="400"/>

  - 위 이미지의 수식이 Kalman Filter를 방정식으로 풀어 쓴 것이다. 뜻하는 것이 무엇인지 좀 더 자세하게 알아보면,
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Kalman Filter Proof of Assumptions_2.png" width="400"/>

  - 위 이미지의 수식에서 $n$은 state vector의 차원을 의미한다.
  - $l$은 control command($u$)의 차원을 의미한다.
  - Gaussian Distribution을 풀어서 쓰게 되는데 이를 이해하려면 아래와 같은 공식을 알고 있어야 한다.
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Kalman Filter Proof of Assumptions_3.png" width="400"/>

  - 위 식을 이해하고 Kalman Filter를 방정식으로 만든 것을 대입하면 아래와 같은 두 식을 만들어낼 수 있다.
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Kalman Filter Proof of Assumptions_4.png" width="400"/>

  - 위 두 이미지에 의해 $[p(x_t|u_t, x_{t-1}), p(z_t|x_t)]$ 이 식이 가우시안 정규 분포를 따른 다는 것을 확인했다.
  - 그렇다면 $bel$함수는 가우시안 분포를 따를까?
  - 아래 이미지에서 알 수 있다시피 우리는 $\bar{\mathrm{bel}}$함수가 가우시안 분포를 따른다고 가정했기 때문에 $bel$ 함수도 가우시안 분포를 따른다고 이야기할 수 있다. 가우시안 분포의 곱은 가우시안 분포로 나오기 때문이다.
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Kalman Filter Proof of Assumptions_5.png" width="400"/>

  - 그렇다면 $\bar{\mathrm{bel}}$함수는 가우시안 분포를 따를까?
  - 아래 이미지에서 알 수 있다시피 $\bar{\mathrm{bel}}$함수의 정의도 가우시안 분포의 곱으로 정의하기 때문에 가우시안 분포를 따른다고 할 수 있다. 하지만 여기는 초기의 $bel$함수도 가우시안 분포를 따른다는 것을 보여주어야 $\bar{\mathrm{bel}}$함수의 가우시안 분포를 따른다는 것이 성립이 된다.
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Kalman Filter Proof of Assumptions_6.png" width="400"/>

  - 모든 성분들은 가우시안 분포를 가진다!
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Kalman Filter Proof of Assumptions_7.png" width="400"/>

  - 가우시안 분포를 표현할 때는 2가지의 parameter가 존재한다.
  - 바로 평균(mean: $μ$)과 공분산 행렬(covariance matrix: $Σ$)이다.
  - 따라서 Bayes Filter에서 $bel$함수로 표현했던 부분을 단 두 개의 매개변수 $μ,Σ$로 나타낼 수 있다.
 
  - 정리
  - 위 모든 내용을 종합하여 Kalman Filter를 증명하는 데 쓰인 특징들은 다음과 같다.
    - 두 가우시안 확률 분포의 곱은 가우시안 확률 분포이다.
    - Linear System에서 Input이 가우시안 확률 분포일 경우 Output도 가우시안 확률 분포이다.
    - 가우시안의 Marginal and conditional distribution도 가우시안 분포이다.
    - 가우시안 분포를 표현할 땐 평균과 공분산 행렬만 있으면 표현 가능하다.
    - 역행렬 연산에 대한 성질도 쓰인다.
 
  - 따라서 Kalman Filter의 pseudo code를 써보면 아래와 같다.
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Kalman Filter Proof of Assumptions_8.png" width="400"/>

  - Input으로는 t-1의 mean 값, t-1의 covariance matrix 값, control command 값 ($u_t$), observation 값($z_t$)이 들어간다.
  - Line 2, 3에는 Prediction step이고, Line 4~6은 Correction step이다.
  - $A_t$는 앞서 정의했던 것과 마찬가지로 따른 Control 및 Noise를 제외한 $[t-1, t]$에서의 state 관계를 나타낸 Matrix이다.
  - $B_t$는 Control Input $u_t$와 state vector와의 관계를 나타내는 Matrix이다.
  - Prediction step에서 현재의 mean값과 covariance matrix 값을 예측하게 된다.
  - Correction step에서는 Observation 값을 이용하여 Prediction step에서 예측된 mean과 convariance matrix를 update하게 된다.
  - $K_t$는 Kalman Gain으로 Line 4에서 정의를 하고, $C_t$는 앞서 정의했던 state vector와 observation 값의 관계를 설명하는 matrix이다.
  - Line 4에서 구한 Kalman Gain 값을 이용하여 Prediction step에서 구했던 mean 값과 covariance matrix 값을 현재의 mean, matrix 값을 구한다.
  - Line 5에서는 mean 값을 구하게 되는데 현재 알게 된 observation $z_t$와 이전에 구한 mean 및 $C_t$를 이용하여 현재 상태의 mean 값을 update한다.
  - Line 6에서는 covariance matrix를 업데이트 하는데, observation으로 인해 uncertainty가 줄어드는 방향으로 update를 진행하게 된다.

- EKF란?
  - Kalman Filter는 Model이 Linear하고, 모든 확률 분포는 가우시안 확률 분포를 가질 때 사용하는 Filter이다. 따라서 이 가정이 깨지게 되면 Kalman Filter는 제대로 작동하지 않는다.
  - 하지만 실제 세계는 이러한 가정을 지키지 못하는 경우가 훨씬 많다. 예를 들어, 2D Plane에서의 Localization을 생각해보더라도 state vector에 방향에 대한 값을 추가해 주는데, 이때 sine과 cosine 값이 들어아기 때문에 model이 Non-linear하게 된다.
  - 따라서 Kalman Filter를 확장시켜 Non-linear한 상황에서도 쓸 수 있게 해주는 Filter가 EKF이다.
  - EKF는 Extended Kalman Filter의 줄임말이다.
  - EKF는 말 그대로 Kalman Filter의 확장 버전이다. 단지 Model이 Non-linear하게만 정의되었을 뿐 알고리즘의 흐름은 Kalman Filter와 비슷하다.
  - 우선 Non-linear한 model은 아래 이미지와 같이 정의할 수 있다.
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/EKF_1.png" width="400"/>

  - 이러한 Non-linear한 function이 문제가 되는 이뉴는 가우시안 확률 분포를 가지는 Input을 model에 넣었을 때 가우시안 확률 분포를 가지지 않는 Output이 나오기 때문이다.
  - 따라서 이러한 문제를 해결하기 위해 Local Linearization이라는 과정을 거친다.
  - Linearization은 1차 테일러 급수식(first order taylor expansion)으로 선형화를 진행하게 된다.
  - EKF도 Kalman Filter와 마찬가지로 Prediction step과 Correction step을 거치는데, 이때 필요한 값을 아래 이미지와 같이 정의한다. 이때 Jacobian도 쓰이게 된다.
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/EKF_2.png" width="400"/>

  - Local Linearization을 하는데 영향을 미치는 요소는 크게 두 가지가 있다.
    - 1차 테일러 급수로 선형화한 값과 실제 Non-linear한 model의 차이
    - Input의 uncertainty (= Covariance Matrix)
  - Input의 uncertainty가 작으면 표준편차가 작으므로, 확률 분포가 좁게 형성되고, 이는 테일러 급수로 선형화한 모델과 실제 Non-linear한 model의 차이를 적게 만들게 된다.
  - EKF를 식으로 조금 더 자세하게 알아보면,
  - Kalman Filter와 마찬가지로
  - $[p(x_t|u_t, x_{t-1}), p(z_t|x_t)]$
  - 두 개의 확률 분포를 구해보면, 아래 이미지와 같이 Model을 Linearized하게 만들어줬기 때문에 가우시안 확률 분포로 나오는 것을 알 수 있다.
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/EKF_3.png" width="400"/>

  - EKF를 pseudo code로 살펴보면 아래와 같다.
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/EKF_4.png" width="400"/>

  - 기존의 Kalman Filter와 엄청 유사하지만 $A_t$, $C_t$가 Jacobian matrix $G_t$, $H_t$로 바뀌었다는 것을 주의하자!
 
  - 만약 Observation model(Sensor)가 Noise가 없다면 계산은 어떻게 될까?
  - Line 4~5를 계산해보면 알겠지만, $μ_t = ({H_t}^T)^{-1} * z_t$이 된다.
  - 이 말은 현재 들어온 observation vetor만을 이용하여 현재의 mean 값을 update한다는 이야기이다.
  - 반대로 Observation model(Sensor)가 Noise가 엄청 많다면 계산은 어떻게 될까?
  - Noise를 나타내는 matrix인 $Q_t$가 무한한 값을 가지게 되고, 그 말은 Kalman Gain 값($K_t$)이 0이라는 이야기이다.
  - 따라서 이전에 prediction step에서 예측한 mean값이 현재의 mean값으로 update가 된다.
  - EKF는 다양한 예로 쓰일 수 있는데 Localization을 할 때 다음과 같이 쓰일 수 있다.
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/EKF_5.png" width="400"/>

  - 마지막으로 EKF를 정리하면 다음과 같다.
    - Kalman Filter의 확장 버전이다.
    - 1차 테일러 급수식을 활용하여 Non-linear model을 Local Linearization을 시도했다.
    - Input sensor의 Uncertainty가 커진다면, 선형화 값이 부정확할 수 있다.

### FAST-LIO 실습
   
- FAST-LIO를 실습하면서 실험해볼 것들
  - LiDAR와 IMU가 FAST-LIO에서 각각 어떤 역할을 하는지
  - 다운샘플링 크기가 속도와 지도 품질에 주는 영향
  - rosbag 재생속도가 실시간 처리 한계를 넘는 지점
  - 시작점으로 돌아왔을 때 발생하는 누적 오차
  - FAST-LIO에 Loop Closure가 없어서 생기는 drift

- 실험 1: LiDAR와 IMU의 역할 확인
  - 실험 1-A: 정상 입력 기준값 측정
    - FAST-LIO 정상 초기화
    - Odometry 평균 발행 주파수: 9.988 Hz
    - Odometry 평균 주기: 약 100.1 ms
    - RViz의 Path와 누적 지도 정상 생성
  - 실험 1-B: LiDAR만 입력
    - /livox/lidar 토픽은 정상 발행
    - IMU 데이터가 없어 FAST-LIO 초기화 실패
    - /Odometry가 발행되지 않음
    - 자세 및 이동량을 추정하지 못해 누적 지도 생성 실패
  - 실험 1-C: IMU만 입력
    - /livox/imu 토픽은 정상 발행
    - IMU 평균 발행 주파수: 약 202.913 Hz
    - IMU 평균 발행 주기: 약 4.93 ms
    - IMU 초기 측정값은 수신되지만 주변 환경의 기하학적 구조를 관측할 수 없음
    - LiDAR 특징점이 없어 위치 보정 및 지도 생성 불가
    - /Odometry와 누적 지도 생성되지 않음

  ### 입력 조건별 기능 비교

| 입력 조건 | 자세 및 운동 변화 추정 | 점군 왜곡 보정 | LiDAR 지도 정합 | 정상 Map/Odometry |
|---|---|---|---|---|
| LiDAR + IMU | 가능 | 가능 | 가능 | 가능 |
| LiDAR만 | 불가능 | 불가능 | 초기화 실패로 진행 불가 | 불가능 |
| IMU만 | 관성 측정값 수신 가능 | 보정 대상 점군 없음 | 불가능 | 불가능 |
      
### ✅ 결론

- **IMU**는 높은 주파수로 가속도와 각속도를 측정하여 로봇의 자세 및 운동 변화를 추정하고 LiDAR 점군의 운동 왜곡을 보정한다.
- **LiDAR**는 주변 환경의 기하학적 특징을 제공하여 위치 오차를 보정하고 지도 정합을 수행한다.
- LiDAR만 입력하면 IMU 기반 초기화와 점군 왜곡 보정이 불가능하며, IMU만 입력하면 위치를 보정할 환경 정보가 없어 지도와 Odometry를 생성할 수 없다.
- 따라서 FAST-LIO에서 정상적인 위치 추정과 지도 생성을 위해서는 **LiDAR와 IMU가 모두 필요하다.**

<p><br></p>

---

## 2026년 7월 14일

### 📝 할 일 (2026-07-14)

- [X] Bayes Filter 이론 공부

### 📌 메모

- Bayes Filter란?
  - Bayes Filter를 이야기 하기 전 우선 베이즈 정리(Bayes' theorem)가 무엇인지 간단히 알아보자.
  - 확률 시간에 들어볼 법한 베이즈 정리는 이전의 경험과 현재의 증거를 토대로 어떤 사건의 확률을 추론하는 과정을 이야기한다. 이 말을 조금 더 확률에 나오는 용어들을 활용해서 이야기하면 prior와 likelihood를 이용하여 posterior를 구할 수 있다는 의미이다.
  - Bayes Filter는 이러한 Bayes' theorem를 반복적으로 사용하는 Filter로 이해하면 된다.
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/State Estimation.png" width="400"/>

  - State Estimation이란 $t$라는 시간에서 로봇의 상태 $x$를 로봇의 관찰값(observation) $z$와, 로봇의 Control command $u$에 의해서 결정하게 되는 것이다.
  - 위 식은 1부터 $t$까지 주어진 observation $z$와 control command $u$를 고려하여 $t$번째 로봇의 상태 $x$를 추정하는 것이다.
  - 여기에 Recursive의 의미를 붙이면 로봇의 상태 $x_{t-1}$를 활용해서 로봇의 상태 $x_t$를 추정하는 것이다.
  - Bayes Filter의 가장 유명한 예제인 Robot의 위치 찾는 것을 예를 들어 알아보자.
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Bayes Filter example_1.png" width="400"/>

  - 로봇은 1차원 공간을 가정하고, Door인지 아닌지 판단할 수 있다. 그리고 Global Environment에 대해 아무것도 모르는 상태라고 해보자. 처음은 아무도 모르는 상태이기 때문에 로봇의 위치를 Uniform distribution으로 나타낼 수 있다.
  - 로봇이 움직이면서 문을 관찰했을 경우, $bel(x)$는 아래와 같이 변한다. (문을 관찰했으므로 문 앞에 로봇에 위치가 있을 확률이 높다고 판단하는 것이다.)
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Bayes Filter example_2.png" width="450"/>

  - 구한 $bel(x)$를 가지고 로봇을 앞으로 조금 움직여보자.
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Bayes Filter example_3.png" width="400"/>

  - 우리가 예측했던 $bel(x)$의 모양은 그대로이지만 로봇이 정확하게 얼마나 움직였는지 불확실성이 존재하기 때문에, 확률 분포가 조금 퍼져있는 형태로 나타내졌다.
  - 그리고 또 다시 한 번 새로운 관찰값을 받아보자.
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Bayes Filter example_4.png" width="400"/>

  - 새로운 관찰값 $p(z|x)$와 기존의 $bel(x)$의 확률 분포를 합쳐 새로운 $bel(x)$를 구할 수 있다.
  - 이처럼 로봇의 이전 $bel(x)$ 값과 observation 값 $(p(z|x))$을 활용해서 현재의 $bel(x)$ 값을 나타내는 것이 Bayes Filter이다.

- Bayes Filter 식 유도
  - 먼저 식 유도를 하기 전 확률에 대한 기본적인 지식을 Remind 해보면,
    1. Bayes' theorem
    2. Markov Property / Assumption
    3. Law of Total Probability
   
  - Bayes' theorem
    - 우리가 지금까지 봤던 베이즈 정리(Bayes' theorem)를 한 장의 슬라이드로 정리하면 아래와 같다.
    <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Bayes' theorem.png" width="400"/>

  - Markov Property / Assumption
    - 그렇다면 Markov Property / Assumption이란 무엇일까?
    - 한 마디로 이야기하면 미래의 상태를 예측할 때, 현재의 상태에 대해서만 영향을 받고 그 이전 모든 과거의 상태에 대해서는 영향을 받지 않는다는 의미이다. 즉, 미래는 과거와 독립적인 확률 과정을 가진다는 의미이다.

  - Law of Total Probability
    - Law of Total Probability도 한 장의 슬라이드로 정리하면 아래와 같다.
    - 조건부 확률 $(p(x|y))$로부터 조건이 붙지 않은 전체 확률 $(p(x))$를 구할 때 사용하는 법칙이다.
    - Marginalization은 Law of Total Probability와 비슷한데 조건부 확률 대신 결합 확률을 사용했다는 차이점만 있다.
    <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Law of Total Probability.png" width="400"/>

  - 그렇다면 자세하게 Bayes Filter를 수식적으로 파헤쳐보자.
  - 우선 $t$번째 시간의 $bel(x_t)$를 정의하면 아래와 같다.
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Bayes Filter Equation_1.png" width="400"/>

  - 이를 Bayes' Rule을 적용하면 아래와 같이 바꿀 수 있다.
  - $p(x,y) = p(y|x)p(x)$를 적용했다고 이해했다.
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Bayes Filter Equation_2.png" width="400"/>

  - 위 식에서 첫 번째 부분을 Markov Assumption을 적용하여 간략하게 나타낼 수 있다.
  - $z_t$를 구하는데 그 이전 값들 $(z_{1:t-1}, u_{1:t}$은 고려하지 않는다는 가정, $u_t$는 현재 값이지만 $z_t$를 구하는데는 영향을 끼치지 않는다.
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Bayes Filter Equation_3.png" width="400"/>

  - Law of Total Probability를 활용해서 위 식의 두 번째 Block의 식도 변형할 수 있다.
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Bayes Filter Equation_4.png" width="400"/>

  - 위 식에서 또 한 번 Markov Assumption을 적용하여 식을 간단하게 나타낼 수 있다.
  - $x_t$를 구하는데 그 이전 값들 $(z_{1:t-1}, u_{1:t-1})$은 고려하지 않는다는 가정
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Bayes Filter Equation_5.png" width="400"/>

  - 위 식에서 맨 마지막 Block에 $p(x_{t-1})$을 구할 때 $u_t$는 고려하지 않아도 되므로 제거한다.
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Bayes Filter Equation_6.png" width="400"/>

  - 이전의 정의한 $bel(x_{t-1})$을 이용하여 식을 Recursive 형태로 써주면 아래와 같다.
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Bayes Filter Equation_7.png" width="400"/>

- Bayes Filter의 개념적인 접근
  - Bayes Filter를 개념적으로 크게 두 가지로 분류할 수 있다.
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Bayes Filter's Conceptual approach.png" width="400"/>

  - Prediction Step : 이전 값의 $bel(x_{t-1})$을 가지고 현재 control command인 $u_t$를 더하여 현재의 상태를 예측하는 단계이다.
  - Correction Step : Prediction Step에서 구한 값과 현재 관찰되는 값 $(z_t)$을 가지고 정교하게 상태값을 계산한다.
  - 여기서 배운 Bayes Filter는 단지 State estimation을 할 때 사용하는 Framework으로 이해하면 된다.
  - Motion model 및 Observation model을 어떻게 정의하느냐, 확률 분포를 어떻게 가정하느냐, Parametric filter인가 Non-parametric filter인가 에 따라 다양하게 확장이 가능하다.
 
### ✅ 결론

- Bayes Filter에 대해서 정리를 하면 state estimation를 할 때 자주 쓰이는 Framework라고 이해를 하면 된다.
- 여러 Filter들의 기본이 되는 Filter이므로 잘 알아두는 것이 중요해 보인다.
- 실제로 Bayes Filter를 사용할 때는 Motion model 및 Observation model을 어떻게 정의하느냐에 따라서 Bayes Filter를 구체적으로 설계할 수 있다.

<p><br></p>

---


## 2026년 3월 17일

### 📝 할 일 (2026-03-17)

- [X] VINS 논문 읽기

### 📌 메모

- 1. Introduction
  - VINS-Mono는 Monocular camera와 IMU를 결합했을 때 단순히 카메라를 썼을 때보다, 여러 장점이 있다고 소개함
    - Scale 값을 얻을 수 있음(Roll, Pitch angle도 얻을 수 있음)
    - 카메라쪽에서 Tracking하기 어려운 환경(Illumination Change, Textureless Area, or Motion Blur)에서도 IMU 센서의 도움을 받아 Tracking을 수행할 수 있음
    - Camera, IMU 모두 저가로 구입할 수 있는 센서
  - 이러한 장점이 있는 반면 큰 Issue들도 존재
    - 초기화 과정이 힘듦
      - : 직접 거리를 측정할 수 있는 센서가 없기 때문에, Visual Structure와 Inertial Measurement의 결합이 어려움
    - VINS(Visual-Inertial Navigation System)은 Non-linear한 System
      - : 대부분의 경우 시스템은 고정 위치에서 시작해야 하며 처음에는 천천히 조심스럽게 움직여야 하므로 실제로 사용이 제한됨
    - VIO(Visual-Inertial Odometry)의 경우, drift 현상이 필연적임
  - 따라서 이런 Issue들을 해결하기 위해 VINS-Mono에서는 다음과 같은 Contribution이 존재함
    - 초기 상태(Initial States)를 모르더라도 초기화할 수 있는 방법을 제안
    - Tightly-Coupled 방식의 Sensor Fusion, Optimization-based Estimation 방법
    - 실시간이 보장된 Relocaization and 4 DOF(Degrees-Of-Freedom) global pse graph optimization
    - pose graph를 저장하고 불러오고 다른 local pose graph와 합칠 수 있음

- 2. Overview
  - VINS-Mono의 전반적인 system은 아래 그림과 같음
  <img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Visual-InertialStateEstimatorDiagram.png" width="450"/>
  
  - VINS-Mono는 우선 Measurement Preprocessing 과정을 거침. 이미지로부터 feature를 뽑아내고, Tracking을 하면서 연속적인 두 이미지 사이에 IMU Measurements를 Preintegrated하는 과정을 거침
  - Measurement Preprocessing 과정이 끝나면 초기화(Initialization) 과정을 거침. 추후 Non-linear Optimization을 할 때 필요한 값들을 모두 구함. 예를 들어, pose, velocity, gravity vector, gyroscope, bias and 3D 특징 점의 위치 등을 구하게 됨
  - 초기화 값으로 구한 값을 가지고 Relocalization Module이 있는 Visual-Inertial Odometry Module은 Pre-integrated된 IMU 측정값과 Feature Observations를 tightly-coupled 방법으로 fusion을 진행함
  - VINS-Mono에서는 Monocular Camera와 IMU 값을 이용하여 초기화하는 방법, Keyframe을 고르는 방법, Tracking을 잘 수행하는 방법등을 제안했으며, Loop Closure와 Pose Graph Reuse 모듈까지 만들어 전체적인 SLAM System을 구축함
  - 이 논문에서는 사용하는 Notation은 다음과 같음:
    - $()^c$ : camera frame
    - $()^w$ : world frame
    - $()^b$ : IMU frame
    - $q$ : 쿼터니언, $R$ : Rotation Matrix
    - $p$ : Translation vector
    - $b_k$ : $k$번째 이미지에서의 IMU(Body) frame
    - $c_k$ : $k$번째 이미지에서의 Camera frame
    - $\otimes$ : 쿼터니언끼리의 곱
    - $\hat{(\cdot)}$ : 추정 값 or noisy measurement
   
- 3. Measurement Preprocessing
  - Visual Measurement와 IMU Measurement의 전처리 과정을 자세하게 살펴보면, Visual Measurement에서는 연속적인 이미지에서의 Tracking을 시도하고, 현재 frame에서 새로운 특징점을 찾음. IMU Measurements에서는 연속적인 두 이미지에서 Pre-integration 과정을 거침
  - Vision Processing Front End
    - 새로운 이미지가 들어오면, KLT Sparse Optical Flow Algorithm을 수행함. Feature를 찾을 때는 GoodFeatureToTrack() 함수를 사용함. 이는 OpenCV()에 있는 함수. 한 이미지당 Feature의 개수는 100~300개 정도를 유지함. Detector는 feature간 너무 붙어 있지 않도록 uniform feature distribution를 적용함
      - KLT Sparse Optical Flow는 VINS-Mono의 시각적 전처리 단계에서 기존에 찾은 특징점들이 다음 프레임에서 어디로 갔는지 쫓아가는(Tracking) 핵심 알고리즘
        - KLT 알고리즘의 3개의 가정
          1. 밝기 불변(Brightness Costancy): 카메라가 아주 짧은 시간동안 움직였을 때, 특정 물체의 밝기나 색상은 변하지 않는다고 가정
          2. 아주 작은 움직임(Small Motion): 시간이 짧으므로, 물체나 픽셀이 아주 조금만 이동했다고 가정함
          3. 공간적 일관성(Spatial Coherence): 이것이 KLT의 가장 핵심적인 아이디어. 하나의 픽셀만 추적하면 노이즈 때문에 실패하기 쉬움. 그래서 '이웃한 픽셀들은 모두 같은 방향, 같은 속도로 움직인다'고 가정함
        - 왜 "Sparse" Optical Flow 인가?
          => 화면 안의 모든 픽셀 200만 개의 움직임을 다 계산하는 것을 'Dense Optical Flow'라고 함. 하지만 이는 계산량이 너무 많아 실시간으로 작동해야 하는 로봇이나 드론에는 쓸 수 없음
        - 그래서 VINS-Mono는 화면에서 추적하기 쉬운 모서리(코너) 같은 뚜렷한 특징점 100~300개 정도만 콕콕 집어서 띄엄띄엄 추적함. 계산량이 획기적으로 줄어들고 속도가 엄청나게 빨라짐. VINS-Mono는 매 프레임 KLT로 기존 특징점들을 빠르게 추적하고, 시야에서 벗어난 개수가 줄어들면 그때 새로운 코너를 찾아서 보충함
      - RANSAC 알고리즘을 이용하여 Outlier 제거를 거친 후, 특징이 추출된 이미지를 unit sphere(단위 구)에 투영을 시킴
        - RANSAC(Random Sample Consensus)은 수많은 데이터 속에 섞여 있는 '가짜 데이터(Outlier)'를 걸러내고 '진짜 데이터(Inlier)'들만 찾아내어 정답을 맞히는 알고리즘
        - 앞서 배운 KLT로 특징점들을 추적하다 보면, 카메라가 움직인게 아니라 실제로 움직이는 자동차를 쫓아가거나, 빛 반사 때문에 엉뚱한 곳을 짚는 경우가 생김. 이런 '거짓말하는 점'들을 무시하고 카메라가 진짜 어떻게 움직였는지 찾아내는 것이 RANSAC의 역할임
          - VINS-Mono에서 RANSAC이 하는 일
          - VINS-Mono는 KLT로 추적된 점들 사이에서 이 과정을 수행
            - 입력: 이전 프레임과 현재 프레임에서 매칭된 수백 개의 특징점 쌍
            - 가설: 무작위로 몇 개의 점만 골라서 "카메라가 이만큼 회전하고 이동했을 거야"라는 모델(Fundamental Matrix 등)을 만듦
            - 검증: 그 모델을 적용했을 때, 나머지 점들이 "맞아, 나도 그 위치쯤에 있어!"라고 동의하는지 확인함
            - 결과: 카메라의 실제 움직임과 맞지 않게 튀는 점들(Outlier)은 이때 가차 없이 삭제됨
          - RANSAC이 좋은 이유
            - 보통의 알고리즘은 모든 데이터를 평균 내어 계산하려고 함. 그래서 데이터 중에 엄청나게 큰 에러(Outlier)가 하나만 섞여 있어도 결과값이 완전히 망가짐
            - 반면, RANSAC은 "어차피 가짜가 섞여 있을 테니, 운 좋게 진짜들만 뽑힐 때까지 여러 번 시도해 보겠다"는 전략을 취함. 그래서 데이터의 절반이 가짜라도 시간만 충분하면 정답을 찾아낼 수 있는 아주 강력하고 끈질긴 알고리즘
      - 이 과정에서 Keyframe 선별도 하게 되는데 두 가지 기준을 가지고 Keyframe을 선별함
        - Last Frame과 Current Frame 간에 특징점들끼리의 픽셀 차이(Parallax)가 일정 threshold 이상일 경우 새로운 Keyframe으로 구분
        - Tracking quality에 따라 구분
      - 특징점끼리의 픽셀 차이를 여기서 Parallax(시차)라고 표현. 이러한 기준을 선정한 이유는 Triangulate를 진행할 때 충분한 Feature 수를 확보하기 위해서이다. 또한 Parallax를 구할 때 Rotation만 일어났을 때만을 대비하여 IMU Measurement에서 측정된 short-term integration of gyroscope measurements를 보상하여 Parallax를 계산함
      - Tracking Quality는 Visual Feature Point의 수로 판단을 할 수가 있는데, Tracking이 되고 있는 Feature Point의 수가 일정 threshold보다 아래로 떨어지면 새로운 feature들이 많이 생기고, 새로운 상황(이미지 및 장면)을 맞이했다고 이해할 수 있음. 따라서 새로운 상황이라고 판단하면 Keyframe을 선별한다고 이해하면 됨

### ✅ 결론

- 계속 읽기...

<p><br></p>

---

## 2026년 3월 16일

### 📝 할 일 (2026-03-16)

- [X] VINS 논문 읽기

### 📌 메모

- OpenVINS의 근원이 VINS의 논문을 찾아서 이 논문을 본격적으로 읽기로 결정
- [VINS-Mono: A Robust and Versatile Monocular Visual-Inertial State Estimator](https://arxiv.org/pdf/1708.03852)
  - 1. VINS-Mono의 핵심 철학: '모든 것을 한 번에 묶어서 푼다(Tightly-Coupled)'
    - : 과거에는 카메라가 계산한 위치 따로, IMU가 예측한 위치 따로 구해서 대충 섞는 방식(Loosely-Coupled)을 썼음. 하지만 VINS-Mono는 카메라가 본 특징점 오차(Vision-Residual)와 IMU가 측정한 가속도/각속도 오차(IMU Residual)를 하나의 거대한 방정식으로 묶어서 동시에 최적화함. 이 방식을 'Tightly-Coupled'라고 부름.
  - 2. 논문의 4단계 파이프라인(흐름도)
    - 1. 측정값 전처리(Measurement Preprocessing)
      - Vision: KLT 알고리즘으로 들어오는 이미지에서 특징점을 추적함
      - IMU Pre-Integration(사전 적분): IMU는 카메라보다 훨씬 빠름. 카메라 프레임 사이사이에 들어오는 수많은 IMU 데이터를 미리 하나로 뭉쳐놓는 기술임. 특히 VINS-Mono는 이때 IMU의 편향(Bias) 오차까지 실시간으로 보정하는 수식을 제안하여 정확도를 끌어올림
    - 2. 초기화(Estimator Initialization)
      - 카메라 한 대(Mono)를 쓰면 실제 거리(Scale)를 알 수 없음
      - VINS-Mono는 정지 상태가 아니라 로봇이 움직이는 와중(on-the-fly)에도 초기화를 성공시키는 강력한 알고리즘을 제안함. 카메라가 대충 그린 뼈대(Vision-Only SfM)와 IMU 데이터를 정렬시켜서 실제 크기(Scale), 중력 방향, 초기 속도, IMU 편향 값을 한 번에 찾아냄
    - 3. 슬라이딩 윈도우 기반 VIO(Local VIO)
      - 최적화 방식은 계산량이 너무 많아진다는 단점이 있음
      - 이를 해결하기 위해 과거의 데이터는 버리고 최근 N개의 핵심 프레임(Key Frame)만 창문(Window)안에 남겨두고 최적화하는 Sliding Window 기법을 사용함
      - 이때 오래된 데이터를 윈도우에서 그냥 삭제하지 않고, Marginalization(주변화)이라는 수학적 기법을 통해 과거 데이터가 품고 있던 정보(Prior)를 압축해서 현재 윈도우에 넘겨줌
    - 4. 4-DOF 글로벌 최적화(Relocalization & Pose Graph Optimization)
      - 아무리 최적화를 잘해도 오래 주행하면 오차가 누적됨
      - DBoW2를 이용해 이미 방문했던 장소를 인식(Loop Detection)하면, 현재 위치를 교정함
      - 가장 멋짐 점은 '4-DOF(x, y, z, yaw)'만 최적화한다는 것임. IMU가 중력을 게속 느끼고 있기 때문에 로봇의 기울어짐(Roll, Pitch)은 이미 절대적으로 정확하게 알고 있으므로, 굳이 계산을 낭비하지 않는 것임
     
### ✅ 결론

- 내 개인 연구 주제에도 연관성이 있는 논문으로 판단되어 계속 읽으면 될듯

<p><br></p>

---

## 2026년 3월 13일

### 📝 할 일 (2026-03-13)

- [X] 오늘 했던 데이터셋 외에 다른 데이터셋으로 테스트하기
- [X] OpenVINS 정확하게 공부하기

### 📌 메모

- OpenVINS에서 제공하는 데이터셋 중 3가지를 골라서 테스트해봄
  - 테스트할 데이터셋이 rosbag은 다운로드가 되지 않아 rosbag2로 다운로드하여 변환 후 rosbag play를 진행함
- OpenVINS는 이름에서 알 수 있듯이 'Open-Source Visual-Inertial Navigation System'의 약자로, 카메라(Visual)와 관성 측정 장치(IMU, Inertial)를 결합하여 로봇의 위치와 자세를 추정하는 플랫폼
  - 1. OpenVINS의 핵심: MSCKF 기반의 필터 방식
    - 가장 큰 특징은 MSCKF(Multi-State Constraint Kalman Filter) 알고리즘을 사용한다는 점
      - => MSCKF는 IMU와 Camera 센서를 사용하여 고정된 Feature에 대해서 measurement update(새로운 노이즈 센서 측정과 이전 예측 상태를 결합하여 개선되고 더 정확한 사후 추정치를 생성함)를 수행하여 odometry(휠 엔코더, IMU, 카메라 등 모션 센서 데이터를 사용하여 시작 위치를 기준으로 로봇이나 차량의 상대적인 위치와 자세 변화를 추정하는 기술)를 제공하는 알고리즘
    - ORB-SLAM과의 차이: ORB-SLAM은 주로 '최적화' 기반으로 전체 지도를 그리며 위치를 잡는다면, OpenVINS는 '필터' 기반임
    - 슬라이딩 윈도우: 모든 과거 데이터를 다 들고 있지 않고, 최근의 카메라 프레임 몇 개만 유지하면서 상태를 업데이트함. 그래서 계산량이 적고 실시간성이 매우 뛰어남
      
  - 2. 왜 OpenVINS를 쓸까?
    - 온라인 캘리브레이션(Online Calibration): 카메라와 IMU 사이의 상대적인 위치(Extrinsics)나 시간 차이(Time Offset)를 로봇이 움직이는 동안 실시간으로 스스로 보정함. 수동으로 값을 맞추는 수고를 덜어줌
    - 확장성: 모듈형 구조라 새로운 센서를 추가하거나 알고리즘 일부를 교체하기가 매우 쉬움
    - 정확도와 속도: EKF(Extended Kalman Filter)기반임에도 불구하고 최적화 기반 알고리즘에 뒤처지지 않는 높은 정밀도를 보여줌. 특히 자원이 제한된 드론이나 소형 로봇에서 강력함
      
  - 3. OpenVINS의 구조
    - Feature Tracking: 카메라 이미지에서 앞서 배운 FAST 같은 코너를 찾아 추적함
    - IMU Preintegration: IMU의 가속도/자이로 데이터를 쌓아서 로봇의 대략적인 움직임을 예측함
    - State Update: 카메라 정보와 IMU 예측치를 합쳐서 로봇의 정확한 위치(x, y, z)와 자세(q)를 확정함

### ✅ 결론

- OpenVINS 감이 완벽히 잡히지 않아 관련 논문 읽기
- ORB-SLAM 구현해보기

<p><br></p>

---

## 2026년 3월 12일

### 📝 할 일 (2026-03-12)

- [X] OpenVINS 플랫폼 테스트

### 📌 메모

- EuRoC에서 제공하는 데이터셋을 사용했는데 현시점 기준으로는 찾을 수 없어서 갖고 있는 KITTI에서 제공하는 public datasets을 기반으로 테스트하였지만, launch 파일 실행하는 터미널에서 지속적으로 보이는 에러와 실질적으로 rviz 화면에서 아무것도 보이지 않았음
  - 문제점의 원인을 알아보니 subscribe.launch 파일을 실행한 터미널에 뜬 내용을 보면 [Init]: failed static init: platform moving too much 로 KITTI 데이터셋에서 초기 동작으로 인해 정적 초기화 조건이 위반되어 오류가 발생한 것으로 보이고, KITTI의 원본 캘리브레이션 값은 OpenVINS가 사용하는 Kalibr 형식과 다름. 단순히 토픽 이름만 바꾼다고 되는 것이 아니라, KITTI용 가속도/자이로 노이즈 모델과 카메라-IMU 간의 변환 행렬(T)을 직접 계산해서 넣어주지 않으면 필터가 즉시 발산(Divergence)하게 됨
- OpenVINS에서 제공하는 튜토리얼을 샅샅이 살펴보던 중 ros2 기준에 데이터(현시점 기준 ros1은 다운로드 불가, https://docs.openvins.com/gs-datasets.html <- 참고)는 zip파일로 다운로드 할 수 있어 다운 후 ros2 파일을 ros1으로 convert 해줄 수 있는 명령어가 있어 변환하고 테스트했더니 정상적으로 성공
  
<img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/OpenVINS(KITTI).png" width="250"/>
<img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/OpenVINS(EuRoC).png" width="250"/>

### ✅ 결론

- 오늘 했던 데이터셋 외에 다른 데이터셋으로 테스트하기
- OpenVINS 정확하게 공부하기

<p><br></p>

---

## 2026년 3월 11일

### 📝 할 일 (2026-03-11)

- [X] 공용 데이터셋을 기반으로 SLAM 테스트
- [X] 교수님께 받은 논문 읽기

### 📌 메모

- Visual SLAM 기반으로 돌리게 되면 내가 원하는 건 ORB-SLAM 이지만 설치 때 의존성 문제가 많다고 해서 Visual SLAM 기반으로 돌려본 경험이 있는 랩원에게 OpenVINS 플랫폼를 추천받아 우선 이것부터 SLAM 테스트해보기로 결정(https://github.com/rpng/open_vins <- 참고)
  - 중간중간에 메모리 부족 문제를 여러 번 겪어서 많이 힘들었지만, OpenVINS 시뮬레이션을 성공적으로 구동함
  - 구동 완료 후 나온 두 화면은 OpenVINS가 로봇의 움직임(궤적)을 얼마나 정확하게 추정하고 있는지를 보여주는 성능 지표와 시각화 결과임
  - 첫 번째 이미지: 궤적 시각화(로봇이 움직인 경로를 2D 평면에 그린 것), 두 번째 이미지: 추정 정확도(시뮬레이션이 실시간으로 돌아가면서 "내가 계산한 위치가 실제와 얼마나 차이 나는가?"를 숫자로 보여주는 데이터 창)
  - 교수님께 받은 논문은 멀티 로봇 시스템에서 특징 지도 병합의 정확성과 효율성을 크게 향상시키는 비반복적인 VSLs 기반 기술을 제시하며, 이는 실시간 로봇 시스템 구현에 중요한 기여를 하는 내용

<img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Trajectory%20Visualization.jpeg" width="250"/>
<img src="https://github.com/Kim-SeongGeon/AISL/blob/main/Image/Estimation%20Accuracy.png" width="250"/>

### ✅ 결론

- OpenVINS 프로젝트 후에 이어서 할 내용 진행
- VSLs 기반 기술 논문 계속 읽기

<p><br></p>

--- 

## 2026년 3월 10일

### 📝 할 일 (2026-03-10)

- 교수님과 진지한 면담(개인 연구 주제 선택 관련)
- 연구실 내에 공용 데이터셋을 기반으로 SLAM 테스트

### 📌 메모

- 교수님께서도 내가 생각한 주제들을 좋게 봐주시고 2번째는 다른 랩원이 하고 있어서 1번과 3번을 잘 연관지어서 진행하고 관련 조언을 해주심
  - 1번째 주제에서 '통신 제약' 조건은 통신 분야의 지식이 많이 부족하므로 패스 (혹은 약간의 제약으로 변경)
  - 1번째 주제를 주요 주체로 잡아서 3번째 주제까지 확장, 3번째는 석사 논문으로, 그리고 임무 계획은 AI 사용이 아니면 굳이임
  - Sparse(featrue 포함) Map Merging은 상업 분야에서는 굳이, 국방 분야에서는 필요성이 있고 실용적인 연구로 보임
  - 시험은 알고리즘을 중요시로 해서 시뮬레이션(Matlab 등)부터 시작
  - baseline 잘 잡기
  - ICP+VSLs 조합 잘 해보기
  - 기하학적 정보(랜드마크의 위치 정보) + 클래스 정보
- 공용 데이터셋을 기반으로 SLAM 테스트를 시도했지만, 예상치 못한 문제들에 많이 부딪혀 내일 관련 공부를 했던 랩원에게 도움 요청함

### ✅ 결론

- 교수님께서 보내주시고 추천해주신 논문들 꾸준히 읽고 공부하기
- 내일은 공용 데이터셋 기반의 SLAM 테스트 배우고 확실하게 내 것으로 만들기

<p><br></p>

---

## 2026년 3월 09일

### 📝 할 일 (2026-03-09)

- 정확한 개인 연구 주제를 선택하기 위한 연구

### 📌 메모

- 학부 연구생부터 해오던 멀티로봇 관련 프로젝트를 석사과정 1학년에 받게 되어 이쪽 분야 중에 내용으로 개인 연구를 진행해야겠다고 생각       
- 방산 기업 취업이 최종 목표이므로 내가 원하는 방산 기업에서 원하는 SW R&D 인재상이 무엇인지 어떤 주제를 선택해야 그 기업에 들어가서 다재다능하게 해낼 수 있을지 조사
  - 취업을 우선시 생각해보면 C++/Python 기반 알고리즘 구현 능력, '무인/로봇' 관련 실질적인 프로젝트와 논문(특히 방산 및 자율주행 연관)과 다양한 로봇 플랫폼(지상 4족, UGV, USV 등)에 이식 가능한 실전형 SW 아키텍처 이해가 필요
  - 멀티 로봇 SLAM을 방위나 전장에서 사용하게 되면 고려되는 환경 특성은 GNSS 취약(실내, 지하, 재난/전장, 전자전 환경), 통신 지연 및 두절(분산하고 견고한 SLAM 및 군집 필요), 다수 이기종 로봇(4족 보행, UGV, 드론, USV 등) 혼합과 센서 제한이나 부분적으로 가려지는(연막, 먼지, 어두운 환경, 제한된 FoV LiDAR 등) 내용들이 있음
  - 이걸 기준으로, 방산 기업 로봇/무인 체계에 잘 맞고 논문 및 포트폴리오로도 괜찮은 주제를 3개 정도 압축해 봄
  1. 통신 제약을 고려한 분산 멀티 로봇 SLAM : 중앙 서버 없이(또는 최소 의존) 로봇들이 부분 맵과 포즈를 주고받으며, 통신 끊김이나 지연 상황에서도 점진적으로 글로벌 맵을 일치시키는 분산 혹은 준-분산 SLAM
  2. 제한된 센서 및 시야에서의 강인 멀티 로봇 SLAM : 제한된 FoV LiDAR, 노이즈가 심한 IMU, 카메라 가려짐 등 방산 환경에서 흔한 센서 조약 조건에서 협력적으로 인식 성능을 올리는 멀티 SLAM
  3. 멀티 로봇 SLAM 기반 군집 임무 계획(MUM-T 염두) : 멀티 SLAM 결과(공유 맵, 각 로봇의 불확실도)를 직접 군집 경로 계획, 탐색 그리고 감시 임무 할당에 연결하는 연구
  - 이 중에서 석사 2년 안에 논문과 데모 구현을 한다고 하면, '통신·센서 제약 환경을 고려한 분산 멀티 로봇 SLAM 및 정찰 임무 계획'을 하나의 큰 주제로 잡고, 1년 차에는 SLAM 쪽을, 2년 차에는 임무 계획/군집 쪽을 붙이는 구조가 알맞다고 판단
 
- 간단한 석사 1~2년차 로드맵(연구+취업 준비)
  - 1년차: 기반 다지기 + 1편 수준 결과
    - 0-6개월
      - 이론·코드: ORB-SLAM 계열, pose graph SLAM, LAMP/LAMP2.0 같이 검증된 멀티 로봇 SLAM 시스템 분석 및 구현 연습
      - 언어/도구: C++/Python, ROS2, Git, 기본 PCL/OpenCV/로봇 시뮬레이터(Gazebo/Ignition, Isaac Sim 등)
    - 6-12개월
      - 소규모 멀티 로봇(예: 3대 UGV 혹은 1 UGV + 1 드론) 시뮬레이션에서 분산/준-중앙집중식 SLAM 구현
      - 국내 학회에 논문 또는 포스터 한 편 정도를 목표로
  - 2년차: 멀티 로봇 + 군집/임무 계획까지 확장
    - 13-18개월
      - 센서 제약(제한 FoV LiDAR, 카메라 occlusion, 통신 dropout)을 넣은 시뮬레이션 환경 구성
      - 이 환경에서 robust loop closure, 통신량 최소화 전략, 분산 최적화 개선
    - 18-24개월
      - SLAM 결과를 사용해 정찰/감시 임무의 경로 계획·역할 분담 알고리즘 개발
      - 국제 학회 + 석사 논문 완성

### ✅ 결론

- 우선 생각한 3가지 방식을 교수님과 진지한 대화를 해보고 정확한 방향을 잡아야겠음
- 그리고 연구실 내에 쉽게 사용할 수 있는 데이터셋을 가지고 간단한 테스트로 SLAM 감을 잡아야겠음

<p><br></p>

---
