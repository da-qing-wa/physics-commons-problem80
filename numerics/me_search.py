"""Generalized-fusion (any maximally entangled effect) version of the search."""
import sys, time, itertools, numpy as np, torch
from bsm import records, occ_factor, perm_amps
from search import polar
torch.set_num_threads(4)
PERMS = list(itertools.permutations(range(4)))

def make(m):
    recs = torch.tensor(records(m)); fac = torch.tensor(occ_factor(records(m)), dtype=torch.float64)
    perms = torch.tensor(PERMS)
    def Ms(U):
        sub = U[:, recs]
        out = []
        for a in range(2):
            for b in range(2):
                M = sub[..., [a, 2+b, 4, 5]]
                G = M[:, :, perms, :]
                out.append(torch.diagonal(G, dim1=-2, dim2=-1).prod(-1).sum(-1))
        P = torch.stack(out, -1).reshape(U.shape[0], -1, 2, 2) / torch.sqrt(fac)[None, :, None, None]
        return P
    return Ms

def me_success_np(U, tol=1e-9):
    recs = records(U.shape[0]); fac = occ_factor(recs)
    P = perm_amps(U, recs) / np.sqrt(fac)[:, None, None]
    tot = 0
    for M in P:
        G = M @ M.conj().T
        n = np.trace(G).real
        if n < 1e-14: continue
        if abs(G[0,0]-G[1,1]) <= tol*n and abs(G[0,1]) <= tol*n:
            tot += n
    return tot / 4

if __name__ == "__main__":
    m, B, steps, seed = map(int, sys.argv[1:5])
    g = torch.Generator().manual_seed(seed)
    Ms = make(m)
    Xr = torch.randn(B, m, 6, generator=g, dtype=torch.float64, requires_grad=True)
    Xi = torch.randn(B, m, 6, generator=g, dtype=torch.float64, requires_grad=True)
    opt = torch.optim.Adam([Xr, Xi], lr=0.03)
    for t in range(steps):
        lam = 0.3 * (300/0.3) ** (t/(steps-1))
        U = polar(torch.complex(Xr, Xi))
        P = Ms(U)
        G = P @ P.conj().transpose(-1, -2)
        tr = (G[..., 0, 0] + G[..., 1, 1]).real
        d = torch.sqrt((G[..., 0, 0] - G[..., 1, 1]).real**2 + 4*G[..., 0, 1].abs()**2 + 1e-30)
        sc = torch.relu(tr - lam*(d**2)/(tr+1e-12)).sum(-1)/4
        loss = -sc.sum(); opt.zero_grad(); loss.backward(); opt.step()
    U = polar(torch.complex(Xr, Xi)).detach().numpy()
    vals = sorted([(float(sc[b]), me_success_np(U[b], 1e-5), b) for b in range(B)], reverse=True)
    print(f"m={m} ME surrogate/exact(tol1e-5) top:", [(round(a,4), round(b,4)) for a,b,_ in vals[:8]])
    from scipy.optimize import least_squares
    from polish import polar_np
    recs = records(m); fac = occ_factor(recs)
    for sv, ev, b in vals[:4]:
        V = U[b]
        for it in range(3):
            P = perm_amps(V, recs) / np.sqrt(fac)[:, None, None]
            G = P @ P.conj().transpose(0, 2, 1); tr = np.trace(G, axis1=1, axis2=2).real
            d = np.sqrt((G[:, 0, 0]-G[:, 1, 1]).real**2 + 4*abs(G[:, 0, 1])**2)
            sel = np.where((d < 0.05*tr) & (tr > 1e-6))[0]
            def res(x):
                W = polar_np((x[:m*6]+1j*x[m*6:]).reshape(m, 6))
                Q = perm_amps(W, recs[sel]) / np.sqrt(fac[sel])[:, None, None]
                H = Q @ Q.conj().transpose(0, 2, 1)
                return np.concatenate([(H[:, 0, 0]-H[:, 1, 1]).real, H[:, 0, 1].real, H[:, 0, 1].imag])
            sol = least_squares(res, np.concatenate([V.real.ravel(), V.imag.ravel()]), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=3000)
            V = polar_np((sol.x[:m*6]+1j*sol.x[m*6:]).reshape(m, 6))
        print("polished ME exact:", me_success_np(V, 1e-8), "resid", np.abs(sol.fun).max(), "  Bell-basis success of same device:", __import__('bsm').success(V, 1e-8))
        np.save(f"me_m{m}_s{seed}_b{b}.npy", V)
