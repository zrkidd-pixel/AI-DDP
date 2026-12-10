# How Much to Trust Each Source

Referenced by: every VC-track agent. Source: guide, section 4 (Table 2).
Complements (does not replace) `_shared/citation-standards.md` and
`_shared/overconfidence-prevention.md`.

**Never base a conclusion on a single kind of source.** Label every figure
either **hard** (a fact taken straight from an original record) or
**estimate** (a number that could be off and still needs a second source).

| Tier | Sources | Label |
|---|---|---|
| **1, highest** | Patents and assignment records, securities and court filings, government grant databases | **Hard** |
| **2, high** | Official first-party pages (a tech transfer office, a company's own site), reputable trade press | Mostly hard; press is an estimate until corroborated |
| **3, medium** | Papers, citation counts, conference proceedings | Estimate for any commercial claim |
| **4, low** | Aggregators, a single market report, scraped databases, headline funding figures | **Always an estimate**; corroborate |

**Deep Scout is Tier 4** for anything it asserts (it is an index of scraped
and classified records). It is an excellent *lead* source and a poor
*evidence* source.

## Tagging convention in the VC track

Every substantive claim in a screen note, packet, email draft or call card
carries one tag, in line:

- `[hard: <source>, <date>]`: seen in a primary record.
- `[estimate: <source>, <date>]`: could be off; needs corroboration.
- `[unverified]`: gathered by the agent, not yet checked by a person.
  **Everything the agent gathers is `[unverified]` until a human clears it
  at the verification gate.**
- `[assumption]`: our own inference.

## The negative-findings rule

See `ip-gate-five-questions.md`. A clean negative is an estimate at medium
confidence at best.
