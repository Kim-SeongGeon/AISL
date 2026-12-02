# Step 3 statistical preregistration — independently observed object relations
Date: 2026-12-02 | Status: **protocol design only; no Step 3 result analyzed**

## Objective and known facts
- Target: IEEE RA-L *conditional* research direction, not validated novel algorithm.
- From user-provided Codex Step 1/2 summaries: 6 final cuboid maps (SemanticKITTI seq05/07), final cuboid lineage 474/474, observations 34,897/34,897, pose timestamps 1,023/1,023, 126/474 final cuboids linked to multiple frontend tracks, 7,037 within-time co-observed object-pair records (not independent units).
- Step 2 reported B/conditionally usable. Relation spread has not been established as calibrated covariance or uncertainty; GT and CLIPPER not involved. Local raw `RESULTS.md`, `PAIR_METRICS.jsonl` are not available in this GitHub checkout and have **not** been re-analyzed here.
- Codex Step 3 will determine which contributions are truly newly measured scans, and how final map revision / pose changes relate. **Do not mark that as completed or claim independence yet.**

## Scientific question / primary falsifiable pilot
Can **past-only** joint observations of two track-consistent objects predict the **future new-scan** XY relative-distance disagreement, beyond trivial predictors (number of jointly observed scans, scene density/object separation, track ambiguity)?

H1: prospective spread of pairwise XY distance computed only on distinct past raw scans predicts later discrepancy. H2: multi-track lineage/ambiguity adds predictive value beyond H1 and counts. Only if both are feasible, later evaluate H3 false-loop reduction and H4 compute cost using *identical* SlideGraph candidate sets and CLIPPER admission rule.

## Units and dependency map
- A measurement = (sequence, local map/segment, raw scan ID/timestamp, physical observation record ID, backend pose version, track ID, final cuboid row/lineage ID, observed center).
- A relation = co-observed object pair within a single scan. Canonical key must be deterministic, unordered object pair, **but do not assert that distinct final rows are distinct physical objects**.
- Repeated scans share scene/poses, adjacent map windows overlap, same object appears in many pair rows. `7,037` is a data-record count, **not 7,037 iid samples or effective N**.
- Sequence 05 and 07 alone provide only two higher-level sequence groups. Do **not** report tight CIs or generalize across environments on a naive row-level bootstrap; show per-sequence raw effects and sensitivity by map/scan-block and object-connected cluster. Need more independent sequences for credible RA-L generalization.

## Leakage control before any scoring
1. Chronological cutoff `t0` chosen **before** reading future outcomes (e.g. by eligible per-track observation positions fixed in manifest, not by observed error). Training = distinct raw scans at/before t0. Testing = later raw scans only.
2. No raw measurement ID appears on both sides, and no cumulative frontend fit containing held-out raw points is used in training or testing features.
3. A final 7D backend cuboid built using future observations must **never** generate the past-side predictor, even when its ID is used as a *post-hoc lineage label*. Where online snapshot/revision is unavailable, mark `future_leakage_unresolved` and **do not score prospective experiment**.
4. Distinct timestamps do not imply independent physical scenes. Report temporal gap, frame overlap, coordinate frame, pose revision and track split/merge status for each record.
5. Ground truth (physical ID and pose) may enter **after** candidate/results frozen for evaluation only. Same-source track join cannot be used as independent true-correspondence label.
6. Never pool partial observations from different map windows without declaring whether raw scans overlap; embargo overlapping map/window data across development/test.
7. Need grouped blocked holdout: hold out complete scene/sequence where possible; otherwise rolling chronological splits within a sequence are a **within-sequence forecasting check**, not independent location generalization. Random pair-row CV forbidden.
These requirements follow general spatiotemporal validation guidance; see references below.

## Feature definitions (computed past-only, no GT)
- `support_unique_scans`: count of distinct raw scan IDs with both objects *newly* observed, not count of cumulative frontend output rows.
- `d_xy(t)`: Euclidean XY separation of observed centers *from the same scan coordinate frame* or exactly same rigid transformation. Verify original SlideGraph is XY-based.
- `median_xy`: median of distinct-past `d_xy(t)`; `MAD_xy`: median absolute deviation about `median_xy`. Raw `MAD` is **not covariance**, nor a calibrated confidence interval.
- `span_seconds`, `scan_gap_distribution`, `track_multiplicity`, `lineage_ambiguity`, `pose_revision_status`.
- **Do not calculate dispersion if repeated measurements are only copies or cumulative centroids**. `cannot_estimate` / `unknown` is a legitimate result.
- Multiple track to final cuboid does not prove duplicate physical object or an error; report as ambiguous.

## Outcomes on genuinely held-out new scans
- Primary exploratory error: `e_xy = |median_xy(past) - d_xy(future new scan)|`, aggregated per relation or per prospective block **without double counting same raw scan**.
- Secondary: mean/median e, 90th percentile, failure rate of unavailable future relation. Do not condition denominator on future successful matches without reporting failure coverage.
- H1 association: Spearman rank rho between `MAD_xy(past)` and future e, **stratify by support and pair distance**; compare against support-only, median-distance-only and simple constant predictor.
- H2 added value: compare grouped out-of-sample absolute error or ranking/calibration metric before/after adding track multiplicity/ambiguity; model capacity/calibration hyperparameters fixed on development groups.
- A predictor of *within-map relation stability* is **not yet** a predictor of *cross-map true correspondences*. Separate later H3 when eligible GT-positive and non-overlap hard-negative map pairs are available.

## Comparison experiments and frozen baseline
**Stage P (no CLIPPER, no GT):**
- P0: no model; constant / past median-difference baseline
- P1: count-only / observation-span-only
- P2: past MAD / robust spread-only
- P3: past MAD + support + track ambiguity, controlling confounders
- P4: pose/map-revision sensitive sensitivity analysis
All use the same eligible object pairs, same cutoffs and failure denominator; no post-hoc cherry-picking.

**Stage M (only if Stage P passes; same GT / native candidate set):**
- M0 native SlideGraph→CLIPPER (stock).
- M1 native + already-tested exact distance lower-bound skipping, as *efficiency* baseline only.
- M2 uniform relaxed/fixed threshold or count-only weighting (trivial ablation).
- M3 proposed observation-supported trust/abstention; semantics, candidate generator, CLIPPER solve, native approval threshold kept otherwise unchanged.
- M4 randomized/shuffled past confidence within suitable map/class/support strata as control for spurious benefit, with precommitted seed.
Include correspondence preservation, false candidates, false loop acceptance, transform XY/yaw error, accepted loop recall, wall time at each boundary, peak RSS. A GT-positive query and a true matched correspondence are different targets.

## Analysis / precision
- Paired comparison same map-pair requests; per pair/request delta is unit for descriptive comparison.
- Sequence-level estimates and their range displayed separately. Only two sequences means **no trustworthy population-level CI** from a naive resample of 7,037 relation rows.
- If >=several independent scene/sequence groups later exist, compute cluster/block bootstrap or grouped cross-validation with uncertainty intervals. Choose block length via observed temporal dependence and disclose sensitivity; never call them independent raw scans just because timestamp differs.
- Report both weighted (by observations) and group-macro averages, and coverage/unavailable fraction. If groups tiny, report descriptive range and do not calculate significance.
- One-sided improvement claims forbidden without negative controls and cost/false acceptance reporting. Pre-register primary endpoint before seeing labels.

## Interpretation and stopping rules
**Green:** deterministic raw-scan lineage and past/future independence documented; relation estimates are prospective and add predictive value against support-only baselines, with consistent direction across available groups; progress to Stage M and additional holdout sequences.
**Amber:** valid only for single-track or a restricted subset → conditional algorithm scope, coverage tradeoff explicitly stated.
**Red:** cumulative copies or final-map leakage cannot be eliminated; relation MAD does not predict future measurement; apparent gain disappears with blocked split; false acceptance increases or overhead dominates → stop algorithm A or revise hypothesis.
Do not use a numeric success threshold chosen after inspecting the test results. Set meaningful thresholds from development/engineering requirements before Stage M.

## Minimum export request for Codex Step 3 (JSONL schema proposal; fields nullable)
```json
{
  "sequence_id": "05",
  "map_id": "seq05_window_name",
  "pair_id": "stable_pair_key",
  "object_ids": ["backend_row_id_1", "backend_row_id_2"],
  "scan_id": "source_scan_identifier",
  "timestamp": 0,
  "observation_ids": ["raw_obs_1", "raw_obs_2"],
  "track_ids": ["track_1", "track_2"],
  "new_measurement_flags": [null, null],
  "cumulative_fit_used": null,
  "pose_source": "input_or_backend",
  "pose_revision_id": null,
  "feature_time_cutoff": null,
  "future_leakage_unresolved": true,
  "xy_distance_m": null,
  "lineage_status": "verified_or_ambiguous_or_unknown"
}
```
For each output: source SHA, script SHA, config, counts/denominators, timing definition, and unknown reason. Schema is a **proposal** and not evidence these fields already exist.

## References
- Spatiotemporal cross-validation review (2024): https://boa.unimib.it/retrieve/84ef5856-98ab-42df-b37a-54855e72bc6f/Otto-2024-Statist%20Surv-VoR.pdf
- Evaluation Procedures for Forecasting with Spatiotemporal Data (2021): https://www.mdpi.com/2227-7390/9/6/691
- Cross-validation strategies for structured data (2017): https://onlinelibrary.wiley.com/doi/10.1111/ecog.02881
- Existing novelty risks: [novelty_review_20261201.md](novelty_review_20261201.md)
- Current research state: [RESEARCH_STATE.md](../RESEARCH_STATE.md)
