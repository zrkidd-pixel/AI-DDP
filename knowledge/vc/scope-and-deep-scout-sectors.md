# Scope and Deep Scout Sector Mapping

Referenced by: Sourcing Agent, Screening Agent.

The mandate scope is **physical sciences and materials only**; biotechnology
and therapeutics are out. Deep Scout tags each record with a sector. This
table is the **default** mapping of Deep Scout sector tags to the scope
gate, drawn from the sector tabs visible in the tool (All, AI/ML, Biotech,
Climate, Deep Tech, Energy, Health, Materials, Robotics, Software).

| Deep Scout tag | Default scope read | Action |
|---|---|---|
| Materials | In scope | Proceed |
| Energy | In scope | Proceed |
| Climate | In scope (clean-energy, water, carbon, materials). Check each record is not a bio/therapeutic play | Proceed; spot-check |
| Deep Tech | In scope if physical (photonics, quantum devices, semiconductors, sensors) | Proceed; spot-check |
| Robotics | Mostly in scope (hardware, actuators, sensing) | Proceed; spot-check |
| Biotech | **Out of scope** | Kill at triage, log "scope: biotech/therapeutic" |
| Health | Usually out (therapeutics, diagnostics, clinical). Physical-science medical hardware is ambiguous | **Escalate**: do not auto-kill; surface to the human |
| AI/ML | Ambiguous. The guide says physical sciences only, so pure software/AI is likely out; AI-for-materials or hardware-coupled AI could be in | **Escalate**: ask the human to confirm the default |
| Software | Ambiguous, same reasoning as AI/ML | **Escalate** |

**These defaults are an assumption, not a rule from the guide.** The guide
states only "physical sciences and materials only". Sourcing Agent
operating rule 3 requires a human to confirm this table before any record
is killed on scope. Sub-category tags (e.g. "Gene & Cell Therapy",
"Computer Vision", "Clean Energy") visible in the feed are more reliable
than the top-level tag; use both. When the tag and the title disagree,
**trust the title and flag the disagreement**.

## Mixed-feed warning

Deep Scout's top-level tags are assigned by a classifier. The feed shown to
the team surfaces items from many institutions, including biotech-flavoured
titles filed under non-bio tags and vice versa. Never kill on the tag
alone when the title or abstract plainly says otherwise. Log both.
