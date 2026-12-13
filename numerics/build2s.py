"""Find single-sector (a,b,c) with <r|ab>^2 = w <r|cc>^2/2 on J^2 at given |w|, then build a two-sector
analyzer (sector basis = logical basis, ancilla columns (C+ +- C-)/sqrt2) and evaluate Bell success."""
import sys, numpy as np
from scipy.optimize import least_squares
import propKC as P
from bsm import success
from polish import polish

def find(n, extra, target, seed, tries=20):
    P.n, P.m = n, n+extra
    P.pairs = [(i, j) for i in range(n) for j in range(i, n)]
    m = n+extra
    rng = np.random.default_rng(seed)
    for k in range(tries):
        x = np.r_[rng.normal(size=6*m), rng.uniform(0, 6.3)]
        ok = None
        for t in np.linspace(0.05, target, int(target/0.01)):
            sol = least_squares(P.resid, x, args=(t,), xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=3000)
            if np.abs(sol.fun).max() < 1e-10: x = sol.x; ok = t
            else: break
        if ok is not None and ok >= target - 1e-9:
            return P.unpack(x[:-1])
    return None

def device(sp, sm):
    (ap, bp, cp), (am, bm, cm) = sp, sm
    mp, mm = len(ap), len(am)
    U = np.zeros((mp+mm, 6), complex)
    U[:mp, 0] = ap; U[mp:, 1] = am   # A0 -> sector +, A1 -> sector -
    U[:mp, 2] = bp; U[mp:, 3] = bm   # B0 -> +, B1 -> -
    U[:mp, 4] = cp/np.sqrt(2); U[mp:, 4] = cm/np.sqrt(2)
    U[:mp, 5] = cp/np.sqrt(2); U[mp:, 5] = -cm/np.sqrt(2)
    return U

if __name__ == "__main__":
    n, extra, target = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    s1 = find(n, extra, target, 11); s2 = find(n, extra, target, 12)
    print("found", s1 is not None, s2 is not None)
    for sm in [s1, s2]:
        U = device(s1, sm)
        print("isometry err", np.abs(U.conj().T@U-np.eye(6)).max())
        p, per, _ = success(U, 1e-8, per_label=True)
        print("Bell success", p, per)
        print("after polish", polish(U, iters=2)[0])
    np.save('sector_sol.npy', np.array([np.concatenate(s1), np.concatenate(s2)]))
