"""Evaluator for Problem 80: Bell discrimination with two single-photon ancillas.

U is an m x 6 isometry (rows = output modes, columns = inputs A0,A1,B0,B1,C,D).
For a sorted 4-record r, P_ab = perm(U[r][:, (a, 2+b, 4, 5)]), Bell amplitudes
Phi+- = P00 +- P11, Psi+- = P01 +- P10, probability |A|^2 / (2 prod n!).
"""
import itertools, math
import numpy as np

PERMS4 = np.array(list(itertools.permutations(range(4))))  # 24 x 4


def records(m):
    return np.array(list(itertools.combinations_with_replacement(range(m), 4)), dtype=np.int64)


def occ_factor(recs):
    out = np.ones(len(recs))
    for k, r in enumerate(recs):
        f = 1
        for v in set(r):
            f *= math.factorial(list(r).count(v))
        out[k] = f
    return out


def perm_amps(U, recs):
    """Return P (R x 2 x 2): P[r,a,b] = perm of rows recs[r], columns (a, 2+b, 4, 5)."""
    sub = U[recs]  # R x 4 x 6
    P = np.zeros((len(recs), 2, 2), dtype=complex)
    for a in range(2):
        for b in range(2):
            cols = [a, 2 + b, 4, 5]
            M = sub[:, :, cols]  # R x 4(rows) x 4(cols)
            # perm = sum_sigma prod_j M[sigma(j), j]
            tot = np.zeros(len(recs), dtype=complex)
            for s in PERMS4:
                tot += M[:, s[0], 0] * M[:, s[1], 1] * M[:, s[2], 2] * M[:, s[3], 3]
            P[:, a, b] = tot
    return P


def bell_amps(U, recs=None, fac=None):
    m = U.shape[0]
    if recs is None:
        recs = records(m)
    if fac is None:
        fac = occ_factor(recs)
    P = perm_amps(U, recs)
    A = np.stack([P[:, 0, 0] + P[:, 1, 1], P[:, 0, 0] - P[:, 1, 1],
                  P[:, 0, 1] + P[:, 1, 0], P[:, 0, 1] - P[:, 1, 0]], axis=1)
    A = A / np.sqrt(2 * fac)[:, None]  # now |A|^2 is the conditional probability
    return A, recs


def success(U, tol=1e-9, per_label=False):
    A, recs = bell_amps(U)
    w = np.abs(A) ** 2
    tot = w.sum(1)
    mx = w.max(1)
    concl = (tot - mx) <= tol * np.maximum(tot, 1e-300) + tol ** 2
    lab = w.argmax(1)
    per = np.zeros(4)
    for l in range(4):
        per[l] = w[concl & (lab == l), l].sum()
    if per_label:
        return per.mean(), per, w.sum(0)
    return per.mean()


def reference_circuit():
    s = np.sqrt(2)
    return 0.5 * np.array([
        [1, 0, 1, 0, 1, 1],
        [0, 1, 0, 1, 1, -1],
        [s, 0, -s, 0, 0, 0],
        [0, s, 0, -s, 0, 0],
        [1, 0, 1, 0, -1, -1],
        [0, 1, 0, 1, -1, 1]], dtype=complex)


if __name__ == "__main__":
    U = reference_circuit()
    print("isometry err", np.abs(U.conj().T @ U - np.eye(6)).max())
    p, per, tot = success(U, per_label=True)
    print("success", p, "per label", per, "total mass per label", tot)
