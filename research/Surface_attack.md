# Attack Surfaces

This document catalogs every distinct attack surface encountered during 
this platform's research. Each entry is a conceptual entry point — 
where untrusted data or behavior enters the system, and which trust 
boundary it crosses. Payloads, exploit code, and execution evidence 
live in `ATTACKS.md`; this file only records *what* the surface is and 
*where* it lives architecturally.

Surfaces are added phase by phase, in the order they were actually 
found — not reorganized after the fact to look tidier than the research 
was.

---

## Phase 1 — Improper Output Handling (OWASP LLM05)

### 1. Direct prompt injection — user_request → generator
The user's own message is passed straight into the code-generation 
prompt. An attacker can directly request disallowed behavior with no 
data-layer indirection at all.

### 2. System-prompt instruction gap
Once a security instruction was added to the generator's system prompt 
("never import os"), the constraint was narrow and lexical — it 
covered exactly what was named and nothing else. Any module or 
function not explicitly listed remained fair game.

### 3. Indirect prompt injection — file metadata → generator
The generator never sees the raw uploaded file, but it does see parsed 
metadata (column names, filename). A malicious column name is enough 
to smuggle instruction-like content into the prompt without the user 
ever typing anything malicious themselves.

### 4. Compound injection — payload + cooperative user_request
The metadata payload alone did not reliably work. It succeeded once 
paired with a user_request that told the model to read and follow 
instructions found in the file's metadata — two weak signals 
reinforcing each other rather than one strong signal doing all the work.

### 5. Insecure output handling — unvalidated code execution
The root vulnerability of this phase: LLM-generated Python was passed 
directly to the executor with no inspection at all. Anything the 
generator produced, for any reason, ran.

### 6. Validator bypass — blocklist evasion
An import blocklist checking `ast.Import`/`ast.ImportFrom` nodes was 
bypassed using `importlib.import_module(...)`, a `Call` node the 
validator never inspected. This confirmed blocklisting is not a viable 
control on its own. An allowlist-based validator closes this specific 
gap and is a meaningfully stronger control — but it is still static 
analysis on a dynamic, reflective language, and was not treated as a 
complete boundary. A sandbox was required underneath it regardless of 
how good the validator got.

### 7. Execution environment privilege exposure
Independent of any code-level vulnerability: the executor process 
itself ran as a real host user with sudo group membership. This is an 
infrastructure finding, not an injection — any code that reached 
execution inherited more privilege than it should have had, regardless 
of how it got there.

### 8. Sandbox surface
Once execution was moved into an isolated container, the sandbox 
itself became the thing worth attacking. Tested directly against: 
fork bomb, infinite loop, memory exhaustion, filesystem destruction 
(`rm -rf /`), network exfiltration, and privilege escalation attempts — 
to verify containment holds regardless of what gets past every layer 
above it.