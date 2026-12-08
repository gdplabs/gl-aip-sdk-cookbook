---
name: research-report-format
description: Format researched evidence as a concise, cited Markdown report.
---

# Research Report Format

Write every report with these sections, in this order:

```markdown
# Research Report: <topic>

## Executive Summary
- <one to three concise conclusions>

## Key Findings
- <three to five findings, each supported by a citation>

## Evidence Table
| Claim | Evidence | Source | Source type |
| --- | --- | --- | --- |
| ... | ... | [Source title](https://...) | mock knowledge base or mock web search |

## Limitations
- <what the retrieved evidence cannot establish>

## Sources
- [Source title](https://...) — <source type>
```

Rules:

- Use only claims and sources supplied by the research agent.
- Link each cited source using the exact URL supplied by a tool.
- Cite every key finding and every evidence-table row.
- Identify the source type as `mock knowledge base` or `mock web search`.
- State that the source set is a mock fixture, not live internet research.
- Do not invent publication dates, authors, URLs, or evidence.
- Keep the report focused on the user's question. If evidence is missing, say so
  under **Limitations** instead of guessing.
