"""Один шаг и цепочки для двух вариантов разрешения:
«минимум» — только обход свидетелей полюсов и покрытие D0;
«основание» — то же плюс рёбра r -> p и r -> q.
E1 — после разрешения полюса перестают быть незаменимыми;
A0 — охват нового узла больше охвата каждого из полюсов."""
import random, collections
from graphcore import reach, ind, resolve, resolve_ground, pairs, longest

V={"min":resolve,"ground":resolve_ground}
def rand_graph(rng,cyc):
    n=rng.randint(5,11); N=list(range(n)); pr=rng.choice([.12,.2,.3])
    return {(a,b) for a in N for b in N if a!=b and (cyc or a<b) and rng.random()<pr*(0.6 if cyc else 1)},N
# ---- A. одиночный шаг: E1, рост Ind, A0 (l=|R|), r в Ind
rng=random.Random(2026)
for cyc in (False,True):
    print("== граф", "с циклами" if cyc else "DAG")
    for name,res in V.items():
        tot=e1=indgrow=a0=rind=0
        for _ in range(60000):
            E,N=rand_graph(rng,cyc); P=pairs(E,N)
            if not P: continue
            p,q=rng.choice(P); E2,N2,r=res(E,N,p,q); tot+=1
            I,I2=ind(E,N),ind(E2,N2); R2=reach(E2,N2)
            if p in I2 or q in I2: e1+=1
            if len(I2)>len(I): indgrow+=1
            if len(R2[r])>max(len(R2[p]),len(R2[q])): a0+=1
            if r in I2: rind+=1
        print(f"{name:6s} шагов={tot} E1-нарушений={e1} |Ind|выросло={indgrow} A0(|R|) выполнена={a0}/{tot} r∈Ind={rind}")
# ---- B. цепочки: максимум длины (полный перебор выборов) на одних и тех же стартах, повторное использование полюсов
print("== цепочки (DAG, полный перебор выборов, лимит 14)")
rng=random.Random(7); stats={k:{"L":[],"capped":0} for k in V}
for _ in range(500):
    E,N=rand_graph(rng,False)
    if not pairs(E,N): continue
    for k,res in V.items():
        L=longest(E,N,0); stats[k]["L"].append(L); stats[k]["capped"]+=(L>=14)
for k in V:
    c=collections.Counter(stats[k]["L"]); print(k,"макс L =",max(stats[k]["L"]),"лимит достигнут:",stats[k]["capped"],"распределение:",dict(sorted(c.items())))
