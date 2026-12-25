"""Что ограничивает длину цепочки разрешений.
1. Гипотеза L <= |Ind0| - 1 на случайных DAG (полный перебор выборов).
2. L против высоты графа и числа вершин (локальный поиск).
3. Повторное использование бывших полюсов в полном дереве выборов.
4. Число достижимых пар между старыми вершинами вдоль дерева выборов."""
import random, collections
from graphcore import reach, ind, pairs, resolve, longest

# ---- 1.
rng=random.Random(21); rows=[]; viol=0; capped=0
for _ in range(1500):
    n=rng.randint(6,11); N=list(range(n))
    E={(a,b) for a in N for b in N if a<b and rng.random()<rng.choice([.2,.25,.3,.4])}
    if not pairs(E,N): continue
    I0=len(ind(E,N)); L=longest(E,N,0,25)
    if L>=25: capped+=1
    rows.append((n,I0,L))
    if L>I0-1: viol+=1
import collections
d=collections.defaultdict(int)
for n,I0,L in rows: d[(I0,L)]+=1
print("n graphs",len(rows),"capped(unbounded?)",capped,"L>|Ind0|-1 violations",viol)
print("max L by |Ind0|:",{i:max(L for n,I,L in rows if I==i) for i in sorted({r[1] for r in rows})})
print("max L by n:",{i:max(L for n,I,L in rows if n==i) for i in sorted({r[0] for r in rows})})

# ---- 2.
def height(E,N):
    R=reach(E,N); memo={}
    adj={n:[b for a,b in E if a==n] for n in N}
    def h(x):
        if x in memo: return memo[x]
        memo[x]=0 if not adj[x] else 1+max(h(y) for y in adj[x]); return memo[x]
    return max(h(x) for x in N)
rng=random.Random(33); worst={}  # per n: max L-h0 and L-n0
data=[]
for restart in range(80):
    n=rng.randint(7,12); N=list(range(n))
    E={(a,b) for a in N for b in N if a<b and rng.random()<.25}
    cur=longest(E,N,0,9)
    for it in range(150):
        E2=set(E); a,b=sorted(rng.sample(N,2)); E2.symmetric_difference_update({(a,b)})
        s=longest(E2,N,0,9)
        if s>=cur: E,cur=E2,s
    data.append((n,height(E,N),len(ind(E,N)),cur))
for n,h,i,L in sorted(data,key=lambda r:-r[3])[:12]: print(f"n0={n} height0={h} |Ind0|={i} L={L}")
print("max L-height:",max(L-h for n,h,i,L in data),"| max L-n0:",max(L-n for n,h,i,L in data),"| capped(9):",sum(L>=9 for *_,L in data))

# ---- 3.
def walk(E,N,used,depth,stats):
    """DFS over all choices; used = set of former poles. record reuse events."""
    P=pairs(E,N); stats['nodes']+=1
    if depth>stats['maxd']: stats['maxd']=depth
    if used & set(ind(E,N)): stats['reentry_Ind']+=1
    for p,q in P:
        if p in used or q in used: stats['pole_reuse']+=1
        E2,N2,r=resolve(E,N,p,q)
        walk(E2,N2,used|{p,q},depth+1,stats)
rng=random.Random(44); tot={'nodes':0,'maxd':0,'reentry_Ind':0,'pole_reuse':0}; ng=0
for _ in range(1200):
    n=rng.randint(6,11); N=list(range(n))
    E={(a,b) for a in N for b in N if a<b and rng.random()<rng.choice([.2,.3,.4])}
    if not pairs(E,N): continue
    ng+=1; walk(E,N,frozenset(),0,tot)
print("graphs",ng,tot)
# also hill-climbed long-chain graphs
tot2={'nodes':0,'maxd':0,'reentry_Ind':0,'pole_reuse':0}
for restart in range(25):
    n=rng.randint(9,12); N=list(range(n))
    E={(a,b) for a in N for b in N if a<b and rng.random()<.25}; cur=longest(E,N,0,8)
    for it in range(120):
        E2=set(E); a,b=sorted(rng.sample(N,2)); E2.symmetric_difference_update({(a,b)})
        s=longest(E2,N,0,8)
        if s>=cur: E,cur=E2,s
    walk(E,N,frozenset(),0,tot2)
print("long-chain graphs",tot2)

# ---- 4.
def oldpairs(E,N,V0):
    R=reach(E,N); return sum(len(R[u]&V0) for u in V0)
rng=random.Random(44)
def climb():
    n=rng.randint(9,12); N=list(range(n))
    E={(a,b) for a in N for b in N if a<b and rng.random()<.25}; cur=longest(E,N,0,8)
    for it in range(120):
        E2=set(E); a,b=sorted(rng.sample(N,2)); E2.symmetric_difference_update({(a,b)})
        s=longest(E2,N,0,8)
        if s>=cur: E,cur=E2,s
    return E,N,cur
stats={'steps':0,'old_increase':0,'old_same_poles_new':0,'old_same_poles_old':0,'decrease':0}
def walk(E,N,V0):
    for p,q in pairs(E,N):
        before=oldpairs(E,N,V0)
        E2,N2,r=resolve(E,N,p,q); after=oldpairs(E2,N2,V0)
        stats['steps']+=1
        if after>before: stats['old_increase']+=1
        elif after<before: stats['decrease']+=1
        else:
            if p in V0 and q in V0: stats['old_same_poles_old']+=1
            else: stats['old_same_poles_new']+=1
        walk(E2,N2,V0)
for _ in range(20):
    E,N,L=climb(); walk(E,N,set(N))
print(stats)
