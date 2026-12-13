# Work log — Problem 80 (two single-photon ancillas, Bell discrimination)

## 2026-12-13
- Read PROMPT.md brief, join.txt, issue #365 (body + comments), Titov repo at 8f8e671 (proof.md, split.md,
  README; Apache-2.0).
- `gh issue list --repo OpenRSI-Foundation/physics-commons --state all --search "Problem 80"`: only #365 is a
  Problem 80 submission (accepted 2026-12-13).
- Downloaded gated package `OpenPhysics-Bench/frontier-boosted-bsm-opt` to `pkg/bsm` (git-ignored). Did not open
  any solution/ or private/ folder (none present). Read task.md, Definitions.lean, Challenge.lean,
  comparator.json, README, RUNS.md, metrics.json; skimmed progress messages + code snippets of the prior run.
- Downloaded sibling datasets' task/ and best_run/ to `pkg/sib` for proof-architecture study.
- Wrote prior_work.md.
- numerics/bsm.py (own evaluator, reproduces 5/8 with profile 1/4,1/4,1,1 on the reference circuit);
  numerics/search.py (batched surrogate relu(w_max − λ(W − w_max)), λ annealed 0.3→3000, Adam) +
  numerics/polish.py (LM onto exact zero rival amplitudes). Random 6-mode starts reach exactly 5/8 after polish.
  Background campaigns: logs/camp_c1.log (m=6,7,8), logs/camp_c2.log (m=9,10).
- Two-sector reduction (my derivation, following OG's photon-number projection and #365 split.md): with ancilla
  q = |g±|², τ = 1−2q, conclusive mass 4P ≤ 2[q(o1 + o3 + M2) + τ o2]; so 5/8 for the two-sector class
  follows from o1 + o3 + M2 ≤ 5/2 (o's = equal-probability overlaps in N₊ = 1, 3; M2 = ++/−− tie term).
  numerics/sector.py: with o's and M2 relaxed to (1 − TV) overlaps the max is ≈ 2.66 (M2 → 2/3): the overlap
  relaxation is too weak.
- numerics/propK.py: max t with law(a,b) = t·law(c,c) on J² (J = supp c): |J| = 3 → t ≤ 1/2; |J| = 4 → t = 1
  feasible. So #365's modulus-ratio quantity M can reach 1 for |J| ≥ 4: the modulus condition alone cannot give 5/8.
- numerics/me_search.py: **generalized fusion (any maximally entangled conclusive effect) with two single
  photons reaches exactly 2/3 on 6 modes** (two independent polished optima, residual 1e-16; same devices have
  Bell-basis success ≈ 0). Hence any argument using only "conclusive effects are maximally entangled"
  (partial traces scalar) cannot prove anything below 2/3; the fixed Bell basis must be used.
- Campaign results (logs/camp_c1.log, logs/camp_c2.log; Bell-basis search, complex isometries, 16 restarts per
  batch, 2000 Adam steps + LM polish): m=6: 12 batches, m=7: 12, m=8: 12, m=9: 6, m=10: 6 (≈ 770 restarts).
  Best exactly 0.625 at every m (82 restarts reached 5/8); never above. Other plateaus 1/2, 0.4722, 0.4644.
- Two-sector decoupling: o3 ≤ sqrt(K3⁺K1⁻), o1 ≤ sqrt(K1⁺K3⁻), M2 ≤ sqrt(K2⁺K2⁻) (Cauchy–Schwarz over ratio
  classes), so (τ = 0) two-sector 5/8 follows from the single-sector inequality K1 + K2 + K3 ≤ 5/2, where
  K(F,G) = Σ_w F-mass(w)·G-mass(w) over classes of equal (F/G)²; K1:(b,a), K2:(ab, cc/√2), K3:(bcc, acc).
  Reference sector: (K1,K2,K3) = (1, 1/2, 1), sum 5/2 (equality). numerics/ksum.py smooth-kernel gradient search
  is ineffective (collision sums are discontinuous); need structured search.
  Easy cases: if any K_i ≤ 1/2 the inequality holds since each K ≤ 1. Also K ≤ max_w s_w, s_w = Σ_{r∈w}|F_rG_r|.
- Rigid lemma (numerics/rigid.py + proof): if b = σE a (K1 = 1) and the 3-photon laws match up to signs (K3 = 1)
  then supp c ∩ supp a lies in one sign class of E (2-mode sub-polynomial argument on records iii, iik), so
  a_J ∥ b_J and K2 ≤ m_J ≤ 1/2. All 280 feasible random rigid configurations (n = 3..6) have m_J = 1/2.
- KEY STEP: K2 ≤ B̂² with B̂ = Σ_r |⟨r|ab⟩||⟨r|cc/√2⟩| = γᵀTγ/√2, γ = |c|, T_ij = |a_i b_j + a_j b_i|.
  T-lemma: for any sign class C (b_i = ±z a_i on C), λ_max(T) ≤ 2 − M_C, M_C = Σ_C |a_i b_i|.
  (The previous frontier run's trace states this inequality; my proof is independent: exact block form of T
  on C₊, C₋, R; Frobenius bound on T_RR; reduction to a 3×3 matrix; Schur complement; scalar inequality
  Φ(k) ≤ 1 − m/2 with Φ concave increasing in k on [|α−β|, 1−m] because max(α,β) ≤ 1/2.)
  numerics/tlemma2.py, tlemma3.py: 10⁶ random samples of the 3×3 reduction, worst margin −3e−9 (tight only at
  the reference equality family t = 1, α = β).
- TWO-SECTOR THEOREM (removes both H1 and H2 of #365 split.md): every two-sector analyzer satisfies
  P ≤ 1/2 + q t⁺ t⁻ / 4 ≤ 5/8, any sector bases, any ancilla preprocessing (q = bunched weight ≤ 1/2).
  Uses the fixed Bell basis: conclusive N₊ ∈ {1,3} records need antidiagonal Ω_σ, whose ratios form a ± pair.
  Chain: 4P ≤ 2q(o1 + o3 + M) + 2τ, o1 ≤ t⁺, o3 ≤ t⁻, M ≤ B̂⁺B̂⁻ ≤ (2−t⁺)(2−t⁻)/2.
- proof.md written (two-sector theorem, P <= 1/2 + q t+ t-/4). Lemma 2 scalar step: Phi(k) concave increasing,
  Phi(1-m) - (1 - m/2) = -(alpha-beta)^2 (2-alpha-beta)/(2 P1 P2) (sympy-verified, check_tlemma.py).
  Direct T-lemma test, 2e5 planted-class instances n <= 8: worst margin -1.6e-6.
- twosector_check.py (structured LM polish inside class): (3,3) max 1/2; (4,4) max 5/8 at q = 1/2, t = 1,
  slack -7.6e-10 (numerical); (4,5) max 1/2. Bound never violated.
- rigid1.py exploration stopped (superseded by Lemma 2).
- twosector_check.py all configs done: (3,3) 5/8 (seed 14), (3,4) 0.509, (4,4) 5/8, (4,5) 1/2, (5,5) 5/8, (2,4) 0.297;
  min slack of 1/2 + q t+ t-/4 over all: -7.6e-10 (numerical). Every 5/8 optimum has q = 1/2, t+ = t- = 1.
- me_search.py 6 16 1500 5 reproduces maximally-entangled conclusive mass 2/3 (resid 1e-16), Bell success ~1e-31.
- lean/TwoSector.lean: `tlemma_core` (scalar core of Lemma 2) builds; axioms propext, Classical.choice, Quot.sound.
- Official checker on reference/submission/circuit.json (own encoding of the six-mode circuit): exact 5/8, L2
  (check_output.txt).
- README.md, drafts/issue.md written. gh activity re-checked 2026-12-13: still only #365 for Problem 80.
