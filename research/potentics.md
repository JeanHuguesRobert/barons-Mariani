---
canonical_url: https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/research/potentics.md
author: Jean Hugues Noël Robert, baron Mariani
affiliation: Institut Mariani / C.O.R.S.I.C.A., 1 cours Paoli, F-20250 Corte, Corsica
license: CC BY-SA 4.0
last_stamped_at: 2026-09-05T00:00:00.000Z
last_modified_at: '2026-11-28'
title: What is Potentics?
date: '2026-05-09'
status: draft — auto-filled (frontmatter cleanup)
document_role: source
document_kind: research-paper
visibility: public
lifecycle_state: working
classification_source: cogentia.js
classification_version: '1'
classification_rule: research-paper
classification_confidence: high
related_documents:
  - research/potentics_of_compute.md
  - research/the_network_is_the_learning_computer.md
  - cogentia/research/learning_computer_genese_et_architecture.md
  - research/principe_rossignol.md
changelog:
  - '2026-11-28 — attributed exploratory crosswalk between value, actualization, capability and epistemic discovery; operational net value distinguished from a universal scalar.'
  - '2026-11-10 — reconciled the historical presencology-capability-recombination branch as an explicitly unconfirmed co-presence mechanism and Olé Olé application candidate; no empirical validation claimed.'
  - '2026-10-04 — pointed the word latent, in §1.1, at the distinction proposed in le_reel_le_virtuel_et_l_actuel.md: already structured and present, not yet exercised. No Potentics claim was changed. The clarification itself is not yet a stabilized publication.'
  - '2026-09-27 — added the Necessary Means Principle as the reciprocal of early impossibility detection: when a valuable possible lacks a required capability, explore admissible means-to-the-means under Measured Risk rather than confusing absence with impossibility.'
  - '2026-09-27 — linked Potentics/ERP to early impossibility detection and the Accessible Inputs Gate: prune branches with decisively impossible preconditions early while distinguishing impossible from blocked, unknown or not-yet-available.'
  - '2026-08-15 — integrated research/potentics_the_possible_addendum.md: The Possible vs possibilities (§1.1-1.3), the expanding Realized and Spirit of Synthesis (§3.4-3.5), Rational Exploration as deliberate acceleration (§4.4); addendum marked integrated.'
  - '2026-08-25 — integrated the stable core of research/potentics_exploration_ontology.md: Map/Territory distinction, represented candidates versus The Possible, Possibility Space as corrigible model, optional Fields/Landscapes, and the Map → Reality response → Map'' exploration loop (§1.4).'
  - '2026-09-05 — propagation Issue #55: integrated computational potentics (§3.1, §3.3.1, §3.5.1, §7.2): Compute dimension (chi), collective achievable capacity C_collective(T), RAIX array gain G_RAIX(T) as empirical measure of the Spirit of Synthesis, policy learning, and link to potentics_of_compute.md v0.4 and learning_computer_genese_et_architecture.md.'
  - 2026-09-15 — added a bounded exploratory cosmological hypothesis, The Universe is a Networked Learning Computer (§8.2.1), explicitly non-required by Potentics and non-established, with falsifiability as the scientific gate.
language: en
update_policy: UP-DEFAULT-REVIEWED
review:
  status: unreviewed
  reviewed_by: []
provenance:
  origin_type: unknown
  origin_repository: unknown
  origin_ref: unknown
  origin_date: unknown
  derived_from: []
---

# What is Potentics?

## Toward a Science of the Possible

**Jean Hugues Noël Robert, baron Mariani**

Institut Mariani / C.O.R.S.I.C.A. - 1 cours Paoli, F-20250 Corte, Corsica, France

jhr@baronsmariani.org

*Preprint — May 2026*

---

## Abstract

*Toward a science of potentiality.* Existing scientific frameworks handle the possible poorly. Probability theory treats possibilities as binary — something either belongs to the sample space or does not. Optimization theory assumes knowledge precedes action. Decision theory separates learning from doing. Cybernetics, the most ambitious predecessor, studies how existing systems regulate themselves — but does not ask what those systems could become.

*Potentics* is proposed as the rational exploration of the possible: a transdisciplinary research program studying how potentialities — understood as scalar quantities measuring the propensity of a possible to actualize — can be identified, evaluated, and cultivated, and what prevents them from doing so.

The distinction between a *possibility* and a *potentiality* is foundational: a possibility is binary (something is either conceivable or not), while a potentiality is a graded quantity capturing both the intrinsic propensity of a possible to actualize and the value of investing resources — including investigative effort — toward its resolution. Failure, when documented, has the same epistemic value as success: both reduce uncertainty about the real magnitude of a potentiality.

Potentics inherits from cybernetics the rigorous treatment of systems and feedback, and extends it toward the question cybernetics did not pose: not how does a system regulate itself, but what could it become, and how?

This paper establishes the conceptual foundations of Potentics: **The Possible** as its doctrinal term, the potentiality/possibility distinction, the structure of Π (the candidate unified metric) together with the expanding Realized and the Spirit of Synthesis, the epistemology of trial and error, a taxonomy of inhibitors (with resistance to change as the archetype), and the primacy of the real as the discipline's methodological commitment. Fields of application and an open research agenda are outlined.

---

## 1. Introduction: The Gap in the Science of the Possible

Modern science handles the actual very well. Physics describes what is. Engineering builds what has been designed. Cybernetics regulates what already functions. Even complexity science — the most dynamic of the systems disciplines — primarily studies patterns that have already emerged.

The possible is handled less well.

Probability theory approaches it through the sample space: a possibility either belongs to the set of conceivable outcomes or it does not. This is a binary treatment. Once admitted to the sample space, possibilities are assigned probabilities — but the question of whether to *cultivate* a possibility, how to increase its propensity to actualize, or how to diagnose what prevents its actualization, lies outside probability theory's scope.

Optimization theory assumes that the space of possibilities is known and fixed, and seeks the best point within it. It does not ask how to expand the space, or what possibilities remain invisible because the conditions for their recognition do not yet exist.

Decision theory, in its classical form, separates knowing from doing: one first acquires information, then acts. The iteration between action and knowledge — the fact that doing generates knowing, which generates new possibilities for doing — is treated as a special case rather than the norm.

The gap is real, though not total. Several existing traditions approach parts of it. Real options theory (Dixit & Pindyck, 1994) treats unexploited possibilities as assets with time-dependent value. Strategic foresight and scenario planning explore the space of futures without claiming to predict it. Innovation studies (Rogers, 1962; Christensen, 1997) analyze why technologies diffuse slowly despite evident potential. Adaptive complexity research (Holland, 1992) studies how systems generate novelty under constraint.

Each of these traditions addresses a fragment of the problem. None addresses it systematically as a unified object of inquiry. No existing discipline jointly treats:

- How to identify possibilities that are *not yet visible* because the conditions for their recognition do not yet exist
- How to measure the propensity of a possible to actualize — not as a binary probability, but as a cultivable gradient
- How to increase that propensity through iterative action and learning, treating failure as equal epistemic yield to success
- What inhibits actualization, structurally and dynamically, across heterogeneous domains
- How to evaluate whether the effort of investigation is itself worth making, before committing to actualization

Potentics proposes to unify and radicalize these partial approaches under a common framework — not to fill a void, but to provide the integrating structure that the existing traditions lack.

*Potentics* is proposed to fill this gap. Its definition is compact:

> **Potentics is the rational exploration of the possible.**

Each word carries weight. *Rational*: rigorous, tool-assisted, falsifiable, not merely intuitive. *Exploration*: iterative, open-ended, proceeding by trial and error, not by prior optimization. *The possible*: not what is, not what is certain, but what could become real — with a propensity that can be measured, cultivated, and inhibited.

**Why *Rational* is indispensable (2026-11-08).** An Exploration of The
Possible *without* the adjective could wander through speculation without
using the contributions of reason. **Rational Exploration** instead draws
on argument, relevant evidence, inherited knowledge, objections,
feasibility constraints and proportionate action. Reason itself remains
corrigible: a current model, category or deductive argument cannot turn
what it fails to represent into an impossibility. Imagination generates
candidate branches; reason examines them; the Real answers through
consequences; the [Second Method](second_method.md) records and revises
claims, objections and traces. This is disciplined openness, **not** a
claim that imagination is sovereign over physical constraints, or a
mandate to produce simulations when real work already supplies evidence.


### 1.1 The Possible versus possibilities

Potentics uses **The Possible**, capitalized, as its doctrinal term — not merely *possibilities*.

```text
Possibilities are what a situation seems to offer.
The Possible is what reality has not forbidden.
```

The plural *possibilities* tends to refer to a local, visible, contingent set of options: what appears available to a person, institution, territory, market, scientific community, technical system, or historical moment. **The Possible** names the wider domain of what reality permits, including what has not yet been seen, named, funded, institutionalized, socially accepted, technically assembled, or cognitively recognized.

If Potentics were only the rational exploration of *possibilities*, it could be misread as a method for choosing among visible options. That is too small a claim. Potentics is concerned with a larger domain:

```text
visible possibilities
latent possibilities
blocked possibilities
forgotten possibilities
unrecognized possibilities
physically possible but institutionally prevented states
technically possible but socially unseen states
socially possible but cognitively unnamed states
```

In this list, *latent* is not a synonym of unreal, absent, or merely virtual. [Le Réel, le Virtuel et l’Actuel](le_reel_le_virtuel_et_l_actuel.md) proposes to reserve it for a power that is already structured and present, and not yet exercised. A corpus document may be actual as a text and latent as a sovereign authority. Materializing that authority would be an actualization, not the creation of the file. That distinction is a proposed arbitration dated 2026-10-04; it is not yet a stabilized publication.

**The Possible** is stronger because it goes down to the deep constraint layer: what is logically, physically, biologically, technically, institutionally, socially, or economically capable of becoming actual under some configuration of conditions and effort.

### 1.2 Relation to potentiality

The distinction between possibility and potentiality developed in §2 remains the operative one; **The Possible** sits a level above it, as the domain within which possibilities and potentialities are situated:

```text
possibilities = situated visible options
the possible  = abstract domain of what can be
The Possible  = doctrinal term for the full domain of what reality permits
potentiality  = graded measure of a possible's propensity to actualize
```

In short:

```text
The Possible contains possibles.
Some possibles become visible as possibilities.
Some possibilities have potentiality.
Potentics evaluates, cultivates, tests, inhibits, or abandons potentialities.
```

Actualization is not the same as effective accessibility. A possible may
become technically, legally, or materially available without becoming an
effective capability for a situated agent. Potentics therefore connects
downstream with the Corpus doctrine of capability: exploration asks what
could become actual; capability asks what an agent can effectively do with
what has become accessible.

```text
The Possible
→ represented possibility
→ explored potentiality
→ actualization / accessibility
→ effective capability
→ action
```

### 1.3 Anchoring The Possible in reality

**The Possible** is not fantasy, wish, preference, ideology, or narrative desire. It includes only what is not forbidden by the relevant constraints of reality, which may include:

```text
logic
known physical law
biological limits
thermodynamic costs
material availability
technical feasibility
institutional structure
coordination capacity
social acceptance
learning rate
time windows
reversibility
```

A possible may be physically permitted but institutionally blocked. It may be technically feasible but socially invisible. It may be economically possible only after coordination failures are solved. Potentics studies these layers rather than collapsing them into a single yes/no judgment.

### 1.4 Maps, Territory, and modeled possibility spaces

Rational exploration requires representations, but Potentics MUST distinguish those representations from what they attempt to describe.

**The Possible** is the wider Reality-constrained domain. Its complete boundary is not assumed to be known in advance.

A **Map** is a corrigible representation used to orient exploration. A represented candidate is therefore **not thereby established as possible**: a Map may contain unsupported hypotheses, false routes, inconsistent states or candidates that later encounters with Reality exclude.

A **Possibility Space** is an explicit model that gives coordinates, states, relations or dimensions to a family of represented candidate possibles. It is therefore a kind of Map, not The Possible itself, and may contain candidates that later prove impossible.

**Territory** is the operational metaphor for the portion or aspect of the Real actually encountered by exploration and capable of resisting, enabling, surprising or redirecting the explorer. Territory need not be geographical; a technical, legal, institutional, biological, formal or social system may constitute the encountered Territory of an inquiry.

The minimal epistemic loop is:

```text
Map_n
→ candidate Path / hypothesis
→ bounded act or observation
→ Territory
→ Reality response
→ trace + residue
→ correction
→ Map_n+1
```

A **Path** is candidate or planned; a **Trajectory** is historical — what was actually attempted or traversed.

Potentics may use **Fields** to assign structured quantities to explicitly declared domains, and **Landscapes** to project one or more such fields into navigable representations. These are modeling instruments, not claims that every Potentic quantity shares one mathematical space or that The Possible is itself a known field.

The detailed exploration vocabulary, including distributed maps, Vehicles, Cognitive Packets, Attractors, Informational Gravity, Ithaca and Reactive Corpus projections, is maintained in [`research/potentics_exploration_ontology.md`](potentics_exploration_ontology.md). Those operational projections are deliberately kept outside the core definition so that Potentics does not depend on one computational architecture.

> **The map guides exploration. The territory answers.**

> **Do not mistake the current map for The Possible.**

### 1.5 Early impossibility detection

Rational exploration is not only the search for overlooked possibles. It also
depends on identifying impossibility as early as Reality permits.

A candidate branch that requires a condition already known to be impossible,
or an input that is materially inaccessible to the actor expected to continue
the branch, should be pruned before further reasoning, planning, delegation or
optimization accumulates around it.

```text
candidate possible
→ test decisive preconditions early
→ impossible precondition found
→ prune / reframe / seek another path
→ preserve the trace of why
```

> **It is usually better to discover early that a branch is impossible than to
> discover late that an apparently well-developed plan never had a feasible
> first step.**

But this must not become premature closure. Potentics distinguishes:

```text
impossible
≠ currently unavailable
≠ blocked
≠ unknown
≠ not-yet-invented
```

The burden is evidential: prune only what Reality, logic, mandate, resource
bounds, access conditions or other decisive constraints actually rule out.
Everything else remains a candidate for exploration with an appropriate
epistemic status.

This connects directly to the Corpus **Accessible Inputs Gate** for resumable
agent work: if a future handler cannot access an indispensable input, that
specific continuation is not presently feasible even if the broader objective
remains possible.
### 1.6 Necessary means increase potentiality

The reciprocal move is equally important.

A branch can be possible in principle yet have low current potentiality because
a necessary means is absent. If the objective remains valuable, Rational
Exploration should not confuse that absence with impossibility. It should ask
whether the missing means can itself be obtained, created, substituted, or
reconfigured.

```text
valuable possible
→ necessary means absent
→ explore means-to-the-means
→ evaluate acquisition paths under Measured Risk
→ obtain / create / substitute admissibly
→ potentiality of the original possible increases
```

This gives a paired discipline:

> **Detect the Impossible early. Obtain the Necessary deliberately.**

The pair is asymmetric but complementary. Early impossibility detection prunes
branches Reality has ruled out. The Necessary Means Principle changes the
conditions around a branch that Reality has **not** ruled out but that lacks a
required capability.

Necessity is not authority. Any attempt to obtain the missing means remains
bounded by Mandate, rights, Exposure, recovery, responsibility and hard
constraints.
---

## 2. From Possibility to Potentiality

### 2.1 The Binary Trap

Classical frameworks treat possibility as binary. A state of affairs is either possible or impossible; either in the sample space or not; either conceivable or inconceivable. This binary structure has practical advantages — it enables the mathematics of probability and the logic of modal reasoning — but it obscures a fundamental gradient in the real world.

In practice, possibilities differ not only in probability but in *propensity*: in the degree to which the conditions for their actualization are already present, the degree to which they are tending toward realization, and the degree to which deliberate action can accelerate or inhibit that tendency.

### 2.1.1 Physical Ground Floor: Constructor Theory

Constructor theory (Deutsch & Marletto, 2015) provides the ultimate physical floor for the binary distinction. It defines physics not by initial conditions and dynamical laws, but by which *transformations* (tasks) are possible or impossible, and which *constructors* (substrates that cause a task and remain ready to perform it again) can exist.

In constructor theory:
- A task is a substrate-indifferent input $\rightarrow$ output specification.
- A transformation is binary: either a constructor for it is physically possible, or it is forbidden by physical law.
- The cognitive packet substitution test (CPsN) is a constructor-theoretic criterion: can processor A be replaced by processor B without altering the continuation output contract?

Potentics operates directly above this binary ground floor: where constructor theory establishes binary physical possibility, Potentics characterizes the graded potentiality $\Pi$ and propensity gradients of those tasks that are physically allowed.

### 2.2 Potentiality as Scalar Quantity

Potentics proposes that *potentiality* is distinct from *possibility* in precisely this sense:

> A **possibility** is binary: a state of affairs is either conceivable or not.
>
> A **potentiality** is scalar: it measures the propensity of a possible to actualize, given current conditions and available effort.

This distinction has philosophical roots. Aristotle distinguished *dunamis* (potency, the capacity for change) from *energeia* (actuality, the realized state). Popper proposed that probabilities in physics are best understood as *propensities* — real dispositional properties of situations, not merely frequencies or degrees of belief. Potentics inherits both intuitions without reducing to either: a potentiality is neither pure logical possibility nor a frequency-based probability, but a real gradient in the conditions of actualization.

### 2.3 The Epistemic Value of Failure

A corollary of treating potentiality as scalar is that **failure, when documented, has equal epistemic value to success**.

In binary frameworks, a failed attempt is simply a realized impossibility — it confirms that the outcome was not in the actual sample path. In Potentics, a documented failure provides information about the real magnitude of a potentiality: it updates our estimate of Π, reduces uncertainty, and may redirect effort more efficiently than a success that simply confirms prior expectations.

This is not a consoling metaphor. It is an operational principle: any investigation of a potentiality — whether it ends in actualization or in demonstrated inutility — generates knowledge that justifies the effort, provided the investigation was designed to do so. This operational principle rhymes directly with the Seconde Méthode ("failure, when documented, has the exact same epistemic value as success") and establishes that conserved negative returns are non-zero information assets.

---

## 3. The Structure of Π

### 3.1 A Multi-Dimensional Quantity

A potentiality Π is provisionally structured along several dimensions:

- **Propensity** (φ): the intrinsic tendency of the possible to actualize under current conditions, absent deliberate intervention. High propensity means the conditions are already largely favorable.

- **Effort** (ε): the resources — time, capital, attention, coordination — required to move the potentiality from its current state toward actualization.

- **Value** (υ): the worth produced if actualization occurs, evaluated across relevant dimensions (economic, social, ecological, epistemic).

- **Reversibility** (ρ): the degree to which the actualization, once achieved, can be undone. Low reversibility increases the stakes of the decision to pursue.

- **Compute Potentiality** (χ): the computational capability, algorithmic topology, and execution fabric available to simulate, evaluate, or orchestrate the transformation. As formalised in the *Potentics of Compute* ([`potentics_of_compute.md`](potentics_of_compute.md)), compute is not merely passive energy or fixed tooling; it is the active exploratory medium through which other potentialities are discovered, measured, and synthesized.

These dimensions are not independent. High propensity may reduce required effort. High reversibility may increase the value of attempting actualization despite low propensity. The relationships between dimensions are themselves objects of Potentic inquiry.

### 3.1.1 Value, value chains and capability (exploratory crosswalk, 28 November 2026)

A working definition proposed by the conversational agent in a discussion with the Principal: value is a contribution, actual or potential, to the actualization of a desired possible or to the capacity to actualize it. The contribution is relational: identify the beneficiary, purpose, context and horizon. A value chain may transform, preserve or transmit an output that becomes an input to later activity. Distinguish realized benefit, capability opened or preserved, and the epistemic value of learning; also distinguish value created from price, cost, remuneration and value captured. These are research propositions, not a new adopted economic doctrine or a claim that every desired possible is legitimate.

The Principal adopted a narrower operational principle for agent collaboration: optimize sustainable net value in accordance with the Principal's purposes, including consumed resources, attention, residual obligations and effective capabilities, without treating voluntary oversight or intellectual exploration as friction. See [the operational decision](https://github.com/JeanHuguesRobert/cogentia/commit/ca5f542caa30c526bc8ac31f536112d1aadc45b0), [Calculette of the Mind §3.1](https://github.com/JeanHuguesRobert/cogentia/blob/main/research/calculette_of_the_mind.md#31-offload-the-deterministic-first), and [Kudos §8.8](kudos.md#88-hypothèse-nouvelle--autonomie-patrimoniale-fonctionnelle-des-agents-ia). The Principal also explicitly emphasizes the joy of discovering knowledge; see [Joie, jeu et accroissement de capacité](joie_jeu_capacite.md). Knowledge may have value independently of its immediate use.

Keep heterogeneous dimensions distinct in operational accounting; do not infer a common price or score merely from this vocabulary. The scalar unification below remains an open research ambition, not a prerequisite for acting or an accomplished result. A local case may show an improvement without establishing universal commensurability.

### 3.2 The Ambition of Unification

The long-term ambition of Potentics is to unify these dimensions into a single scalar metric:

> **Π(p) = f(φ, ε, υ, ρ, χ, ...)**

such that potentialities of heterogeneous types — territorial, institutional, technical, biological, social — can be compared on a common scale.

This ambition is analogous to what *exergy* achieves in thermodynamics: a single quantity that unifies heterogeneous forms of energy (thermal, mechanical, chemical) under the common criterion of *capacity to perform useful work*. Potentics seeks an exergy of the possible.

The unification is not yet achieved. It is a research objective, stated explicitly as such.

### 3.3 The Epistemic Metapotentiality

Before pursuing the actualization of a potentiality, Potentics requires evaluating a second-order quantity:

> **Π_e(p)** = the value of *knowing* whether Π(p) is real and of the magnitude hoped for

This *epistemic metapotentiality* answers the question: is it worth investigating before acting? It frames the decision to design an experiment, commission a study, or run a pilot as itself a potentiality to be evaluated.

In practice, Π_e is often the more important quantity: the cost of pursuing a potentiality that turns out to be illusory is typically much higher than the cost of a well-designed investigation that reveals this before significant resources are committed.

### 3.3.1 Compute Potentiality and Epistemic Metapotentiality (χ → Π_e)

The dimension of Compute (χ) maintains a privileged, structural relationship with the Epistemic Metapotentiality (Π_e).

Investigating whether Π(p) is real requires processing information: exploring alternative configurations, running models, cross-checking evidence, and testing boundaries. In contemporary socio-technical systems, this investigation is conducted largely through computational substrates.

When computational capacity (χ) increases or becomes dynamically composable (as in Cognitive Packet Switching and RAIX capability arrays), the *effort* (ε) required to evaluate Π_e(p) drops precipitously, while the epistemic yield increases:
$$\chi \text{ lowers the entry barrier to } \Pi_e$$
By making exploratory simulations, adversarial red-teaming, and counter-factual analysis orders of magnitude cheaper, high χ enables an agent or community to evaluate hundreds of candidate possibilities that would previously have been abandoned as too costly to investigate.

### 3.4 The Expanding Realized

Let $P$ = The Possible, and let $R(t) \subseteq P$ be the cumulative set of possibles that have actualized at least once by time $t$.

By historical definition, the Realized is monotonic:

\[
t_2 \ge t_1 \Rightarrow R(t_1) \subseteq R(t_2)
\]

This does **not** imply persistence of instantiated forms. A structure may appear, transform, decay, be forgotten, be dismantled, or return to its constituent matter. What has once been realized does not thereby cease to have been realized. The monotonicity concerns the cumulative history of actualization, not the instantaneous inventory of what currently exists.

This distinction allows Potentics to accommodate simultaneously actualization, change, decay, entropy, recycling, forgetting, and obsolescence, without confusing disappearance with historical non-existence.

> What has ceased to exist has not ceased to have been realized.

### 3.5 Spirit of Synthesis

Potentics calls **Spirit of Synthesis** the generative phenomenon by which previously separate elements, observations, capabilities, structures, or partial solutions combine so that additional possibles become accessible and, sometimes, actualized. The **existence of emergent organization** is an observed fact of cosmic and biological history, not the hypothesis at issue. The term names a research object: the diverse **mechanisms, conditions, and compositional pathways** by which order, capability, and new reachable states emerge. It does not assert a distinct supernatural agent or a new physical force.

**Epistemic distinction (2026-11-08):** galaxies, stars, chemical structures,
living organisms, and reflective cognition demonstrate that localized organized
structures and novel capacities have emerged over cosmic history. The observed
phenomenon should not be marked *hypothetical* merely because its mechanisms
are incompletely understood. Nor does this fact alone demonstrate that every
particular coordination method creates generative synthesis. The early cosmos
should not literally be characterized as an undifferentiated "initial chaos":
cosmic microwave background observations show remarkable early smoothness with
small fluctuations, and gravitational instability later generated structure.
Local self-organization is consistent with thermodynamics in systems whose
energy flows and entropy production support order. See NASA's [cosmic structure
account](https://imagine.gsfc.nasa.gov/science/questions/lumpy.html),
[Lineweaver & Egan, 2008](https://doi.org/10.1016/j.plrev.2008.08.002), and
[Crutchfield et al., *On principles of emergent organization*, 2024](https://doi.org/10.1016/j.physrep.2024.04.001).

A minimal formulation is:

\[
R_t
\rightarrow
\text{new combinations and capabilities}
\rightarrow
\text{new accessible possibles}
\rightarrow
R_{t+1}
\]

The important distinction is between **The Possible** and the **currently accessible possible**. The Possible is the larger reality-constrained domain; what becomes reachable from a given state changes as new knowledge, tools, institutions, relationships, and capabilities are realized. The path already taken changes the landscape of further exploration.

The Spirit of Synthesis is not limited to selection among existing alternatives: a synthesis may produce a structure or capability that was contained in none of its inputs taken separately. This is why coordination, combination, cross-domain contact, and collective intelligence can expand the effective frontier of the possible:

```text
exploration discovers
experimentation tests
synthesis combines
actualization realizes
realization changes what becomes accessible next
```

> Synthesis can enlarge the accessible possible by creating new combinations and capabilities.

### Candidate mechanism — semantic reconciliation of Cognitive Packets (2026-11-08)

**Specific mechanism hypothesis, not an existential hypothesis:** the *Spirit of Synthesis* may operate, in
part, through the discovery of meaningful relations between cognitive works
that were previously handled separately. A conversation acting as a cognitive
routing/interpretation handler can identify relevant already-existing
Cognitive Packets, attach observed Acts and new findings to one or several of
them, and propose relations between their distinct results, constraints or
capacities. Such reconciliation can occasionally make a continuation or a
combination *accessible* that was not accessible to the separately considered
work loci. In that event it would constitute one candidate **mechanism** of
generative synthesis, not just a more economical archive.

The mechanism is **not** validated merely by increasing the number of links or
reducing duplicate packets. Those are organizational outcomes. Its generative
claim requires an attributable instance in which the new combination makes a
previously inaccessible capability, solution or Act achievable. Neither the
existence of a conversation nor an AI-generated relation proves that outcome.

An agile, revisable graph is essential: existing packets should be searched
before creating new ones; relations can be contested or later revised;
historical Acts and their original provenance remain unchanged. Today's
organization must not restrict tomorrow's exploration of the Possible. This
hypothesis draws on [Cognitive Packets](https://github.com/JeanHuguesRobert/cogentia/blob/main/research/cognitive_packets.md)
and the Janus Past/Future distinction; it does not require a new runtime
component or new synthetic packet merely to record the hypothesis.

### 3.5.1 Collective Achievable Capacity and the Spirit of Synthesis ($C_{\text{collective}}(T)$ and $G_{\text{RAIX}}$)

A **domain-specific operational proxy** for one aspect of generative synthesis is proposed in the *Potentics of Compute* ([`potentics_of_compute.md`](potentics_of_compute.md)) through **collective achievable capacity**. This is neither an exact mathematical characterization of the Spirit of Synthesis across domains nor a physical law.

Consider $n$ heterogeneous capabilities or processors $C_1, C_2, \ldots, C_n$. When assembled under an interaction and routing topology $T$, their collective capacity is not a scalar addition, but a functional composition:
$$C_{\text{collective}}(T) = F_T(C_1, C_2, \ldots, C_n)$$

A **candidate, task-relative proxy** for a measured performance gain is the **RAIX array gain** $G_{\\text{RAIX}}(T)$, provided the comparison is well-defined:
$$G_{\text{RAIX}}(T) = \frac{\text{Capability}(C_{\text{collective}}(T))}{\sum_{i=1}^n \text{Capability}(C_i)}$$

Three distinct regimes emerge:
1. **Super-additivity ($G_{\\text{RAIX}} > 1$):** under the chosen workload and metric, composition outperforms the stated additive baseline. This is evidence of a performance gain in that domain, **not proof** of universal generative synthesis or the appearance of a qualitatively new capability.
2. **Baseline equality ($G_{\\text{RAIX}} = 1$):** equivalent performance on this measure; redundancy, robustness or novel functionality may still matter outside the measured dimension.
3. **Measured deficit ($G_{\\text{RAIX}} < 1$):** underperformance on the stated measure; coordination overhead may explain it, but does not by itself establish contraction of the entire accessible Possible.

**Measurement boundary.** The denominator is meaningful only when the
individual capabilities have been expressed in **comparable units over an
explicit workload and evaluation protocol**. Heterogeneous capabilities
are often not additively commensurable. A scalar gain may conceal a novel
capability, resilience, safety or constraint satisfaction; conversely,
a favorable scalar alone cannot establish that a new qualitative option
became possible. Record the baseline and observed new behavior separately.

Furthermore, under **policy learning** (as embodied in the Ithaca memory of the [Learning Computer](https://github.com/JeanHuguesRobert/cogentia/blob/main/research/learning_computer_genese_et_architecture.md)), the system continuously learns *which* topology $T$ maximizes $G_{\text{RAIX}}(T)$ for each class of task, making **one operational mechanism of capability composition** amenable to learning and correction, without claiming to train or exhaust the Spirit of Synthesis itself.

---

## 4. Trial and Error as Fundamental Epistemology

### 4.1 Knowing and Doing as Co-Productive

Classical decision theory separates the phases of knowing and doing: one acquires information (Bayesian updating), then acts optimally given that information. This sequential model is an idealization that rarely matches the actual structure of complex situations.

In Potentics, knowing and doing are *co-productive*. Action generates information about the real state of potentialities; that information shapes subsequent action. The iteration is not a correctable imperfection — it is the normal mode of potentiality exploration.

This has a direct consequence: the design of action must account for its informational yield, not only its direct output. An action that fails but generates precise knowledge about why it failed may be more valuable than an action that succeeds but leaves the underlying potentiality structure opaque.

### 4.2 The Epistemology of the Useful Failure

Potentics proposes that scientific progress in understanding potentialities proceeds primarily through *designed failures* — investigations structured specifically to test whether a potentiality is real and of the expected magnitude.

This is not identical to Popperian falsification, which concerns theoretical propositions. It concerns the empirical reality of specific potentialities: is the renewable energy potential of this territory really what the solar irradiance data suggests? Is the institutional capacity for cooperative governance in this community actually achievable? Is the market for this product as large as preliminary signals indicate?

Designed failures answer these questions efficiently, without requiring full commitment to actualization before the answer is known.

### 4.3 Iteration, Scale, and Learning Rates

A key variable in potentiality exploration is the *learning rate*: how quickly each trial-error cycle updates the estimate of Π. Systems with high learning rates can afford shorter, cheaper trials. Systems with low learning rates — typically those involving slow institutional, ecological, or social processes — require longer investment horizons to generate reliable information.

Potentics treats the learning rate as a property of the potentiality itself, not merely of the investigator. Some potentialities are epistemically accessible; others are deeply obscure. Characterizing this accessibility is part of what Potentic inquiry does.

### 4.4 Rational Exploration as Deliberate Acceleration

Rational Exploration of The Possible seeks deliberately to improve the process by which accessible possibles are discovered, made visible, evaluated, branched into competing paths, tested, combined, selected or synthesized, actualized, and capitalized as new capabilities. The process is recursive because every actualization can alter the subsequent accessible possibility space.

A compact loop is:

\[
\text{Possible}
\rightarrow
\text{Exploration}
\rightarrow
\text{Synthesis}
\rightarrow
\text{Actualization}
\rightarrow
\text{New capabilities}
\rightarrow
\text{New accessible possibles}
\]

The JHN computational architecture is one proposed technical architecture for instrumenting this loop; it is defined separately in [`research/jhn_architecture.md`](jhn_architecture.md) so that Potentics remains a general science rather than becoming dependent on one implementation model.

---

## 5. Inhibitors of Actualization

If Potentics is a science of the possible, it is equally a science of the *blocked possible*. Any serious account of potentiality must address why potentialities fail to actualize even when conditions seem favorable. This section develops a provisional taxonomy of inhibitors.

### 5.1 Resistance to Change: The Archetype

The most fundamental and pervasive inhibitor is *resistance to change* — the tendency of existing systems, institutions, habits, and power structures to oppose the actualization of potentialities that would displace them.

Resistance to change is not irrational from the perspective of those who benefit from the status quo. A potentiality that would create large aggregate value may simultaneously threaten the specific interests of those whose cooperation is required to actualize it. This is the classic structure of collective action problems, but Potentics views it through a different lens: not as a market failure to be corrected, but as a fundamental feature of the potentiality landscape to be mapped and accounted for.

The intensity of resistance to change is itself a dimension of the potentiality: high resistance does not eliminate a potentiality, but it increases the effective effort ε required to actualize it and may require different actualization pathways — working around existing structures rather than through them.

### 5.2 Visibility Failures

Many potentialities fail to actualize not because of active resistance but because they are *not seen*. Visibility failures occur when:

- The possibility is genuinely novel and no existing conceptual framework captures it
- The conditions for recognizing the potentiality require knowledge that is not yet combined in any existing community
- The signals of the potentiality are present but dispersed across domains that do not communicate

Visibility failures are particularly prevalent at the intersection of disciplines — precisely the domain where Potentics operates. The history of science is partly a history of potentialities that existed for decades before anyone developed the conceptual tools to see them.

### 5.3 Coordination Failures

Many potentialities require the simultaneous commitment of multiple actors, none of whom finds it rational to commit unilaterally. This produces a *coordination failure*: the potentiality is visible to all, its value is understood, and yet it remains unactualized because the problem of synchronizing commitment is not solved.

Coordination failures differ from resistance to change: in the former, all parties would benefit from actualization but cannot coordinate; in the latter, some parties benefit from non-actualization and actively resist. The distinction matters because the appropriate Potentic intervention differs: coordination failures call for focal points, pre-commitment devices, and trusted intermediaries; resistance to change calls for different actualization pathways or for changing the distribution of costs and benefits.

### 5.4 Resource and Timing Mismatches

Potentialities have characteristic resource requirements and temporal windows. A potentiality may be real and visible, with no active inhibitors, and yet fail to actualize because:

- The required resources are available but not at the right time or in the right form
- The temporal window for actualization is short and the preparation time required exceeds it
- The actors who possess the resources are not the actors who perceive the potentiality

Resource and timing mismatches are among the most correctable inhibitors — they yield to coordination, financial engineering, and institutional design — but they are also among the most frequently overlooked.

### 5.5 Epistemic Failures

Finally, potentialities fail to actualize because they are incorrectly evaluated — estimated too high (leading to premature commitment and subsequent disappointment) or too low (leading to abandonment of real opportunities).

Epistemic failures are the specific domain where Potentics can contribute most directly: by providing rigorous methods for estimating Π, by designing investigations that efficiently test estimates, and by calibrating learning across domains. The entire apparatus of Π_e — the epistemic metapotentiality — is a response to the systematic problem of epistemic failure.

---

## 6. The Primacy of the Real

### 6.1 A Methodological Commitment

Potentics makes an explicit methodological commitment:

> **A model of a potentiality is valid only if practice confirms it — and a practice is intelligible only if a model illuminates it.**

This *primacy of the real* is neither pure empiricism (which would reject theoretical modeling) nor pure rationalism (which would accept models on logical grounds alone). It is a commitment to the continuous mutual constraint of theory and practice.

This has consequences for how Potentic claims are validated. A potentiality estimate is not confirmed by logical coherence or by the sophistication of the model that generates it. It is confirmed by whether the predicted propensity to actualize matches what is observed when actualization is attempted — including, crucially, by whether designed failures reveal the mechanism of inhibition that the model predicted.

### 6.2 Against Model Reification

A specific danger that the primacy of the real guards against is *model reification*: the confusion of a model of a potentiality with the potentiality itself.

Model reification is endemic in planning, economics, and policy: a projected growth rate is treated as a fact; a cost-benefit ratio is treated as a justification rather than an estimate; a scenario becomes a prediction. In each case, the model has displaced the real potentiality it was meant to illuminate.

Potentics treats all estimates of Π — including its own — as working hypotheses, permanently subject to revision by contact with reality. The notation of "tentative hypothesis, to be tested" is not a rhetorical hedge: it is an expression of the discipline's core commitment.

### 6.3 The Productive Tension

The primacy of the real does not mean that theory is subordinate to practice. It means they are in *productive tension*: theory shapes what to look for in practice; practice reveals what theory has missed. The ideal of Potentics is not the triumph of one over the other but their continuous mutual refinement — the cycle that Peirce called *abduction*, Dewey called *inquiry*, and working scientists and engineers call, more simply, learning.

---

## 7. Fields of Application

### 7.1 Where Potentics Applies

Potentics applies wherever a potentiality is under-exploited — where the propensity of a real possible to actualize falls short of what conditions would permit, due to some combination of inhibitors identifiable by Potentic analysis.

The practical priority is for domains where Π is at least partially *measurable* — where proxies for propensity, effort, and value exist, allowing the framework to generate testable estimates rather than qualitative stories.

### 7.2 Domains with Favorable Measurement Conditions

**Energy and territory.** Renewable energy potentials are among the best-characterized potentialities: solar irradiance, wind speed, hydraulic gradient, and storage capacity are measurable with precision. The gap between physical potential and actualized capacity is documented, and inhibitors (regulatory, financial, institutional) are often identifiable. This is why the MareNostrum architecture — Mediterranean solar exergy transformed into sovereign AI compute — serves as an illustrative case: not because energy is the core of Potentics, but because it offers clean measurement and tractable inhibitor analysis.

**Biological and ecological systems.** Ecosystem resilience, species recovery potential, soil regeneration, and agricultural yield gaps are all potentialities with empirical measurement traditions. The inhibitors (land use, pollution, market structure) are often well-characterized.

**Markets and innovation.** Technology adoption curves, diffusion of innovations (Rogers, 1962), and market formation processes all represent potentiality trajectories. The gap between an innovation's technical potential and its actualized market presence is a canonical Potentic object.

**Urban and territorial development.** Unused land, vacant buildings, underutilized infrastructure, and depopulated territories all represent potentialities whose inhibitors (regulatory, financial, social) are accessible to analysis. The propensity to actualize can be partly measured through demographic and economic data.

### 7.3 Domains with Challenging Measurement

**Institutional and governance potentialities.** The potential for institutional reform, cooperative governance, or policy innovation is real but harder to measure. Propensity can be estimated through historical analogies, stakeholder analysis, and political economy models — but with much wider uncertainty bands.

**Individual and collective human potential.** Education, health, and social mobility research has long attempted to measure unrealized human potential. Potentics can frame this tradition more explicitly around the inhibitor/accelerator structure, particularly the role of resistance to change in perpetuating under-actualization.

**Ideas and paradigm shifts.** The history of science and technology is partly a history of potentialities that took decades to actualize — not for lack of technical feasibility, but because conceptual, institutional, and social inhibitors prevented earlier realization. Characterizing these inhibitors retrospectively can guide the identification of similar patterns in current unexplored territories.

---

## 8. Potentics as a Research Program

### 8.1 Relationship to Predecessor Disciplines

Potentics does not emerge from nowhere. Its most direct intellectual ancestor is cybernetics.

Cybernetics (Wiener, 1948) was the first great attempt at a transdisciplinary science of systems: it unified the study of regulation, control, and communication across biological, mechanical, and social systems. Its central contribution was the concept of *feedback* — the mechanism by which systems use information about their outputs to regulate their inputs.

Cybernetics asks: **how does a system regulate itself?**
Potentics asks: **what could a system become, and how?**

These are not competing questions. The second presupposes the first: understanding what a system could become requires understanding how it currently regulates itself. Potentics inherits from cybernetics the rigorous treatment of systems, feedback, and information — and extends it toward the question of actualization.

| Discipline | Central question | Limitation for Potentics |
|-----------|-----------------|--------------------------|
| Constructor theory | Which transformations are possible or impossible? | Binary physical layer (possible vs impossible); does not model graded potentiality Π above the binary floor |
| Cybernetics | How does a system regulate itself? | Concerned with existing systems, not their potentialities |
| Complexity science | How do patterns emerge? | Describes emergence, does not guide its cultivation |
| Probability theory | How likely is each outcome? | Binary sample space; does not model propensity gradients |
| Decision theory | What is the optimal action given known possibilities? | Separates knowing from doing; assumes fixed possibility space |
| Optimization | What is the best point in a known space? | Does not expand the space or identify invisible possibilities |
| Real options theory | What is the value of an unexploited possibility? | Financial framing; does not address inhibitors or cultivation |
| Strategic foresight | What futures are plausible? | Descriptive; does not generate Π estimates or inhibitor maps |
| Innovation studies | Why do innovations diffuse slowly? | Domain-specific; no unified metric across heterogeneous potentialities |

Potentics proposes to occupy the position left vacant by all of these: a rigorous, iterative, practically-grounded science of how the possible becomes real.

### 8.2 Open Research Questions

- Can Π be unified into a single comparable metric across heterogeneous domains?
- What is the relationship between Π and established concepts (expected utility, propensity, exergy, free energy)?
- How should Π_e be estimated in practice — what proxies are available for the value of investigation?
- Is there a general theory of inhibitor interaction — how do multiple inhibitors compound or cancel?
- Does resistance to change exhibit universal structural features across domains, or is it irreducibly domain-specific?
- What learning rate characterizes different classes of potentialities, and what determines it?
- Can Potentics be formalized mathematically without losing its commitment to the primacy of the real?
- Can **“The Universe is a Networked Learning Computer”** be formalized so that learning means a measurable change in accessible capability topology, and does that formulation produce empirical consequences distinguishable from fixed-law dynamical descriptions?

### 8.2.1 Exploratory cosmological hypothesis — The Universe is a Networked Learning Computer

**Status: exploratory hypothesis — not required by Potentics, not established physics.**

Potentics does not require this hypothesis. It is a speculative research path worth exploring through Rational and Joyful Exploration of The Possible.

The conjecture asks whether the physical Universe itself may be an information-bearing, procedural and distributed computational substrate: not a simulation necessarily executed by an external computer, but the computer itself.

In its stronger form, the hypothesis asks whether the history of the Universe may modify not only its state but the topology of capabilities accessible to subsequent transformations:

```text
possible
→ exploration
→ synthesis
→ realization
→ stabilized capability
→ structure
→ new accessible possibles
```

In this reading, **“the function creates the organ”**: recurrent useful transformations may become progressively embodied in structure, while those structures in turn open new transformations. The **Spirit of Synthesis** names the candidate generative operation connecting dispersed possibilities to ordered, embodied capabilities.

This is **not presented as an established physical theory**. Its scientific value depends entirely on whether it can be formalized sufficiently to generate discriminating, falsifiable consequences and survive Reality Tests. Failure to do so, or repeated conflict with the Real, is itself a legitimate Potentic result and should lead to correction, narrowing, or abandonment of the hypothesis.

#### Expansion (2026-11-08): from a situated Learning Computer to a computational Universe

The conjunction with [*The Network is the Learning Computer*](the_network_is_the_learning_computer.md)
changes the possible **scale**, not the epistemic status, of the conjecture.
Three propositions must remain distinct:

1. **Computational description:** physical systems can be modeled, to varying
   degrees, with computational or informational structures. This alone does
   not entail that the Universe *is* a computer.
2. **Physical information processing:** physics constrains how systems store,
   transform and transmit information. Lloyd (2002) derives computational
   capacity bounds for the Universe; this does not identify a literal global
   program, packet format or learning objective.
3. **Computational ontology:** reality may fundamentally consist of
   computational transformations. This stronger claim remains debated, and
   an even stronger **learning Universe** would need its own definition of
   adaptive capability changes distinguishable from ordinary state evolution.

If one *conditionally adopts* the third proposition, a situated Fractanet
Learning Computer can be interpreted as **an emergent computational
organization within a computational Universe**, not an external machine
simulating Reality. At different scales, traces of earlier transformations
constrain later transformations; localized configurations may preserve
functional structures; interactions may permit new combinations and new
reachable capabilities. Human reflection and packet-based cognitive routing
would then be a specialized late-emerging case of the more general process,
not evidence that stars, particles or the cosmos possess human-like goals,
consciousness, symbolic packet identities, or governed mandates.

The recent [Janus](https://github.com/JeanHuguesRobert/cogentia/blob/main/research/janus_cognitive_gatekeeper.md)
and [Cognitive Packet](https://github.com/JeanHuguesRobert/cogentia/blob/main/research/cognitive_packets.md)
analysis offers a **heuristic**, not a claimed physical isomorphism:

- **Past:** observed traces allow evidence-qualified reconstructions of
  antecedent pathways; history persists without being exhaustively knowable.
- **Present:** some previously separate observations and capacities may be
  combined; the *Spirit of Synthesis* names the emergence of new accessible
  possibilities through such composition.
- **Future:** realized combinations change subsequent reachable paths;
  the organization of those paths is itself revisable, not frozen by the
  present model.

Crucially, **evolution is not automatically learning**. Learning in the
Fractanet sense requires demonstrable, experience-dependent alteration of
future behavior or capability composition with grounded feedback. Neither
increasing cosmic complexity nor ordinary irreversible dynamics, by
itself, supplies such a criterion. Also, causal events in physics are not
literally COP Acts, and physical state is not literally a Cognitive Packet.
The strongest open question is whether a useful scale-independent concept
of *capability formation* can be stated **without** equivocation among
causal dynamics, computation, adaptation and deliberate cognitive learning.

Relevant prior work and objections: Konrad Zuse, *Rechnender Raum* (1969);
Edward Fredkin, *Digital Mechanics* (1990);
[Seth Lloyd, *Computational Capacity of the Universe* (2002)](https://doi.org/10.1103/PhysRevLett.88.237901);
[Seth Lloyd, *The Universe as Quantum Computer* (2013)](https://arxiv.org/abs/1312.4455);
[Wolfram Physics Project](https://wolframinstitute.org/research/wolfram-physics-project);
[Stanford Encyclopedia of Philosophy, *Computation in Physical Systems*](https://plato.stanford.edu/entries/computation-physicalsystems/);
and [Anderson & Piccinini, *Ontic Pancomputationalism* (2024)](https://doi.org/10.1093/9780191872075.003.0009).
This is a conditional conceptual expansion of an existing hypothesis, **not**
an assertion of a new cosmological theory or a mandate to launch simulations.

#### Physical thermodynamics versus metaphorical thermodynamics (2026-11-08)

Maintain a strict epistemic separation. **Physical thermodynamics** concerns
measurable energy, heat, work, entropy, and physical transformations. It
applies literally to computers and networks as physical systems (power,
heat dissipation and resource limits), and to natural systems through the
appropriate physical models. The rise of local organization is not an
exception to thermodynamic constraints.

**Metaphorical thermodynamics** in cognitive, social, organizational or
Potentic reasoning is a heuristic for phenomena such as dissipation of
attention, irreversible decisions, information dispersion, coordination
cost, or resource constraints. These are not automatically thermodynamic
entropy, state functions or conservation laws; in particular "cognitive
entropy" must specify its variables and domain before any mathematical
claim. Analogies with exergy do not make the Possible an energy or
validate conversion formulas between cognitive and physical units.

A formal information-theoretic entropy, when precisely defined over a
probability distribution, is a legitimate mathematical quantity, but its
relationship to physical thermodynamic entropy requires a distinct
physical argument. Do not transfer the second law, physical temperature,
force fields, or universal scaling laws by verbal similarity.

**Informational Gravity** is likewise an explicit metaphor for situated
cognitive-packet routing, not physical gravitation (see
[Cogentia's canonical definition](https://github.com/JeanHuguesRobert/cogentia/blob/main/research/informational_gravity.md)).
The computational-Universe conjecture does not erase these boundaries:
physical substrate, computational description, organizational analogy,
and speculative ontology retain separate claims and standards of evidence.

#### Recursive locality and scale (2026-11-08)

The computational-Universe conjecture also raises a **scale-continuity**
question. [Fractalisation](https://github.com/JeanHuguesRobert/cogentia/blob/main/research/fractalisation_method_hypothesis_2026-11-02.md)
and the [Principle of Locality](https://github.com/JeanHuguesRobert/cogentia/blob/main/research/locality_principle.md)
allow us to consider situated compositions below, at, and above human and
agent scales: neither human cognition nor our Fractanet need be the first or
last organizational level. This is a conjecture about recursively useful
organizational **relations**, not an established infinite geometrical
fractal or a scale-invariant law of physics. In particular, physical
relativistic locality differs from the method's minimum-sufficient-locality
rule; observed large-scale cosmic homogeneity constrains literal universal
spatial fractality. The potential continuity of *mechanisms of capability
formation* is the interesting question, while their material substrates,
constraints and epistemic regimes can differ sharply.

### 8.3 Methodological Commitments

Any Potentic investigation should:

1. **Identify the potentiality precisely** — what possible state of affairs, currently unrealized, is under study?
2. **Estimate Π with explicit assumptions** — what are the dimensions of the estimate, and how uncertain is each?
3. **Evaluate Π_e before committing** — is the investigation itself worth making, and how should it be designed to maximize learning?
4. **Map the inhibitors** — what is preventing actualization, and which inhibitors are addressable?
5. **Design for failure** — structure the investigation so that non-actualization generates as much learning as actualization would.
6. **Update and iterate** — revise estimates in light of results; do not treat initial estimates as more reliable than practice.

---

### Presencology: mapping exploration within The Possible

Potentics maps potentiality: what may actualize, with what propensity, value, effort, reversibility, and inhibitors. A complementary research programme, **Presencology**, studies the presence of entities and explorers within the spaces being considered.

The distinction is structural:

> **Potentics maps what may actualize and with what potentiality.**
>
> **Presencology maps what occupies, has occupied, is expected to occupy, or might occupy relevant regions of those spaces.**

A map of The Possible is not The Possible itself. The Possible is multidimensional and may contain physical, technical, legal, institutional, social, economic, epistemic, and other dimensions. Any usable map is therefore a projection:

\[
\pi_i : \Omega \rightarrow M_i
\]

A **Potentiality Map** estimates structure in such a projection. A corresponding **Presence Map** records or estimates where relevant entities or exploratory agents are, have been, are expected to be, or could be.

Their divergence is potentially informative but not directly arithmetic:

\[
\mathrm{PresenceDensity} \not\Rightarrow \mathrm{Potentiality}
\]

Low presence in a high-potentiality region may indicate under-exploration, but it may also reflect cost, risk, inaccessible dimensions, bad modelling, or rational avoidance. Determining when Potentiality Maps and Presence Maps jointly improve exploration is therefore an explicit research problem.

This yields a sibling relation:

```text
Potentics       -> maps potentialities in projections of The Possible
Presencology    -> maps presences in those projections
Rational Exploration of The Possible
                -> uses both, together with traces, uncertainty and mandate,
                   to decide where and how to explore next
```

The canonical source for this complementary programme is [`presencology.md`](presencology.md).


#### Candidate mechanism: co-presence and recombination of capabilities

A distinct, **unconfirmed causal hypothesis** is that the relevant co-presence
of carriers of complementary capacities can make additional possibles visible
or actionable. Those carriers can be persons, institutions, agents, datasets,
compute, energy, legal powers or other compatible resources. Neither proximity
nor an encounter alone proves increased potentiality.

    separate capacities
      -> relevant co-presence
      -> encounter and possible coordination
      -> recombined, jointly actionable capacity
      -> newly visible or more accessible possibles

Two outcomes must be distinguished: **epistemic visibility** (a possibility
becomes perceptible) and **capacity for actualization** (resources or abilities
become jointly available). Presencology can observe or propose relevant
presence configurations; Potentics asks whether these genuinely change the
accessible possible set or its potentialities. Trust, mandate, timing,
compatibility, incentives and communication remain possible inhibitors.

The local **Olé Olé** service is a candidate field of application, not evidence
that the hypothesis is established: improved perception of nearby presences
*might* facilitate encounters, exchange and capacity recombination. Outcomes
could range from a changed individual plan to a lasting collective project.
Neither the service nor its agents should prescribe encounters or goals to
people by default. The purpose is to increase informed options, subject to
consent and actual observed effects.

*Provenance:* recovered and reconciled from the historical
presencology-capability-recombination branch (2026-07), rather than
promoting its superseded addendum wholesale.

---

## 9. Conclusion

Potentics begins from a simple observation: the possible is poorly served by existing scientific frameworks. Probability theory makes it binary. Optimization assumes it is fixed. Decision theory separates knowing from doing. Cybernetics — the most ambitious predecessor — studies what systems are, not what they could become.

The proposal is correspondingly simple: treat the possible as a proper object of scientific inquiry, with its own concepts (potentiality as scalar quantity, Π as candidate unified metric, Π_e as epistemic metapotentiality), its own epistemology (trial and error as co-productive knowing and doing), and its own taxonomy of obstacles (inhibitors, with resistance to change as the archetype).

The philosophical foundation of this proposal is what the author calls *Possibilism* — the conviction that the rational exploration of what is potentially possible has intrinsic value, independent of whether the potentiality actualizes. Potentics is the attempt to give Possibilism the tools of a research program rather than merely a disposition. Whether it succeeds in being more than philosophy — in generating genuinely useful and empirically testable claims — is itself an open potentiality, appropriately subject to the discipline's own methods.

The framework is explicitly incomplete. Π is not yet unified. The measurement of propensity across heterogeneous domains remains an unsolved problem. The relationship between Potentics and its predecessor traditions — real options theory, strategic foresight, innovation studies, cybernetics — requires further development. These are not objections to publishing a first formulation; they are the research agenda that a first formulation is supposed to open.

---

> **Potentics is proposed as an open research program. All definitions, metrics, and hypotheses are first approximations, subject to revision by contact with practice. Empirical tests, critiques, and extensions from any discipline are invited. The framework will be validated — or not — by whether it proves useful for guiding the rational exploration of real possibilities.**

---

## Acknowledgments

This paper was developed using the *Seconde méthode* — a practice of systematic critical review in which drafts are submitted to independent AI reasoning systems prior to human revision. Anthropic's Claude (Sonnet 4.6) contributed to the structuring and formulation of successive drafts; xAI's Grok provided critical evaluation of earlier versions focused on the MareNostrum architecture, identifying the gap between the disciplinary ambition of Potentics and its thermodynamic instantiation that motivated the present reframing. The author remains solely responsible for all scientific claims.

The conceptual roots of Potentics extend further back: in the author's ongoing development of the philosophy of Possibilism, and in the broader intellectual tradition of cybernetics, which first demonstrated that a rigorous transdisciplinary science of systems was possible.

---

## References

Aristotle. *Metaphysics*, Book Θ (On Potentiality and Actuality). Trans. W. D. Ross. Oxford: Clarendon Press.

Christensen, C. M. (1997). *The Innovator's Dilemma*. Harvard Business Review Press.

Dewey, J. (1938). *Logic: The Theory of Inquiry*. Henry Holt.

Dixit, A. K., & Pindyck, R. S. (1994). *Investment under Uncertainty*. Princeton University Press.

Holland, J. H. (1992). *Adaptation in Natural and Artificial Systems*. MIT Press.

Peirce, C. S. (1878). How to make our ideas clear. *Popular Science Monthly*, 12, 286–302.

Popper, K. R. (1990). *A World of Propensities*. Thoemmes.

Rogers, E. M. (1962). *Diffusion of Innovations*. Free Press.

Simon, H. A. (1962). The architecture of complexity. *Proceedings of the American Philosophical Society*, 106(6), 467–482.

Tainter, J. A. (1988). *The Collapse of Complex Societies*. Cambridge University Press.

Wiener, N. (1948). *Cybernetics: Or Control and Communication in the Animal and the Machine*. MIT Press.

Robert, J. H. (2026). What is Potentics? Toward a science of organized potentials. Institut Mariani / C.O.R.S.I.C.A. [earlier version, superseded by the present paper]

---

*Released under CC BY-SA 4.0. Comments and contributions: jhr@baronsmariani.org | github.com/JeanHuguesRobert/barons-Mariani*
<!-- BEGIN_AUTO: backlinks -->
### Backlinks

*These documents link to this file:*
- [Barons Mariani](../README.md)
- [Capable — Carte doctrinale](../projects/capable/doctrine.md)
- [Concept Index — barons-Mariani](concepts.md)
- [La démocratie spectaculaire](la_democratie_spectaculaire.md)
- [Le Réel, le Virtuel et l’Actuel](le_reel_le_virtuel_et_l_actuel.md)
- [Les morts dialoguent avec les vivants — Notes pour une anthropologie de la présence des morts en Corse](dialogue_vivants_morts_corse_note_preliminaire.md)
- [Lettre à mon ami d’outre-tombe, René Descartes — De la joie d’explorer le Possible](lettre_descartes_joie_explorer_possible.md)
- [Parked: External review of Potentics v1.0-rc1 received — human arbitration pending](../.cogentia/issues/jeanhuguesrobert-barons-mariani/issue-00024.md)
- [Potentics Addendum — The Possible versus possibilities](potentics_the_possible_addendum.md)
- [Principe d’effectivité — Une loi ne vaut que par ses effets](principe_effectivite.md)
- [Quand le Réel répond](quand_le_reel_repond_pkd.md)
- [Research Index — barons-Mariani](index.md)
- [Rossignol — l’âne qui interroge le Réel](rossignol.fr.md)
- [Rossignol — the donkey who questions Reality](rossignol.md)
- [Sailing the Cognitive Waves](cognitive_waves.md)
- [The Booster Principle](booster_principle.md)
- [The Network is the Learning Computer](the_network_is_the_learning_computer.md)
- [Trail — Capable](trails/capable.md)
- [Ubuesque, kafkaïen et Machine à Empêcher](autonomia/grille_ubuesque_kafkaien_machine_a_empecher.md)
- [[Reality Test] FractaCognition récursive — transmettre puis vérifier une leçon entre handlers](https://github.com/JeanHuguesRobert/cogentia/issues/261)
- [Cogentia Workflows](https://github.com/JeanHuguesRobert/cogentia/blob/main/research/cogentia_workflows.md)
- [Cognitive Packets](https://github.com/JeanHuguesRobert/cogentia/blob/main/research/cognitive_packets.md)
- [Continuations and Cognitive Packets — early agent briefing](https://github.com/JeanHuguesRobert/cogentia/blob/main/docs/continuations_and_cognitive_packets_for_agents.md)
- [Fractalisation — Une méthode de composition scalable des capacités d'agir](https://github.com/JeanHuguesRobert/cogentia/blob/main/research/fractalisation_method_hypothesis_2026-11-02.md)
- [FractaXXXX — A Generative Grammar of Possibilities](https://github.com/JeanHuguesRobert/cogentia/blob/main/research/fractaxxxx.md)
<!-- END_AUTO: backlinks -->
