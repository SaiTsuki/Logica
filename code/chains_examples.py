"""Явные примеры цепочек разрешений.
1. Граф на 13 вершинах: самая длинная цепочка при разных лимитах перебора.
2. Граф на 9 вершинах: контрпример к гипотезе L <= |Ind0| - 1.
3. Варианты «минимум» и «основание» на тех же графах и локальный поиск длинных цепочек."""
import random, sys
from graphcore import ind, resolve, resolve_ground, longest

V={"min":resolve,"ground":resolve_ground}
# ---- 1.
E0=[(0, 3), (0, 5), (0, 7), (0, 8), (0, 9), (1, 2), (1, 4), (1, 6), (1, 10), (1, 11), (1, 12), (2, 5), (2, 9), (2, 11), (3, 4), (4, 9), (5, 8), (5, 10), (5, 11), (5, 12), (6, 8), (6, 12), (7, 9), (7, 11), (8, 10), (8, 12), (9, 10), (10, 11)]
E=set(E0); N=list(range(13))
# longest with memo-free DFS cap 40, report whether any path hits cap
import sys; sys.setrecursionlimit(10000)
for cap in (8,12,20,40):
    print("cap",cap,"->",longest(E,N,0,cap),flush=True)

# ---- 2.
names="u x p v z q b c d".split(); ix={n:i for i,n in enumerate(names)}
adj={"u":"x p b c","x":"p","p":"b c","v":"z q d c","z":"q","q":"d c"}
E={(ix[a],ix[b]) for a,s in adj.items() for b in s.split()}; N=list(range(9))
print("|Ind0|",len(ind(E,N)),"L",longest(E,N,0,30),"conj bound",len(ind(E,N))-1)

# ---- 3.
E13=set(E0); E9=E
for nm,(E,n) in {"13-вершинный (L_min=6)":(E13,13),"9-вершинный":(E9,9)}.items():
    N=list(range(n)); print(nm,{k:longest(E,N,0,20,r) for k,r in V.items()})
# каждый вариант оптимизирует СВОЮ длину: локальный поиск стартов, затем сравниваем максимумы
def climb(res,seed,restarts=40,iters=120,cap=8):
    rng=random.Random(seed); best=0; bestg=None
    for _ in range(restarts):
        n=rng.randint(9,12); N=list(range(n))
        E={(a,b) for a in N for b in N if a<b and rng.random()<.25}; cur=longest(E,N,0,cap,res)
        for it in range(iters):
            E2=set(E); a,b=sorted(rng.sample(N,2)); E2.symmetric_difference_update({(a,b)})
            s=longest(E2,N,0,cap,res)
            if s>=cur: E,cur=E2,s
        if cur>best: best,bestg=cur,(E,N)
    return best,bestg
for k,res in V.items():
    b,g=climb(res,11); print(f"локальный поиск, вариант {k}: макс L = {b} (лимит поиска 8)",flush=True)
    if b>=8: print("  лимит достигнут: проверяю с лимитом 25:",longest(*g,0,25,res))
# перекрёстная проверка: граф, найденный для 'ground', прогнать через 'min' и наоборот
for k in V:
    b,g=climb(V[k],12,restarts=25)
    print(f"граф найден для {k} (L={b}); L по min={longest(*g,0,20,resolve)}, L по ground={longest(*g,0,20,resolve_ground)}",flush=True)
