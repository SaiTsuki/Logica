import random, time
from core import *
from freeze import *
def sem(R, p, q):
    a, b = R[p], R[q]; return q not in a and p not in b and (a & b) and (a - b) and (b - a)
rng = random.Random(21); pool = []
while len(pool) < 40:
    n = rng.randint(6, 7); N = list(range(n))
    E = {(a, b) for a in N for b in N if a < b and rng.random() < .3}
    I = sorted(ind(E, N)); R = reach(E, N)
    pr = [(a, b) for i, a in enumerate(I) for b in I[i+1:] if sem(R, a, b)]
    if pr: p, q = rng.choice(pr); pool.append((E, N, p, q))
print("пар:", len(pool), "(n=6..7, полюса не замораживаются, seed=21)")
print("доля 'необходим' = нет обхода из <=m добавленных рёбер при доле замороженных φ; в скобках: освободить в среднем узлов при решении <=3 узлов")
t0 = time.time()
for m in (1, 2, 3, 4):
    row = []
    for phi in (0.0, 0.2, 0.4, 0.6, 0.8):
        r2 = random.Random(5); nec = 0
        for E, N, p, q in pool:
            fr = {x for x in N if x not in (p, q) and r2.random() < phi}
            nec += necessary_given(E, N, p, q, fr, m=m)
        row.append(f"φ={phi}: {nec/len(pool):.2f}")
    print(f"m={m}: " + " | ".join(row), f"[{time.time()-t0:.0f}с]", flush=True)
