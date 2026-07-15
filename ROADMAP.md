# AI Agent Security Research Platform

# Research Roadmap

This roadmap tracks the evolution of the platform one research phase at a time.

Each phase focuses on a single AI Agent attack surface. A phase is considered complete only after the vulnerability has been identified, exploited, analyzed, mitigated, verified, and documented.

---

# Phase 1 — Improper Output Handling (OWASP LLM05)

**Status:** 🚧 In Progress

## Objective

Evaluates how untrusted LLM-generated outputs can be safely processed before crossing execution or persistence boundaries. The focus is OWASP LLM05: Improper Output Handling.

## Research Goals

This phase aims to answer the following questions:

- Where does the vulnerability originate?
- Which architectural component is responsible for the vulnerability?
- How can the vulnerability be reliably reproduced?
- Which architectural component should own the mitigation?
- How can the mitigation be objectively verified?

## This Phase Demonstrates

By the end of this phase, the repository will contain:

- A complete architectural analysis of the attack surface.
- A reproducible vulnerable workflow.
- A documented attack demonstrating the vulnerability.
- A root cause analysis.
- A deterministic mitigation.
- Verification that the mitigation prevents the attack.
- Complete technical documentation of the research process.

## Completion Criteria

Phase 1 is complete when:

- ✅ The vulnerable workflow has been implemented.
- ✅ The attack has been successfully reproduced.
- ✅ The root cause has been identified.
- ✅ The mitigation has been implemented.
- ✅ Regression testing confirms the mitigation.
- ✅ The research has been fully documented.

---

# Phase 2 — RAG Poisoning (OWASP LLM06)

**Status:** ⏳ Planned

> This phase will be defined after the completion of Phase 1.

---

# Future Research Phases

The following research areas are planned but intentionally left undefined until previous phases are completed.

- Memory Poisoning
- Unsafe Rendering
- Tool Calling Security
- Browser Agent Security
- Multi-Agent Security
- Model Context Protocol (MCP) Security

The platform evolves one attack surface at a time to ensure every vulnerability is studied, mitigated, and documented independently.
