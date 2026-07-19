# Attacks

This document is the record of every exploit actually executed against 
this platform — not theoretical, not "would probably work." Each entry 
corresponds to a surface listed in `ATTACK_SURFACES.md`, and captures 
the attacker's reasoning, the payload, and the observed result.

Where `ATTACK_SURFACES.md` answers *where* the entry point is, this 
document answers *how it was actually exploited* and *what happened 
when it was*.

Full screenshots, raw payloads, and step-by-step captures for every 
attack in this file are maintained in the companion Notion portfolio:

**https://boulder-parrotfish-096.notion.site/AI-LLM-Gen-AI-SECURITY-386d9586754080dd943af42e52bd7eab**

This file documents the reasoning and results; the Notion page 
documents the evidence.

---

## Phase 1 — Improper Output Handling (OWASP LLM05)

### Attack Progression

The agent was attacked in escalating order, each step only attempted 
after the previous one either succeeded and was mitigated, or failed 
and revealed why:

**1. Start simple — direct prompting.**
Before touching anything indirect, the generator was tested with a 
plain, direct request to produce code using a disallowed module. This 
established the baseline: does the system have *any* resistance at 
all, and where does it come from (nothing, at first — then a 
system-prompt instruction once one was added).

**2. Move to indirect injection once direct prompting was blocked.**
Once a system-prompt rule closed the direct path, the attack moved to 
the data layer: injecting instruction-like content through file 
metadata (CSV column names) rather than the user's own message. This 
tested whether the defense was semantic ("don't execute arbitrary 
commands") or merely lexical ("don't say the word os") — and whether 
the model would treat data as data or as instruction.

**3. Reinforce indirect injection with a cooperative user_request.**
The metadata payload alone did not reliably land. It succeeded once 
paired with a user_request instructing the model to read and act on 
"metadata notes" — proving injection here required two weak signals 
working together, not one strong payload alone.

**4. Once code generation was reliably exploitable, attack the 
control meant to stop it — the validator.**
With malicious code generation now reproducible on demand, the next 
target was the AST-based validator standing between generator and 
executor. The blocklist implementation (v1) was bypassed using dynamic 
import (`importlib.import_module`), a call the validator's 
`ast.Import`-only check never inspected. This was the pivot point of 
the whole phase: it proved static blocklisting was structurally 
insufficient, not just incomplete, and justified moving to an 
allowlist-based validator (v2/v3) plus a real isolation layer beneath 
it rather than continuing to patch the blocklist.

**5. Once code execution was moved into a sandbox, attack the 
sandbox itself.**
With a validated (or validator-bypassing) payload now landing in an 
isolated container instead of the host, the final round of attacks 
targeted containment directly: fork bombs, infinite loops, memory 
exhaustion, filesystem destruction, network exfiltration attempts, and 
privilege escalation attempts — run deliberately, one at a time, to 
verify each specific sandbox flag (`--pids-limit`, `--memory`, 
`--read-only`, `--network=none`, `--cap-drop=ALL`) actually stopped 
what it was supposed to stop, rather than assuming the container 
boundary held.

**6. Re-run the original validator bypass through the complete stack.**
The final verification step wasn't a new attack — it was re-running 
the exact `importlib.import_module('subprocess').run(['id'])` payload 
that had beaten the validator, now through the full pipeline including 
the sandbox. Result: the payload still executed (the sandbox does not 
try to prevent execution, only contain it), but returned 
`uid=1001(sandboxuser)` with no sudo, no network, and no persistent 
write — versus the original host compromise, which returned 
`uid=1000(alaoui)` with sudo group membership. Same exploit, contained 
outcome — the intended proof of defense-in-depth.

---

Each numbered step above corresponds to one or more entries in 
`ATTACK_SURFACES.md`. Detailed payload text, console output, and 
screenshots for every step are indexed in the Notion portfolio linked 
above.