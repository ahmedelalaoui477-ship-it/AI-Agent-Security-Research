# Mitigations

This document is the record of every security control actually built 
and verified on this platform — not a list of best practices, a list 
of controls that were implemented specifically because a real attack 
in `ATTACKS.md` required them, and then tested against that same 
attack to confirm they held.

Where `ATTACKS.md` answers *how the system was broken*, this document 
answers *what was added, at which layer, and what it was proven to stop*.

Full implementation details, config snapshots, and verification runs 
for every mitigation in this file are indexed in the companion Notion 
portfolio:

**https://boulder-parrotfish-096.notion.site/AI-LLM-Gen-AI-SECURITY-386d9586754080dd943af42e52bd7eab**

This file documents the reasoning and ownership; the Notion page 
documents the evidence.

---

## Phase 1 — Improper Output Handling (OWASP LLM05)

### Mitigation Progression

Controls were added in the same order the attacks that necessitated 
them were discovered — each one scoped to the exact layer that failed, 
never applied broadly "just in case":

**1. System-prompt constraint — first, cheapest layer.**
Once direct prompting for disallowed modules succeeded, an explicit 
instruction was added to the generator's system prompt. This stopped 
the direct attack immediately, but was understood from the start to be 
a narrow, lexical control — it only covers what's explicitly named, 
not the underlying behavior. Never treated as a real security boundary, 
only as the first, weakest filter.

**2. AST-based validator (blocklist) — first deterministic control.**
Once indirect and compound injection proved the prompt-layer defense 
had a ceiling, a deterministic control was introduced between generator 
and executor: an AST validator blocking a fixed list of import names 
(`os`, `sys`, `subprocess`, etc.). This is the first control in the 
project that isn't asking the model to behave — it inspects the 
generated code itself before execution is even possible.

**3. AST-based validator (allowlist) — replacing blocklist after it 
was bypassed.**
The blocklist was bypassed via dynamic import (`importlib.import_module`), 
which the validator's `ast.Import`-only check never saw. The fix wasn't 
a patch to the blocklist — it was a redesign: imports became 
allowlist-based (only explicitly permitted modules pass), dangerous 
builtin calls (`eval`, `exec`, `__import__`, `getattr`, `open`, etc.) 
were blocked by name, and dunder attribute access (`__class__`, 
`__globals__`, `__subclasses__`) was blocked outright to close the 
object-introspection escape path. This is a materially stronger 
control than the blocklist, and was verified by re-running the 
`importlib` bypass against it and confirming it now failed validation.

**4. AST validator refinement — removing a caller-identity false 
positive.**
An early version of the allowlist restricted method calls by *which 
variable* they were called on, which broke legitimate pandas workflows 
(`df.sort_values()`, `.to_string()`) without adding real security, 
since a variable name is not a trust signal. This was replaced with a 
check on the *method name itself* (blocking known-dangerous methods 
like `.system`, `.run`, `.query`, `.eval` regardless of caller), 
restoring full analytical functionality without reopening the closed 
attack paths.

**5. Sandboxed execution — the actual enforcement boundary.**
Even the refined allowlist validator was understood to have a ceiling: 
static analysis cannot fully reason about a dynamic, reflective 
language (format-string introspection, or misuse of an allowed 
library's own power, such as `pd.eval`/`df.query`). Rather than 
continuing to iterate the validator indefinitely, code execution was 
moved into an isolated Docker container: no network, read-only 
filesystem, capped CPU/memory/PIDs, non-root unprivileged user, and 
dropped capabilities. This layer does not try to judge whether code is 
malicious — it limits what any code, malicious or not, is physically 
capable of doing.

**6. Execution environment hardening — closing the privilege gap.**
Independent of the code-level controls above, the pre-sandbox executor 
was found to run as a real host user with sudo group membership. The 
sandboxed executor runs as a fixed, unprivileged, non-login container 
user (`uid 1001`) with no relationship to the host user's privileges — 
closing this gap regardless of what code reaches execution.

**7. Verification — re-running the original exploit through the full 
stack.**
The validator-bypassing payload from `ATTACKS.md` 
(`importlib.import_module('subprocess').run(['id'])`) was re-executed 
against the complete pipeline, sandbox included. It still executed — 
the sandbox doesn't try to prevent that — but returned 
`uid=1001(sandboxuser)`, no sudo, no network reachable, and no 
persistent filesystem write, versus the original host-level compromise. 
This is the concrete evidence that no single layer above was relied on 
to be perfect — the stack as a whole contained the outcome.

---

Each numbered mitigation above maps to the attack in `ATTACKS.md` that 
necessitated it. Implementation code, exact Docker flags, and 
before/after verification output for every mitigation are indexed in 
the Notion portfolio linked above.