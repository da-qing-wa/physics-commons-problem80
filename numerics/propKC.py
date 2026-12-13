"""Max |w| such that <r|ab>^2 = w <r|cc/sqrt2>^2 for all r in J^2 (complex ratio constant up to sign)."""
import sys, numpy as np
from scipy.optimize import least_squares
n, extra = 3, 2
m = n + extra
pairs = [(i, j) for i in range(n) for j in range(i, n)]
def unpack(x):
    X = (x[:3*m] + 1j*x[3*m:6*m]).reshape(m, 3)
    c = np.zeros(m, complex); c[:n] = X[:n, 2]; c /= np.linalg.norm(c)
    Y = np.column_stack([c, X[:, 0], X[:, 1]])
    Q, Rr = np.linalg.qr(Y); Q = Q * (np.diag(Rr)/abs(np.diag(Rr)))[None, :]
    return Q[:, 1], Q[:, 2], Q[:, 0]
def amps(a, b, c):
    A, C = [], []
    for i, j in pairs:
        if i == j: A.append(np.sqrt(2)*a[i]*b[i]); C.append(c[i]**2)
        else: A.append(a[i]*b[j]+a[j]*b[i]); C.append(np.sqrt(2)*c[i]*c[j])
    return np.array(A), np.array(C)
def resid(x, t):
    a, b, c = unpack(x[:-1]); A, C = amps(a, b, c)
    w = t*np.exp(1j*x[-1])
    r = A**2 - w*C**2
    return np.concatenate([r.real, r.imag])
def main():
  n, extra, R, seed = map(int, sys.argv[1:5])
  global m, pairs
  globals()['n'] = n; m = n + extra; pairs = [(i, j) for i in range(n) for j in range(i, n)]
  rng = np.random.default_rng(seed)
  best = 0
  for rr in range(R):
      x = np.r_[rng.normal(size=6*m), rng.uniform(0, 6.3)]
      ok = None
      for t in np.linspace(0.05, 1.0, 96):
          sol = least_squares(resid, x, args=(t,), xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=3000)
          if np.abs(sol.fun).max() < 1e-10: x = sol.x; ok = t
          elif ok is not None: break
      if ok is not None and ok > best:
          best = ok; print(f"restart {rr}: feasible up to |w|={ok:.3f}", flush=True)
  print("n", n, "best |w|", best)

if __name__ == "__main__":
    main()
