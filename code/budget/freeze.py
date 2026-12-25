"""Необходимость относительно запретов (замороженных узлов) и минимальное размораживание = «какое допущение нарушить».
Добавляемое ребро (x,y) допустимо, только если x и y НЕ заморожены. Граф остаётся ацикличным.
 necessary_given(F)  : нет допустимого набора из <=m рёбер, снимающего конфликт.
 min_unfreeze(F)     : минимальное число замороженных узлов, которые надо освободить, чтобы конфликт снялся (и сами рёбра)."""
from itertools import combinations
from core import reach, ind
from nec_resource import is_acyclic

def dissolves(E, N, p, q, frozen, m):
    free = [n for n in N if n not in frozen]
    cand = [(a, b) for a in free for b in free if a != b and (a, b) not in E]
    for k in range(1, m + 1):
        for add in combinations(cand, k):
            E2 = set(E) | set(add)
            if not is_acyclic(E2, N): continue
            I2 = ind(E2, N)
            if p not in I2 and q not in I2: return add
    return None

def necessary_given(E, N, p, q, frozen, m=3):
    return dissolves(E, N, p, q, frozen, m) is None

def min_unfreeze(E, N, p, q, frozen, m=3, max_u=4):
    fl = sorted(frozen)
    for u in range(0, max_u + 1):
        for U in combinations(fl, u):
            fr = set(frozen) - set(U)
            add = dissolves(E, N, p, q, fr, m)
            if add is not None: return set(U), add
    return None, None
