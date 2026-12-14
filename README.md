# Problem 80: 5/8 is optimal for every two-sector analyzer (no extra hypotheses)

Physics Commons Problem 80 / OpenPhysics-Bench `frontier-boosted-bsm-opt`: unambiguous discrimination of the
four dual-rail Bell states with two independent single-photon ancillas, one passive interferometer with any
number of vacuum modes, and photon-number-resolving detectors. The best known analyzer reaches 5/8; the
best accepted universal upper bound is 0.74999 (accepted issue
[#365](https://github.com/OpenRSI-Foundation/physics-commons/issues/365)).

## Result (partial)

**Theorem.** Every *two-sector* analyzer (the class defined in #365's
[split.md](https://github.com/DTitovAI/physics-commons-research/blob/8f8e671f7086a3a48b9f7b5964f7ed6070e2ebdf/problem-80/split.md):
detector modes split into two sectors, each of the three input subspaces A, B, C has a basis whose output
columns lie in one sector; arbitrary vacuum modes, sector bases and ancilla preprocessing) has success probability

    P <= 1/2 + q t+ t- / 4 <= 5/8,

where q <= 1/2 is the weight of the bunched ancilla branches and t± <= 1 are single-photon "ratio-class
masses" of the two sectors. Equality P = 5/8 holds for the known six-mode circuit.

Full proof: [proof.md](proof.md).

## What is new, and what is not

* **Relative to accepted Physics Commons issues:** #365 proves 5/8 for this class only under **hypothesis 1**
  (m_J <= 1/2 in one sector) or **hypothesis 2** (proportional intensities in both sectors). The theorem here
  needs neither hypothesis, and comes with the quantitative form 1/2 + q t+ t-/4.
* **Relative to the previous frontier run in the OpenPhysics-Bench package** (`axf-bsm-astra-1`; unpublished,
  unaudited, gated): that run already claims 5/8 for a class containing every two-sector analyzer, namely
  signal rails separated by one detector bipartition in some local bases, with arbitrary ancilla columns.
  The claim is on paper. Its logical-basis case is checked in Lean. Our Lemma 2 (the T-lemma
  λ_max(|a_i b_j + a_j b_i|) <= 2 - m), statement and proof route, is taken from that run's record, and
  the run's proof has the same overall architecture as ours (ratio classes for the one/three-photon records,
  the T-lemma in both sectors for the two-photon overlap). Details and what was read when: proof.md,
  Remark 4; prior_work.md §2; the trace.
* **What remains new here:** a public, self-contained written proof for the two-sector class with arbitrary
  sector bases; the quantitative bound 1/2 + q t+ t-/4 with its equality conditions; and the numerical
  checks.
* The scalar core of Lemma 2 is machine-checked in Lean 4 / Mathlib ([lean/TwoSector.lean](lean/TwoSector.lean),
  theorem `tlemma_core`, axioms: propext, Classical.choice, Quot.sound). The previous run's Lean development
  covers more (its whole logical-basis separated-rail theorem).
* Side remark: counting *any* maximally entangled conclusive effect (generalized fusion), our numerics find
  six-mode devices with value 2/3 > 5/8 (we do not claim this value is new). So arguments that only use
  maximal entanglement of conclusive effects cannot reach 5/8; the fixed Bell basis must enter, as it does
  through Lemma 1.

Not claimed: the unrestricted 5/8 bound (Lean target `BoostedBSM.UpperBound`) and any analyzer above 5/8. The
open interval for general analyzers remains [5/8, 0.74999].

## Checker

The official checker verifies circuits (> 5/8) or a Lean proof of the universal bound; neither applies to a
partial result, so there is no checker verdict for the claim. As a consistency check of our model, the
official checker (run as `python3 -I <package>/task/check.py reference/submission` from a separate directory)
on the known six-mode circuit `reference/submission/circuit.json` returns exact success 5/8, matching the
record (`check_output.txt`).

## Reproduction

Python 3 with numpy, scipy, sympy, torch (CPU). From this folder:

    cd numerics
    python3 check_tlemma.py              # direct T-lemma test (2e5 instances) + sympy identities of §4.5
    python3 tlemma3.py                   # random test of the 3x3 reduction of Lemma 2
    OMP_NUM_THREADS=4 python3 twosector_check.py 4 4 16 1500 12   # optimise inside the two-sector class,
                                         # compare with 1/2 + q t+ t-/4 (prints min slack)
    python3 -c "from bsm import *; print(success(reference_circuit(), 1e-9))"   # 0.625
    OMP_NUM_THREADS=4 python3 campaign.py 6,7,8 12 16 2000 100   # unrestricted search, m = 6, 7, 8
    OMP_NUM_THREADS=4 python3 campaign.py 9,10 6 16 2000 200     # unrestricted search, m = 9, 10
                                         # (logs in numerics/logs/camp_c*.log; maximum found: exactly 5/8)
    OMP_NUM_THREADS=4 python3 me_search.py 6 16 1500 5   # generalized-fusion search, value 2/3

Lean (Lean v4.35.0, Mathlib rev 56a005855ea17e0b0958f73ec801ae140b0a1679):

    cd lean && lake build TwoSector      # prints the axioms of tlemma_core

`lean/lakefile.toml` points `packagesDir` at a local prebuilt Mathlib; adjust it to your installation.

## Files

* `proof.md` — the theorem and proof.
* `lean/TwoSector.lean` — Lean proof of the scalar core of Lemma 2.
* `numerics/` — evaluator (`bsm.py`, exact record enumeration), unrestricted search (`search.py`,
  `polish.py`, `campaign.py`), two-sector checks (`twosector_check.py`, `check_tlemma.py`, `tlemma*.py`),
  generalized-fusion search (`me_search.py`), exploratory scripts (`sector.py`, `ksum.py`, `propK*.py`,
  `rigid*.py`, `build2s.py`).
* `prior_work.md` — summary of accepted issue #365 and other prior work used.
* `log.md` — work log. `trace/trajectory.md` — redacted agent trajectory.

## Sources

* Accepted issue #365 (D. Titov) and its materials, in particular split.md (definition of the two-sector
  class): https://github.com/OpenRSI-Foundation/physics-commons/issues/365,
  https://github.com/DTitovAI/physics-commons-research/tree/8f8e671f7086a3a48b9f7b5964f7ed6070e2ebdf/problem-80
* A. Olivo, F. Grosshans, "Ancilla-assisted linear optical Bell measurements and their optimality",
  Phys. Rev. A 98, 042323 (2018), https://arxiv.org/abs/1806.01243 (reference 5/8 analyzer).
* OpenPhysics-Bench, `frontier-boosted-bsm-opt` task package (task statement, checker, Lean definitions; the
  package also records the previous frontier run `axf-bsm-astra-1`, which claims the 5/8 bound for a class
  containing all two-sector analyzers and from which Lemma 2 is taken; see proof.md, Remark 4):
  https://huggingface.co/datasets/OpenPhysics-Bench/frontier-boosted-bsm-opt (gated; not redistributed here).
* Sibling OpenPhysics-Bench datasets frontier-lo-bell-4photon, frontier-knill-two-ancilla-cz,
  frontier-lo-fusion-1photon, frontier-lo-cz-bellpair, frontier-lo-ghzn-generation (gated): their READMEs and
  the theorem list of the P94 Lean proof were read for orientation; nothing from them is used.

## License

Code: Apache-2.0 (LICENSE-APACHE-2.0.txt). Text and data: CC BY 4.0 (see LICENSE).
