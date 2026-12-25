"""Аудит кодировок и графового разрешения.
exhaustive_checks: перебор всех графов без петель на 1–4 вершинах — независимая проверка reach/W,
  транзитивного замыкания и его свойства убивать незаменимость.
run_case: девять кодировок в трёх вариантах (разреженный, с опорами, насыщенный) и перебор
  консервативных обходов.
nonminimal_example: «минимальный» Res не минимален по включению добавленных рёбер.
"""
from graphcore import reach, W, ind, resolve
from cases import CASES

def closure(E, N):
    return {(a, b) for a, dest in reach(E, N).items() for b in dest}


def audit(E, N, p, q):
    R = reach(E, N)
    independent = q not in R[p] and p not in R[q]
    semantic = bool(R[p] & R[q]) and bool(R[p] - R[q]) and bool(R[q] - R[p])
    wp, wq = W(E, N, p), W(E, N, q)
    return dict(independent=independent, semantic=semantic,
                W_p=sorted(wp), W_q=sorted(wq),
                necessary=bool(independent and semantic and wp and wq))


def resolution_check(E, N, H, M, p, q, r):
    R, S = reach(E, N), reach(H, M)
    D = (R[p] | R[q]) - {p, q}
    missing = D - S[r]
    wp, wq = W(H, M, p), W(H, M, q)
    return dict(novel=r not in N, preserved=p in M and q in M,
                poles_dispensable=not wp and not wq,
                missing_burden=sorted(missing),
                res_graph=(r not in N and not wp and not wq and not missing),
                ind_after=sorted(ind(H, M)))


def reference_reach(E, N):
    # Независимая от DFS в exp.py проверка булевым Флойдом–Уоршеллом.
    R = {(a, b): (a, b) in E for a in N for b in N}
    for k in N:
        for a in N:
            for b in N:
                R[a, b] = R[a, b] or (R[a, k] and R[k, b])
    return {a: {b for b in N if R[a, b]} for a in N}


def exhaustive_checks():
    count = 0
    for n in range(1, 5):
        N = list(range(n))
        possible = [(a, b) for a in N for b in N if a != b]
        for mask in range(1 << len(possible)):
            E = {e for i, e in enumerate(possible) if mask & (1 << i)}
            R = reference_reach(E, N)
            assert reach(E, N) == R
            for x in N:
                M = [a for a in N if a != x]
                S = reference_reach({e for e in E if x not in e}, M)
                expected = {(a, b) for a in M for b in M
                            if a != b and b in R[a] and b not in S[a]}
                assert W(E, N, x) == expected
            C = closure(E, N)
            assert reach(C, N) == R
            assert not ind(C, N)
            count += 1
    return count


def run_case(case):
    names = list(case.labels)
    names.remove('r')
    names.sort()
    index = {name: i for i, name in enumerate(names)}
    p, q = index['p'], index['q']
    N = list(range(len(names)))
    sparse = {(index[a], index[b]) for a, b in case.edges}
    anchored = sparse | {(index['u'], p), (index['v'], q)}
    graphs = {'sparse': sparse, 'anchored': anchored, 'saturated': closure(anchored, N)}
    result = dict(key=case.key, title=case.title, source=case.source,
                  text_verdict=case.text_verdict, labels=case.labels,
                  assumption_status='CONJECTURE', assumption=case.assumption,
                  node_ids={str(i): name for name, i in index.items()}, variants={})
    for variant, E in graphs.items():
        before = audit(E, N, p, q)
        H, M, r = resolve(E, N, p, q)
        after = resolution_check(E, N, H, M, p, q, r)
        D = reach(E, N)[p] | reach(E, N)[q]
        # В этих DAG полюса отсутствуют даже в индуцированном домене D v5.
        assert p not in D and q not in D
        assert not ind(closure(E, N), N)
        assert after['res_graph']
        result['variants'][variant] = dict(
            edges=sorted(E), before=before, generated=after,
            added_edges=sorted(H-E), r_id=r,
            admissible_generated=before['necessary'] and after['res_graph'],
            old_reach_gains=sorted((a, b) for a in N for b in reach(H, M)[a]
                                  if b in N and b not in reach(E, N)[a]),
            poles_in_v5_domain=False)
    assert not result['variants']['sparse']['before']['necessary']
    assert result['variants']['anchored']['before']['necessary']
    assert not result['variants']['saturated']['before']['necessary']
    # Все подмножества четырёх транзитивных обходов вход→область.
    # Они не меняют достижимость ни одной старой вершины.
    base_R = reach(anchored, N)
    bypasses = sorted({(index['u'], d) for d in base_R[p]} |
                      {(index['v'], d) for d in base_R[q]})
    counts = {True: 0, False: 0}
    for mask in range(1 << len(bypasses)):
        B = anchored | {e for i, e in enumerate(bypasses) if mask & (1 << i)}
        assert reach(B, N) == base_R
        counts[audit(B, N, p, q)['necessary']] += 1
    result['conservative_bypass_sweep'] = dict(
        possible_edges=bypasses, accepted=counts[True], rejected=counts[False],
        total=1 << len(bypasses))
    if case.key == 'lake':
        r = max(N) + 1
        M = N + [r]
        # Кандидат N3 из рассказа, отдельно от искусственного Res:
        # исторический q остаётся, его действующие связи удалены;
        # r принимает лишь p-ветвь и не достигает b (прозрачности).
        H = {e for e in anchored if q not in e}
        H |= {(index['u'], r), (r, index['a']), (r, index['c'])}
        candidate = resolution_check(anchored, N, H, M, p, q, r)
        assert candidate['missing_burden'] == [index['b']]
        assert not candidate['res_graph']
        result['narrative_candidate'] = dict(edges=sorted(H), check=candidate,
                                            note='CONJECTURE: модель подавления q, не измеренные данные озера')
    return result


def nonminimal_example():
    # Те же исходные требования могут быть покрыты меньшим числом рёбер.
    N = list(range(7))
    u, v, p, q, a, b, c = N
    E = {(u,p), (v,q), (p,a), (a,c), (q,b), (b,c)}
    H, M, r = resolve(E, N, p, q)
    K = H - {(r,c)}
    assert audit(E, N, p, q)['necessary']
    assert resolution_check(E, N, K, M, p, q, r)['res_graph']
    return dict(edges=sorted(E), added=sorted(H-E), redundant_edge=[r,c],
                smaller_added=sorted(K-E))


def main():
    checks = exhaustive_checks()
    results = [run_case(c) for c in CASES]
    nonminimal_example()
    lines = ['# Аудит кодировок и графового разрешения — результаты вычислений', '',
             'VERIFIED-BY-CODE. Кодировки — CONJECTURE; данные не являются физической верификацией.', '',
             '| Кейс | Текст | Nec sparse | Nec anchored | Nec saturated | Res после генерации |',
             '|---|---|---|---|---|---|']
    for r in results:
        v = r['variants']
        values = ['да' if v[k]['before']['necessary'] else 'нет'
                  for k in ('sparse','anchored','saturated')]
        lines.append('| '+' | '.join([r['title'], r['text_verdict'], *values, 'да (все 3)'])+' |')
    lines += ['', 'Res при ложном Nec вычислен диагностически; допустимый переход этим не установлен.',
              f'Независимая проверка reach/W и насыщения: {checks} графов на 1–4 вершинах.',
              'Для озера искусственно сгенерированный Res проходит; предложенный в тексте кандидат N3 отвергнут: не покрыта прозрачность воды.',
              'Названный «минимальным» Res не минимален по включению добавленных рёбер: найдено удалимое r→c.', '']
    for r in results:
        s = r['conservative_bypass_sweep']
        lines += ['## '+r['title'], '',
                  'Источник: `'+r['source']+'`. Тип по тексту: '+r['text_verdict']+'.',
                  '**CONJECTURE (кодирование):** '+r['assumption'],
                  'Nec истинен в '+str(s['accepted'])+' случаях из '+str(s['total'])+' наборов консервативных обходов.', '']
    print('\n'.join(lines))

if __name__ == '__main__':
    main()
