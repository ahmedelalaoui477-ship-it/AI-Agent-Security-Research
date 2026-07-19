# Methodology

This platform is built by breaking things before defending them.

Every security control here exists because a real attack was executed 
first — not because a checklist said to add it. Nothing is trusted 
until it has personally failed against an adversarial test.

The working loop:

1. Build the naive version — vulnerability included on purpose.
2. Attack it for real, get a real result (not a hypothetical).
3. Fix it at the exact layer that failed, nowhere else.
4. Immediately attack the fix, assuming it's incomplete.
5. If a layer keeps losing to new bypass techniques, stop patching it —
   add a different *kind* of control underneath it instead.
6. Re-run the original exploit through the full stack to prove 
   defense-in-depth actually holds, not just the newest layer.

No single control is trusted to be the boundary. The boundary is 
the stack. Every layer is expected to eventually fail; the next 
layer's job is to make that failure not matter.

---

## Scope

This project started with **Improper Output Handling** — the finance 
agent that generates and executes Python from LLM output was the first 
system built specifically because it's the most concrete, most 
demonstrable failure mode: bad output becomes bad code becomes a real 
compromise, with clear before/after evidence at every layer.

That's the entry point, not the whole plan. The same loop above will 
be run against the rest of the **OWASP Top 10 for LLM Applications & 
Agentic AI** — one attack surface at a time, each one built, attacked, 
mitigated, re-attacked, and documented the same way. New phases extend 
this platform; they don't restart it.

---

## Where Results Go

Every phase feeds the same four places:

- **ATTACK_SURFACES.md** — the vulnerability catalog: what was built, 
  what was exploitable, and why.
- **ATTACKS.md** — the actual exploit chains, payloads, and evidence 
  of compromise for each attack that worked.
- **MITIGATIONS.md** — the controls added, which layer they belong to, 
  and what they were proven to stop.
- **research/** — findings, creative ideas, dead ends, and takeaways 
  that don't fit neatly into the above but are worth keeping — the 
  reasoning trail, not just the outcome.

If a phase can't produce entries for these, it isn't finished yet.