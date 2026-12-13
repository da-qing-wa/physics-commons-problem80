"""Optimise Bell success over two-sector analyzers only, then compare with the bound 1/2 + q t+ t- /4.
Parametrisation: sector s has m_s modes and an m_s x 3 isometry (A_s, B_s, C_s); sector bases of the qubits
are logical rotated by local unitaries VA, VB (2x2); ancilla modes gamma, delta = R (C+, C-) with R in U(2).
Usage: python3 twosector_check.py m_plus m_minus batch steps seed"""
import sys, numpy as np, torch
from search import make_eval, polar
from polish import polar_np
from bsm import success
from scipy.optimize import least_squares
torch.set_num_threads(4)

def build(Xp, Xm, VA, VB, R):
    Up, Um = polar(Xp), polar(Xm)          # B x m_s x 3
    Bn, mp, mm = Up.shape[0], Up.shape[1], Um.shape[1]
    Z = lambda k: torch.zeros(Bn, k, dtype=Up.dtype)
    colsA = [torch.cat([Up[:, :, 0], Z(mm)], 1), torch.cat([Z(mp), Um[:, :, 0]], 1)]   # A+, A-
    colsB = [torch.cat([Up[:, :, 1], Z(mm)], 1), torch.cat([Z(mp), Um[:, :, 1]], 1)]
    colsC = [torch.cat([Up[:, :, 2], Z(mm)], 1), torch.cat([Z(mp), Um[:, :, 2]], 1)]
    VA, VB, R = polar(VA), polar(VB), polar(R)
    # logical column k of A = sum_x VA[x,k] A_x  (VA columns = logical states in sector basis)
    A = [VA[:, 0, k, None]*colsA[0] + VA[:, 1, k, None]*colsA[1] for k in range(2)]
    B = [VB[:, 0, k, None]*colsB[0] + VB[:, 1, k, None]*colsB[1] for k in range(2)]
    C = [R[:, 0, k, None]*colsC[0] + R[:, 1, k, None]*colsC[1] for k in range(2)]
    return torch.stack(A + B + C, -1), Up, Um, R

def tmax(a, b, tol=1e-7):
    keep = (np.abs(a) > 1e-9) & (np.abs(b) > 1e-9)
    w = (b[keep]/a[keep])**2; s = np.abs(a[keep]*b[keep])
    best = 0
    for v in w:
        best = max(best, s[np.abs(w - v) <= tol*np.abs(v)].sum())
    return best

if __name__ == "__main__":
    mp, mm, Bn, steps, seed = map(int, sys.argv[1:6])
    g = torch.Generator().manual_seed(seed)
    rnd = lambda *s: torch.complex(torch.randn(*s, generator=g, dtype=torch.float64), torch.randn(*s, generator=g, dtype=torch.float64))
    P = [rnd(Bn, mp, 3), rnd(Bn, mm, 3), rnd(Bn, 2, 2), rnd(Bn, 2, 2), rnd(Bn, 2, 2)]
    for p in P: p.requires_grad_(True)
    bell_w = make_eval(mp + mm); opt = torch.optim.Adam(P, lr=0.03)
    for t in range(steps):
        lam = 0.3*(3000/0.3)**(t/(steps-1))
        U, *_ = build(*P)
        w = bell_w(U); W = w.sum(-1); mx = w.max(-1).values
        sc = torch.relu(mx - lam*(W - mx)).sum(-1)/4
        opt.zero_grad(); (-sc.sum()).backward(); opt.step()
    with torch.no_grad():
        U, Up, Um, R = build(*P)
    # structured polish: LM on rival amplitudes of near-conclusive records, inside the two-sector class
    from bsm import bell_amps, records, occ_factor
    recs = records(mp+mm); fac = occ_factor(recs)
    shapes = [(mp,3),(mm,3),(2,2),(2,2),(2,2)]; sizes = [a*b for a,b in shapes]
    def unpack(x):
        out=[]; k=0
        for (a,b),n in zip(shapes,sizes):
            out.append(torch.tensor((x[k:k+n]+1j*x[k+n:k+2*n]).reshape(1,a,b))); k+=2*n
        return out
    newP = [[] for _ in range(5)]
    for b in range(Bn):
        x = np.concatenate(sum([[p[b].detach().numpy().real.ravel(), p[b].detach().numpy().imag.ravel()] for p in P], []))
        for it in range(2):
            u = build(*unpack(x))[0][0].numpy()
            A_, _ = bell_amps(u, recs, fac); w_ = abs(A_)**2; mx_ = w_.max(1); lab = w_.argmax(1)
            sel = np.where(((w_.sum(1)-mx_) <= 1e-2*mx_) & (mx_ > 1e-6))[0]
            if len(sel) == 0: break
            mask = np.ones((len(sel),4),bool); mask[np.arange(len(sel)),lab[sel]] = False
            def res(x):
                uu = build(*unpack(x))[0][0].numpy(); Aa,_ = bell_amps(uu, recs[sel], fac[sel]); r = Aa[mask]
                return np.concatenate([r.real, r.imag])
            x = least_squares(res, x, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=2000).x
        for i,p in enumerate(unpack(x)): newP[i].append(p)
    with torch.no_grad():
        U, Up, Um, R = build(*[torch.cat(l,0) for l in newP])
    worst_gap = 1
    for b in range(Bn):
        u = U[b].numpy(); p = success(u, 1e-7)
        q = 2*abs(R[b,0,0].item()*R[b,0,1].item())**2   # gamma = R00 C+ + R10 C-, delta = R01 C+ + R11 C-
        tp = tmax(Up[b, :, 0].numpy(), Up[b, :, 1].numpy()); tm = tmax(Um[b, :, 0].numpy(), Um[b, :, 1].numpy())
        bound = 0.5 + q*tp*tm/4
        worst_gap = min(worst_gap, bound - p)
        if p > 0.55:
            print(f"b={b} P={p:.6f} q={q:.4f} t+={tp:.4f} t-={tm:.4f} bound={bound:.6f} slack={bound-p:.2e}")
    print(f"m+={mp} m-={mm}: max P={max(success(U[b].numpy(),1e-7) for b in range(Bn)):.6f}, min slack={worst_gap:.3e}")
