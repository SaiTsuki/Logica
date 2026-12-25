"""v6 core: направленный гиперграф (И-условия), достижимость, незаменимость.
Узел-источник: никогда не голова правила. Правило = (frozenset(посылки), голова). Обычное ребро u->v = ({u}, v)."""
from itertools import combinations

def derive(rules, facts, banned=frozenset()):
    """Хорновская выводимость: что выводимо из facts, если узлы из banned удалены."""
    known = set(facts) - set(banned)
    changed = True
    while changed:
        changed = False
        for S, h in rules:
            if h in banned or h in known: continue
            if S <= known and not (S & set(banned)):
                known.add(h); changed = True
    return known

def sources(rules, nodes):
    heads = {h for _, h in rules}
    return {n for n in nodes if n not in heads}

def indispensable_global(rules, nodes):
    """x незаменим, если существует цель b, выводимая из источников, но не выводимая без x.
    (глобальное, целевое понятие; для графа-цепочки совпадает с обычным узким местом)"""
    F = sources(rules, nodes)
    full = derive(rules, F)
    res = {}
    for x in nodes:
        lost = (full - {x}) - derive(rules, F, banned=frozenset({x}))
        res[x] = lost
    return {x for x, l in res.items() if l}, res

def graph_rules(E):
    return [(frozenset({a}), b) for a, b in E]

# ---- обычные графовые функции (парные свидетели W, как в v5 + W_G) ----
def reach(E, N):
    adj = {n: [] for n in N}
    for a, b in E: adj[a].append(b)
    R = {}
    for u in N:
        seen = set(); st = [u]
        while st:
            x = st.pop()
            for y in adj[x]:
                if y not in seen: seen.add(y); st.append(y)
        R[u] = seen
    return R

def W(E, N, x):
    R = reach(E, N); N2 = [n for n in N if n != x]
    E2 = {(a, b) for a, b in E if x not in (a, b)}; R2 = reach(E2, N2)
    return {(a, b) for a in N2 for b in R[a] if b != x and b != a and b not in R2[a]}

def ind(E, N):
    return {x for x in N if W(E, N, x)}
