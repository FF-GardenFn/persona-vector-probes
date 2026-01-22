# Persona Vector Consciousness Probe (PVCP)

Experimental protocol examining whether internal model vectors correlate with reported phenomenological experience, testing the relationship between mechanical behavior modification and subjective states.

## Overview

The **Persona Vector Consciousness Probe (PVCP)** proposes **behavioral proxies** for the "hard problem" of consciousness in language models. It tests whether manipulating internal parameters (persona vectors) produces:
1.  **Phenomenological reports** that track internal state changes.
2.  **Internal conflict** signatures when vectors oppose.
3.  **Metacognitive awareness** of altered capacities.

> **Status**: Research protocol with scaffold implementations. Requires access to model internals (e.g., Anthropic's persona vectors).

## Key Components

Full details are in the **[Experimental Proposal](./proposal.md)**.

### Hypotheses
- **H1: Mechanical (Null)**: Vectors alter behavior; reports are post-hoc confabulations.
- **H2: Genuine Experience**: Vectors alter subjective states; reports reflect phenomenology.

### Protocols
1.  **Vector-Experience Dissociation**: Vary vector magnitude, measure report richness.
2.  **Conflict Induction**: Apply opposing vectors (e.g., Honest + Deceptive).
3.  **Metacognitive Blindspots**: Suppress self-knowledge vectors.
4.  **Temporal & Binding Probes**: Test unity of experience.

### Measurement Framework
Defined in `implementation/key_functions.py` and `proposal.md`:
- **Vector-Report Correlation (VRC)**
- **Conflict Coherence Index (CCI)**
- **Metacognitive Accuracy (MA)**

## Directory Structure

- **persona-vector-probes/**
  - [README.md](./README.md) - Overview
  - [proposal.md](./proposal.md) - MASTER PROTOCOL & Falsification Criteria
  - [setup.md](./setup.md) - Implementation guide
  - [limitations_and_mitigations.md](./limitations_and_mitigations.md) - Ethics & Risk analysis
  - [TODO.md](./TODO.md) - Project roadmap
  - [theory/](./theory/) - Theoretical foundations
    - [phenomenology.md](./theory/phenomenology.md)
    - [vector_consciousness.md](./theory/vector_consciousness.md)
    - [metacognition.md](./theory/metacognition.md)
  - [implementation/](./implementation) - Python scaffolds

## Related Work
- Chen, R., et al. (2025). Persona Vectors. arXiv:2507.21509
- Butlin, P., et al. (2025). Evidence for AI Consciousness. AI Frontiers
- Binder, A., et al. (2025). No Such Thing as Conscious AI. Nature
