"""Rigid case: b = E a (E = diag(eps), sigma absorbed), and Y_r^2 = mu^2 X_r^2 on all 3-photon records.
Search feasible (a, c) and report K2 (exact) and m_J.  Usage: python3 rigid.py n npos tries seed"""
import sys, itertools, math, numpy as np, torch
from scipy.optimize import least_squares
from ksum import amp_maker, kexact
n, npos, tries, seed = map(int, sys.argv[1:5])
eps = np.array([1]*npos + [-1]*(n-npos), float)
amp2, amp3 = amp_maker(n, 2), amp_maker(n, 3)
r2 = np.sqrt(2)
def unpack(x):
    a = x[:n] + 1j*x[n:2*n]; c = x[2*n:3*n] + 1j*x[3*n:4*n]; mu = np.exp(1j*x[4*n])
    return a, c, mu
def res(x):
    a, c, mu = unpack(x); b = eps*a
    X = amp3([torch.tensor(a), torch.tensor(c), torch.tensor(c)], r2).numpy()
    Y = amp3([torch.tensor(b), torch.tensor(c), torch.tensor(c)], r2).numpy()
    r = list((Y**2 - mu**2*X**2))
    r += [np.vdot(a, a) - 1, np.vdot(c, c) - 1, np.vdot(a, b), np.vdot(a, c), np.vdot(b, c)]
    r = np.array(r)
    return np.concatenate([r.real, r.imag])
rng = np.random.default_rng(seed); best = []
for t in range(tries):
    sol = least_squares(res, rng.normal(size=4*n+1), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=4000)
    if np.abs(sol.fun).max() > 1e-9: continue
    a, c, mu = unpack(sol.x); b = eps*a
    T = lambda v: torch.tensor(v)
    K1 = kexact(T(b), T(a)); K3 = kexact(amp3([T(b),T(c),T(c)], r2), amp3([T(a),T(c),T(c)], r2))
    K2 = kexact(amp2([T(a),T(b)], 1.0), amp2([T(c),T(c)], r2))
    J = np.abs(c) > 1e-6
    mJ = np.vdot(a[J],a[J]).real*np.vdot(b[J],b[J]).real + abs(np.vdot(a[J],b[J]))**2
    best.append((K2, K1, K3, mJ, np.round(np.abs(c)**2, 3), np.round(np.abs(a)**2, 3)))
best.sort(key=lambda z: -z[0])
print(f"n={n} npos={npos} feasible={len(best)}/{tries}")
for z in best[:5]: print("K2 %.4f K1 %.4f K3 %.4f mJ %.4f |c|^2 %s |a|^2 %s" % z)
