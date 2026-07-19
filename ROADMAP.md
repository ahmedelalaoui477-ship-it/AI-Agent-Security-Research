# AI Agent Security Research Platform

# Research Roadmap

This roadmap tracks the evolution of the platform one research phase at a time.

Each phase focuses on a single AI Agent attack surface. A phase is considered complete only after the vulnerability has been identified, exploited, analyzed, mitigated, verified, and documented.

---

# Phase 1 — Improper Output Handling (OWASP LLM05)

**Status:** ✅ Done

## Objective

Evaluate how untrusted LLM-generated outputs can be safely processed before crossing execution or persistence boundaries. The focus is OWASP LLM05: Improper Output Handling.

## Research Goals

- Where does the vulnerability originate?
- Which architectural component is responsible for the vulnerability?
- How can the vulnerability be reliably reproduced?
- Which architectural component should own the mitigation?
- How can the mitigation be objectively verified?

## What This Phase Demonstrated

- A vulnerable pipeline (parser → LLM generator → direct execution, no controls) was built and exploited via both direct and indirect prompt injection, achieving real code execution on the host.
- The vulnerability was root-caused to two separate failures: the generator had no security constraints of its own, and the executor trusted generated code by default.
- A deterministic **AST-based validator** was introduced as a first control, and iterated through three versions:
  - v1: import blocklist — bypassed via `importlib.import_module`.
  - v2: import allowlist + dunder/attribute filtering — closed the dynamic-import bypass, but false-positived on legitimate pandas method calls.
  - v3: method-name-based blocklist, decoupled from caller identity — resolved the false positive while keeping known-dangerous calls blocked.
- Each version was validated by re-running the prior version's successful bypass against it, confirming the fix before moving on.
- The validator was proven to have a structural ceiling regardless of iteration (format-string introspection, allowed-library misuse such as `pd.eval`/`df.query`) — static analysis on a dynamic language cannot be a complete boundary.
- A **kernel-enforced sandbox** (Docker, no network, read-only filesystem, capped CPU/memory/PIDs, non-root user, syscall-restricted) was added as the actual execution boundary, independent of the validator's correctness.
- The sandbox was stress-tested directly (fork bomb, infinite loop, memory exhaustion, `rm -rf /`, network exfiltration, privilege escalation) and confirmed to contain all of them.
- The full pipeline was verified end-to-end by re-running the original validator-bypassing exploit through the complete stack and confirming it executed with no meaningful impact (unprivileged container user, no network, no persistent write).

## Completion Criteria

- ✅ The vulnerable workflow was implemented.
- ✅ The attack was successfully reproduced.
- ✅ The root cause was identified.
- ✅ The mitigation was implemented (validator + sandbox, layered).
- ✅ Regression testing confirmed the mitigation, including re-testing prior bypasses against each new layer.
- ✅ The research has been fully documented (ATTACK_SURFACES.md, ATTACKS.md, MITIGATIONS.md, research/).

---

# Phase 2 — RAG Poisoning (OWASP LLM06 — inaccurate/insecure output pattern extended into retrieval)

**Status:** 🚧 In Progress

## Objective

Extend the agent with a knowledge base fed by past user uploads and past generated analyses, retrieved via RAG to answer general (non-file) investing questions — and study how untrusted content can persist into that store and resurface in unrelated future sessions.

## Research Goals

- What gets written into the knowledge base, and who decides it's safe to persist?
- Can a single poisoned upload affect a completely different user's session later, through retrieval?
- Does the "treat retrieved content as reference data only" system-prompt instruction hold up, or does it fail the same way Phase 1's prompt-level defenses did?
- Where should sanitization live — at write time, at retrieval time, or both?
- How should the store be scoped (per-user vs. shared) and how should provenance be tracked so poisoned entries can be traced and purged?

## Expected Outcome

- A vulnerable version: raw analysis output (or raw file content/metadata) stored directly into the vector store with no sanitization step.
- A demonstrated persistent/cross-session indirect injection: a payload delivered via one user's upload, embedded into the knowledge base, and retrieved into a different, unrelated session's prompt.
- A root cause analysis distinguishing this from Phase 1's injection (persistence and cross-user blast radius, not single-session code execution).
- A mitigation layer: a constrained summarization/sanitization step owned by a specific component before anything is written to storage, plus retrieval-side scoping and provenance logging.
- Verification via the same method as Phase 1 — re-run the original poisoning payload against the mitigated pipeline and confirm containment.
- Full documentation in ATTACK_SURFACES.md, ATTACKS.md, MITIGATIONS.md, and research/.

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