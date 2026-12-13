"""b = E a exactly (single-photon class rigid). Maximise |w| s.t. (Z/W)^2 = w on all records in J^2,
J = supp c (fixed support pattern given by mask). Usage: python3 rigid1.py n npos jmask tries seed"""
import sys, numpy as np, torch
from scipy.optimize import least_squares
from ksum import amp_maker, kexact
n, npos = int(sys.argv[1]), int(sys.argv[2]); jm = np.array([int(ch) for ch in sys.argv[3]], bool)
tries, seed = int(sys.argv[4]), int(sys.argv[5])
eps = np.array([1]*npos + [-1]*(n-npos), float)
amp2 = amp_maker(n, 2); r2 = np.sqrt(2)
pairs = [(i, j) for i in range(n) for j in range(i, n)]
inJ = torch.tensor([jm[i] and jm[j] for i, j in pairs])
def unpack(x):
    a = x[:n] + 1j*x[n:2*n]; c = np.zeros(n, complex); c[jm] = x[2*n:2*n+jm.sum()] + 1j*x[2*n+jm.sum():2*n+2*jm.sum()]
    return a, c, x[-1]
def res(x, t):
    a, c, ph = unpack(x); b = eps*a
    Z = amp2([torch.tensor(a), torch.tensor(b)], 1.0)[inJ].numpy(); W = amp2([torch.tensor(c), torch.tensor(c)], r2)[inJ].numpy()
    r = list(Z**2 - t*np.exp(1j*ph)*W**2) + [np.vdot(a, a)-1, np.vdot(c, c)-1, np.vdot(a, b), np.vdot(a, c), np.vdot(b, c)]
    r = np.array(r); return np.concatenate([r.real, r.imag])
rng = np.random.default_rng(seed); best = 0
for k in range(tries):
    x = rng.normal(size=2*n+2*jm.sum()+1); ok = None
    for t in np.linspace(0.02, 1.0, 50):
        sol = least_squares(res, x, args=(t,), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=3000)
        if np.abs(sol.fun).max() < 1e-10: x, ok = sol.x, t
        elif ok is not None: break
    if ok is not None and ok > best: best = ok
print(f"n={n} npos={npos} J={sys.argv[3]}  max |w| (=U(J^2)) found: {best:.3f}")
