# Deep Scout: the fund's internal sourcing tool

Referenced by: Sourcing Agent, Screening Agent, `_shared/data-source-directory.md` (VC entry).

**What it is.** Deep Scout is Deep Venture Partners' internal tool. As of
the screenshots on file it indexes about **47,136 university technologies**
and has these areas: **Feed** (incoming discoveries, filterable by sector
and university), **Research** (an AI "Research Intelligence" search over the
corpus), **Pipeline**, and **Admin**.

## What a Deep Scout record looks like (from the screenshots)

- A university code and name, e.g. `DUT · Dalian University of Technology`,
  `ECNU · East China Normal University`, `ECUST · East China University of
  Science and Technology`, and for the sector view a location label such as
  `CHICAGO` plus a sub-category (`Data & Analytics`, `Gene & Cell
  Therapy`, `Clean Energy`, `Computer Vision`, `ML Models & Algorithms`).
- A title.
- A type tag: `PATENT` or `RESEARCH`.
- A numeric field shown as `N/A` in the screenshots (purpose not yet
  confirmed; do not interpret it).
- A review queue count ("47136 to review").

## How data reaches the agents

**Agreed mode: CSV or Excel export** dropped in
`<deal>/sourcing/deep-scout-exports/`. Other modes (pasted batches,
screenshots, an API) are allowed as a fallback, but the export is the
default. The exact export columns are **not yet confirmed**; the ingest
helper (`engine/vc_deepscout_ingest.py`) maps columns by alias using
`knowledge/vc/deep-scout-field-map.json`, so when the real export is seen,
edit that one file rather than the code.

## Cautions specific to this feed

1. **Much of the raw feed is from excluded geographies.** The very first
   screenshots show records from Dalian, East China Normal and East China
   University of Science and Technology. China is a **hard geography
   exclusion** (Hong Kong and Chinese-owned rights count as China). Expect a
   large share of an unfiltered export to die at the geography gate, so run
   it first and report the count.
2. **Elite-school records exist too** (e.g. a Chicago label). The guide
   favours overlooked schools, but this is a weight, not a gate.
3. **The tag is a classifier output**, not a fact. See
   `scope-and-deep-scout-sectors.md`.
4. **Deep Scout is a lead source, not a primary source.** Its figures and
   fields are Tier 4 under `source-trust-tiers.md` ("aggregators ... scraped
   databases"): label anything taken from it an **estimate** until corroborated
   at a primary source.
5. **Confidentiality.** The export is the fund's own data. Keep it inside the
   deal folder and the fund's approved tools.

## Unknowns to resolve when the real export is in hand

- Which columns exist (inventor/PI names, assignee, patent numbers, dates, URLs, abstracts, country)
- What the `N/A` field is
- Whether records carry a country, or only a university name

Until then, the Screening Agent treats missing Gate 1 inputs as `unknown`
and routes them to the public-record pull (`public-record-pulls.md`).
