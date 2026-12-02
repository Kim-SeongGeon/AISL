# Step 4 — failure taxonomy, ambiguity feasibility, and novelty screen
Date: 2026-12-02 | **Web-side preanalysis only; Codex Step 4 results not received**

## Context, constraints
- Mac Codex audit Step 3 = C: independent scan provenance and calibrated covariance unavailable in existing cumulative fit. Covariance gate is not primary method; original six dirty files untouched.
- Previously logged native map pairs and resident request comparisons exist, but archived pairs are **not** an independently labeled large dataset and cannot establish false-loop rate.
- Aim: choose RA-L-worthy problem **after seeing frozen stock failure evidence**, avoiding selection based on a few cherry-picked pairs.

## Verified relevant literature (URL; use correct claim scope)
1. MIT ACL CLIPPER (ICRA 2021): geometric compatibility, weighted graph densest clique; merely weighting edges, graph consistency, or changing gate not novel. https://acl.mit.edu/projects/robust-data-association
2. *Sequential Testing for Descriptor-Agnostic LiDAR Loop Closure in Repetitive Environments* (arXiv v1 2025-12-10): truncated SPRT accumulating multi-frame descriptor similarity; prevents repeating simple temporal consensus as novel. https://arxiv.org/abs/2512.09447
3. Gupta et al., *Efficiently closing loops in LiDAR-based SLAM using point cloud density maps*, IJRR, published online 2026-06-25: density BEV ORB, self-similarity pruning for perceptual aliasing; global place retrieval pipeline, not direct SlideGraph object-candidate match. https://doi.org/10.1177/02783649261449269
4. *GLoC: Global–local graph fusion and clique search for LiDAR place recognition* (2026): co-visibility, edge-length, transformation consistency, maximal clique. Full text not inspected (publisher 403); take claims from searchable abstract only. https://www.sciencedirect.com/science/article/pii/S0924271626002911
5. *A Semantic-Geometric Graph Descriptor for Robust LiDAR Place Recognition and Loop Closure Detection*, online 2026-08-28: repetitive-layout challenges, triangle semantic-geometric descriptor/hierarchical matching. https://ieeexplore.ieee.org/abstract/document/11670325
6. *SGRO*, JACIII 2026: SlideSLAM baseline and iterative transform stability checks. https://www.fujipress.jp/jaciii/jc/jacii003000062138/?full=1
- The source list does not establish exhaustive novelty. Full-paper method comparisons and implementation semantics remain needed.

## Fixed failure taxonomy (post-hoc labels must cite evidence)
F0 **No triangle candidate**: initial correspondence missing; no solver score. Possible perception sparsity / class or geometry mismatch. Never label a false loop.
F1 **Candidate exists; consistency graph small or disconnected**: compatibility removed possible true matches; check triangle/order/threshold.
F2 **High candidate count, low unique-object support**: duplicate triangle matches inflate row count; distinguish raw rows from unique physical objects (physical IDs may be unknown).
F3 **High-quality accepted but pose estimate wrong**: planar XY vs 3D roll/pitch/z limitation; assess XY/yaw separately, GT only post-frozen; not necessarily false revisit.
F4 **High-confidence accepted negative**: nonoverlap map pair accepted; only if independent negative GT supports the label. Main hard-negative failure if exists.
F5 **False rejection of true revisit**: valid GT-positive pair rejected, multiple causes; do not collapse with F0.
F6 **Latency growth / memory**: candidate graph construction, compatibility, solve, IPC, process startup, data loading measured separately; don't confuse resident latency with end-to-end.
F7 **Semantic aliasing / repeated structure**: spatially distinct scenes with similar object layouts. Must be linked to independent negative GT, otherwise merely a hypothesis.
F8 **Ambiguous multi-hypothesis consistency**: several distinct strong candidate sets or transformations; can't infer this from one solver result or from high raw match count alone.
F9 **Unknown / insufficient evidence**: necessary GT, lineage, repeated consistency, or profiling unavailable.

A single map pair may have more than one diagnostic F-category; primary classification is the first *verified* failure stage and all other tags are supplemental.

## Record schema for each *unique map-pair scenario*, separate paired repeats
- `scenario_id`, seq, mapA/mapB origin and overlap, environment, source hashes, stock config and solver seed, pair orientation.
- `eligible_loop` derived independent GT only after output frozen: positive / negative / gray / unknown; predefined GT distance and temporal exclusion.
- `nA,nB`, class histograms, number of raw triangle candidates, unique tentative object correspondences (not physical truth), duplicated row ratio, graph nodes/edges/degree, CLIPPER selected row count & unique-object count, solver score, accepted flag.
- pose output: XY, yaw, returned z/roll/pitch, post-hoc XY/yaw/3D errors, validity of GT and source.
- timing: triangle construction, matching, graph compatibility, CLIPPER solve, total resident, cold-process; peak RSS.
- failure label, reason & missing evidence fields; repeated calls of same pair not counted as independent scenarios.

## Main hypothesis candidates & discriminators
**Candidate D: Ambiguity-aware verification**, provisional:
If two *distinct* correspondence/pose hypotheses have near-equal stock compatibility support, single-best CLIPPER output may hide perceptual aliasing. Test whether ambiguity relates to **post-hoc pose error / hard-negative false loop**, while preserving true revisits.
- Evidence precondition: actual repeated-object hard negatives and reproducible distinct candidate sets; not inferred from raw row count.
- Cheapest offline diagnostic (no solver changes): existing candidate graph connected components, class-degree distribution, unique-object support, duplicate mappings, repeated solver seed/stability if already available. Component count is **not** the number of independent rigid-transform hypotheses.
- If actual alternative hypotheses are needed, only after initial evidence; bounded perturbations/second-best search must account for compute overhead and solver nondeterminism.
- Compare to trivial guards: number of correspondences, unique-object count, score margin (if available), simple overlap threshold, hard negative filtering, known baseline timing.
- Failure of discriminator => reject D, do not retrofit ground truth into ranking.

**Candidate E: Saliency / relation distinctiveness before graph solve**:
Aim to pick object relation combinations unlikely to be confused in a scene without losing genuine correspondence; novelty vulnerable to SGLC relation selection and graph/triangle descriptor work.
- Evidence precondition: class+geometric similarity of *nonoverlap* map pairs, where discriminative relation fails vs stock.
- Controls: uniform relation drop, random subset at fixed candidate budget, class-frequency heuristic, original SGLC idea without implying equal descriptors.
- Must preserve GT-positive, compare false-loop acceptance, runtime and RSS, and truly novel method required.

**Candidate F: Budgeted verification / early exit**:
Compute allocation conditioned on verified hard negatives vs true positive retrieval. Very high novelty overlap with SPRT, staged verification and resource-bounded matching.
- Evidence precondition: solver cost dominates realistic resident/wall, and gain not simply existing exact lower-bound.
- Compare fixed budget, candidate ordering, trivial early thresholds, original distance lower bound, same calls vs same cumulative wall-time.
- Without a distinct reliability guarantee or mechanism, not a lead RA-L concept.

## Decision plan from Codex Step 4
**Gate 0 — data integrity:** baseline inputs, branch, 6 uncommitted changes, GT provenance, same samples; no C++ integration.
**Gate 1 — verify failure existence:** ≥1 *independently grounded* F4/F5/F8 scenario with reproducible source. If absent, candidate D has no motivating evidence; collect more hard-negative map pairs instead of inventing them.
**Gate 2 — error attribution:** distinguish F0/F1/F2/F3/F4. Check prior seq05 3D error due to planar solver **before** claiming graph ambiguity.
**Gate 3 — inexpensive diagnostic:** component-level / duplicated candidate / unique-object support vs correctly accepted and rejected cases. Do not tune on held-out.
**Gate 4 — develop only if novel and relevant:** at least one mechanism improves precision-recall tradeoff vs simple controls on independent negative and positive scenarios **and** efficiency overhead tolerable. Fix numerical acceptance threshold *before* test data.
- No-Go on D if alternative hypotheses not observable, all errors upstream, or repeated structures aren't independently grounded.
- Select E/F only after explicit failure attribution, not just because their names sound interesting.

## Open limitations
- Real Step 4 Codex files are Mac paths and absent from connected GitHub; direct inspection pending.
- No verified independent scene-level false-loop distribution, no actual second-best competing hypotheses, no end-to-end ATE/RPE from this web analysis.
- CLIPPER weighted graph support in **upstream** does not establish how current pinned SlideGraph integration exposes/uses it; inspect local code.
