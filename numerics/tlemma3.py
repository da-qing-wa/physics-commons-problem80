import numpy as np, sys
rng = np.random.default_rng(2)
def test(variant, N=600000):
    worst = -9
    for it in range(N):
        A = rng.uniform(0, 1)
        t = rng.uniform(0, 1/np.sqrt(A)) if rng.random() < .6 else rng.uniform(.8, 1.0)/np.sqrt(A)
        AR, BR = 1-A, 1-t*t*A
        k = np.sqrt(max(AR*BR, 0))
        dmax = min(A, k/t) if t > 0 else A
        D = rng.uniform(-1, 1)*dmax if rng.random() < .7 else rng.choice([-1, 1])*dmax
        Ap, Am = (A+D)/2, (A-D)/2
        ep2, em2 = max(BR + t*t*AR - 2*t*t*D, 0), max(BR + t*t*AR + 2*t*t*D, 0)
        kap = np.sqrt((AR*BR + t*t*D*D)/2) if variant == 0 else k
        L = 1 - t*A/2
        Q = np.array([[t*Ap, 0, np.sqrt(Ap*ep2)/2], [0, t*Am, np.sqrt(Am*em2)/2], [np.sqrt(Ap*ep2)/2, np.sqrt(Am*em2)/2, kap]])
        v = np.linalg.eigvalsh(Q)[-1] - L
        if v > worst: worst = v; arg = (A, t, D)
    print("variant", variant, "worst", worst, arg)
test(0); test(1)
