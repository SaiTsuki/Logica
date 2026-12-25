"""Направленный гиперграф как набор хорновских правил: (frozenset(источники) -> цель). Достижимость = выводимость.
Бинарный граф кодирует дизъюнкцию входов (ИЛИ); гиперребро кодирует конъюнкцию (И):
цель выводима, только если есть все посылки."""
def derive(rules, facts, banned=frozenset()):
    known=set(facts)-set(banned); ch=True
    while ch:
        ch=False
        for S,t in rules:
            if t not in known and t not in banned and S<=known: known.add(t); ch=True
    return known

def indispensable(rules,nodes,facts,goal):
    """Узлы не из фактов, без которых цель перестаёт быть выводимой."""
    return {x for x in nodes if x not in facts and goal in derive(rules,facts) and goal not in derive(rules,facts,frozenset({x}))}

# Закон полноты: система S жизнеспособна, ТОЛЬКО если есть ВСЕ четыре части: двигатель, трансмиссия, орган, управление
facts={"dvig","trans","organ","upr"}
H=[(frozenset({"dvig","trans","organ","upr"}),"S")]
print("гиперграф (И): незаменимы =",sorted({x for x in facts if "S" in derive(H,facts) and "S" not in derive(H,facts,frozenset({x}))}))
# Бинарная кодировка тех же отношений: dvig->S, trans->S, organ->S, upr->S (читается как ИЛИ)
B=[(frozenset({a}),"S") for a in ("dvig","trans","organ","upr")]
print("бинарный граф (ИЛИ): незаменимы =",sorted({x for x in facts if "S" in derive(B,facts) and "S" not in derive(B,facts,frozenset({x}))}))
# Цепочка с узким местом в бинарной кодировке: a->p->b : p незаменим и там и там
C=[(frozenset({"a"}),"p"),(frozenset({"p"}),"b")]
print("цепочка: p незаменим:", "b" in derive(C,{"a"}) and "b" not in derive(C,{"a"},frozenset({"p"})))
# Гибрид: цель g выводится двумя независимыми способами: {a,b}->g ИЛИ {c}->g. Кто незаменим?
D=[(frozenset({"a","b"}),"g"),(frozenset({"c"}),"g")]
print("И/ИЛИ: незаменимы для g из {a,b,c}:",sorted({x for x in "abc" if "g" in derive(D,set("abc")) and "g" not in derive(D,set("abc"),frozenset({x}))}),"(пусто: ни один не узкое место по отдельности)")
