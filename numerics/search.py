"""Batched surrogate search for analyzers above 5/8.

Surrogate per record: relu(w_max - lam * (W - w_max)), lam annealed upward, so that at large lam only
(nearly) conclusive records count. Final scoring uses the exact evaluator with a tolerance.
Usage: python3 search.py m batch steps seed [real]
"""
import sys, time, itertools
import numpy as np
import torch
from bsm import records, occ_factor, success

torch.set_num_threads(4)
PERMS = list(itertools.permutations(range(4)))


def make_eval(m, dtype=torch.complex128):
    recs = torch.tensor(records(m))
    fac = torch.tensor(occ_factor(records(m)), dtype=torch.float64)
    norm = 1.0 / torch.sqrt(2 * fac)
    perms = torch.tensor(PERMS)  # 24x4

    def bell_w(U):  # U: B x m x 6
        sub = U[:, recs]  # B x R x 4 x 6
        out = {}
        for a in range(2):
            for b in range(2):
                cols = [a, 2 + b, 4, 5]
                M = sub[..., cols]  # B x R x 4 x 4
                # gather M[sigma(j), j]
                G = M[:, :, perms, :]  # B x R x 24 x 4 x 4  (rows permuted)
                diag = torch.diagonal(G, dim1=-2, dim2=-1)  # B x R x 24 x 4
                out[a, b] = diag.prod(-1).sum(-1)
        A = torch.stack([out[0, 0] + out[1, 1], out[0, 0] - out[1, 1],
                         out[0, 1] + out[1, 0], out[0, 1] - out[1, 0]], -1) * norm[None, :, None]
        return A.real ** 2 + A.imag ** 2  # B x R x 4
    return bell_w


def polar(X):
    # X: B x m x 6 -> X (X^H X)^{-1/2}
    H = X.conj().transpose(-1, -2) @ X
    e, V = torch.linalg.eigh(H)
    return X @ (V * e.clamp_min(1e-12).rsqrt()[..., None, :]) @ V.conj().transpose(-1, -2)


def run(m, B, steps, seed, real=False):
    g = torch.Generator().manual_seed(seed)
    bell_w = make_eval(m)
    Xr = torch.randn(B, m, 6, generator=g, dtype=torch.float64)
    Xi = torch.zeros_like(Xr) if real else torch.randn(B, m, 6, generator=g, dtype=torch.float64)
    Xr.requires_grad_(True)
    params = [Xr]
    if not real:
        Xi.requires_grad_(True)
        params.append(Xi)
    opt = torch.optim.Adam(params, lr=0.03)
    lam0, lam1 = 0.3, 3000.0
    for t in range(steps):
        lam = lam0 * (lam1 / lam0) ** (t / max(1, steps - 1))
        U = polar(torch.complex(Xr, Xi))
        w = bell_w(U)
        W = w.sum(-1)
        mx = w.max(-1).values
        s = torch.relu(mx - lam * (W - mx)).sum(-1) / 4  # B
        loss = -s.sum()
        opt.zero_grad()
        loss.backward()
        opt.step()
        if t == int(0.7 * steps):
            for gp in opt.param_groups:
                gp["lr"] = 0.01
    with torch.no_grad():
        U = polar(torch.complex(Xr, Xi)).numpy()
    res = []
    for b in range(B):
        res.append((success(U[b], tol=1e-6), float(s[b]), U[b]))
    return res


if __name__ == "__main__":
    m, B, steps, seed = map(int, sys.argv[1:5])
    real = len(sys.argv) > 5 and sys.argv[5] == "real"
    t0 = time.time()
    res = run(m, B, steps, seed, real)
    res.sort(key=lambda r: -r[0])
    vals = np.array([r[0] for r in res])
    print(f"m={m} B={B} steps={steps} seed={seed} real={real} time={time.time()-t0:.1f}s")
    print("top exact:", np.round(vals[:10], 6))
    print("surrogate of top:", [round(r[1], 6) for r in res[:5]])
    hist = np.unique(np.round(vals, 4), return_counts=True)
    print("hist:", dict(zip(hist[0].tolist(), hist[1].tolist())))
    np.save(f"out_m{m}_s{seed}{'_r' if real else ''}.npy", np.array([r[2] for r in res[:5]]))
