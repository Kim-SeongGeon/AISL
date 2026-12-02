# Step 4 decision note — duplicate triangle support and CLIPPER cost (2026-12-02)

**Status**: user-provided Codex summary only; local Mac `STEP4_FEASIBILITY.md` and `MATCHING_FAILURE_AUDIT.md` are not available to this web workspace, so raw histograms, function boundaries and provenance are NOT verified independently. No code changes or experimental performance claims.

## 1. Step 4 results (user-reported)
- Track A: B — 15s isolated replay generated 99 new-scan point records, 87 had a new-scan-only center. Raw point ID, physical object identity and covariance remain unverified. Do not promote uncertainty gate.
- Track B: after existing distance-lower-bound skip, triangle construction and CLIPPER overhead remain. Representative case: 531 candidate rows, 133 unique tentative correspondences, score 7.19ms, solve 1.52ms.
- Derived arithmetic (not measured performance): ratio 531/133=3.99 raw rows per unique pair; 398 extra rows / 531 =74.95% row duplication; score represents 7.19/(7.19+1.52)=82.55% of ONLY these two timed regions, not total runtime.
- Original dirty 6 files and data preserved; Step 4 artifacts only on Mac.

## 2. Critical distinction in terms
- `raw_triangle_rows`: repeated (source object index, target object index) candidate rows emitted by triangle matches; *verify exact meaning in pinned C++ source*.
- `unique_correspondences`: unique ordered (objectA,objectB) tuples (133); **not** unique physical object pairs and not necessarily unique valid matches.
- `support_count`: number of triangle hypotheses producing that same correspondence; `support_count` is not independent measurement evidence.
- `candidate_compatibility`: weighted edges between rows/correspondences as scored by actual pinned SlideGraph→CLIPPER implementation.
- `output_equivalence`: raw selected row indices, selected unique tuples, acceptance decision, returned transform, objective/score, and runtime; these are different equivalence criteria.
- A many-to-one duplicate reduction may preserve set of unique tentative tuples while modifying graph size, clique density, support multiplicity, score thresholds, selected solution and eventual transform. No equivalence guarantee without source semantics/proof.

## 3. Prior-art risk
- SGRO (Yang et al., JACIII 2026) explicitly states each valid triangle yields 3 correspondences and duplicate correspondences are merged before forming matching graph: https://www.fujipress.jp/jaciii/jc/jacii003000062138/?full=1 . Therefore basic dedup cannot be claimed original.
- CLIPPER supports weighted geometric compatibility/densest clique; re-weighting duplicate multiplicity isn't itself a novel method: https://acl.mit.edu/projects/robust-data-association ; https://arxiv.org/abs/2402.07284 .
- Other graph matching formulations use weighted association graphs: https://pmc.ncbi.nlm.nih.gov/articles/PMC4713099/ . Exhaustive novelty still unchecked.

## 4. Next offline verification, **before method invention**
1. Inspect exact pinned C++ code that produced 531 and 133: row type, candidate keys, matching-score function, CLIPPER API, eigen/matrix construction, acceptance threshold, selected outputs and transform.
2. Confirm where duplicate rows enter:
   - Before expensive score? During score construction? Already collapsed before solver? (If collapsed before score, 531→133 compression may not speed score as hypothesized.)
   - Does each duplicate row have identical coordinates/class/score, or different triangle-local context?
   - What are per-key multiplicity histogram (min/median/p90/max), duplicate multiplicity by class and selected inlier subset?
3. **Zero-change offline baseline**: deterministic export of ordered raw correspondence tuples, row-to-key mapping, score/affinity matrix shape, solver selected rows and chosen unique tuples, final acceptance+pose. Do not use approximate float tuple comparisons for key identity.
4. Non-invasive separate-run experiment: naive stable dedup vs baseline, and explicit support-count record without using it as algorithm weight. **Observe changes** in matching and acceptance; do not call it lossless if outputs differ.
5. If exact matrix row duplicates are *truly identical* in full algorithm and constraints, investigate mathematically justified quotient contraction with explicitly reconstructed objective. If matrix duplicates are not equivalent, **stop 'lossless compression' claim**; formulate a heuristic quality-speed/recall tradeoff instead.
6. Include native positives and independently grounded negatives, scene-level distinct pairs. Do not use repeated calls as independent test scenes.
7. Performance measurements: triangle generation, descriptor score, compatibility matrix, CLIPPER solver, total resident time, peak RSS, warm/cold separation; paired order crossover/replications and source hashes.
8. Compare explicit alternatives: stock 531, stable one-per-key 133 (unweighted), count-only weight, original exact lower-bound; optional support threshold. No artificially selected 'best one' using GT.

## 5. Decision gates
- **D0 (path)**: 531 rows actually feed which function; score 7.19ms/solve 1.52ms use same map pair/repetition/measurement boundary?
- **D1 (semantic)**: are duplicates computationally and mathematically equivalent in solver/decision? If not, retain support info and do not assert exact preservation.
- **D2 (effect)**: dedup improves real stage time without unacceptable true-match loss or false acceptance rise on independent scenes; report coverage and support hist.
- **D3 (novelty)**: Does the proposed algorithm offer something beyond SGRO pre-graph duplicate merging, ordinary hashing, or CLIPPER graph weighting? If no, treat as engineering efficiency baseline and redirect to a concrete unmatched failure mode.
- **D4 (RA-L)**: beyond preprocessing speed, show method-level novel idea, broad correctness/robustness evidence, and if claiming system applicability then end-to-end SLAM improvements.

## 6. Optional research directions, **not approved algorithms**
- Exact *objective-preserving* graph quotient only if duplicate neighborhoods/weights and solver constraints admit proof.
- Cheap approximate compressed compatibility with bounded error and explicit uncertainty/false-loop guard, only if actual score bottleneck derives from duplicated rows.
- Distinctiveness-aware support that uses triangle provenance and prevents concentrated repeated structures from dominating; requires separate hard negative and positive data, and comparison vs SGRO/simple support count.
- If none passes, abandon support compression as journal main contribution; use it only as baseline implementation improvement.
