"""Отрицательные контроли: какие конструкции разрешения не должны проходить.
check возвращает словарь флагов и три предиката перехода (слабый, сильный, усиленный);
cases — положительные контроли P1, P2, граница B1 и отрицательные N1–N11;
constructor_sweep — все DAG на 6 вершинах в фиксированном топологическом порядке.
Только стандартная библиотека.
"""
import itertools
from graphcore import reach, W, resolve

u, v, p, q, a, b, c = range(7)
BASE = {(u,p), (v,q), (p,a), (p,c), (q,b), (q,c)}


def without(E, N, removed):
    return {e for e in E if not (set(e) & removed)}, [x for x in N if x not in removed]


def check(E, N, H, M, r, conflict=True, worlds=({0}, {1}), allowed=None):
    R, S = reach(E, N), reach(H, M)
    wp, wq = W(E, N, p), W(E, N, q)
    hp, hq = W(H, M, p), W(H, M, q)
    D = (R[p] | R[q]) - {p,q}
    nec = (q not in R[p] and p not in R[q] and bool(R[p] & R[q])
           and bool(R[p]-R[q]) and bool(R[q]-R[p]) and bool(wp) and bool(wq))
    frame = r not in N and r in M and set(N) <= set(M)
    coverage = D <= S[r]
    weak = frame and coverage and not (hp and hq)
    strong = frame and coverage and not hp and not hq
    K, L = without(H, M, {p,q})
    Z = reach(K, L)
    joint_cover = D <= Z[r]
    mediated = all(r in Z[x] and y in Z[r] for x,y in wp | wq)
    causal = []
    for pole, witnesses in ((p,wp), (q,wq)):
        Kx, Lx = without(H, M, {pole,r})
        Zx = reach(Kx, Lx)
        causal.append(any(y not in Zx[x] for x,y in witnesses))
    preserved = all((R[x] & set(N)) <= S[x] for x in N)
    cert_conflict = bool(worlds[0]) and bool(worlds[1]) and not (worlds[0] & worlds[1])
    # allowed — заранее заданная таблица разрешений игрушечного окружения J.
    # None означает разрешение всех рёбер, НЕ независимую верификацию их смысла.
    valid_j = allowed is None or (H-E) <= allowed
    flags = dict(nec_W=bool(nec), conflict_label=conflict,
                 conflict_certificate=cert_conflict, frame=frame,
                 both_dispensable=not hp and not hq, coverage=coverage,
                 joint_coverage=joint_cover, mediated_witnesses=mediated,
                 attribution=all(causal), old_reach_preserved=preserved,
                 valid_J=valid_j)
    return dict(flags=flags, raw_weak=bool(weak), raw_strong=bool(strong),
                transition_weak=bool(nec and conflict and weak),
                transition_strong=bool(nec and conflict and strong),
                strengthened=all(flags.values()),
                W_before={'p': sorted(wp), 'q': sorted(wq)},
                W_after={'p': sorted(hp), 'q': sorted(hq)},
                new_old_pairs=sorted((x,y) for x in N for y in S[x]
                                     if y in N and y not in R[x]))


def cases():
    N = list(range(7)); E = BASE.copy(); r = 7; M = N+[r]
    H, _, _ = resolve(E,N,p,q)
    yield 'P1', 'Штатный общий посредник', E,N,H,M,r,{},True
    yield 'N1', 'Изолированное новое имя', E,N,E.copy(),M,r,{},False
    yield 'N2', 'Обёртка r→p,q', E,N,E|{(r,p),(r,q)},M,r,{},False
    yield 'N3', 'Обойдён только p', E,N,E|{(u,r),(r,a),(r,b),(r,c)},M,r,{},False
    bypass = {(u,a),(u,c),(v,b),(v,c)}
    yield 'N4', 'Обходы работают без r', E,N,E|bypass|{(r,a),(r,b),(r,c)},M,r,{},False
    redundant = {(u,q),(v,p),(p,b),(q,a),(r,p),(r,q)}
    yield 'N5', 'Полюса заменяют друг друга, вместе необходимы', E,N,E|redundant,M,r,{},False
    yield 'N6', 'Стирание частной функции b', E,N,H-{(r,b),(q,b)},M,r,{},False
    N9 = list(range(9)); E9 = E|{(7,8)}
    H9,M9,r9 = resolve(E9,N9,p,q)
    yield 'N7', 'Потеря внешнего обязательства 7→8', E9,N9,H9-{(7,8)},M9,r9,{},False
    disjoint = E-{(q,c)}; Hd,Md,rd = resolve(disjoint,N,p,q)
    yield 'N8', 'Нет общей области полюсов', disjoint,N,Hd,Md,rd,{},False
    yield 'N9', 'Нет метки конфликта', E,N,H,M,r,{'conflict':False},False
    yield 'N10', 'Ложно объявленная логическая несовместимость', E,N,H,M,r,{'worlds':({0,1},{1})},False
    # J задаётся независимо от проверки Res: единственное запрещённое ребро r→b.
    allowed = {(x,y) for x in M for y in M if x != y and (x,y) != (r,b)}
    yield 'N11', 'Запрещённое окружением ребро r→b', E,N,H,M,r,{'allowed':allowed},False
    # Второй положительный контроль имеет непрямое покрытие c и меньше рёбер.
    chain = {(u,p),(v,q),(p,a),(a,c),(q,b),(b,c)}
    Hc,Mc,rc = resolve(chain,N,p,q)
    yield 'P2', 'Непрямое покрытие общей функции', chain,N,Hc-{(rc,c)},Mc,rc,{},True
    yield 'B1', 'Граница: работающий r и резервные обходы', E,N,H|bypass,M,r,{},False


def constructor_sweep():
    # Все DAG на фиксированном топологическом порядке из 6 вершин.
    total = pairs = 0
    N = list(range(6)); possible = list(itertools.combinations(N,2))
    for mask in range(1 << len(possible)):
        E = {e for i,e in enumerate(possible) if mask & (1 << i)}
        total += 1
        R = reach(E,N)
        I = {x for x in N if W(E,N,x)}
        for x,y in itertools.combinations(sorted(I),2):
            if (y in R[x] or x in R[y] or not R[x]&R[y]
                    or not R[x]-R[y] or not R[y]-R[x]):
                continue
            # check использует фиксированные p=2,q=3: переименовываем пару.
            remaining = [z for z in N if z not in (x,y)]
            targets = [z for z in N if z not in (p,q)]
            rename = dict(zip(remaining, targets)); rename.update({x:p,y:q})
            F = {(rename[s],rename[t]) for s,t in E}
            H,M,r = resolve(F,N,p,q)
            result = check(F,N,H,M,r)
            assert result['strengthened'], (F,result)
            pairs += 1
    return dict(ordered_DAGs=total, necessary_pairs=pairs)


def main():
    results = []
    expected_accepts = {'transition_weak': {'P1','P2','B1','N3','N4','N5','N7','N10','N11'},
                        'transition_strong': {'P1','P2','B1','N4','N5','N7','N10','N11'}}
    for key,title,E,N,H,M,r,options,expected in cases():
        out = check(E,N,H,M,r,**options)
        assert out['strengthened'] == expected, (key,out)
        for predicate, accepted in expected_accepts.items():
            assert out[predicate] == (key in accepted), (key,predicate,out)
        results.append(dict(key=key,title=title,weak=out['transition_weak'],strong=out['transition_strong'],
                            strengthened=out['strengthened'],
                            failed=[k for k,val in out['flags'].items() if not val]))
    sweep = constructor_sweep()
    lines = ['# Отрицательные контроли — вычислительные результаты', '', '**VERIFIED-BY-CODE.**', '',
             '| Контроль | Слабый переход | W-переход | Усиленный | Причины отказа усиленного |',
             '|---|---|---|---|---|']
    for row in results:
        verdicts = ['да' if row[k] else 'нет' for k in ('weak','strong','strengthened')]
        failures = ', '.join(row['failed']) or '—'
        lines.append('| '+' | '.join([row['key']+' '+row['title'],*verdicts,failures])+' |')
    lines += ['', f'Перебор: {sweep["ordered_DAGs"]} DAG в фиксированном топологическом порядке; '
              f'{sweep["necessary_pairs"]} необходимых пар. Конструктор проходит усиленные '
              'структурные условия во всех случаях при разрешающем J.', '',
              'Слабый переход — адаптация отрицания конъюнкции v5 к глобальному W, '
              'а не буквальный Nec насыщенного v5. Сертификаты конфликта относятся '
              'только к игрушечным логическим конфликтам C1.']
    print('\n'.join(lines))

if __name__ == '__main__':
    main()
