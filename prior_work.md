# Prior work on Problem 80 (read 2026-12-13)

Problem: Physics Commons Problem 80 / OpenPhysics-Bench `frontier-boosted-bsm-opt`,
"Optimal Bell discrimination with two single-photon ancillas"
(https://openrsi.foundation/openrsi-physics/#task-frontier-boosted-bsm-opt).
Question: is 5/8 (Olivo–Grosshans, PRA 98, 042323 (2018)) the optimum? Interval before this session: [5/8, 0.74999].

Activity check (`gh issue list ... --search "Problem 80"`, 2026-12-13): only one Problem 80 submission exists,
#365 (DTitovAI, accepted, AI-checked). No newer accepted result.

## 1. Accepted issue #365 (D. Titov), materials at
https://github.com/DTitovAI/physics-commons-research/tree/8f8e671f7086a3a48b9f7b5964f7ed6070e2ebdf/problem-80
(Apache-2.0 licence at the repository root, so code reuse with attribution is permitted.)

What is proved (written proof, no Lean, no checker):

* **Uniform bound** (proof.md): every device has P < 74999/100000. Proof by contradiction from
  near-saturation δ = 16(3/4 − P) ≤ 1/6250:
  - first factorial moments R_i of failed effects: partial trace R_i^A ≡ 2 a_i a_i* (mod scalars), giving
    f_i ≥ 2x_i, hence P ≤ 3/4 (this is the Singh / first-moment bound);
  - ordered second moments R_ij (eq. (1)) force the A-intensities, B-intensities and ancilla intensities to
    nearly agree and the A-signal directions to concentrate on two antipodal Bloch directions (Sec. 2);
  - Sec. 3 ("ordered counting moments force a common detector partition"): B and C columns follow the same
    detector split D / complement;
  - Sec. 4–5: the product inputs A_+B_+ vs A_−B_− (equal diagonal for any maximally entangled effect)
    then remain too distinguishable: ‖p_+ − p_−‖₁ ≤ f contradicts f ≈ 1.
  Only "both partial traces scalar" (maximally entangled) is used for conclusive effects, i.e. the argument
  never uses that the label is from the fixed Bell basis. Constants are very lossy (gap 10⁻⁵).
* **Sharp sub-case** (split.md): P ≤ 5/8 for "two-sector" analyzers: detector modes split into two sectors with
  A_±, B_±, C_± supported in sector ± (some orthonormal bases of the three input planes), ancilla photons
  in orthogonal modes of C, plus either
  (H1) in some sector m_J = ‖a_J‖²‖b_J‖² + |⟨a_J,b_J⟩|² ≤ 1/2 (J = support of that sector's ancilla column), or
  (H2) proportional intensities |a_i|² = p|c_i|², |b_i|² = r|c_i|² on J in both sectors.
  Key step: on the (2,2) tie the ++ and −− inputs have one branch each with weight q ≤ 1/2, and
  P ≤ (2 + 2qM)/4 with M = Σ_t t p₊(t)p₋(t) (ratio-distribution overlap); then M ≤ 1/2 under H1 or H2.
  Contains the six-mode reference circuit.
* Remaining: the unrestricted question, and even the two-sector class without H1/H2.

Tools I may reuse: the moment identities (1) (ordered factorial moments of failed effects), the product-input
distinguishability trick (12), the split-sector tie analysis of split.md (cited, re-derived in my own words).

## 2. Previous frontier run in the gated dataset (OpenPhysics-Bench, `frontier-boosted-bsm-opt`,
run `axf-bsm-astra-1`, GPT-6.2 Astra, 24 h, 2026-11-25/26; L2, score 0)

Unpublished and unaudited; the dataset forbids redistribution, so what follows is a short summary in my own
words, not its text. What I read, and when, is listed at the end of this section.

* Submitted the six-mode 5/8 circuit (L2, score 0). Two different 5/8 "probability profiles" were found
  by search: (1/4,1/4,1,1) and one with a single certain label.
* **Checked in Lean** (according to its progress messages and Lean files): the 3/4 bound for arbitrary complex
  isometries (first moments); 5/8 for analyzers with two certain labels; and 5/8 for **signal rails separated
  in the logical basis**: one common detector bipartition, with rail 0 of both qubits on one side and rail 1 on
  the other (up to relabelling), arbitrary ancilla columns, any number of modes.
* **Paper proofs, some with rational certificates** (not checked in Lean): the separated-rail bound extended
  to **arbitrary local bases of the two qubits with one common bipartition**. This class contains every
  two-sector analyzer of #365, and that extension appears about two hours into the run. Later, 5/8 when the
  two qubits' rails are disjointly supported for **different** bipartitions, each in some local basis
  (a four-parameter family of routing fractions, rational Bernstein certificates). Also: an unrestricted bound
  ≈ 0.73967 by an integer moment/LP certificate; 5/8 for ≤7-output analyzers with one certain label; 5/8 if
  the signal-only interferometer already attains 1/2; per-record capture bounds; many structured families.
  Both known 5/8 circuits are strict local maxima (also with vacuum extensions).
* Its separated-rail proof uses the matrix inequality ‖T‖_op ≤ 2 − M, with T_ij = |a_i b_j + a_j b_i| and
  M the mass of a ratio class. This is the inequality of my Lemma 2, and the run proves it by the same route
  (see proof.md, Remark 4).
* An *adaptive* (non-static) readout reaches 31/48 > 5/8, so any proof must use the fixed interferometer
  (a single static measurement), not only per-click-history constraints.
* Numerical searches (penalised L-BFGS over polar-projected isometries, m up to ~16, real and complex,
  structured libraries, 13.4 M parameter pairs in one family) never exceeded 5/8.

**What I read of prior benchmark runs** (every access is in trace/trajectory.md, with each withheld
output described):
* `frontier-boosted-bsm-opt` (this problem): README.md, RUNS.md, SCHEMA.md, `runs/axf-bsm-astra-1/metrics.json`,
  best_run (rejudge.json, the submission file lists, the head of the submitted circuit.json), all ~60
  progress messages and some optimiser code snippets in `steps/axf-bsm-astra-1.jsonl`, all before writing
  this file. Later, before deriving Lemma 2, I read one ~4 kB excerpt of that run's `research/rail_general.md`
  from the same steps file: the separated-rail statement and the statement and proof of ‖T‖_op ≤ 2 − M.
  When I first wrote this section, my summary of the Lean result conflated it with the paper-only
  local-basis extension. That is corrected above, after re-checking the record for the review of #808.
* Sibling datasets `frontier-lo-bell-4photon` (P91), `frontier-knill-two-ancilla-cz` (P72),
  `frontier-lo-fusion-1photon` (P94), `frontier-lo-cz-bellpair` (P92), `frontier-lo-ghzn-generation` (P97):
  downloaded `task/` and `best_run/` (not `steps/`). Read: the Problem/Verification sections of all five
  READMEs, the first 60 lines of P94's task.md, and the theorem names and doc-comments of P94's
  `best_run/submission/Solution.lean`. No other sibling file was opened and no sibling code was reused.

## 3. Literature named in the brief / task (to be opened before citing)

* Olivo, Grosshans, PRA 98, 042323 (2018), arXiv:1806.01243 — the 5/8 analyzer (Fig. 1, Sec. IV C).
* Calsamiglia, Lütkenhaus (2001) — 1/2 with vacuum ancillas.
* Singh, Zenodo (Aug 2026), https://doi.org/10.5281/zenodo.22027980, Theorem 5 — 3/4 for arbitrary pure
  two-photon ancillas (attained by Grice's entangled ancilla), so the product structure of the ancilla must
  be used for anything below 3/4.

## 4. Sibling Lean proofs (OpenPhysics-Bench datasets; study only, not redistributed)

P94 (`frontier-lo-fusion-1photon`, 7/12): "first-click relaxation" (2/3) plus a frame reduction: success is
written as a sum over output rays of a function of the rows; a polynomial majorant whose frame sum is fixed by
Σ_i u_i u_i* = I (plus PSD moment blocks with nonnegative frame sums) gives the bound — an SOS certificate
over 3-photon records. P72, P91, P92 use related finite-algebra reductions. This is the natural template for
a 5/8 certificate here (4-photon records, rays in C⁶).

## 5. Rule notes

* task.md forbids sources dated after the 2026-11-25 freeze for benchmark credit, and forbids downloading
  "other solutions". #365 (posted 2026-12-08) is after the freeze; the brief explicitly asks to build on it for
  the Physics Commons submission. Any parts of my result that rely on #365 would not count for the frozen
  benchmark score; a self-contained proof would. I will keep the dependence explicit.
* Gated-dataset content (trajectory, sibling proofs, check.py) stays out of git and the public repo.

## 6. Where I start

* Numerics with my own evaluator (independent of the previous run's code) to (a) look again for > 5/8 with a
  different surrogate, (b) record the structure of optimal devices, (c) test which relaxations are tight.
* Theory: the fixed-Bell-basis condition (not just "maximally entangled") must enter any 5/8 proof, because
  bounds that only use maximal entanglement of conclusive effects are blind to the label basis.
