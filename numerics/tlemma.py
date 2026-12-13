"""Check lambda_max(Q) <= 1 - s A/2 on the constrained domain, and the full lemma on random/structured data."""
import numpy as np
rng = np.random.default_rng(0)
worst = -1
for t in range(400000):
    A = rng.uniform(0, 1)
    s = rng.uniform(0, 1/np.sqrt(A)) if rng.random() < .7 else 1/np.sqrt(A)*rng.uniform(.9, 1)
    AR, BR = 1-A, 1-s*s*A
    k = np.sqrt(max(AR*BR, 0))
    d = rng.uniform(-1, 1)*min(A, k/s if s > 0 else A)   # A+ - A-, orthogonality |s d| <= k
    Ap, Am = (A+d)/2, (A-d)/2
    hp = np.sqrt(Ap)*(np.sqrt(BR)+s*np.sqrt(AR)); hm = np.sqrt(Am)*(np.sqrt(BR)+s*np.sqrt(AR))
    Q = np.array([[s*Ap, 0, hp/2], [0, s*Am, hm/2], [hp/2, hm/2, k]])
    v = np.linalg.eigvalsh(Q)[-1] - (1 - s*A/2)
    if v > worst: worst = v; arg = (A, s, d)
print("max of lambda_max(Q) - (1 - sA/2):", worst, "at (A,s,A+-A-)=", arg)
