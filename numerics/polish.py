"""Polish a near-optimal analyzer: pick near-conclusive (record,label) pairs and drive rival amplitudes to 0."""
import numpy as np
from scipy.optimize import least_squares
from bsm import bell_amps, records, occ_factor, success

def polar_np(X):
    u, s, vh = np.linalg.svd(X, full_matrices=False)
    return u @ vh

def polish(U, rel=1e-2, iters=3, verbose=False):
    m = U.shape[0]
    recs = records(m); fac = occ_factor(recs)
    best = (success(U, 1e-9), U)
    for it in range(iters):
        A, _ = bell_amps(U, recs, fac)
        w = np.abs(A) ** 2
        mx = w.max(1); lab = w.argmax(1); W = w.sum(1)
        sel = np.where((W - mx) <= rel * mx)[0]
        sel = sel[mx[sel] > 1e-6]
        mask = np.ones((len(sel), 4), bool); mask[np.arange(len(sel)), lab[sel]] = False
        def resid(x):
            X = (x[:m*6] + 1j * x[m*6:]).reshape(m, 6)
            V = polar_np(X)
            Aa, _ = bell_amps(V, recs[sel], fac[sel])
            r = Aa[mask]
            return np.concatenate([r.real, r.imag])
        x0 = np.concatenate([U.real.ravel(), U.imag.ravel()])
        sol = least_squares(resid, x0, method='lm' if 2*mask.sum() >= 2*m*6 else 'trf', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=3000)
        U = polar_np((sol.x[:m*6] + 1j * sol.x[m*6:]).reshape(m, 6))
        p = success(U, 1e-9)
        if verbose:
            print(f"  polish it={it} |S|={len(sel)} resid={np.abs(sol.fun).max():.2e} exact={p:.6f}")
        if p > best[0]:
            best = (p, U)
    return best

if __name__ == "__main__":
    import sys
    arr = np.load(sys.argv[1])
    for U in arr:
        print("before", success(U, 1e-6))
        p, V = polish(U, verbose=True)
        print("after", p)
