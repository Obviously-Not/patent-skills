---
name: claim-support-map
description: "Map supplied patent claim limitations to disclosure passages and drawings, including dependency and earlier-version questions. Use for drafting, review, or continuation preparation."
license: MIT-0
metadata:
  version: "1.0.0"
---

# Claim Support Map

Place the claim beside the evidence a human needs to assess its proposed scope.
Keep exact text verification separate from the meaning and sufficiency of support.

## Inputs

Identify the claim version, specification version, drawings, and family documents
actually supplied. Preserve claim numbering. If earlier-priority support is requested,
identify each earlier document separately; do not assume all family members share
one effective date. Read [the evidence guide](references/evidence.md).

## Build the map

1. Preserve the exact claim and its dependencies. Resolve inherited limitations
   through the dependency chain and flag missing claims or ambiguous references.
2. Divide the claim into reviewable limitations without silently changing
   negation, actor, timing, dependency, or a relationship among components.
3. Find candidate supporting passages, figure references, and relevant definitions.
   Preserve locators and original words. If terminology differs, explain the proposed
   correspondence rather than rewriting the source to make it match.
4. Distinguish a direct description, a proposed inference, support for only a
   narrower example, and a gap. State when separate passages do not explicitly
   establish the claimed combination or order.
5. Consider the full proposed scope, alternatives, working ranges, and functional
   structure. Keep written-description and enablement questions separate.
6. For version comparisons, map each limitation to each dated document. Highlight
   later explicit detail without automatically calling it legal new matter.

## Verify and deliver

Use the quotation helper on extracted text and supplied line bounds. A quote
matching a file is only a text match. Finding the same word in an unrelated sense
is not support; different words can describe the same mechanism.

Use [the support-table template](assets/report.md): claim/limitation, inherited
context, candidate passage and locator, drawing, match status, proposed semantic
relationship, unresolved question, and reviewer decision. Keep original text and
candidate edits separate. Structured rows should have stable IDs.

Example: a disclosure of checking approval before a transaction does not, without
more, establish that it checks the same transaction at execution time. Identify the
relationship that needs support instead of treating both as matching check steps.

Load [the resource index](references/resources.md) for the relevant description,
enablement, and benefit-claim authorities. Check current primary text before
applying a legal proposition. Do not conclude that quotations alone establish
sufficient support or the broadest defensible claim.
