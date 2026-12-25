"""«Идеальность» графа: число достижимых пар f на вершину, на ребро, на вершину и ребро.
1. Один шаг разрешения на случайных DAG.
2. Цепочки до 12 шагов на DAG и на графах с циклами.
3. Локальная f/V по компоненте полюсов и присоединённая цепь."""
import random
from graphcore import reach, pairs, resolve

# ---- 1.
def npairs(E,N): return sum(len(s) for s in reach(E,N).values())
def ideality(E,N,kind):
    f=npairs(E,N)                      # "функция": число объяснительных достижимостей
    if kind=="f/(V+E)": return f/(len(N)+len(E))
    if kind=="f/E": return f/max(1,len(E))
    if kind=="f/V": return f/len(N)
rng=random.Random(77); res={k:[0,0,0] for k in ("f/(V+E)","f/E","f/V")}; tot=0
for _ in range(40000):
    n=rng.randint(6,11); N=list(range(n))
    E={(a,b) for a in N for b in N if a<b and rng.random()<rng.choice([.2,.3,.4])}
    P=pairs(E,N)
    if not P: continue
    p,q=rng.choice(P); E2,N2,r=resolve(E,N,p,q); tot+=1
    for k in res:
        a,b=ideality(E,N,k),ideality(E2,N2,k)
        res[k][0 if b>a+1e-12 else 1 if abs(b-a)<=1e-12 else 2]+=1
print("шагов",tot); 
for k,v in res.items(): print(k,"рост/равно/падение:",v)

# ---- 2.
def fv(E,N): return sum(len(s) for s in reach(E,N).values())/len(N)
rng=random.Random(101)
for cyc in (False,True):
    steps=bad=0; worst=None
    for _ in range(6000):
        n=rng.randint(6,12); N=list(range(n))
        E={(a,b) for a in N for b in N if a!=b and (cyc or a<b) and rng.random()<rng.choice([.1,.15,.25])*(0.7 if cyc else 1.4)}
        for _s in range(12):
            P=pairs(E,N)
            if not P: break
            p,q=rng.choice(P); a=fv(E,N); E,N,_=resolve(E,N,p,q); b=fv(E,N); steps+=1
            if b<=a+1e-12: bad+=1; worst=worst or (a,b)
    print("циклы" if cyc else "DAG","шагов",steps,"нарушений f/V:",bad,worst)

# ---- 3.
def comp(E,N,x):
    adj={n:set() for n in N}
    for a,b in E: adj[a].add(b); adj[b].add(a)
    seen={x}; st=[x]
    while st:
        y=st.pop()
        for z in adj[y]:
            if z not in seen: seen.add(z); st.append(z)
    return seen
def fvc(E,N,x):
    C=comp(E,N,x); R=reach(E,N); return sum(len(R[u]) for u in C)/len(C)
rng=random.Random(5); steps=bad=0; ex=None
for _ in range(20000):
    n=rng.randint(6,13); N=list(range(n))
    E={(a,b) for a in N for b in N if a<b and rng.random()<rng.choice([.12,.2,.3])}
    for _s in range(8):
        P=pairs(E,N)
        if not P: break
        p,q=rng.choice(P); a=fvc(E,N,p); E,N,_r=resolve(E,N,p,q); b=fvc(E,N,p); steps+=1
        if b<=a+1e-12: bad+=1; ex=ex or (a,b)
print("локальная f/V (компонента полюсов): шагов",steps,"нарушений",bad,ex)
# адверсарно: цепь, ПРИСОЕДИНЁННАЯ к гаджету (общий корень), чтобы компонента была большой
G={(0,2),(1,3),(2,4),(2,6),(3,5),(3,6)}
for L in (10,20,40):
    N=list(range(7+L)); E=set(G)
    for i in range(L):
        if i>0: E.add((7+i-1,7+i))
    E.add((7,0))              # цепь -> u : цепь становится предком гаджета
    P=pairs(E,N); p,q=P[0]; a=fvc(E,N,p); E2,N2,_=resolve(E,N,p,q); b=fvc(E2,N2,p)
    print("присоединённая цепь",L,f"{a:.3f}->{b:.3f}","рост" if b>a+1e-12 else "ПАДЕНИЕ")
