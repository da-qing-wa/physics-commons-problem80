"""Single-sector conjecture test: K1 + K2 + K3 <= 5/2 for orthonormal a, b, c in C^n.

For a pair of amplitude functions (F, G) over records r, K(F,G) = sum over pairs (r, r') with equal ratio
classes (F(r)/G(r))^2 = (F(r')/G(r'))^2 of |F(r)|^2 |G(r')|^2   (collision sum; equals sum_w F-mass(w) G-mass(w)).
  K1: F = b(j), G = a(j)                         (single photon)
  K2: F = <r|a b>, G = <r|c c/sqrt2>             (two photons)
  K3: F = <r|b c c/sqrt2>, G = <r|a c c/sqrt2>   (three photons)
Smoothed version replaces the class indicator by exp(-d^2/eps), d = normalised cross-ratio distance.
Usage: python3 ksum.py n restarts steps seed
"""
import sys, itertools, math
import numpy as np
import torch

torch.set_num_threads(4)


def amp_maker(n, k):
    R = list(itertools.combinations_with_replacement(range(n), k))
    idx = torch.tensor(R)
    fac = torch.tensor([math.prod(math.factorial(r.count(v)) for v in set(r)) for r in R], dtype=torch.float64)
    perms = torch.tensor(list(itertools.permutations(range(k))))

    def amp(cols, norm):  # amplitude <r| prod a_col^dagger |0> / norm
        M = torch.stack(cols, -1)[idx]
        G = M[:, perms, :]
        p = torch.diagonal(G, dim1=-2, dim2=-1).prod(-1).sum(-1)
        return p / torch.sqrt(fac) / norm
    return amp


def ksoft(F, G, eps):
    # pairwise cross-ratio distance between records r, r': (F_r G_r')^2 vs (F_r' G_r)^2
    A = (F[:, None] * G[None, :]) ** 2
    B = (F[None, :] * G[:, None]) ** 2
    scale = A.abs() + B.abs() + 1e-30
    d = (A - B).abs() / scale
    ker = torch.exp(-d ** 2 / eps)
    w = (F.abs() ** 2)[:, None] * (G.abs() ** 2)[None, :]
    return (w * ker).sum()


def kexact(F, G, tol=1e-7):
    F = F.detach().numpy(); G = G.detach().numpy()
    A = (F[:, None] * G[None, :]) ** 2
    B = (F[None, :] * G[:, None]) ** 2
    scale = np.abs(A) + np.abs(B) + 1e-300
    same = (np.abs(A - B) <= tol * scale) & (scale > 1e-24)
    w = (np.abs(F) ** 2)[:, None] * (np.abs(G) ** 2)[None, :]
    return float((w * same).sum())


def terms(X, amps, soft, eps):
    Q, _ = torch.linalg.qr(X)
    a, b, c = Q[:, 0], Q[:, 1], Q[:, 2]
    amp2, amp3 = amps
    r2 = torch.tensor(np.sqrt(2.0))
    K = soft if soft is not None else kexact
    args = (eps,) if soft is not None else ()
    K1 = K(b, a, *args)
    K2 = K(amp2([a, b], 1.0), amp2([c, c], r2), *args)
    K3 = K(amp3([b, c, c], r2), amp3([a, c, c], r2), *args)
    return K1, K2, K3


if __name__ == "__main__":
    n, R, steps, seed = map(int, sys.argv[1:5])
    torch.manual_seed(seed)
    amps = (amp_maker(n, 2), amp_maker(n, 3))
    out = []
    for rr in range(R):
        X = torch.randn(n, 3, dtype=torch.complex128, requires_grad=True)
        opt = torch.optim.Adam([X], lr=0.02)
        for t in range(steps):
            eps = 0.3 * (1e-6 / 0.3) ** (t / (steps - 1))
            K1, K2, K3 = terms(X, amps, ksoft, eps)
            loss = -(K1 + K2 + K3)
            opt.zero_grad(); loss.backward(); opt.step()
        with torch.no_grad():
            e = terms(X, amps, None, None)
            s = terms(X, amps, ksoft, 1e-6)
        out.append((sum(e), e, float(sum(s))))
    out.sort(key=lambda z: -z[0])
    print(f"n={n} R={R}")
    for tot, e, s in out[:6]:
        print("exact %.6f  K1 %.4f K2 %.4f K3 %.4f   soft %.6f" % (tot, *e, s))
