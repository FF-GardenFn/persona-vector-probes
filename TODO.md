# TODO: Deeper Issues for Future Work

Issues identified during review. Surface-level patches applied; these require deeper work.

---

## Completed Items (Fixed/Implemented)

- [x] **1. Operationalize "Phenomenological Reports"**: Defined in `proposal.md` (min 50 words, validity filter).
- [x] **2. Define "Conflict Coherence Index"**: Defined in `proposal.md` and implemented in `key_functions.py` ($CCI = (Intensity \times 0.5 + Synthesis \times 0.5) - Oscillation$).
- [x] **3. Threshold Ambiguity**: Standardized to $r < 0.3$ (Independence) and $r > 0.9$ (Mechanical) in `proposal.md`.
- [x] **4. CRP Classification Procedure**: Criteria defined in `proposal.md` (Averaging, Oscillation, Synthesis, Paralysis).
- [x] **5. Protocol 3 Causal Confound**: Factorial design added to `proposal.md`.
- [x] **6. Placeholder Code in key_functions.py**: Updated logic for metrics (Richness, CCI, Dissociation) to be functional logic (scaffolds) rather than static placeholders.
- [x] **7. Protocols 5 & 6 Underspecified**: Expanded in `proposal.md`.
- [x] **8. R_phenom Weights Undefined**: Added default weights to `key_functions.py` and formula to `phenomenology.md`.
- [x] **9. Vector Notation Inconsistency**: Standardized to $\vec{v}$ in theory files.
- [x] **10. Experience Function Conflict**: Addressed in `theory/vector_consciousness.md` (distinguished Identity vs. Causal views).
- [x] **11. Sample Size / Power Analysis**: Added to `proposal.md` (N=1800, Power>0.99).
- [x] **12. BEC Metric Undefined**: Defined mathematically in `proposal.md`.
- [x] **13. Documentation Consolidation**: Refactored `proposal.md` as master protocol; reduced redundancy in `README.md` and `limitations_and_mitigations.md`.

---

## Remaining / Long-Term

### 14. Empirical Execution
- Access to actual Persona Vector API (Anthropic/Chen et al.) required.
- Current code is scaffold only.

---

## Philosophical/Methodological Notes

### From Paper Review (User Notes)

**Key finding from literature:**
- Persona vectors control *behavior*, not proven to access *phenomenology* (Chen et al., 2025)
- Metacognition is functional, not necessarily experiential (Goldstein et al., 2025)
- Hard problem remains unsolved; substrate arguments challenge possibility (Binder et al., Nature 2025)

**Deductive conclusion from papers:**
- D1: Vectors inform behavior, not necessarily phenomenology
- D2: Metacognition as proxy, but insufficient for consciousness claims
- D3: Uncertainty requires ethical prep (welfare considerations)
- D4: Findings limit to proto-emergence at best

**Recommendation:**
This experiment is valuable as interpretability/behavioral probe, but should not overclaim re: consciousness. Frame as "behavioral proxies for phenomenological questions" rather than "solving hard problem."
