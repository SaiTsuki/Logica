"""Ядро вычислительных экспериментов: парные свидетели незаменимости и графовое разрешение.

Граф задан списком вершин N = [0, .., n-1] и множеством направленных рёбер E;
пара (a, b) читается как a -> b. Если не сказано иное, граф ациклический (DAG).

reach(E, N)   R[u] — вершины, достижимые из u, включая саму u.
W(E, N, x)    пары (a, b): b достижимо из a в исходном графе и недостижимо после удаления x.
              Каждая пара — путь, который держится только на x; это свидетель незаменимости x.
ind(E, N)     незаменимые вершины — те, у кого W непусто.
pairs(E, N)   пары (p, q) незаменимых вершин с независимыми и пересекающимися охватами
              (семантическая компонента необходимости формальной схемы, вычисленная на текущем графе).
"""


def reach(E,N):
    adj={n:[] for n in N}
    for a,b in E: adj[a].append(b)
    R={}
    for u in N:
        seen=set(); st=[u]
        while st:
            x=st.pop()
            for y in adj[x]:
                if y not in seen: seen.add(y); st.append(y)
        R[u]=seen
    return R

def W(E,N,x):
    R=reach(E,N); N2=[n for n in N if n!=x]; E2={(a,b) for a,b in E if x not in(a,b)}
    R2=reach(E2,N2)
    return {(a,b) for a in N2 for b in R[a] if b!=x and b!=a and b not in R2[a]}

def ind(E,N): return {x for x in N if W(E,N,x)}

def wcount(E,N): return sum(len(W(E,N,x)) for x in N)

def resolve(E,N,p,q):
    """Графовое разрешение: новый узел r; рёбра a->r->b замыкают все свидетели p и q; r покрывает D0."""
    R=reach(E,N); D0=(R[p]|R[q])-{p,q}
    wit=W(E,N,p)|W(E,N,q)
    r=max(N)+1; E2=set(E)
    for a,b in wit:
        if a not in(p,q): E2.add((a,r))
        elif a in (p,q): pass
        if b not in(p,q): E2.add((r,b))
    for d in D0: E2.add((r,d))
    return E2,N+[r],r

def resolve_ground(E,N,p,q):
    """Вариант «основание»: то же, плюс r -> p и r -> q (новое не только обходит полюса, но и обосновывает их)."""
    E2,N2,r=resolve(E,N,p,q); return E2|{(r,p),(r,q)},N2,r

def sem(R,p,q):
    a,b=R[p],R[q]; return q not in a and p not in b and (a&b) and (a-b) and (b-a)

def pairs(E,N):
    I=sorted(ind(E,N)); R=reach(E,N)
    return [(p,q) for i,p in enumerate(I) for q in I[i+1:] if sem(R,p,q)]

def longest(E,N,d=0,cap=14,res=resolve):
    """Полный перебор выборов пар: длина самой длинной цепочки разрешений (не больше cap)."""
    if d>=cap: return d
    P=pairs(E,N)
    if not P: return d
    return max(longest(*res(E,N,p,q)[:2],d+1,cap,res) for p,q in P)
