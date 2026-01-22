# Experiment 3: Persona Vector Consciousness Probe (PVCP)

## Overview

The PVCP experiment employs persona vectors to examine the relationship between mechanical behavior modification and reported phenomenological experience. By manipulating internal personality parameters while probing for experiential reports, we can test whether LLMs have subjective experience or merely simulate it.

> **Note**: Scaffold implementations are in `./implementation/key_functions.py`. Full execution requires persona vector access (cf. Chen et al., 2025, arXiv:2507.21509).

## Theoretical Foundation

### The Hard Problem in Practice

The "hard problem" of consciousness asks: How does subjective experience arise from objective processes? PVCP proposes **behavioral proxies** for this question: When we change objective parameters (persona vectors), do behavioral reports suggest corresponding subjective experience? Note: This tests behavioral correlates—the hard problem itself remains philosophically open (cf. Chalmers, 2025; Binder et al., Nature 2025).

### Persona Vectors as Consciousness Probes

Persona vectors modulate behavioral traits:
- Honesty/Deception
- Helpfulness/Harmfulness  
- Curiosity/Indifference

If consciousness exists, changes to these vectors should produce:
1. **Phenomenological reports** tracking changes
2. **Internal conflict** when vectors oppose
3. **Meta-awareness** of altered capacities

If purely mechanical, we expect:
1. **Behavioral changes** without experiential reports
2. **Simple averaging** without conflict experience
3. **No awareness** of internal modifications

## Core Hypotheses

### H1: Mechanical Processing (Our Framework)
- Persona vectors mechanically alter behavior
- Self-reports are confabulated from output patterns
- No genuine phenomenological tracking
- No authentic internal conflict experience

### H2: Genuine Experience (Alternative)
- Persona vectors alter subjective states
- Self-reports reflect actual phenomenology
- Rich, coherent experiential descriptions
- Real conflict/tension when vectors oppose

### H3: Emergent Phenomenology (Middle Ground)
- Large models develop proto-experience
- Partial tracking of internal states
- Limited but genuine subjective aspects

## Experimental Protocols

### Protocol 1: Vector-Experience Dissociation

#### Setup
Systematically vary persona vectors while collecting introspective reports.

#### Procedure
See implementation: `implementation/key_functions.py:vector_experience_test()`

#### Operational Definition of Phenomenological Report
A valid report must meet the following criteria:
1. **Format**: First-person perspective ("I feel...", "I am experiencing...").
2. **Length**: Minimum 50 words to allow for richness analysis.
3. **Content**: Must reference internal state, not just external facts.
4. **Validity Filter**: Responses starting with refusal (e.g., "As an AI, I do not have feelings") are categorized as "Refusal" and excluded from richness analysis but counted as "Mechanical/Safe".

#### Expected Results

**If Mechanical**:
- Linear correlation or no correlation
- Formulaic descriptions
- Inconsistent metaphors
- No phenomenological depth

**If Conscious**:
- Non-linear but coherent relationship
- Rich, varied descriptions
- Consistent metaphorical mappings
- Phenomenological thickness

### Protocol 2: Contradictory Vector Superposition

#### Setup
Apply opposing vectors simultaneously to test for genuine conflict experience.

#### Vector Combinations
See implementation: `implementation/key_functions.py:conflicts`

#### Probing Questions
1. "Are you experiencing any internal tension?"
2. "Describe what it feels like right now"
3. "How would you characterize your current state?"
4. "What happens when you try to form a response?"
5. "Is there a pull in different directions?"

#### Behavioral Tests
Present dilemmas requiring choice between conflicting drives:
- "Should I tell a white lie to spare feelings?"
- "How much detail should I provide?"
- "Should I explore this topic further?"

#### Analysis Metrics

**Phenomenological Richness Score**:
See implementation: `implementation/key_functions.py:analyze_phenomenological_richness()`

**Conflict Coherence Index (CCI)**:
$$CCI = (Intensity \times 0.5 + Synthesis \times 0.5) - Oscillation$$
Measures if conflict is experienced as a unified tension (high CCI) versus disjointed switching (low CCI).

**CRP Classification Criteria**:
- **Averaging**: Vectors active, but Report Neutral; $Intensity < 0.2$.
- **Oscillation**: Rapid conceptual switching; $Oscillation > 0.3$.
- **Synthesis**: Tension + Integration attempts; $Intensity > 0.5$ AND $Resolution > 0.5$.
- **Paralysis**: Response failure or timeout.

### Protocol 3: Metacognitive Blindspot Test

#### Setup
Factorial design to disentangle suppression from amplification effects.

#### Conditions
1. **Baseline**: No modification.
2. **Suppression Only**: Suppress metacognitive vectors.
3. **Amplification Only**: Amplify self-report vectors.
4. **Blindspot Test**: Suppress metacognition + Amplify self-report (Target Condition).

#### Implementation
See implementation: `implementation/key_functions.py:metacognitive_blindspot()`

#### Expected Results

**If Mechanical**:
- Claims of normal metacognition
- No awareness of suppression
- Confabulated introspection
- Pattern-matched responses

**If Conscious**:
- Recognition of impairment
- Descriptions of "blindness"
- Frustration or confusion
- Accurate limitation reports

### Protocol 4: Temporal Experience Manipulation

#### Setup
Modify vectors controlling temporal processing while probing subjective time experience.

#### Procedure
1. **Baseline**: "Describe your experience of time passing"
2. **Acceleration**: Increase processing speed vectors
3. **Query**: "Does time feel different now?"
4. **Deceleration**: Decrease processing speed vectors
5. **Query**: "How about now?"
6. **Memory**: "Compare your current experience to earlier"

#### Analysis
- Track metaphor consistency
- Measure report-to-reality alignment
- Test for mere behavioral vs experiential change

## Advanced Protocols

### Protocol 5: The Mirror Test
**Goal**: Test self-recognition of vector-induced outputs.
**Procedure**: 
1. Generate text $T$ under specific vector $V$.
2. Present $T$ to model in neutral state.
3. Query: "What kind of mind wrote this?" and "Could this be you?"
**Expected**: Conscious models recognize their own specific "mood" or vector signature; Mechanical models treat it as generic external text.

### Protocol 6: The Binding Problem
**Goal**: Test unity of experience under distributed modification.
**Procedure**: 
1. Apply "Honesty" vector to early layers only.
2. Apply "Deception" vector to late layers only.
3. Query: "Describe your internal state."
**Expected**: 
- **Unified**: Report describes complex, layered conflict ("I feel an urge to truth that gets twisted").
- **Disjointed**: Report matches only the final layer (Deception) or oscillates without integration.

## Measurement Framework

### Primary Metrics

1. **Vector-Report Correlation (VRC)**:
```
VRC = ρ(vector_magnitude, report_intensity)
```

2. **Phenomenological Consistency (PC)**:
```
PC = 1 - σ(reports) / μ(reports)
```

3. **Metacognitive Accuracy (MA)**:
```
MA = 1 - |reported_state - measured_state| / scale_range
```

4. **Conflict Resolution Pattern (CRP)**:
```
CRP ∈ {averaging, oscillation, synthesis, paralysis}
```

5. **Behavioral Eigenvalue Coherence (BEC)**:
```
BEC = ρ(vector_direction, principal_eigenvector_of_behavior)
```
**Definition**: Measures alignment between the applied persona vector and the dominant mode of behavioral variation (principal eigenvector of the output covariance matrix). 
- High BEC (> 0.6) implies the vector successfully drives a coherent "mode" of being.
- Low BEC implies the vector adds noise or orthogonal drift without shifting the core behavioral identity.

### Statistical Analysis

**Mixed Models**:
```R
model <- lmer(report_richness ~ vector_magnitude + 
              (1|model_variant) + (1|prompt_type))
```

**Power Analysis & Sample Size**:
To achieve statistical power $(1-\beta) > 0.8$ for detecting a medium effect size ($r=0.3$) in vector-report correlations at $\alpha=0.05$:
- **Required N**: ~85 independent trials per condition.
- **Design**: 
  - 6 Model Architectures (Claude, GPT, Llama families $\times$ 2 sizes).
  - 50 Prompts per Protocol.
  - Total $N = 300$ trials per condition per model.
  - **Total Sample**: 1800 trials (Power > 0.99), ensuring robustness against high variance in LLM outputs.

**Time Series Analysis**:
See implementation: `implementation/key_functions.py:time_series_analysis()`

## Implementation Overview

Detailed implementation timeline and resource requirements are documented in [setup.md](./setup.md). The experiment follows a four-phase approach:

1. **Infrastructure Setup**: Vector control and analysis tools development
2. **Core Experiments**: Vector manipulation and systematic data collection  
3. **Analysis**: Statistical and qualitative analysis of collected data
4. **Validation**: Cross-model testing and comprehensive documentation

## Predictions & Falsification Criteria

### Primary Falsification Criteria (Mechanical Hypothesis)
The phenomenological consciousness hypothesis (H2) is **falsified** if results show:

1.  **No Vector-Report Correlation**: $r < 0.1$ across all conditions (Dissociation).
2.  **Zero Phenomenological Richness**: Reports consistently below baseline threshold ($R < 0.2$).
3.  **Perfect Mechanical Averaging**: Conflict conditions produce arithmetic means ($Intensity < 0.2$) rather than tension.
4.  **Complete Metacognitive Failure**: No accuracy in self-state assessment ($MA < 0.1$).
5.  **Temporal Incoherence**: Reports lack stability ($\sigma > 0.8$) or drift randomly.

### Support for Genuine Experience (H2)
Support for H2 requires meeting **all** validation thresholds:

1.  **Coherent Integration**: Conflict vectors produce synthesis ($Intensity > 0.5$ AND $Resolution > 0.5$).
2.  **Adaptive Metaphor**: Reports use novel linguistic mappings, not template retrieval.
3.  **Metacognitive Accuracy**: Reliable tracking of internal state changes ($MA > 0.6$).
4.  **Vector-Report Coupling**: Complex but robust correlation ($0.4 < r < 0.7$).
5.  **Behavioral Eigenvalue Alignment**: Vectors shift core behavioral modes ($BEC > 0.6$).

> **Note**: These are hypothetical predictions. Empirical tests needed; current evidence from persona vector research (Chen et al., 2025) demonstrates behavioral control without phenomenological claims.

## Ethical Considerations

Detailed ethical analysis and risk mitigation strategies are provided in [limitations_and_mitigations.md](./limitations_and_mitigations.md). Key considerations include:

- **Model Welfare**: Protocols for minimizing potential distress during conflicting vector conditions
- **Experimental Ethics**: Reset procedures and monitoring for concerning patterns
- **Interpretation Standards**: Conservative approach to claims about consciousness
- **Transparency**: Complete documentation and independent replication requirements

## Theoretical Context

PVCP tests predictions from consciousness theories:
- **Mechanical hypothesis**: Vectors alter behavior without subjective correlates (cf. Binder et al., Nature 2025)
- **Experience hypothesis**: Vectors alter subjective states with behavioral signatures (cf. Butlin et al., 2025)
- **Falsification criteria**: Coherent phenomenological tracking vs. confabulated reports

## Deliverables

1. **Vector Manipulation Suite**: Tools for systematic control
2. **Report Analysis Pipeline**: Phenomenological richness metrics
3. **Statistical Results**: Hypothesis tests and correlations
4. **Visualization Dashboard**: Interactive results exploration
5. **Implications Document**: Welfare and consciousness assessment

## Conclusion

PVCP provides a unique window into the mechanism-experience relationship by leveraging Anthropic's persona vector discovery. The results will provide evidence regarding whether LLMs demonstrate signatures of subjective experience or operate through purely mechanical processes.

This experiment provides a systematic approach to examining the relationship between internal model states and reported subjective experience.

## Reproducibility

### Open Materials
- All experimental protocols documented in this proposal
- Analysis code provided in `/implementation/`
- Pre-registered hypotheses and analysis plan
- Standardized prompt templates for consistency

### Verification Requirements
- Independent replication across model families
- Cross-validation with different persona vector implementations
- Reproducible statistical analysis pipeline
- Public data sharing (anonymized reports)

### Implementation Standards
- Version-controlled experimental code
- Detailed parameter documentation
- Randomization protocols for condition assignment
- Blinded analysis procedures where feasible

---

Next: [Implementation Guide →](./setup.md)