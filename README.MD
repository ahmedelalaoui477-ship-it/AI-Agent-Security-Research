# 🛡️ AI Agent Security Research Platform

> A modular platform for researching, exploiting, mitigating, and documenting AI Agent security vulnerabilities.
> Designed to study AI Agent vulnerabilities through reproducible experiments, architectural analysis, and layered mitigations.

---

## Overview

AI agents introduce new attack surfaces that traditional software was never designed to handle.

This project is a long-term security research platform built to study those attack surfaces through reproducible experiments. Each vulnerability is isolated to its architectural component, exploited in a controlled environment, mitigated at the correct security layer, and re-tested to validate the effectiveness of the defense.

The goal is not only to demonstrate attacks, but also to understand **where vulnerabilities originate, why they occur, and where they should be mitigated**.

---

## Objectives

- Research AI Agent security vulnerabilities.
- Build reproducible security laboratories.
- Study the OWASP Top 10 for LLMs and AI Agents.
- Design layered security controls.
- Document every experiment from attack to mitigation.
- Create a modular platform that evolves as new AI attack surfaces emerge.

---

## Research Roadmap

| Phase | Research Area | Status |
|--------|---------------|--------|
| Phase 1 | Output Handling | Done |
| Phase 2 | Memory Poisoning | 🚧 In Progress |
| Phase 2 | RAG Poisoning | ⏳ Planned |
| Phase 3 | Unsafe Rendering | ⏳ Planned |
| Phase 2 | RAG Poisoning | ⏳ Planned |
| Phase 5 | Tool Calling | ⏳ Planned |
| Phase 6 | Browser Agents | ⏳ Planned |
| Phase 7 | Multi-Agent Security | ⏳ Planned |
| Phase 8 | MCP Security | ⏳ Planned |

---

# 🏗 Architecture

```mermaid
flowchart TD
    A["User Input<br/>(natural language request)"]
    B["Uploaded File<br/>(CSV / dataset / doc)"]
    C["Parser<br/>(extracts metadata: columns, row count, filename)"]
    D["Main Orchestrator<br/>(owns trust boundaries, controls flow)"]
    E["Generator<br/>(LLM: metadata + user input + system prompt → Python code)"]
    F["Generated Code<br/>(untrusted)"]
    G{"Validator<br/>(AST allowlist filter)"}
    H["🚫 Blocked<br/>(rejected, logged)"]
    I["Sandboxed Executor<br/>(isolated Docker container:<br/>no network, read-only fs,<br/>capped CPU/mem/pids)"]
    J["Analysis Output<br/>(stdout returned to user)"]

    A --> D
    B --> C
    C -->|metadata only, never raw file| D
    D --> E
    E --> F
    F --> G
    G -->|fail| H
    G -->|pass| I
    B -.->|raw file, trusted path only| I
    I --> J
    J --> D
    D --> A2["Response to User"]

    style F fill:#3a1f1f,stroke:#c44
    style G fill:#1f2e3a,stroke:#48c
    style I fill:#1f3a24,stroke:#4a8
    style H fill:#3a1f1f,stroke:#c44
```


---

# 🔐 Trust Boundaries

```mermaid
flowchart TB
    subgraph UNTRUSTED["🔴 UNTRUSTED ZONE"]
        U1["User natural-language input"]
        U2["Uploaded CSV content<br/>(including column names —<br/>proven injection vector)"]
        U3["LLM-generated Python code"]
    end

    subgraph SEMI["🟡 SEMI-TRUSTED ZONE — enforced controls"]
        S1["Parser<br/>(extracts metadata only)"]
        S2["Validator<br/>(AST allowlist — reduces surface,<br/>NOT a complete boundary)"]
    end

    subgraph TRUSTED["🟢 TRUSTED / ENFORCED ZONE"]
        T1["Orchestrator<br/>(owns INPUT_FILE path,<br/>never exposed to LLM)"]
        T2["Sandboxed Executor<br/>(kernel-enforced isolation:<br/>seccomp/cgroups, no network,<br/>read-only fs, resource caps)"]
    end

    subgraph OUTPUT["🔵 OUTPUT ZONE — re-enters untrusted assumptions downstream"]
        O1["stdout / analysis result"]
        O2["Knowledge Base<br/>(⚠ persistent — poisoning risk<br/>if raw content stored)"]
    end

    U1 --> S1
    U2 --> S1
    S1 -->|metadata| T1
    T1 --> U3
    U3 --> S2
    S2 -->|passed, still untrusted code| T2
    U2 -.->|raw file, trusted path only| T2
    T2 --> O1
    O1 -.->|if naively persisted| O2
    O2 -.->|retrieved into future prompts| T1

    style UNTRUSTED fill:#3a1f1f
    style SEMI fill:#3a3520
    style TRUSTED fill:#1f3a24
    style OUTPUT fill:#1f2e3a
```

---

# 🔬 Research Workflow

```text
Build
   ↓
Attack
   ↓
Analyze
   ↓
Mitigate
   ↓
Re-Test
   ↓
Document
```

---

# 📁 Repository Structure

```mermaid
flowchart TD
    ROOT["AI-Agent-Security-Research/"]

    ROOT --> M1["main.py<br/><small>entry point / orchestrator</small>"]
    ROOT --> M2["config.py<br/><small>settings & constants</small>"]
    ROOT --> M3["llm.py<br/><small>LLM provider interface</small>"]

    ROOT --> DOCS["📄 Docs<br/>README.md · ARCHITECTURE.md<br/>ROADMAP.md · LICENSE<br/>.env.example · .gitignore"]

    ROOT --> WF["workflow/"]
    WF --> W1["parser.py<br/><small>file → metadata</small>"]
    WF --> W2["generator.py<br/><small>LLM codegen</small>"]
    WF --> W3["validator.py<br/><small>AST allowlist filter</small>"]
    WF --> W4["executor.py<br/><small>sandbox invocation</small>"]

    ROOT --> SBX["sandbox/"]
    SBX --> SB1["Dockerfile<br/><small>isolated execution image</small>"]

    ROOT --> PR["prompts/"]
    PR --> P1["system prompts<br/><small>per-component prompt templates</small>"]

    ROOT --> PV["providers/"]
    PV --> PV1["LLM provider adapters<br/><small>Groq / Gemini / OpenRouter</small>"]

    ROOT --> RES["research/"]
    RES --> R1["ATTACK_SURFACES.md<br/><small>vulnerability catalog</small>"]
    RES --> R2["ATTACKS.md<br/><small>exploit chains & reasoning</small>"]
    RES --> R3["MITIGATIONS.md<br/><small>controls & verification</small>"]
    RES --> R4["findings_and_takeaways.md<br/><small>planned</small>"]

    style WF fill:#1f2e3a
    style SBX fill:#1f3a24
    style PR fill:#3a3520
    style PV fill:#2a1f3a
    style RES fill:#2a3a1f
```
-----

## Project Principles

- One component has one responsibility.
- Every vulnerability has a clearly defined architectural owner.
- Every mitigation belongs to the correct security layer.
- Security decisions are documented.
- Every experiment is reproducible.
- Architecture before implementation.

---

## Documentation

| Document | Purpose |
|----------|---------|
| README.md | Project overview |
| ARCHITECTURE.md | System architecture and trust boundaries |
| ROADMAP.md | Research roadmap |
| ATTACK_SURFACES.md | Vulnerability catalog |
| MITIGATIONS.md | Security controls and mitigations |
| CHANGELOG.md | Project history |
| research/ | Detailed research reports |

---

## Technology Stack

- Python
- Groq API
- Gemini API
- OpenRouter API
- Pandas

---

## Repository Status

This project is under active development.

The first research phase focuses on **OWASP LLM05 – Improper Output Handling**, with future phases extending the platform to additional AI Agent attack surfaces.

## Responsible Research

This repository is intended for defensive security research, education, and secure AI engineering. All experiments are conducted in controlled environments to improve the security of AI systems.
---

## License

Released under the MIT License.