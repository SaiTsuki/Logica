import random, collections
from core import *
from freeze import *
def sem(R, p, q):
    a, b = R[p], R[q]; return q not in a and p not in b and (a & b) and (a - b) and (b - a)
rng = random.Random(11)
# собрать пары (граф, p, q)
pool = []
while len(pool) < 120:
    n = rng.randint(6, 8); N = list(range(n))
    E = {(a, b) for a in N for b in N if a < b and rng.random() < .28}
    I = sorted(ind(E, N)); R = reach(E, N)
    pr = [(a, b) for i, a in enumerate(I) for b in I[i+1:] if sem(R, a, b)]
    if pr: p, q = rng.choice(pr); pool.append((E, N, p, q))
print("пар:", len(pool))
print("доля замороженных узлов -> P(конфликт необходим) | среднее число узлов, которые надо освободить (если можно)")
for phi in (0.0, 0.2, 0.4, 0.6, 0.8, 1.0):
    nec = 0; unf = []
    for E, N, p, q in pool:
        others = [x for x in N if x not in (p, q)]
        frozen = {x for x in others if rng.random() < phi}
        # полюса можно свободно менять: заморожены только прочие узлы
        if necessary_given(E, N, p, q, frozen):
            nec += 1
            U, add = min_unfreeze(E, N, p, q, frozen, max_u=3)
            if U is not None: unf.append(len(U))
    print(f"φ={phi:.1f}: P(необходим)={nec/len(pool):.2f} | освободить в среднем {sum(unf)/max(1,len(unf)):.2f} узл. (в {len(unf)} из {nec} необходимых случаев удалось ≤3)")
