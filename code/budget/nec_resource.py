"""Необходимость относительно ресурсов (идеи: Гегель §§147-149 'круг условий'; Альтшуллер ВПР-лестница; v5 'все консервативные расширения').
Определение. Дан граф G, полюса p,q (оба в Ind(G), Nec^sem), метки областей scope(v) in {0,1,2}: 0 внутрисистемный, 1 внешняя среда, 2 надсистема.
Ресурсный уровень k разрешает ДОБАВЛЯТЬ рёбра только между вершинами с scope<=k (перепривязка существующих ресурсов, новых узлов нет).
 dissolve_cost(k) = минимальное число добавляемых рёбер E' (из разрешённых), после которых p,q не в Ind(G+E') (и граф остаётся ацикличным, если acyclic=True).
 nec_level(p,q) = минимальное k, при котором dissolve_cost(k) конечна; None = конфликт НЕ снимается перепривязкой ресурсов (нужен новый элемент: r).
 Nec_R(k): конфликт необходим относительно ресурсов уровня k, если dissolve_cost(k) не существует.
"""
from itertools import combinations
from core import reach, ind

def is_acyclic(E, N):
    R = reach(E, N); return all(u not in R[u] for u in N)

def dissolve_cost(E, N, p, q, scope, k, max_edges=3, acyclic=True):
    cand = [(a, b) for a in N for b in N if a != b and (a, b) not in E and scope[a] <= k and scope[b] <= k]
    for m in range(1, max_edges + 1):
        for add in combinations(cand, m):
            E2 = set(E) | set(add)
            if acyclic and not is_acyclic(E2, N): continue
            I2 = ind(E2, N)
            if p not in I2 and q not in I2: return m, add
    return None

def nec_level(E, N, p, q, scope, max_edges=3):
    for k in (0, 1, 2):
        r = dissolve_cost(E, N, p, q, scope, k, max_edges)
        if r: return k, r
    return None, None

def new_node_cost(E, N, p, q):
    """стоимость разрешения новым узлом r (минимальный Res из v5-экспериментов): 1 узел + |A| + |D| рёбер"""
    from core import W
    R = reach(E, N); D = (R[p] | R[q]) - {p, q}
    A = {a for a, b in W(E, N, p) | W(E, N, q)}
    return 1 + len(A) + len(D)
