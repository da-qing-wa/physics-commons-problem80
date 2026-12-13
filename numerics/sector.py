"""Two-sector reduction test.

Sector s has orthonormal a_s, b_s, c_s in C^{m_s}. With q = 1/2 (balanced ancilla), the conjectured
inequality is  o1 + o3 + M2 <= 5/2, where (all overlaps = sum of pointwise minima, a relaxation of the
exact-equality conditions):
  o3 = ovl( L3(a+,c+,c+) x |b-|^2 , L3(b+,c+,c+) x |a-|^2 )
  o1 = ovl( L3(b-,c-,c-) x |a+|^2 , L3(a-,c-,c-) x |b+|^2 )
  M2 = ovl( L2(a+,b+) x L2(c-,c-) , L2(c+,c+) x L2(a-,b-) )
Lk = photon-count law of k photons created in the listed modes (normalised).
Usage: python3 sector.py m_plus m_minus restarts steps seed
"""
import sys, itertools, math
import numpy as np
import torch

torch.set_num_threads(4)


def recs(m, k):
    return list(itertools.combinations_with_replacement(range(m), k))


def law_maker(m, k):
    R = recs(m, k)
    idx = torch.tensor(R)
    fac = torch.tensor([math.prod(math.factorial(r.count(v)) for v in set(r)) for r in R], dtype=torch.float64)
    perms = torch.tensor(list(itertools.permutations(range(k))))

    def law(cols):  # cols: list of k vectors (complex, length m) -> law over R
        M = torch.stack(cols, -1)[idx]  # R x k(rows) x k(cols)
        G = M[:, perms, :]  # R x k! x k x k
        p = torch.diagonal(G, dim1=-2, dim2=-1).prod(-1).sum(-1)
        w = (p.real ** 2 + p.imag ** 2) / fac
        return w / w.sum()  # normalisation handles the repeated-mode factor (c,c)
    return law


def ovl(P, Q):
    return torch.minimum(P, Q).sum()


def gram_schmidt(X):
    Q, _ = torch.linalg.qr(X)
    return Q


def F(Xp, Xm, laws):
    L3p, L2p, L3m, L2m = laws
    Up = gram_schmidt(Xp); Um = gram_schmidt(Xm)
    ap, bp, cp = Up[:, 0], Up[:, 1], Up[:, 2]
    am, bm, cm = Um[:, 0], Um[:, 1], Um[:, 2]
    alp, bep = ap.abs() ** 2, bp.abs() ** 2
    alm, bem = am.abs() ** 2, bm.abs() ** 2
    o3 = ovl(torch.outer(L3p([ap, cp, cp]), bem).ravel(), torch.outer(L3p([bp, cp, cp]), alm).ravel())
    o1 = ovl(torch.outer(L3m([bm, cm, cm]), alp).ravel(), torch.outer(L3m([am, cm, cm]), bep).ravel())
    M2 = ovl(torch.outer(L2p([ap, bp]), L2m([cm, cm])).ravel(), torch.outer(L2p([cp, cp]), L2m([am, bm])).ravel())
    return o1, o3, M2


if __name__ == "__main__":
    mp, mm, R, steps, seed = map(int, sys.argv[1:6])
    torch.manual_seed(seed)
    laws = (law_maker(mp, 3), law_maker(mp, 2), law_maker(mm, 3), law_maker(mm, 2))
    best = []
    for rr in range(R):
        Xp = torch.randn(mp, 3, dtype=torch.complex128, requires_grad=True)
        Xm = torch.randn(mm, 3, dtype=torch.complex128, requires_grad=True)
        opt = torch.optim.Adam([Xp, Xm], lr=0.02)
        for t in range(steps):
            o1, o3, M2 = F(Xp, Xm, laws)
            loss = -(o1 + o3 + M2)
            opt.zero_grad(); loss.backward(); opt.step()
        with torch.no_grad():
            o1, o3, M2 = F(Xp, Xm, laws)
        tot = float(o1 + o3 + M2)
        best.append((tot, float(o1), float(o3), float(M2)))
    best.sort(reverse=True)
    print(f"m+={mp} m-={mm} R={R}")
    for b in best[:8]:
        print("total %.6f  o1 %.6f o3 %.6f M2 %.6f" % b)
