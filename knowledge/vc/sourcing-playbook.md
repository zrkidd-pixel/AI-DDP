# Sourcing Playbook

Referenced by: Sourcing Agent. Source: guide, section 1.

**Purpose.** Find raw candidates before any judgement. The edge is that
university invention is an under-capitalised asset class: only about 3.5%
of university inventions are ever commercialised (AUTM, the Association of
University Technology Managers; cited from the guide, not independently
verified by this repo), so a large supply exists that no investor is working.

## Principles

1. **Thesis first, not a company.** Name the technology to hunt in, then find
   the researchers working on it. Chase ideas, not people; team quality is
   judged later, on a call.
2. **Overlooked universities.** Most VCs cluster at about a dozen elite
   schools (Ivy League plus). Target the strongest research group in a
   technology area at a non-elite school, where few or no investors compete
   and early, cheap entry is possible. (A weight, not a gate.)
3. **Three channels, earliest first.**
   - **Research grants**, especially federal SBIR and STTR awards, which fund
     commercialisation and so carry built-in intent: SBIR.gov; the NSF, NIH
     and DOE award databases.
   - **Preprints** (papers shared publicly before peer review) for the
     frontier before any patent: arXiv, chemRxiv.
   - **Technology-transfer-office disclosures and patents**, where licensable
     university-owned rights live: the university's own tech transfer page,
     Google Patents, Justia, the USPTO assignment database.
   Grants and preprints find the frontier earliest; the tech transfer office
   shows what has protectable rights. **Deep Scout** (`deep-scout-guide.md`)
   is the fund's internal index across these.
4. **Reach the researcher directly.** It tends to hold the entry price near
   about $1M; a tech transfer office or accelerator (a fixed-length programme
   that funds and coaches young companies) route runs roughly five to seven
   times higher, about $7M.
5. **Fresh research means a live team.** Prefer recent grants, new papers, a
   current lab roster. Research more than about six years stale is a signal
   the people have moved on.
6. **Geography and ecosystem, early.** Hard exclude Iran, China (Hong Kong and
   Chinese-owned rights count as China), Russia and sanctioned states. North
   America is a positive weight. The team must work in English. A city
   without a large enough talent pool and with no relevant industry
   ecosystem is a pass however good the science.

## Hard rules

- Physical sciences only; biotechnology or therapeutics stops here.
- Geography is an exclusion list, not an inclusion list.
- **Log every kill with a one-line reason**, so a later rule change can
  reopen it cheaply.

## What the Sourcing phase produces

- A **thesis list**: the technology areas being hunted, human-confirmed.
- A **candidate pool** with **filter-stage counts at every step**
  (raw -> deduplicated -> geography -> scope -> freshness flags), never just a
  final number.
- A **kill log** (candidate, gate, one-line reason, date) and an
  **escalation list** for ambiguous records (see `scope-and-deep-scout-sectors.md`).
- Nothing is silently dropped: every removed record appears in the kill log
  or the suspected-geography bucket.
