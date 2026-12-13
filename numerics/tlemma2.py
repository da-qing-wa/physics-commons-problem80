import numpy as np
rng = np.random.default_rng(1)
worst = -9
for it in range(1000000):
    A = rng.uniform(0, 1)
    t = rng.uniform(0, 1/np.sqrt(A)) if rng.random() < .6 else rng.uniform(.8, 1.0)/np.sqrt(A)
    AR, BR = 1-A, 1-t*t*A
    kk = np.sqrt(max(AR*BR, 0))
    dmax = min(A, kk/t) if t > 0 else A
    D = rng.uniform(-1, 1)*dmax if rng.random() < .7 else rng.choice([-1, 1])*dmax
    Ap, Am = (A+D)/2, (A-D)/2
    ep2, em2 = BR + t*t*AR - 2*t*t*D, BR + t*t*AR + 2*t*t*D
    if min(ep2, em2) < -1e-12: continue
    ep, em = np.sqrt(max(ep2, 0)), np.sqrt(max(em2, 0))
    kap = np.sqrt((AR*BR + t*t*D*D)/2)
    Q = np.array([[t*Ap, 0, np.sqrt(Ap)*ep/2], [0, t*Am, np.sqrt(Am)*em/2], [np.sqrt(Ap)*ep/2, np.sqrt(Am)*em/2, kap]])
    v = np.linalg.eigvalsh(Q)[-1] - (1 - t*A/2)
    if v > worst: worst = v; arg = (A, t, D, t*A)
print("max lambda_max(Q) - (1 - M/2):", worst, " at (A,t,D,M)=", arg)
