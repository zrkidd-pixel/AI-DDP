# VC Fund Mandate Template

Referenced by: every VC-track agent (`agents/vc/`). Source: *The Sourcing and
Diligence Method*, Deep Venture Partners, July 2026 v2 (the "guide").

**This copy is the blank-for-the-deal template.** `engine/aiddp_new_deal.py
--track vc` copies it into each engagement root as `fund-mandate.md`; agents
read and write that deal-local copy, never this one. Fields marked *(from the
guide)* are already filled in because the guide states them as fund-wide
rules; fields marked *(fill in)* are asked for conversationally by the
Sourcing Agent (see `agents/vc/sourcing-agent.md`, rule 8) and written into
the deal-local file by the agent.

## Fund parameters

- **Fund name / vintage:** *(fill in)*
- **Entry check size range:** *(fill in)*
- **Entry valuation / equity:** about $1M valuation for 10-20% equity *(from the guide, section 6)*
- **Instruments:** SAFE (simple agreement for future equity) or convertible note *(from the guide, section 7)*
- **Stage:** earliest stage, including before a company legally exists *(from the guide, section 7)*
- **Scope (hard gate):** physical sciences and materials only. Biotechnology and therapeutics are out of scope and stop the review at once *(from the guide, sections 1-2)*
- **Geography (hard gate, exclusion list):** Iran; China (Hong Kong and Chinese-owned rights count as China); Russia; sanctioned states. Everything else is eligible *(from the guide)*
- **Geography (weight, not a gate):** North America is a positive weight
- **Language (gate):** the team must work in English
- **Ecosystem (gate):** the city needs a sufficiently large talent pool and a relevant industry ecosystem
- **Market size (weight):** roughly $10B or more, with a stated reason it is compelling now ("why now")
- **Capital intensity (weight):** licensable design or process IP favoured; factories and any path above $100M are a poor fit
- **Entry price preference (weight):** reach the researcher directly to hold entry near $1M; a tech-transfer-office or accelerator route runs roughly 5-7x higher (about $7M)
- **Freshness (weight):** work pursued now (recent grants, papers, current lab roster); research more than about six years stale suggests the people have moved on
- **Target-school preference (weight):** strongest group in a technology area at an overlooked (non-elite) university; the ~dozen elite schools are picked over
- **LP-imposed restrictions, if any:** *(fill in)*
- **Sector theses currently being hunted:** *(fill in; the Sourcing Agent proposes options, a human picks. Thesis first, not a company)*
- **Active extensions:** *(fill in; none, or from `extensions/README.md`. The PE-specific packs rarely apply to VC; "none apply" is a valid recorded answer)*

## Gates versus preferences (one-paragraph reminder)

A **gate** is a hard pass or fail on an explicit exclusion. A **partner
preference** is a weight that lowers a score and goes to the partner; it is
never a reason to kill on your own. Full rule: `knowledge/vc/gates-and-preferences.md`.

## How this file is used

- **Sourcing Agent** applies scope, geography and freshness to the raw candidate pool.
- **Screening Agent** runs the triage lens and six gates from the scope/geography/price/market fields here.
- **Outreach and Call Prep Agents** take the fund description (earliest stage, ~$1M for 10-20%, instruments) from here, so what is said outside the fund is consistent.
