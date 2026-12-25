# Dialectics of Nature

**A Formal Supplement to _Toward a Formal Schema for Dialectical Transitions_ (v. 5)**

_Working draft — not for citation_

---

**Abstract**

This document extends the formal schema of dialectical transitions developed in v. 5 from the domain of _theory-structures_ to the domain of _material system-structures_. The core operation is a systematic substitution of semantic/explanatory vocabulary by causal/dynamical/constraint vocabulary, embedded in a multi-level, non-equilibrium, environment-sensitive ontology of physical systems. We introduce the notion of a _material system-structure_ $S$, redefine explanatory reach as a triple of causal, constraint, and flow reach, replace the logical conflict relation by a typology of nine real incompatibilities, strengthen the necessity predicate with a dynamical component, add a condition of _dynamical realizability_ to admissible transitions, and extend the three resolution types to include spatial, temporal, and scale-separating subtypes. Negative outcomes (catastrophe, deferral, oscillation, suppression, fragmentation) are elevated to first-class statuses. All axioms of v. 5 are restated in the new signature, with three optional postulates governing level-elevation, environmental coupling, and the thermodynamic grounding of conflicts. The document closes with a canonical verification pipeline and a library of seven reference cases.

---

## Table of Contents

- [1. Prefatory Note on Scope](#1-prefatory-note-on-scope)
- [2. Material System-Structure](#2-material-system-structure)
  - [2.1 Signature](#21-signature)
- [3. Reach Functions](#3-reach-functions)
  - [3.1 Causal reach](#31-causal-reach)
  - [3.2 Constraint reach](#32-constraint-reach)
  - [3.3 Flow reach](#33-flow-reach)
  - [3.4 Multi-reach envelope](#34-multi-reach-envelope)
- [4. Conservative Extension of a System-Structure](#4-conservative-extension-of-a-system-structure)
- [5. Typology of Material Conflicts](#5-typology-of-material-conflicts)
- [6. Structural Necessity of Material Conflict](#6-structural-necessity-of-material-conflict)
  - [6.1 Definition](#61-definition)
  - [6.2 Representation audit](#62-representation-audit)
- [7. Admissible Natural Dialectical Transitions](#7-admissible-natural-dialectical-transitions)
  - [7.1 Definition](#71-definition)
  - [7.2 Types of novelty](#72-types-of-novelty)
- [8. Resolution of Material Conflict](#8-resolution-of-material-conflict)
  - [8.1 Definition](#81-definition)
  - [8.2 Three types of material resolution](#82-three-types-of-material-resolution)
- [9. Negative Outcomes](#9-negative-outcomes)
- [10. Operationalisation of the Level Map](#10-operationalisation-of-the-level-map)
- [11. Multi-Level Structure and Emergence](#11-multi-level-structure-and-emergence)
- [12. Environment and Non-Equilibrium Grounding](#12-environment-and-non-equilibrium-grounding)
  - [12.1 Environmental coupling](#121-environmental-coupling)
  - [12.2 Thermodynamic grounding](#122-thermodynamic-grounding)
- [13. Axioms](#13-axioms)
  - [13.1 Axioms on admissible transitions](#131-axioms-on-admissible-transitions)
  - [13.2 Axiom on resolution](#132-axiom-on-resolution)
  - [13.3 Postulates on the dialectical process](#133-postulates-on-the-dialectical-process)
- [14. Measure of Dialectical Progress](#14-measure-of-dialectical-progress)
- [15. Axiom Comparison Table](#15-axiom-comparison-table)
- [16. Canonical Verification Cases](#16-canonical-verification-cases)
- [17. Open Problems](#17-open-problems)
- [18. Summary](#18-summary)

---

## 1. Prefatory Note on Scope

The present document is a formal companion to v. 5 of _Toward a Formal Schema for Dialectical Transitions_. All definitions in v. 5 are assumed; this supplement does not repeat them but explicitly maps each component of the theory-structure signature $T = (V, E, \bot, h, \ell, R_{\exp})$ to its material analogue. Cross-references to v. 5 are indicated by **[v5: § n]**.

The guiding methodological principle is a **two-sided constraint**.

- **Avoid naive Hegelian cosmism.** Asserting that “nature thinks dialectically” without operational criteria produces no predictions and settles no disputes. Every concept introduced below must admit, at least in principle, empirical or mathematical instantiation.
- **Avoid reduction to existing dynamical theories.** Bifurcation theory, synergetics, viability theory, and non-equilibrium thermodynamics each capture important aspects of structural change in physical systems. The dialectical supplement adds one specific ingredient none of them provides alone: a formal account of _structurally necessary conflict_ and a typed classification of its _resolution_.

We therefore adopt the following working characterisation.

**Definition 1.1 (Dialectics of nature — informal).**  
_Dialectics of nature_ is a formal theory of material systems in which internally and structurally necessary tensions between incompatible but indispensable components or regimes can lead to the emergence of a new organisation that transforms the structural role of the original poles.

The precise content of every term in Definition 1.1 is supplied in the sections that follow.

---

## 2. Material System-Structure

### 2.1 Signature

We replace the theory-structure signature of **[v5: § 1.1]** by the following.

**Definition 2.1 (Material system-structure).**  
A _material system-structure_ is a tuple  
$$
S = (V,\, E,\, \bot,\, \Sigma,\, M,\, \Lambda,\, h,\, \ell,\,
     R_c,\, R_k,\, R_s,\, E_{\mathrm{env}},\, J)
$$
whose components are specified below.

**Definition 2.2 (Node set $V$).**  
$V$ is a finite non-empty set of _system nodes_. A node may represent any of the following: particles, clusters, or domains; fields or modes; chemical species; cells, organs, or populations; processes; functional subsystems; regimes; macrovariables; or patterns of organisation.

*Remark.* Unlike v. 5, a node need not denote a conceptual object. It may denote a process, a regime, a dynamical invariant, or a constraint.

**Definition 2.3 (Edge set $E$ and edge-type families).**  
$E \subseteq V \times R \times V$ is a set of typed directed edges. The set of edge-types $R$ is partitioned into three families:

1. **Causal/dynamical family** $R_c$:  
   $$
   R_c \supseteq \{\mathsf{drives},\; \mathsf{transforms},\; \mathsf{transports},\;
     \mathsf{activates},\; \mathsf{inhibits},\; \mathsf{couples\text{-}to},\;
     \mathsf{dissipates\text{-}into}\}.
   $$

2. **Constraint/compatibility family** $R_k$:  
   $$
   R_k \supseteq \{\mathsf{constrains},\; \mathsf{excludes},\; \mathsf{stabilises},\;
     \mathsf{destabilises},\; \mathsf{requires},\; \mathsf{competes\text{-}with}\}.
   $$

3. **Structural/emergent family** $R_s$:  
   $$
   R_s \supseteq \{\mathsf{composed\text{-}of},\; \mathsf{realises},\;
     \mathsf{subsists\text{-}in},\; \mathsf{coarse\text{-}grains\text{-}to},\;
     \mathsf{specialises},\; \mathsf{parametrises}\}.
   $$

**Definition 2.4 (Conflict relation $\bot$).**  
$\bot \subseteq V \times V$ is symmetric and irreflexive. In the material setting $p \bot q$ denotes a _real incompatibility_ between the regimes, requirements, tendencies, or constraints associated with nodes $p$ and $q$. A typology of conflict modes is given in Section 5.

**Definition 2.5 (State space $\Sigma$).**  
$\Sigma$ is the set of admissible microstates, macrostates, or trajectories of $S$. Distinguishing $\Sigma$ from $V$ allows us to separate the structural description from the dynamical one, and to discuss both static incompatibility and the actual paths along which it develops.

**Definition 2.6 (Dynamics $M$).**  
$$
M : \Sigma \times \Theta \longrightarrow \mathcal{P}(\Sigma)
$$
is the transition operator (deterministic flow, semi-group, stochastic kernel, or agent-based update rule), where $\Theta$ is a parameter space (time, external forcing, control variables). $M$ enables us to distinguish a static structural incompatibility from the _dynamically realised_ paths along which it is developed or resolved.

**Definition 2.7 (Coarse-graining family $\Lambda$).**  
$$
\Lambda = \{\lambda_i : \Sigma \to \Sigma_i\}_{i \in I}
$$
is a family of surjective maps (coarse-graining or projection maps) associating $S$ with a family of reduced descriptions at different scales or levels of observation. $\Lambda$ is required for the multi-level account of Section 11 and for the representation-invariance checks of Section 6.

**Definition 2.8 (Genesis relation $h$).**  
$h \subseteq V \times V \times V$ is the _immediate genesis relation_. In the material setting, $h(p, q, r)$ means: _a new organisational unit, regime, or variable $r$ arose as the result of the reorganisation of the tension between $p$ and $q$_. As in v. 5, $h$ is symmetric in its first two arguments and is typically empty in the base structure $S$; it is populated in $S'$ after a transition.

**Definition 2.9 (Level map $\ell$).**  
$\ell : V \to \mathbb{N}$ assigns each node an _organisational level_. In the material setting, level is not a purely conceptual order but a multi-factor quantity; its operationalisation is discussed in Section 10.

**Definition 2.10 (Environment and coupling).**  
$E_{\mathrm{env}}$ denotes the environment of $S$ and $J : \Sigma \times \Sigma^{\mathrm{env}} \to \mathbb{R}^k$ is the exchange-flux map (energy, matter, information). This component is absent from the theory-structure of v. 5; its role in dialectical transitions is discussed in Section 12.

---

## 3. Reach Functions

Explanatory reach $\operatorname{Exp}_T(v)$ of **[v5: § 1.2]** is replaced by three reach functions whose union constitutes the _multi-reach envelope_.

### 3.1 Causal reach

**Definition 3.1 (Causal reach).**  
Let $\vec{G}^{\mathrm{caus}}_S = (V, E^c)$ where $E^c = \{(u,v) \mid (u,\tau,v) \in E,\; \tau \in R_c\}$. The _causal reach_ of $v \in V$ is  
$$
\operatorname{CReach}_S(v) = \{u \in V \mid \exists \text{ directed path } v \to u \text{ in } \vec{G}^{\mathrm{caus}}_S\}.
$$

### 3.2 Constraint reach

**Definition 3.2 (Constraint reach).**  
Let $\vec{G}^{\mathrm{con}}_S = (V, E^k)$ where $E^k = \{(u,v) \mid (u,\tau,v) \in E,\; \tau \in R_k\}$. The _constraint reach_ of $v \in V$ is  
$$
\operatorname{KReach}_S(v) = \{u \in V \mid \exists \text{ directed path } v \to u \text{ in } \vec{G}^{\mathrm{con}}_S\}.
$$

### 3.3 Flow reach

**Definition 3.3 (Flow reach).**  
$\operatorname{FReach}_S(v)$ is the set of nodes to which $v$ is connected by directed paths of energy, matter, or information flux, as registered in the edge labels of $R_c$ that carry an explicit flow semantics (e.g. $\mathsf{transports}$, $\mathsf{dissipates\text{-}into}$).

### 3.4 Multi-reach envelope

**Definition 3.4 (Multi-reach envelope).**  
$$
\operatorname{Reach}_S(v) = \bigl(\operatorname{CReach}_S(v),\; \operatorname{KReach}_S(v),\; \operatorname{FReach}_S(v)\bigr).
$$

*Remark.* In v. 5 a single explanatory reach suffices because theory-structures carry a unified inferential-support relation. Material systems require three distinct reach dimensions: a mechanism may dominate causally without dominating as a constraint, or vice versa. Resolution of a conflict is assessed independently along each dimension.

---

## 4. Conservative Extension of a System-Structure

The v. 5 notion of conservative extension (**[v5: § 1.3]**) requires modification: adding a node to a theory-structure is a modelling operation, whereas a change in a material system is an _ontic_ event. Two regimes must be distinguished.

**Definition 4.1 (Conservative model extension).**  
$S^+ \succeq_c S$ (_conservative model extension_) if, for every $v \in V$ and for all three reach dimensions $X \in \{\mathrm{C}, \mathrm{K}, \mathrm{F}\}$:  
$$
X\!\operatorname{Reach}_{S^+}(v) \cap V = X\!\operatorname{Reach}_{S}(v).
$$
New nodes in $V^+ \setminus V$ may be causally or constraint-connected to old nodes, but must not create new effective dependencies _among_ old nodes at the chosen coarse-graining level.

**Definition 4.2 (Maximal conservative extension $S^{\max}$).**  
$S^{\max}$ is the unique maximal element of the class of all conservative model extensions of $S$. Its existence follows from the finiteness of $V$ (Axiom A1).

*Remark (Two modes of “adding a node”).* In the material setting, extending a model may mean (a) resolving a previously coarse-grained description — a _modelling move_ that falls under Definition 4.1 — or (b) the system itself undergoing a real structural change. Dialectical transitions (§ 7) are of type (b); they are not conservative extensions but _ontic transitions_. The distinction is critical: failing to make it conflates empirical discovery with structural development.

---

## 5. Typology of Material Conflicts

The four conflict modes of **[v5: § 1.4]** (logical, ontological, functional, methodological) are replaced by the following nine types, ordered from energetic to multi-level.

**Definition 5.1 (Material conflict types).**  
Let $p \bot q$ in $S$. The conflict is:

- **P1 (Energetic).** The system cannot simultaneously satisfy the energetic requirements of both $p$ and $q$: operating $p$ at its characteristic level draws power from the same budget as $q$.
- **P2 (Kinematic/Dynamic).** The required modes of motion or temporal evolution of $p$ and $q$ are mutually incompatible: the trajectory that realises $p$ forecloses the trajectory that realises $q$ in $\Sigma$.
- **P3 (Geometric/Topological).** The spatial organisation required for $p$ to function is incompatible with the spatial organisation required for $q$ within the same physical domain.
- **P4 (Thermodynamic).** $p$ and $q$ impose conflicting demands on the entropy budget, dissipation channels, or free-energy landscape: one drives the system toward a local order parameter while the other stabilises global dissipation.
- **P5 (Functional).** Both $p$ and $q$ are necessary for the maintenance of the system, but the constraints they respectively impose on shared degrees of freedom are incompatible.
- **P6 (Resource).** $p$ and $q$ require the same limited resource (substrate, signal molecule, carrier frequency, physical territory), and the supply cannot simultaneously satisfy both.
- **P7 (Temporal).** $p$ and $q$ operate on incompatible time scales, rhythms, or temporal windows: the activation of one regime necessarily interferes with the other’s characteristic period.
- **P8 (Multi-level).** The micro-dynamics required by $p$ and the macro-structure required by $q$ are mutually incompatible under the current organisation: the micro-to-macro map that sustains $q$ generates a back-constraint that prevents $p$, and vice versa.
- **P9 (Control/Regulatory).** $p$ and $q$ impose incompatible feedback or control signals on the same variable: one tends to upregulate while the other tends to downregulate, and the system cannot execute both regulatory programs simultaneously.

*Remark.* Types P1–P4 are _physical_ in the strict sense and admit quantitative formulation via energy budgets, kinematic constraints, geometric packings, and thermodynamic potentials respectively. Types P5–P9 require functional or regulatory vocabulary that is irreducible at the relevant level of description. A given empirical conflict typically belongs to several types simultaneously; the typology is a decomposition, not a partition.

---

## 6. Structural Necessity of Material Conflict

### 6.1 Definition

**Definition 6.1 (Structural necessity in $S$).**  
Let $p, q \in V$ with $p \bot q$. The conflict is _structurally necessary_ in $S$, written $\operatorname{Nec}_S(p,q)$, if both of the following components hold.

**Structural component** $\operatorname{Nec}^{\mathrm{str}}_S(p,q)$:  
Let  
$$
D_{p,q} = \operatorname{CReach}_{S^{\max}}(p) \cup \operatorname{CReach}_{S^{\max}}(q)
        \cup \operatorname{KReach}_{S^{\max}}(p) \cup \operatorname{KReach}_{S^{\max}}(q),
$$
and let $G[\![D_{p,q}]\!]$ denote the induced subgraph of $\vec{G}^{\mathrm{caus}}_{S^{\max}} \cup \vec{G}^{\mathrm{con}}_{S^{\max}}$ on $D_{p,q}$. Then $p$ and $q$ are _directed bottleneck nodes_ of $G[\![D_{p,q}]\!]$: removing either strictly decreases the number of ordered pairs $(u,v) \in D_{p,q}^2$ connected by a directed causal-or-constraint path.

**Dynamical component** $\operatorname{Nec}^{\mathrm{dyn}}_S(p,q)$:

$$
\begin{aligned}
\operatorname{CReach}_S(p) \cap \operatorname{CReach}_S(q) &\neq \varnothing, \\
\operatorname{CReach}_S(p) \setminus \operatorname{CReach}_S(q) &\neq \varnothing, \\
\operatorname{CReach}_S(q) \setminus \operatorname{CReach}_S(p) &\neq \varnothing.
\end{aligned}
$$

These conditions assert that $p$ and $q$ exert overlapping but non-identical causal influence; the conflict is thus genuinely productive rather than a duplication of roles. Moreover, the conflict must be _empirically manifest_: it generates detectable dynamical cost in $M$ (e.g. increased energy expenditure, decreased trajectory stability, oscillatory frustration, or reduced viable domain in $\Sigma$).

### 6.2 Representation audit

*Remark (Representation audit).* If $\operatorname{Nec}^{\mathrm{dyn}}_S(p,q)$ fails, this signals not the absence of conflict but an inadequate model of the system: the independent causal/constraint roles of $p$ and $q$ have not been encoded in the graph. The appropriate response is to refine the system-structure, not to conclude that the conflict is absent. This parallels the semantic audit of **[v5, Remark 1.5]**.

*Remark (Invariance under coarse-graining).* A conflict $p \bot q$ that satisfies $\operatorname{Nec}_S(p,q)$ at one level of $\Lambda$ may fail to satisfy it at a coarser level. A conflict is _robustly necessary_ if $\operatorname{Nec}_{S_i}(p_i, q_i)$ holds for the projections $p_i = \lambda_i(p)$, $q_i = \lambda_i(q)$ at every level $\lambda_i \in \Lambda$ at which the distinction $p/q$ remains meaningful. This invariance property is essential for distinguishing real structural conflict from description artefact.

---

## 7. Admissible Natural Dialectical Transitions

### 7.1 Definition

**Definition 7.1 (Admissible natural dialectical transition).**  
The relation of _admissible natural dialectical transitions_ is  
$$
{\Rightarrow}_{\mathrm{nat}} \subseteq \bigl\{(S,p,q) \mid p \bot q,\; \operatorname{Nec}_S(p,q)\bigr\} \times \mathcal{T},
$$
where $\mathcal{T}$ is the class of all material system-structures. We write $S \xRightarrow{(p,q)}_{\mathrm{nat}} S'$ for $(S,p,q,S') \in {\Rightarrow}_{\mathrm{nat}}$.

A transition $S \xRightarrow{(p,q)}_{\mathrm{nat}} S'$ is admissible only if $S' = (V',E',\bot',\Sigma',M',\Lambda',h',\ell')$ satisfies:

1. **Novelty.** There exists $r \in V' \setminus V$.
2. **Historical preservation.** $p, q \in V'$.
3. **Structural change.** $S' \not\cong S$.
4. **Dynamical realizability.** There exists a trajectory $\sigma : [0,T] \to \Sigma \cup \Sigma'$, consistent with $M$ and external forcing in $\Theta$, along which the transition from the organisation of $S$ to that of $S'$ is achieved. Realizability may proceed via:
   - bifurcation (parameter crossing a critical value),
   - threshold (finite perturbation in $\Sigma$),
   - fluctuation-and-stabilisation (stochastic pathway with positive probability under $M$), or
   - incremental accumulation of structural tension followed by sudden reorganisation (“slow build, fast switch”).

   A transition that is logically possible but dynamically unreachable within the actual constraints of $M$ does not qualify.

*Remark (Comparison with v. 5).* The first three conditions mirror **[v5, Def. 1.6]**. Condition 4 is new and has no analogue in the theory-structural setting: theory-structures do not have dynamics, and any logically consistent successor is reachable by revision. Material systems are subject to equations of motion, energy barriers, and kinematic constraints; condition 4 enforces this.

### 7.2 Types of novelty

In v. 5 the new node $r$ is simply a new concept. In the material setting, the new node $r \in V' \setminus V$ may be any of the following:

1. A new dynamical regime (e.g. convection cells emerging from a quiescent fluid).
2. A new effective degree of freedom (an order parameter that did not exist before the transition).
3. A new stable pattern of organisation (spatial or temporal).
4. A new subsystem of control (a regulatory circuit).
5. A new level of organisation (§ 10).
6. A new channel of dissipation.
7. A new interface between scales (a coupling between micro-dynamics and macro-structure).
8. A new symmetry breaking or new invariant manifold.

---

## 8. Resolution of Material Conflict

### 8.1 Definition

**Definition 8.1 (Resolution in a material system).**  
Let $S \xRightarrow{(p,q)}_{\mathrm{nat}} S'$. We say that the transition _resolves_ the conflict $(p,q)$, written $\operatorname{Res}_{p,q}(S,S')$, if there exists a node $r \in V' \setminus V$ such that:

**(I) Structural–topological resolution.**  
$p$ and $q$ are no longer directed bottleneck nodes in $G[\![D'_{p,q}]\!]$ (computed in ${S'}^{\max}$):  
$$
\neg\,\operatorname{Nec}^{\mathrm{str}}_{S'}(p,q).
$$
Causal, constraint, and flow routes that previously required routing through $p$ or $q$ can now be re-routed through $r$ or redistributed across the new organisation.

**(II) Functional–dynamical subsumption.**  
$r$ assumes a substantial portion of the causal-and-constraint burden previously borne by $p$ and $q$:
$$
\operatorname{CReach}_{S'}(r) \supseteq \bigl(\operatorname{CReach}_S(p) \cup \operatorname{CReach}_S(q)\bigr) \setminus \{p,q\},
$$
and analogously for $\operatorname{KReach}$.

**(III) Viability/stability gain.**  
At least one of the following holds in $S'$ relative to $S$:
- the viable domain $\{\sigma \in \Sigma' \mid M'(\sigma,\theta) \neq \varnothing\}$ is strictly larger,
- the frequency or severity of destructive regime transitions is reduced,
- the constraint frustration $\Phi(S) = |\{(p,q) \mid p \bot q,\; \operatorname{Nec}_S(p,q)\}|$ satisfies $\Phi(S') < \Phi(S)$.

*Remark.* Condition III has no direct analogue in v. 5 and is specific to the material setting. It prevents “paper resolutions” in which a new node $r$ satisfies conditions I and II formally while leaving the system no more stable or viable than before.

### 8.2 Three types of material resolution

**Definition 8.2 (Type I — eliminative/generative resolution).**  
$\operatorname{Res\text{-}I}_{p,q}(S,S')$ holds iff $\operatorname{Res}_{p,q}(S,S')$ and neither $(p, \mathsf{subsists\text{-}in}, r) \in E'$ nor $(q, \mathsf{subsists\text{-}in}, r) \in E'$. The prior regimes are superseded: $r$ reorganises the system without preserving $p$ and $q$ as internal functional moments.

**Definition 8.3 (Type II — sublative resolution (_Aufhebung_)).**  
$\operatorname{Res\text{-}II}_{p,q}(S,S')$ holds iff $\operatorname{Res}_{p,q}(S,S')$ and both $(p, \mathsf{subsists\text{-}in}, r) \in E'$ and $(q, \mathsf{subsists\text{-}in}, r) \in E'$. The prior poles are _preserved as functional moments_ within the new organisation. This is the material analogue of Hegelian _Aufhebung_: the conflict is simultaneously cancelled, preserved, and elevated.

**Definition 8.4 (Type III — parametric/differentiating resolution).**  
$\operatorname{Res\text{-}III}_{p,q}(S,S')$ holds iff $\operatorname{Res}_{p,q}(S,S')$ and the conflict is resolved not through a higher-order node but by the introduction of a separation parameter $d$ with values $d_1 \neq d_2$, such that  
$$
p\!\upharpoonright_{d=d_1} \;\text{ and }\; q\!\upharpoonright_{d=d_2} \;\text{ are compatible in } S'.
$$
The generated object is a parametrised family; conditions (I) and (II) of Definition 8.1 are satisfied by the family as a whole. Type III subdivides into four subtypes:

- **IIIa.** _Spatial segregation._ $p$ and $q$ are resolved by spatial phase separation into distinct domains (e.g. lipid-bilayer compartmentalisation).
- **IIIb.** _Temporal alternation._ $p$ and $q$ are resolved by temporal scheduling across non-overlapping windows (e.g. circadian gating of incompatible metabolic programs).
- **IIIc.** _Scale separation._ $p$ operates at one scale and $q$ at another, with an interface node $r$ mediating their coupling (e.g. fast neural firing and slow synaptic plasticity mediated by calcium dynamics).
- **IIId.** _Control parametrisation._ $p$ and $q$ become compatible as the limiting cases of a shared control variable whose range is extended in $S'$ (e.g. allosteric regulation parametrising activating and inhibiting conformations of a single enzyme).

*Remark (Conflict persistence under resolution).* $\operatorname{Res}_{p,q}(S,S')$ does not require the deletion of the edge $p \bot q$ from $\bot'$. The local conflict may persist while losing its globally disruptive role. This mirrors **[v5, Remark 1.9]**.

---

## 9. Negative Outcomes

Not every admissible transition resolves its triggering conflict. Unlike v. 5, where partiality is mentioned only abstractly (Axiom 2.6), the material setting demands a full typology of non-resolving outcomes, since physical systems frequently fail to reorganise productively.

**Definition 9.1 (Non-resolving outcome types).**  
Let $S \xRightarrow{(p,q)}_{\mathrm{nat}} S'$ be admissible. If $\neg\,\operatorname{Res}_{p,q}(S,S')$, the outcome is classified as one of the following:

- **N1. Deferral.** The new organisation $S'$ temporarily reduces the cost of the conflict without satisfying condition (I) or (II) of Definition 8.1. The conflict is likely to re-emerge.
- **N2. Oscillation.** The system cycles between configurations dominated by $p$ and configurations dominated by $q$ without stabilising in a new regime.
- **N3. Catastrophe.** The conflict destroys the system: $\Sigma' = \varnothing$ or the viable domain collapses.
- **N4. Suppression.** One pole ($p$ or $q$) is deactivated by external forcing without being dissolved or incorporated; the structural tension remains latent and re-emerges when the forcing is removed.
- **N5. Fragmentation.** The system splits into two or more subsystems, each inheriting one pole, with no new integrating organisation.
- **N6. Metastable coexistence.** The conflict is maintained without resolution by a precarious balance of opposing forces. The system is stable in the short term but fragile to perturbation.

*Remark.* Outcome types N1–N6 make precise what it means to say that “not every contradiction is productive” (v. 5, Axiom 2.6). A formal dialectics of nature must account for all six outcomes, since physical and biological systems exhibit all of them. The absence of a full negative typology in prior formalisations is one of the chief sources of the charge that dialectical schemes merely relabel outcomes as they occur.

---

## 10. Operationalisation of the Level Map

The level map $\ell : V \to \mathbb{N}$ remains an open problem in v. 5 (**[v5, § 2.5, item 1]**). We propose a multi-factor criterion.

**Definition 10.1 (Multi-factor level).**  
$$
\ell(r) = f\bigl(I_r,\, C_r,\, D_r,\, S_r,\, M_r\bigr),
$$
where:

- $I_r$ – _Integration degree._ The degree to which the components of $r$ form a causally closed loop that would not be maintained without $r$.
- $C_r$ – _Constraint closure._ The degree to which $r$ introduces a new closed constraint network over its components (i.e. a network whose maintenance requires no external support).
- $D_r$ – _Downward control._ The effective downward causal influence $r$ exerts on its component nodes.
- $S_r$ – _Scale elevation._ The ratio of the characteristic scale of $r$ to that of its components, measured in the relevant physical units.
- $M_r$ – _Metasystem order._ Following Turchin’s notion of metasystem transition: $M_r = \max_{v \in \operatorname{CReach}(r) \cap V} \ell(v) + 1$ whenever $r$ parametrises its predecessor nodes via $\mathsf{parametrises}$-edges in $R_s$.

We propose three independent operational criteria, any one of which suffices to certify a level increment.

**Definition 10.2 (Closure criterion).**  
$\ell(r) > \max(\ell(p),\ell(q))$ if $r$ introduces a new closed constraint loop over $p$ and $q$: the loop is self-sustaining and would dissolve without $r$.

**Definition 10.3 (Dynamical criterion).**  
$\ell(r) > \max(\ell(p),\ell(q))$ if the appearance of $r$ is accompanied by a new order parameter, a new time-scale separation, or a new attractor that does not reduce trivially to the attractors of the subsystem formed by $p$ and $q$ alone.

**Definition 10.4 (Metasystem criterion).**  
$\ell_{\mathrm{MST}}(r) = \max_{v \in \operatorname{CReach}_{S'}(r) \cap V} \ell(v) + 1$ whenever there exist edges $(r, \mathsf{parametrises}, p)$ and $(r, \mathsf{parametrises}, q)$ in $E'$. Under $\ell_{\mathrm{MST}}$, Postulate P2 is satisfied for Type III resolutions when $r$ parametrises both conflict poles.

*Remark.* As noted in **[v5, Remark 2.4]**, $\ell_{\mathrm{MST}}$ is grounded in $\mathsf{parametrises}$-edges which lie in $R_s$ rather than $R_c$ or $R_k$, and hence are invisible to the causal-constraint reach subgraph. The metasystem criterion is therefore selective for Type III and silent on Types I and II. A unified metric over all three types remains an open problem (see § 17).

---

## 11. Multi-Level Structure and Emergence

**Definition 11.1 (Level stack).**  
A _level stack_ for $S$ is a sequence  
$$
S_1 \;\stackrel{\lambda_{1\to 2}}{\longrightarrow}\; S_2 \;\stackrel{\lambda_{2\to 3}}{\longrightarrow}\; \cdots \;\stackrel{\lambda_{n-1\to n}}{\longrightarrow}\; S_n
$$
where each $\lambda_{i \to i+1} \in \Lambda$ is a surjective coarse-graining, $S_1$ is the finest description, and $S_n$ the coarsest.

**Definition 11.2 (Inter-level non-reducibility).**  
A node $r \in V'$ constitutes a _new level_ with respect to the level stack of $S$ if:

1. $r$ does not reduce trivially to any existing node under any $\lambda_i \in \Lambda$;
2. $r$ stably organises the ensemble of its component nodes and introduces effective downward constraints on them; and
3. the appearance of $r$ cannot be predicted from the dynamics $M$ of $S$ at the same coarse-graining level as $r$.

*Remark.* Condition 3 is the formal counterpart of the informal claim that “the whole is more than the sum of its parts.” It does not assert causal overdetermination; it asserts that the coarse-grained equations of motion of $S$ at the level of $r$ do not contain $r$ as a variable. $r$ is genuinely novel.

---

## 12. Environment and Non-Equilibrium Grounding

### 12.1 Environmental coupling

**Definition 12.1 (Environmentally coupled system-structure).**  
A system-structure $S$ is _environmentally coupled_ if $E_{\mathrm{env}} \neq \varnothing$ and $J \neq 0$, i.e. the system exchanges energy, matter, or information with its environment. Conflicts in an environmentally coupled system may be:

- (a) _Internal_ ($p, q \in V$),
- (b) _System–environment_ (one pole is $v \in V$ and the other is a boundary condition in $E_{\mathrm{env}}$), or
- (c) _Co-evolutionary_ (the system and environment mutually constrain each other’s development).

### 12.2 Thermodynamic grounding

**Definition 12.2 (Thermodynamic conflict grounding).**  
A conflict $p \bot q$ of type P4 is _thermodynamically grounded_ if it can be expressed as a competition between two terms in a free-energy-like functional $\mathcal{F}[S]$:
$$
\mathcal{F}[S] = \mathcal{F}_p[S] + \mathcal{F}_q[S] + \mathcal{F}_{\mathrm{int}}[S],
$$
where $\mathcal{F}_p$ and $\mathcal{F}_q$ are locally minimised by incompatible configurations and $\mathcal{F}_{\mathrm{int}}$ encodes their coupling. A Type II resolution then corresponds to the appearance of a new dissipation channel $r$ such that $\mathcal{F}[S']$ has a lower minimum than $\mathcal{F}[S]$.

*Remark.* Many paradigmatic dialectical transitions in nature have explicit thermodynamic formulations. Bénard convection resolves the conflict between thermal conduction (type P4) and viscous dissipation (type P2) via a Type II resolution: convection rolls subsume both poles as internal functional moments. The thermodynamic formulation yields quantitative predictions (critical Rayleigh number, wavelength of rolls) unavailable in a purely qualitative schema.

---

## 13. Axioms

The axioms of v. 5 are restated for the natural setting.

### 13.1 Axioms on admissible transitions

**Axiom A1 (Finiteness).**  
For every material system-structure $S$, the node set $V$ is finite (as a model of the system at the chosen level of description).

**Axiom A2 (Novelty).**  
If $S \xRightarrow{(p,q)}_{\mathrm{nat}} S'$, then there exists $r \in V' \setminus V$.

**Axiom A3 (Historical preservation).**  
If $S \xRightarrow{(p,q)}_{\mathrm{nat}} S'$, then $p, q \in V'$.

**Axiom A4 (Structural change).**  
If $S \xRightarrow{(p,q)}_{\mathrm{nat}} S'$, then $S' \not\cong S$.

**Axiom A5 (Necessity condition).**  
If $S \xRightarrow{(p,q)}_{\mathrm{nat}} S'$, then $\operatorname{Nec}_S(p,q)$.

**Axiom A6 (Partiality).**  
$\Rightarrow_{\mathrm{nat}}$ is not total on conflicts: there exist $S$ and $p \bot q$ with $\operatorname{Nec}_S(p,q)$ such that no $S'$ satisfies $S \xRightarrow{(p,q)}_{\mathrm{nat}} S'$. Many structurally necessary conflicts yield outcomes N1–N6 rather than a productive transition.

**Axiom A7 (Dynamical realizability).**  
If $S \xRightarrow{(p,q)}_{\mathrm{nat}} S'$, then condition 4 of Definition 7.1 is satisfied.

### 13.2 Axiom on resolution

**Axiom A8 (Functional preservation under sublation — optional).**  
If $S \xRightarrow{(p,q)}_{\mathrm{nat}} S'$ and $\operatorname{Res\text{-}II}_{p,q}(S,S')$ holds with generated node $r$, then $(p, \mathsf{subsists\text{-}in}, r) \in E'$ and $(q, \mathsf{subsists\text{-}in}, r) \in E'$.

### 13.3 Postulates on the dialectical process

**Postulate P1 (Natural continuity postulate — weak form).**  
For any $S$ and any $p, q \in V$ with $\operatorname{Nec}_S(p,q)$, there exists at least one dynamically realizable admissible transition $S \xRightarrow{(p,q)}_{\mathrm{nat}} S'$ consistent with $M$ and the exchange fluxes $J$.

*Remark.* The weak form does not assert resolution. It asserts only that some structural response to the conflict is dynamically accessible. The stronger assertion — that a _resolving_ transition exists — is the material analogue of the revised Axiom 2.8 of v. 5 and is here left as an optional strengthening, because many natural systems terminate in catastrophe or permanent oscillation.

**Postulate P2 (Hegelian postulate — removable).**  
If $S \xRightarrow{(p,q)}_{\mathrm{nat}} S'$ and $\operatorname{Res}_{p,q}(S,S')$, then there exists $r \in V' \setminus V$ with $h'(p,q,r)$ and $\ell'(r) > \max(\ell'(p), \ell'(q))$.

*Remark (Status of Postulate P2).* This postulate encodes the Hegelian thesis that dialectical resolution is always accompanied by a level elevation. It is marked removable for the same reasons as in v. 5: (a) $\ell$ is not yet fully operationalised; (b) Type IIIa–b resolutions (spatial segregation, temporal alternation) resolve conflicts without elevating the organisational level of the poles. Removing this postulate yields a _weak natural dialectical system_ retaining Axioms A1–A7.

**Postulate P3 (Environmental postulate).**  
If $S$ is environmentally coupled and the conflict $p \bot q$ is of system–environment type, then any resolving transition $S \xRightarrow{(p,q)}_{\mathrm{nat}} S'$ must be consistent with the exchange-flux map $J'$ of $S'$: the new organisation must be thermodynamically sustainable given the available boundary conditions.

---

## 14. Measure of Dialectical Progress

**Definition 14.1 (Conflict count).**  
$$
\Phi(S) = \bigl|\{(p,q) \in V \times V \mid p \bot q,\; \operatorname{Nec}_S(p,q)\}\bigr|.
$$

**Definition 14.2 (Dialectical progress relation).**  
$S \preceq S'$ iff there exists a sequence of admissible natural dialectical transitions with resolutions  
$$
S = S_0 \;\xRightarrow{(p_0,q_0)}_{\mathrm{nat}}\; S_1 \;\xRightarrow{(p_1,q_1)}_{\mathrm{nat}}\; \cdots \;\xRightarrow{(p_{n-1},q_{n-1})}_{\mathrm{nat}}\; S_n = S'
$$
such that $\operatorname{Res}_{p_i,q_i}(S_i, S_{i+1})$ for all $i$.

Candidate progress measures along chains in $\preceq$ include:

1. Decrease in conflict count: $\Phi(S') < \Phi(S)$.
2. Viability gain: the viable domain of $S'$ strictly contains that of $S$ under a common coarse-graining $\lambda$.
3. Adaptive gain: the range of external perturbations the system can absorb without catastrophe is larger in $S'$ than in $S$.
4. Integration-differentiation balance: $S'$ achieves higher integration without reducing differentiation, as measured by $I_r$ and the number of functionally distinct nodes.

*Remark.* None of these measures alone constitutes an unconditional notion of “progress”. We therefore speak of _stability gain_, _viability gain_, and _adaptive gain_, reserving the word “progress” for contexts in which a specific measure has been fixed by the problem domain.

---

## 15. Axiom Comparison Table

| Component | Version 5 (theory-structures) | Natural extension (system-structures) |
|-----------|-------------------------------|---------------------------------------|
| Nodes $V$ | Concepts, propositions | Particles, fields, species, regimes, processes |
| Reach | $\operatorname{Exp}_T(v)$ via $R_{\exp}$-paths | $(\operatorname{CReach}, \operatorname{KReach}, \operatorname{FReach})$ |
| Conflict types | C1 logical, C2 ontological, C3 functional, C4 methodological | P1–P9 (energetic through control/regulatory) |
| Necessity $\operatorname{Nec}$ | Directed articulation point in $T^{\max}$ + semantic overlap | Causal–constraint bottleneck in $S^{\max}$ + dynamical component |
| Transition | Relation $\Rightarrow$; novelty + preservation | + Dynamical realizability (Axiom A7) |
| Resolution | Topological + subsumption | + Viability/stability gain |
| Type III | Parametric family (formal) | Subtypes IIIa–IIId (spatial, temporal, scale, control) |
| Negative outcomes | Partiality only (Axiom 2.6) | N1–N6 typology |
| Environment | Absent | $E_{\mathrm{env}}, J$; Postulate P3 |
| Thermodynamics | Absent | Def. 12.2; optional |
| Level map $\ell$ | Open problem | Closure, dynamical, MST criteria |
| A8 (continuity) | $\exists$ admissible $S'$ | Weak: $\exists$ realizable transition; strong: $\exists$ resolving |
| A0 (Hegelian) | Removable | Removable; fails for IIIa–b |

---

## 16. Canonical Verification Cases

The following seven cases constitute a minimal reference library for testing whether the axioms and definitions above yield non-trivial formal descriptions of known physical transitions.

**Example 16.1 (Bénard convection).**  
*System.* A horizontal fluid layer heated from below.  
*Conflict.* $p$ = thermal conduction (type P4); $q$ = viscous dissipation (type P2).  
*Necessity.* Both are indispensable maintenance mechanisms; their reach overlaps in the temperature-gradient variable.  
*Transition.* Crossing the critical Rayleigh number $Ra_c$.  
*Novel regime.* $r$ = convection roll (Type II resolution: both conduction and viscosity subsist as internal moments).  
*Resolution.* The rolls constitute a new dissipation channel that subsumes both poles; the system is more stable at $Ra > Ra_c$.

**Example 16.2 (Ferromagnetic phase transition).**  
*Conflict.* $p$ = exchange interaction (type P5); $q$ = thermal fluctuations (type P2).  
*Novel regime.* $r$ = spontaneous magnetisation as order parameter (Type I below $T_c$: thermal fluctuations are not preserved as internal moment).  
*Note.* A Type IIId (control parametrisation) reading is also possible: the applied field parametrises $p$ and $q$ as limiting cases along the hysteresis loop.

**Example 16.3 (Turing reaction-diffusion patterns).**  
*Conflict.* $p$ = autocatalytic activation (type P5, P6); $q$ = lateral inhibition via fast diffusion (type P2, P3).  
*Novel regime.* $r$ = stable spatial pattern (Type IIIa: spatial segregation of activator and inhibitor domains).  
*Level.* $r$ is a new spatial degree of freedom absent from the well-mixed system.

**Example 16.4 (Autocatalytic network – origin of metabolism).**  
*Conflict.* $p$ = thermodynamic instability of monomers (type P4); $q$ = kinetic insufficiency of uncatalysed reactions (type P2).  
*Novel regime.* $r$ = autocatalytic closure (Type II: both poles subsist as moments — thermodynamic driving is the energy source; kinetic channelling is the catalytic network).  
*Significance.* The first historically documented Type II resolution at the prebiotic level.

**Example 16.5 (Origin of compartmentalisation).**  
*Conflict.* $p$ = need for molecular concentration (type P6); $q$ = need for exchange with environment (type P5, P1).  
*Novel regime.* $r$ = lipid bilayer membrane (Type IIIa spatial segregation: inside and outside are distinct domains).  
*Resolution.* The membrane resolves the conflict by selective permeability — it subsumes concentration (inside) and exchange (selective channels) as spatial moments.

**Example 16.6 (Transition to multicellularity).**  
*Conflict.* $p$ = individual cell replication (type P5, P6); $q$ = division of labour for collective survival (type P5, P7).  
*Novel regime.* $r$ = differentiated cell types within a multicellular body (Type II: both replication and specialisation are preserved as internal moments regulated by the developmental programme).  
*Level.* $\ell(r) > \ell(p), \ell(q)$: a new level of organisation with downward control (developmental signals) over component cells.

**Example 16.7 (Ecosystem regime shift).**  
*System.* A shallow lake with competing clear-water and turbid-water stable states.  
*Conflict.* $p$ = nutrient-driven algal growth (type P6, P1); $q$ = macrophyte-driven water clarity (type P5, P3).  
*Transition.* Crossing the eutrophication threshold.  
*Outcome.* Catastrophic (N3): the conflict is not resolved but the clear-water regime collapses; $p$ eliminates $q$ rather than incorporating it.  
*Significance.* A canonical instance of a negative outcome (catastrophe); illustrates that Postulate P1 is satisfied in the weak but not the strong form.

---

## 17. Open Problems

**OP1. Unified level metric.**  
Construct a single metric $\ell^* : V \to \mathbb{N}$ that (a) agrees with the closure criterion (Def. 10.2), the dynamical criterion (Def. 10.3), and the metasystem criterion (Def. 10.4) whenever each is applicable, and (b) yields well-defined level assignments for all three resolution types.

**OP2. Compositional law.**  
If $S \xRightarrow{(p,q)}_{\mathrm{nat}} S'$ and $S'$ contains a new structurally necessary conflict $(p', q')$, characterise the relation between the composite sequence $S \xRightarrow{(p,q)}_{\mathrm{nat}} S' \xRightarrow{(p',q')}_{\mathrm{nat}} S''$ and the original transition. In particular: can the progress relation $\preceq$ be given a composition law that makes it a preorder with decidable comparisons?

**OP3. Finite characterisation of $\operatorname{Nec}^{\mathrm{str}}$.**  
The current definition of $\operatorname{Nec}^{\mathrm{str}}_S(p,q)$ appeals to $S^{\max}$, the computation of which requires saturating the graph. Provide a direct structural criterion on $S$ itself — without explicit construction of $S^{\max}$ — that certifies or falsifies the bottleneck condition.

**OP4. Formal treatment of Type IIIa–d.**  
Definition 8.4 describes Type III subtypes informally via a separation parameter $d$. A precise treatment requires extending the signature to parametrised families of system-structures, possibly via a fibred or sheaf-like construction over a parameter space $\mathcal{D}$. This generalises the open problem for Type III noted in **[v5, § 2.5, item 5]**.

**OP5. Invariance criterion for necessary conflict.**  
Provide necessary and sufficient conditions on the coarse-graining family $\Lambda$ under which a conflict $p \bot q$ satisfying $\operatorname{Nec}_S(p,q)$ at level $\lambda_i$ also satisfies it at every level $\lambda_j$ for $j < i$ (finer levels). This invariance criterion would distinguish robust material conflicts from description artefacts.

**OP6. Relation to existing dynamical theories.**  
Give a formal embedding (or non-embedding) of the present framework into each of the following:  
(a) bifurcation theory (local bifurcations of ODEs),  
(b) synergetics (order-parameter equations),  
(c) viability theory (viable sets under constraints),  
(d) non-equilibrium thermodynamics (entropy production and dissipative structures).  
The goal is to identify the precise formal contribution of the dialectical schema: the formalisation of structurally necessary conflict and typed resolution must add something to each of these theories, and the addition must be made explicit.

---

## 18. Summary

The present supplement establishes a formal schema for dialectical transitions in material systems as a conservative extension of the theory-structural schema of v. 5. The principal results are:

1. **Signature extension.** The theory-structure $T = (V, E, \bot, h, \ell, R_{\exp})$ is replaced by the system-structure $S = (V, E, \bot, \Sigma, M, \Lambda, h, \ell, R_c, R_k, R_s, E_{\mathrm{env}}, J)$, incorporating state space, dynamics, coarse-graining maps, and environmental coupling.
2. **Reach replacement.** Explanatory reach is replaced by the triple $(\operatorname{CReach}, \operatorname{KReach}, \operatorname{FReach})$ of causal, constraint, and flow reach.
3. **Conflict typology.** The four logical/epistemic conflict modes of v. 5 are replaced by nine physical types P1–P9.
4. **Strengthened necessity.** The necessity predicate gains a dynamical component ensuring empirical manifestation of the conflict.
5. **Dynamical realizability.** Admissible transitions must be traceable by a trajectory consistent with the system’s dynamics.
6. **Extended resolution typology.** Type III is expanded to four subtypes (spatial, temporal, scale, control). Resolution requires a viability/stability gain in addition to topological and subsumptive conditions.
7. **Negative outcomes.** Six non-resolving outcome types (N1–N6) are defined, making the framework suitable for analysing failure modes.
8. **Level operationalisation.** Three independent operational criteria (closure, dynamical, metasystem) are proposed for the level map $\ell$.

Six open problems remain, of which the most pressing for empirical application are the unified level metric (OP1), the compositional law for transition sequences (OP2), and the invariance criterion for necessary conflict (OP5).