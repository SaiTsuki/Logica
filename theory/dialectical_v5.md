# Toward a Formal Schema for Dialectical Transitions  
**Revised Core: Sections 2–3**  
*Working draft — not for citation*

---

## Table of Contents
- [Prefatory Note on Scope](#prefatory-note-on-scope)
- [1. Formal Core](#1-formal-core)
  - [1.1 Signature](#11-signature)
  - [1.2 Explanatory Reach](#12-explanatory-reach)
  - [1.3 Conservative Extension](#13-conservative-extension)
  - [1.4 Structural Necessity of Conflict](#14-structural-necessity-of-conflict)
  - [1.5 Admissible Dialectical Transitions](#15-admissible-dialectical-transitions)
  - [1.6 Resolution of Conflict](#16-resolution-of-conflict)
- [2. Axioms](#2-axioms)
  - [2.1 Axioms on admissible transitions](#21-axioms-on-admissible-transitions)
  - [2.2 Axioms on resolution](#22-axioms-on-resolution)
  - [2.3 Postulates on the dialectical process](#23-postulates-on-the-dialectical-process)
  - [2.4 Summary](#24-summary)
  - [2.5 Open problems inherited and new](#25-open-problems-inherited-and-new)

---

## Prefatory Note on Scope

This document presents a revised and self-contained reconstruction of Sections 2 and 3
of the working paper *Toward a Formal System of Dialectical Generation* (v. 3).
The revision incorporates the following principal changes relative to v. 3:

1. The *structural necessity* predicate $\Nec_T$ is strengthened by adding a
   semantic component $\Nec^{\mathrm{sem}}$ and by grounding the structural component
   $\Nec^{\mathrm{str}}$ in a representation-invariant notion of conservative extension.
2. The *generation operator* $\oplus$ is replaced by a *relation of admissible dialectical transitions* $\Rightarrow$, eliminating spurious determinism.
3. A new predicate $\Res_{p,q}(T,T')$ (*resolution*) is introduced, separating the question of whether a transition is admissible from the question of whether it successfully resolves the conflict that triggered it.
4. The Marxian continuity postulate (formerly A8) is restated in terms of $\Res$.
5. The Hegelian postulate (A0) is retained as a removable optional strengthening.

The overall claim of the paper is correspondingly revised: the system provides a *formal schema for the structural conditions of admissible and resolving dialectical transitions between theory-structures*, not a constructive mechanism for generating novel concepts.

---

## 1. Formal Core

### 1.1 Signature

**Definition 1.1 (Theory-structure).** A *dialectical theory-structure* is a tuple
$$
T = (V,\, E,\, \bot,\, h,\, \ell,\, R_{\mathrm{exp}})
$$
where:
1. $V$ is a finite non-empty set of *nodes* (concepts, propositions, distinctions).
2. $E \subseteq V \times R \times V$ is a set of typed directed edges, where
   $R$ is a finite set of *edge-types*. A minimal $R$ includes
   $$
   \{\mathsf{supports},\; \mathsf{refines},\; \mathsf{restricts},\;
     \mathsf{negates},\; \mathsf{depends\_on},\; \mathsf{subsists\_in}\}.
   $$
3. $\bot \subseteq V \times V$ is a symmetric, irreflexive *conflict relation*: $p \mathbin{\bot} q \Rightarrow q \mathbin{\bot} p$ and $\neg(p \mathbin{\bot} p)$.
4. $h \subseteq V \times V \times V$ is the *immediate genesis relation*; $h(p,q,r)$ means $r$ is generated from the tension between $p$ and $q$. Symmetry: $h(p,q,r) \Rightarrow h(q,p,r)$. In the base theory $T$, $h$ is typically empty; it is populated in $T'$ after a transition.
5. $\ell : V \to \mathbb{N}$ is the *level map*.
6. $R_{\mathrm{exp}} \subseteq R$ is the designated set of *explanatory edge-types* — those edge-types that propagate explanatory support. In the minimal version, $R_{\mathrm{exp}} = \{\mathsf{supports},\, \mathsf{depends\_on}\}$.

**Remark.** Making $R_{\mathrm{exp}}$ an explicit component of the signature rather than a global parameter allows different theory-structures to employ different notions of explanatory propagation. All subsequent definitions that appeal to explanatory reach are parameterised by the $R_{\mathrm{exp}}$ of the theory-structure in question.

**Remark.** The conflict relation $\bot$ is a primitive. It need not coincide with logical negation; see Definition 1.5 for a typology of conflict modes. The genesis relation $h$ can be derived from the transition relation once the latter is defined (see Remark 1.3); it is retained as a primitive here for continuity with v. 3.

---

### 1.2 Explanatory Reach

The notion of *explanatory reach* is central to the revised definitions of both necessity and conservative extension. It is therefore introduced here as a first-class auxiliary concept.

**Definition 1.2 (Explanatory reach).** Let $T = (V, E, \bot, h, \ell, R_{\mathrm{exp}})$. Define the *explanatory subgraph* of $T$ as the directed graph
$$
\vec{G}^{\mathrm{exp}}_T \;=\; (V,\; E^{\mathrm{exp}}),
\quad\text{where}\quad
E^{\mathrm{exp}} = \{(u,v) \mid (u,\tau,v) \in E,\; \tau \in R_{\mathrm{exp}}\}.
$$
The *explanatory reach* of a node $v \in V$ in $T$ is
$$
\Exp_T(v) \;=\; \bigl\{\, u \in V \;\big|\;
\exists \text{ directed path } v \to u \text{ in } \vec{G}^{\mathrm{exp}}_T \bigr\}.
$$

**Remark.** Edge-types such as $\mathsf{restricts}$, $\mathsf{negates}$, and $\mathsf{subsists\_in}$ are deliberately excluded from $R^{\mathrm{exp}}$. Their role in the theory-structure is relational rather than explanatory: they constrain, negate, or record sublation, but do not propagate the kind of inferential support that constitutes explanatory dependence. Restricting $\Exp_T$ to $R^{\mathrm{exp}}$-paths prevents these relations from inflating or distorting explanatory reach.

---

### 1.3 Conservative Extension

The structural necessity criterion (Definition 1.5) requires that certain nodes remain articulation points not merely in the given graph $T$ but in any *conservative extension* of $T$. This subsection makes the notion of conservative extension precise.

**Definition 1.3 (Conservative extension).** A theory-structure $T^{+} = (V^+, E^+, \bot^+, h^+, \ell^+)$ is a *conservative extension* of $T$, written $T^+ \succeq_c T$, if:
1. $V \subseteq V^+$, $E \subseteq E^+$, $\bot \;\subseteq\; \bot^+$;
2. $\forall v \in V:\quad \Exp_{T^+}(v) \cap V \;=\; \Exp_T(v)$.

Condition (2) is the key constraint: adding new edges or nodes to obtain $T^+$ is permissible only if it does not create new explanatory paths *among the old nodes*. New edges may extend the reach of old nodes to new nodes in $V^+ \setminus V$, but they must not shortcut existing explanatory relations within $V$.

**Remark (Algorithmic characterisation).** Since $V$ is finite (Axiom 2.1), there exists a unique *maximal conservative extension* $T^{\max}$, obtained by adding to $E$ every directed edge $(u, \tau, v)$ with $u, v \in V$ and $\tau \in R^{\mathrm{exp}}$ that does not alter any $\Exp_T(w)$ for $w \in V$. By maximality, $\Nec^{\mathrm{str}}_T(p,q)$ holds if and only if $p$ and $q$ are directed articulation points in $T^{\max}$. This reduces the infinitary quantifier “in all conservative extensions” to a single check on the finite graph $T^{\max}$.

---

### 1.4 Structural Necessity of Conflict

**Definition 1.4 (Conflict types).** Let $p, q \in V$ with $p \mathbin{\bot} q$. The conflict is:

- **C1. Logical** — if $p$ and $q$ are connected by a $\mathsf{negates}$ edge or their truth-conditions are classically incompatible.
- **C2. Ontological** — if $p$ and $q$ assign incompatible structures to the same domain of objects.
- **C3. Functional** — if both nodes are required by the theory but impose structurally incompatible constraints on the theory-graph.
- **C4. Methodological** — if the conflict arises from incompatible methodological requirements (e.g. tractability vs. rigour).

**Definition 1.5 (Structural necessity).** Let $p, q \in V$ with $p \mathbin{\bot} q$. The conflict is *structurally necessary* in $T$, written $\Nec_T(p,q)$, if both components hold:

**Structural component** $\Nec^{\mathrm{str}}_T(p,q)$:
Let $D_{p,q} = \Exp_{T^{\max}}(p) \cup \Exp_{T^{\max}}(q)$ and let $\vec{G}^{\mathrm{exp}}_{T^{\max}}[D_{p,q}]$ denote the subgraph of $\vec{G}^{\mathrm{exp}}_{T^{\max}}$ induced by $D_{p,q}$. Then $p$ and $q$ are directed articulation points of $\vec{G}^{\mathrm{exp}}_{T^{\max}}[D_{p,q}]$, i.e. removing either strictly decreases the number of pairs $(u,v) \in D_{p,q}^2$ with $u \neq v$ between which a directed explanatory path exists.

**Semantic component** $\Nec^{\mathrm{sem}}_T(p,q)$:
$$
\Exp_T(p) \cap \Exp_T(q) \;\neq\; \emptyset,
\qquad
\Exp_T(p) \setminus \Exp_T(q) \;\neq\; \emptyset,
\qquad
\Exp_T(q) \setminus \Exp_T(p) \;\neq\; \emptyset.
$$

**Remark (Diagnostic function of $\Nec^{\mathrm{sem}}$).** The semantic component serves as a *representation audit*: if $\Nec^{\mathrm{sem}}_T(p,q)$ fails, this signals that the graph does not adequately represent the independent explanatory roles of $p$ and $q$, not that the conflict is absent. Both worked cases (Section 7) illustrate this: an initial coding of the Boltzmann case failed $\Nec^{\mathrm{sem}}$ and was corrected by explicitly representing the explanatory scope of phenomenological thermodynamics.

**Remark (Relation to prior definition).** In v. 3, $\Nec_T$ was defined purely via articulation points in the undirected auxiliary graph $G_T$. The revised definition differs in three respects:
1. the auxiliary graph is directed and restricted to explanatory edge-types;
2. articulation-point status is checked in $T^{\max}$ rather than $T$, removing dependence on the encoding density of $T$;
3. the semantic component is added, ensuring that structural indispensability is accompanied by genuine explanatory tension.

---

### 1.5 Admissible Dialectical Transitions

**Definition 1.6 (Admissible dialectical transition).** The *relation of admissible dialectical transitions* is
$$
{\Rightarrow} \;\subseteq\;
\bigl\{(T, p, q) \mid p \mathbin{\bot} q,\; \Nec_T(p,q)\bigr\} \times \mathcal{T},
$$
where $\mathcal{T}$ denotes the class of all theory-structures. We write $T \xRightarrow{(p,q)} T'$ for $(T,p,q,T') \in {\Rightarrow}$.

A transition $T \xRightarrow{(p,q)} T'$ is admissible only if $T' = (V', E', \bot', h', \ell')$ satisfies:
1. **Novelty**: there exists $r \in V' \setminus V$;
2. **Historical preservation**: $p, q \in V'$;
3. **Structural change**: $T' \not\cong T$.

**Remark (From operator to relation).** In v. 3, generation was modelled as a partial function $\oplus : \{(T,p,q)\} \rightharpoonup \mathcal{T}$. The present relation replaces this in two respects. First, the same conflict $(p,q)$ may admit multiple non-isomorphic resolutions $T'_1, T'_2, \ldots$, corresponding to historically distinct conceptual developments. Second, the system no longer claims to produce or compute the generated theory; it provides structural conditions that a candidate $T'$ must satisfy in order to count as a genuine dialectical development of $T$.

**Remark (Status of $h$).** Given an admissible transition $T \xRightarrow{(p,q)} T'$ with generated node $r \in V' \setminus V$, the genesis relation can be defined derivatively:
$$
h'(p,q,r) \;\Leftrightarrow\; T \xRightarrow{(p,q)} T' \;\text{ and }\; r \in V' \setminus V.
$$
The genesis relation is thus a record of the transition, not an independent primitive.

---

### 1.6 Resolution of Conflict

Not every admissible transition resolves the conflict that triggered it. A transition may merely shift, restate, or defer the conflict. The following predicate captures the stronger notion of *resolution*.

**Definition 1.7 (Resolution).** Let $T \xRightarrow{(p,q)} T'$. We say that the transition *resolves* the conflict $(p,q)$, written $\Res_{p,q}(T,T')$, if there exists a node $r \in V' \setminus V$ such that the following two conditions hold:

1. **Topological resolution.**
   $$
   \neg\,\Nec^{\mathrm{str}}_{T'}(p,q),
   $$
   i.e. $p$ and $q$ are no longer directed articulation points in $\vec{G}^{\mathrm{exp}}_{T'^{\,\max}}[D'_{p,q}]$, where $D'_{p,q} = \Exp_{T'}(p) \cup \Exp_{T'}(q)$. Paths that previously required routing through $p$ or $q$ can now be re-routed through $r$.

2. **Explanatory subsumption.**
   $$
   \Exp_{T'}(r) \;\supseteq\;
   \bigl(\Exp_T(p) \cup \Exp_T(q)\bigr) \setminus \{p,\, q\}.
   $$
   The generated node $r$ covers the full prior explanatory burden of both $p$ and $q$ within the old vocabulary.

Depending on the relationship between $r$ and the prior poles $p, q$, resolutions are classified into three types.

- **Type I — Generative resolution.** $\Res_{p,q}(T,T')$ holds and neither $(p,\mathsf{subsists\_in},r)$ nor $(q,\mathsf{subsists\_in},r)$ belongs to $E'$. The prior terms are *superseded*: $r$ displaces them without preserving them as internal moments. Their content is not carried forward in the structure of $r$.
  $$
  \Res\text{-I}_{p,q}(T,T') \;\stackrel{\mathrm{def}}{\iff}\;
  \Res_{p,q}(T,T') \;\wedge\; (p,\mathsf{subsists\_in},r)\notin E' \;\wedge\; (q,\mathsf{subsists\_in},r)\notin E'.
  $$

- **Type II — Sublative resolution (*Aufhebung*).** $\Res_{p,q}(T,T')$ holds and both $(p,\mathsf{subsists\_in},r) \in E'$ and $(q,\mathsf{subsists\_in},r) \in E'$. The prior terms are *sublated*: preserved as functional moments within $r$. This is the formal analogue of Hegelian *Aufhebung* and of determinate negation.
  $$
  \Res\text{-II}_{p,q}(T,T') \;\stackrel{\mathrm{def}}{\iff}\;
  \Res_{p,q}(T,T') \;\wedge\; (p,\mathsf{subsists\_in},r)\in E' \;\wedge\; (q,\mathsf{subsists\_in},r)\in E'.
  $$

- **Type III — Parametric resolution.** The conflict is resolved not by a higher-order concept but by introducing a new parameter dimension $d$ with values $d_1 \neq d_2$ such that $p$ and $q$ become compatible as restrictions:
  $$
  p\!\upharpoonright_{d=d_1} \quad\text{and}\quad q\!\upharpoonright_{d=d_2} \quad\text{are compatible in } T'.
  $$
  The generated object is a parametrised family rather than a single new node. Conditions (I) and (II) are satisfied by the parametrised family taken as a whole.

**Remark (Conflict persistence under resolution).** $\Res_{p,q}(T,T')$ does *not* require the deletion of the edge $p \mathbin{\bot} q$ from $\bot'$. The conflict relation may persist locally in $T'$ while losing its globally disruptive role — i.e. its articulation-point status within $D'_{p,q}$. This reflects the dialectical observation that resolved contradictions are often preserved as subordinate moments rather than erased.

**Remark (Asymmetry of Types I and II).** The two types record genuinely different epistemic verdicts about the prior pole $p$. Under Type I ($\varepsilon$-$\delta$ reconstruction of limits), $p$ in its original form was a productive but ultimately dispensable heuristic: infinitesimals were not needed, only a different ontology of the limit. Under Type II (Boltzmann statistical mechanics), $p$ was correctly posed: its content survives in $r$ as an explicit functional moment. The system distinguishes these outcomes structurally, through the presence or absence of $\mathsf{subsists\_in}$ edges, rather than through external historical commentary.

---

## 2. Axioms

The axioms below govern the transition relation $\Rightarrow$ and the resolution predicate $\Res$. They are grouped by function.

### 2.1 Axioms on admissible transitions

**Axiom 2.1 (Finiteness).**  
For every theory-structure $T$, the set $V$ is finite.

**Axiom 2.2 (Novelty).**  
If $T \xRightarrow{(p,q)} T'$, then there exists $r \in V' \setminus V$.

**Axiom 2.3 (Historical preservation).**  
If $T \xRightarrow{(p,q)} T'$, then $p, q \in V'$.

**Axiom 2.4 (Structural change).**  
If $T \xRightarrow{(p,q)} T'$, then $T' \not\cong T$.

**Axiom 2.5 (Necessity condition).**  
If $T \xRightarrow{(p,q)} T'$, then $\Nec_T(p,q)$.

**Axiom 2.6 (Partiality).**  
$\Rightarrow$ is not total on conflicts: there exist $T$ and $p \mathbin{\bot} q$ such that no $T'$ satisfies $T \xRightarrow{(p,q)} T'$. Not every contradiction is productive.

### 2.2 Axioms on resolution

**Axiom 2.7 (Functional preservation — optional strengthening).**  
If $T \xRightarrow{(p,q)} T'$ with generated node $r$, and if $\Res\text{-II}$ applies, then $(p, \mathsf{subsists\_in}, r) \in E'$ and $(q, \mathsf{subsists\_in}, r) \in E'$. This is the formal analogue of determinate negation.

**Remark.** Axiom 2.7 is not universally imposed. It holds for Type II transitions by definition; Types I and III are not required to satisfy it. Whether a given historical transition satisfies it is an empirical question about the worked case.

### 2.3 Postulates on the dialectical process

**Axiom 2.8 (Marxian continuity postulate).**  
For any $T$ and any $p, q \in V$ with $\Nec_T(p,q)$:
$$
\exists T' :\quad T \xRightarrow{(p,q)} T' \quad\text{and}\quad \Res_{p,q}(T,T').
$$

**Remark (Revised strength of A8).** In v. 3, the continuity postulate asserted only that $\oplus(T,p,q)$ is defined for every structurally necessary conflict, i.e. that some admissible $T'$ exists. The revised postulate is stronger: it asserts the existence of a *resolving* transition. The philosophical content is correspondingly more precise: it is not enough that some development occurs; the development must genuinely alter the structural status of the conflict. The postulate remains metaphysically substantive. It can be weakened to a conditional or modal form — “if sufficient conceptual resources are available…” — without affecting the core formal architecture.

**Axiom 2.9 (Hegelian postulate — distinguished, removable).**  
If $T \xRightarrow{(p,q)} T'$ and $\Res_{p,q}(T,T')$, then there exists $r \in V' \setminus V$ with $h'(p,q,r)$ and $\ell'(r) > \max(\ell'(p), \ell'(q))$.

**Remark (Status of A0).** Axiom 2.9 encodes the specifically Hegelian thesis that dialectical resolution is always accompanied by an elevation of conceptual level. It is marked as removable for two reasons. First, the level map $\ell$ is not yet operationalised (see open problem 1); without an independent criterion for level, A0 is not decidable on concrete examples. Second, Type I and Type III resolutions provide worked cases where level elevation is either absent or indeterminate, suggesting that A0 is a feature of a proper subclass of dialectical transitions rather than a universal law. Removing A0 yields a weaker *non-Hegelian generative system* retaining Axioms 2.1–2.8.

---

### 2.4 Summary

| Component            | Version 3                                         | Revised                                                     |
|----------------------|---------------------------------------------------|-------------------------------------------------------------|
| Theory-structure     | $(V,E,\bot,h,\ell)$                               | unchanged                                                   |
| Explanatory reach    | implicit / undefined                              | $\Exp_T(v)$ via $R^{\mathrm{exp}}$-paths                    |
| Conservative ext.    | absent                                            | Def. 1.3 via $\Exp_T$                                       |
| $\Nec_T$             | articulation pt. in $G_T$ (undirected)            | $\Nec^{\mathrm{str}} \wedge \Nec^{\mathrm{sem}}$ in $T^{\max}$ |
| Generation           | partial function $\oplus$                         | relation $\Rightarrow$                                      |
| Resolution           | absent                                            | $\Res_{p,q}(T,T')$, three subtypes                          |
| A8                   | $\exists$ admissible $T'$                         | $\exists$ *resolving* $T'$                                  |
| A0                   | part of core                                      | removable optional postulate                                |

---

### 2.5 Open problems inherited and new

The following problems from v. 3 remain open and are affected by the revision:

1. **Operationalisation of $\ell$.**  
   Until $\ell$ is given an independent criterion, A0 (Axiom 2.9) is not decidable on concrete cases. Candidate definitions include: depth from axiomatic nodes, explanatory compression ratio, or cardinality of subsumed prior concepts.

   A further candidate, motivated by the cybernetic tradition (Turchin's *metasystem transition*), defines $\ell$ via the type-theoretic order of $r$ relative to $p$ and $q$. The key observation is that a Type III resolution (Definition 1.7) already exhibits the relevant structure: the new parameter dimension $d$ makes $p$ and $q$ into *restrictions* of a parametrised family, i.e. $p$ and $q$ become instances of $r$ rather than independent nodes. One may therefore set
   $$
   \ell_{\mathrm{MST}}(r) \;=\; \max_{v \,\in\, \Exp_T(r) \cap V} \ell(v) \;+\; 1
   $$
   whenever there exists an edge $(r, \mathsf{restricts}, p)$ or $(r, \mathsf{restricts}, q)$ in $E'$, indicating that $p$ and $q$ are specialisations of $r$ along dimension $d$. Under $\ell_{\mathrm{MST}}$, Axiom 2.9 is satisfied for Type III transitions precisely when $r$ parametrises the conflict poles rather than merely adjoining a new node at the same conceptual order.

   **Remark.** This criterion is structurally grounded: it relies only on edges already present in $E'$ and avoids appeal to any external notion of “higher-order concept”. Its limitation is equally structural: since $\mathsf{restricts} \notin R_{\mathrm{exp}}$ (Remark of §1.2), the elevation certified by $\ell_{\mathrm{MST}}$ is invisible to the explanatory subgraph $\vec{G}^{\mathrm{exp}}_{T'}$. The metasystem criterion therefore applies selectively to Type III transitions and is silent on Types I and II, where no $\mathsf{restricts}$-based parametrisation is introduced. Whether a unified metric covering all three resolution types can be constructed remains open.

2. **Finite characterisation of $\Nec^{\mathrm{str}}$.**  
   Remark (Algorithmic characterisation) reduces the infinitary condition to a check on $T^{\max}$, but a direct structural criterion on $T$ itself — without constructing $T^{\max}$ explicitly — would be preferable.

3. **Compositionality.**  
   If $T \xRightarrow{(p,q)} T'$ and $T'$ contains a new structurally necessary conflict $(p', q')$, what is the relation between $T \xRightarrow{(p,q)} T' \xRightarrow{(p',q')} T''$ and the original $T$? A composition law for resolving transitions would yield a formal analogue of dialectical sequence.

4. **Measure of dialectical progress.**  
   The preorder $T \preceq T''$ defined by reachability via resolving transitions raises the question of whether any quantity (structural tension, explanatory compression, conflict count) decreases monotonically along such sequences.

5. **Formalisation of $\Res\text{-III}$.**  
   Parametric resolution is currently described informally via restrictions $p\!\upharpoonright_{d=d_1}$. A precise treatment requires extending the signature to allow parametrised families of theory-structures, possibly via a fibred or sheaf-like construction over a parameter space $D$.

6. **Identity of theories through development.**  
   Two theory-structures at different stages of a dialectical sequence may be “about the same subject matter” without being isomorphic. A formal account is needed; candidates include injective graph morphisms and core-preservation conditions.