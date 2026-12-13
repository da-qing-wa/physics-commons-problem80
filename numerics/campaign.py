import sys, time, numpy as np, torch
from search import run
from polish import polish
from bsm import success
ms = [int(x) for x in sys.argv[1].split(',')]
nb = int(sys.argv[2]); B = int(sys.argv[3]); steps = int(sys.argv[4]); seed0 = int(sys.argv[5])
real = len(sys.argv) > 6 and sys.argv[6] == 'real'
best = 0
for m in ms:
    allv = []
    for k in range(nb):
        seed = seed0 + 1000 * m + k
        t0 = time.time()
        res = run(m, B, steps, seed, real)
        out = []
        for p0, s, U in res:
            if s > 0.45:
                p, V = polish(U, iters=2)
            else:
                p, V = p0, U
            out.append(p)
            if p > 0.625 + 1e-7:
                np.save(f'HIT_m{m}_seed{seed}_{p:.8f}.npy', V)
                print('!!! HIT', m, seed, p, flush=True)
            if p > best:
                best = p
        allv += out
        print(f'm={m} seed={seed} {time.time()-t0:.0f}s top={sorted(out)[-3:]}', flush=True)
    h = np.unique(np.round(allv, 4), return_counts=True)
    print(f'== m={m} summary best={max(allv):.8f} hist(top)={list(zip(h[0][-6:].tolist(), h[1][-6:].tolist()))}', flush=True)
