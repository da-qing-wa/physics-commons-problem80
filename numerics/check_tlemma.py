"""Direct check of the T-lemma: lambda_max(T) <= 2 - M_C for orthonormal a, b with a planted sign class C
(b_i = eps_i z a_i on C), T_ij = |a_i b_j + a_j b_i|.  Also symbolic checks of the scalar identities."""
import numpy as np, sympy as sp
rng = np.random.default_rng(7)
worst = -9
for it in range(200000):
    n = rng.integers(2, 9); nc = rng.integers(1, n+1)
    a = rng.normal(size=n) + 1j*rng.normal(size=n)
    if rng.random() < 0.5: a[nc:] *= rng.uniform(0, 0.3)          # often concentrate a on C
    a /= np.linalg.norm(a)
    eps = rng.choice([-1, 1], size=nc)
    if rng.random() < 0.5: eps = np.where(np.arange(nc) < nc//2, 1, -1)
    z = np.exp(1j*rng.uniform(0, 6.3))*rng.uniform(0.2, 2)
    b = np.zeros(n, complex); b[:nc] = eps*z*a[:nc]
    if nc < n:
        b[nc:] = rng.normal(size=n-nc) + 1j*rng.normal(size=n-nc)
        aR = a[nc:]
        if np.linalg.norm(aR) < 1e-9: continue
        b[nc:] -= (np.vdot(a, b)/np.vdot(aR, aR))*aR
    elif abs(np.vdot(a, b)) > 1e-12: continue
    if abs(np.vdot(a, b)) > 1e-9 or np.linalg.norm(b) < 1e-9: continue
    b /= np.linalg.norm(b)
    T = np.abs(np.outer(a, b) + np.outer(b, a))
    MC = np.abs(a[:nc]*b[:nc]).sum()
    v = np.linalg.eigvalsh(T)[-1] - (2 - MC)
    if v > worst: worst, arg = v, (n, nc, MC)
print("direct T-lemma: max lambda_max(T) - (2 - M_C) =", worst, "at (n, |C|, M_C) =", arg)

al, be, s, k = sp.symbols('alpha beta s k', nonnegative=True)
P1, P2 = 2 - 3*al - be, 2 - al - 3*be
c1 = al/P1 + be/P2; c2 = 2*al**2/P1 + 2*be**2/P2; m = al + be
expr = sp.simplify((c1 - c2 - m/2) - (be - al)/2*(al/P1 - be/P2))
print("c1 - c2 - m/2 == (beta-alpha)/2 (alpha/P1 - beta/P2):", expr == 0)
cross = sp.expand(al*P2 - be*P1 - (al - be)*(2 - al - be))
print("alpha P2 - beta P1 == (alpha-beta)(2-alpha-beta):", cross == 0)
Phi = c1*(1 + m**2 - k**2)/(2*m) - c2 + k
print("Phi(1-m) == c1 - c2 + 1 - m:", sp.simplify(Phi.subs(k, 1 - m) - (c1 - c2 + 1 - m)) == 0)
