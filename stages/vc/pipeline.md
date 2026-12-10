# VC Track: Pipeline and Gates

Source: *The Sourcing and Diligence Method*, Deep Venture Partners, July 2026 v2 (the "guide"). Track name in the engine: `vc` (`aiddp_gate.py init --track vc`, or `aiddp_new_deal.py --track vc`).

## Phases (in the guide's order) and where the guide sections land

| # | Phase (folder) | Guide section | Agent | Reviewer | Produces |
|---|---|---|---|---|---|
| 1 | `sourcing` | 1 Sourcing | `agents/vc/sourcing-agent.md` | Compliance/MNPI (data cleared for use) | thesis, candidate pool, filter-stage counts, kill log, escalations |
| 2 | `screening` | 2 One-minute triage, 3 Gated screen | `agents/vc/screening-agent.md` | `agents/vc/verification-agent.md` | triage log, screen notes (6 gates, red team), verdicts |
| 3 | `diligence` | 4 Diligence and verification | `agents/vc/diligence-agent.md` | `agents/vc/verification-agent.md` | deal packet, verification checklist |
| 4 | `outreach` | 5 First-contact outreach | `agents/vc/outreach-agent.md` | `agents/vc/verification-agent.md` | verified drafts (human sends), sent/reply log |
| 5 | `call` | 6 Docket and call card, 7 Running the call | `agents/vc/call-prep-agent.md` | `agents/vc/verification-agent.md` | docket, call card, call note |
| 6 | `decision` | 8 Decision and the lessons loop | `agents/vc/decision-lessons-agent.md` | `agents/vc/verification-agent.md` | decision record, revival trigger, sector note, proposed rule change |

**Every phase has a human-approval gate** (agreed). The engine blocks writes
into phase N's folder until gates 1..N-1 are approved. Approving a phase
unlocks the next.

## Execution

Linear. Unlike the PE Underwriting swarm there is no parallel stage: each
phase's output is the next phase's input. Within a phase, work is per
candidate and can be batched.

```
sourcing -> screening -> diligence -> outreach -> call -> decision
   |           |            |           |         |         |
  gate        gate         gate        gate      gate      gate
```

## Backward loops (documented, not engine-enforced)

- **Layer-0 kill** (three inventor indexes return zero on "what is filed"): kill before outreach, log a revival trigger.
- **Deflected builder answer** (outreach or call): Pass/Watch with a revival trigger. A deflection is a no.
- **Builder and IP gates both fail on the call**: close warmly and early; go to `decision`.
- **Revival trigger fires** (a Watch's named event happens): re-enter at `screening` for that candidate; annotate, do not overwrite, the earlier decision record.

## Gate: what must be true to open each

- **sourcing -> screening:** stage counts documented; kill log complete; thesis and sector mapping human-confirmed; escalations resolved or carried forward explicitly; human approves the pool.
- **screening -> diligence:** every lead has a triage verdict; Full-screen notes cover all six gates (or show "open" with the reason); every Kill/Watch has a revival trigger; human approves the shortlist.
- **diligence -> outreach:** each packet COMPLETE; verification checklist closed **by a human**; Verification Agent report READY; human approves.
- **outreach -> call:** each draft verified and **sent by a human**; outcomes logged; human approves.
- **call -> decision:** docket, verified card and call note per call; builder/stage/price outcomes recorded; human approves.
- **decision (close):** every candidate has a decision record, reason, revival trigger where required, and a routed lesson; human approves.

## What the engine does and does not enforce

Enforced mechanically: no writes into a later phase's folder before the
earlier gates are approved; no phase approval without a human (terminal, or
`--chat` quoting their words). **Not** enforced by code: the verification
checklist being closed, the packet being COMPLETE, the sending of an email by a
human. Those rely on the agent rules and the human's approval.

## Hand-offs for a human to confirm before relying on this track

1. The Deep Scout sector mapping (`knowledge/vc/scope-and-deep-scout-sectors.md`), notably AI/ML, Software, Health.
2. Deep Scout's real export columns (`knowledge/vc/deep-scout-field-map.json`).
3. The correspondence voice standard (referenced by the guide; not part of the document provided, so not encoded here).
