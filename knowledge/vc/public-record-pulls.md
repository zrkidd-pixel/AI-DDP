# Public-Record Pulls (supports both modes)

Referenced by: Screening, Diligence, Outreach, Call Prep Agents. Source: guide, sections 1, 3, 4, 5, 6.

Agreed design: **support both modes.**

- **Mode A: checklist.** The agent writes a per-candidate pull checklist and
  a result template; a person runs the searches and pastes the results back.
  Works in any environment. **Default.**
- **Mode B: direct pull.** If the outbound hosts below are reachable from
  the session, the agent may run the lookups itself. If a host is blocked,
  say so, fall back to Mode A for that source, and do not report the pull as
  done. Never disable TLS verification or work around the proxy.

In **both** modes, everything retrieved is `[unverified]` until a person
clears it (`verification-gate.md`), and the **scope and date of every
search is logged** (negative-findings rule).

## Sources by question

| Question | Source | Host(s) | Tier |
|---|---|---|---|
| Patents by inventor / assignee | Google Patents | patents.google.com | 1 |
| Patents by inventor / assignee | Justia | patents.justia.com | 1 |
| Patents (third index for Layer 0) | FreePatentsOnline | freepatentsonline.com | 1 |
| Who owns the rights now | USPTO assignment database | assignment.uspto.gov | 1 |
| Federal grants (SBIR/STTR) | SBIR.gov | sbir.gov | 1 |
| Grants | NSF / NIH / DOE award databases | nsf.gov, reporter.nih.gov, science.osti.gov | 1 |
| Preprints | arXiv, chemRxiv | arxiv.org, chemrxiv.org | 3 |
| Licensable rights / portfolio | The university's own tech transfer page | university domain | 2 |
| Faculty role, lab roster | University faculty page | university domain | 2 |
| Existing spinouts | Company website, press, state business registries | various | 2 |
| Competitor financings | Company sites, trade press, regulator filings; licensed: PitchBook, Crunchbase, Preqin | see `_shared/data-source-directory.md` | 2 to 4 |
| Market size | At least two independent studies | see `_shared/data-source-directory.md` | 4 |

## Standard patent pull (the "docket")

For each inventor **and** each university assignee, record:

1. Search tool, query string, date run, number of results.
2. For each hit: number, assignee, inventors, priority/filing date, status
   (granted / pending / provisional), claim 1 summary (does it claim the
   thing or a way of making it?).
3. Licence status per the tech transfer office page.
4. The priority date set against the professor's own publication dates
   (include supporting-information dates).
5. A one-line read on each of the five Gate 1 questions.

## Layer-0 rule

Resolve from public record **before asking the researcher anything**:
competition, substitutes, market size, ecosystem, prior spinouts, and
whether anything is filed at all. **Never ask a professor what you can look
up.** If the question is "what is filed" and three independent inventor
indexes (Google Patents, Justia, FreePatentsOnline) each return zero, kill
the lead now, before outreach (log it, with the revival trigger).
