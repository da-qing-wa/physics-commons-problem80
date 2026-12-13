"""Max t such that law(a,b) = t * law(c,c) on J^2 (J = support of c), a,b,c orthonormal in C^m."""
import sys, numpy as np
from scipy.optimize import least_squares
n, extra, R, seed = map(int, sys.argv[1:5])
m = n + extra
rng = np.random.default_rng(seed)
pairs = [(i, j) for i in range(n) for j in range(i, n)]
def unpack(x):
    X = (x[:3*m] + 1j*x[3*m:6*m]).reshape(m, 3)
    c = np.zeros(m, complex); c[:n] = X[:n, 2]; c /= np.linalg.norm(c)
    Y = np.column_stack([c, X[:, 0], X[:, 1]])
    Q, Rr = np.linalg.qr(Y)
    Q = Q * (np.diag(Rr) / abs(np.diag(Rr)))[None, :]
    return Q[:, 1], Q[:, 2], Q[:, 0]
def resid(x, t):
    a, b, c = unpack(x)
    r = []
    for i, j in pairs:
        if i == j:
            U = 2*abs(a[i]*b[i])**2; V = abs(c[i])**4
        else:
            U = abs(a[i]*b[j] + a[j]*b[i])**2; V = 2*abs(c[i]*c[j])**2
        r.append(U - t*V)
    return np.array(r)
best = 0
for rr in range(R):
    x = rng.normal(size=6*m)
    t = 0.3
    ok = None
    for t in np.linspace(0.3, 1.0, 71):
        sol = least_squares(resid, x, args=(t,), xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=4000)
        if np.abs(sol.fun).max() < 1e-10:
            x = sol.x; ok = t
        else:
            break
    if ok is not None and ok > best:
        best = ok
        a, b, c = unpack(x)
        print(f"restart {rr}: feasible up to t={ok:.3f}", "|c|^2=", np.round(abs(c[:n])**2, 4), flush=True)
print("best t", best)
