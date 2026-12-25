"""Случайные цепочки разрешений на DAG и полный перебор выборов пар на малых графах."""
import random
from graphcore import pairs, resolve, longest

def chain(E,N,rng,maxlen=60):
    """Случайная цепочка: на каждом шаге равновероятно выбирается одна из необходимых пар."""
    L=0
    while L<maxlen:
        P=pairs(E,N)
        if not P: return L,False
        p,q=rng.choice(P); E,N,_=resolve(E,N,p,q); L+=1
    return L,True

rng=random.Random(5); best=0; unb=0; hist={}
for _ in range(3000):
    n=rng.randint(5,12); N=list(range(n)); pr=rng.choice([.15,.25,.35])
    E={(a,b) for a in N for b in N if a<b and rng.random()<pr}
    L,cut=chain(E,N,rng)
    hist[L]=hist.get(L,0)+1; best=max(best,L); unb+=cut
print("DAG random chains: max len",best,"hit cap:",unb); print(sorted(hist.items()))
# adversarial: exhaustive DFS on small graphs for longest chain
rng=random.Random(9); mx=0;arg=None
for _ in range(400):
    n=rng.randint(5,9); N=list(range(n))
    E={(a,b) for a in N for b in N if a<b and rng.random()<rng.choice([.2,.3])}
    l=longest(E,N,0)
    if l>mx: mx=l;arg=(sorted(E),n)
print("exhaustive-choice max chain len (cap 14):",mx,arg)
