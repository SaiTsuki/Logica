"""Проверка структурной компоненты необходимости (Def. 1.5 формальной схемы) на всех графах без петель на 1..4 вершинах.

Def. 1.3 (замечание): T^max получается добавлением каждого объяснительного ребра (u, v), u, v из V,
которое не меняет ни одного охвата. Def. 1.5 (Nec^str): p и q — направленные точки сочленения
графа, порождённого доменом D = Exp(p) U Exp(q) в T^max, то есть удаление любой из них строго
уменьшает число пар (u, v) из D, u != v, соединённых направленным путём.

Для каждого (граф, p, q) считаются два прочтения:
  по букве: соединённые пары в D до удаления сравниваются с соединёнными парами в D после удаления x
      (пары, инцидентные x, просто исчезают). Вершина вне D не может быть точкой сочленения G[D].
  «узкое место»: сравниваются соединённые пары в D \\ {x} до и после удаления x (рёбра, инцидентные x,
      удалены). Здесь уменьшение означало бы, что x действительно держал пути между другими вершинами.

Оба прочтения считаются для двух соглашений об охвате: путь длины >= 1 и путь длины >= 0 (вершина
в собственном охвате). Перебор написан по определению, независимо от остального кода.
"""
import itertools

def reach_sets(n, edges, reflexive):
    adj = [[False] * n for _ in range(n)]
    for a, b in edges:
        adj[a][b] = True
    R = []
    for v in range(n):
        stack, seen = [v], {v}
        while stack:
            x = stack.pop()
            for y in range(n):
                if adj[x][y] and y not in seen:
                    seen.add(y)
                    stack.append(y)
        R.append(seen if reflexive else seen - {v})
    return R

def joined(R, D):
    return sum(1 for u in D for v in D if u != v and v in R[u])

def conservative_closure(n, edges):
    R = reach_sets(n, edges, False)
    E = set(edges)
    for u in range(n):
        for v in R[u]:
            if u != v:
                E.add((u, v))
    return E

def delete_vertex(edges, x):
    return [(a, b) for (a, b) in edges if a != x and b != x]

def count(n, reflexive):
    graphs = total = inside = by_letter = bottleneck = changed = 0
    for bits in itertools.product((0, 1), repeat=n * (n - 1)):
        graphs += 1
        edges = [(i, j) for i in range(n) for j in range(n)
                 if i != j and bits[i * (n - 1) + (j if j < i else j - 1)]]
        R0 = reach_sets(n, edges, reflexive)
        Emax = conservative_closure(n, edges)
        R1 = reach_sets(n, Emax, reflexive)
        if any(R0[v] != R1[v] for v in range(n)):
            changed += 1
        for p in range(n):
            for q in range(n):
                if p == q:
                    continue
                D = set(R1[p]) | set(R1[q])
                if not D:
                    continue
                total += 1
                if not (p in D and q in D):
                    continue  # вершина вне D точкой сочленения G[D] быть не может
                inside += 1
                letter = neck = True
                for x in (p, q):
                    Dx = D - {x}
                    after = reach_sets(n, delete_vertex(Emax, x), reflexive)
                    if joined(after, D) >= joined(R1, D):
                        letter = False
                    if joined(after, Dx) >= joined(R1, Dx):
                        neck = False
                by_letter += letter
                bottleneck += neck
    print(f"n={n}  графов={graphs}  пар (p,q) с непустым D={total}"
          f" | обе вершины в D={inside}"
          f" | Nec^str по букве={by_letter}, из них «узкое место»={bottleneck}"
          f" | замыкание меняло охват в {changed} графах")

def main():
    for reflexive in (False, True):
        print("== охват:", "путь длины >= 0 (вершина в собственном охвате)" if reflexive else "путь длины >= 1")
        for n in range(1, 5):
            count(n, reflexive)

if __name__ == "__main__":
    main()
