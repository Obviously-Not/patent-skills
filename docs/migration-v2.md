# Existing skill migration

18 December 2026. The original four command/folder names are retained. Their
machine names now match their lowercase directory names. Each new skill has its
own complete package, references, report template, helper, UI metadata, and license.

## Scanner outputs

The scanners retain `scan_metadata`, `patterns`, stable `pattern_id` values, and
source locations. Structured handoffs now identify schema version 2.0. They add
implementation/mechanism/invariant levels, source versions, known ordinary
alternatives, supported remaining differences, questions, and set-aside findings.
The in-progress adversarial review and commit-history discipline were preserved.

Mandatory four-axis scores, decimal defensibility/centrality consultation gates,
and automatic share cards are retired. A requested legacy score uses the bundled
uncalibrated rubric and does not suppress findings or decide consultation value.
Consumers expecting mandatory `score`, `patent_signals`, `final_analysis`,
`recommend_attorney_consultation`, or automatically generated `claim_angles` must
adapt; this is an intentional schema change, not binary-compatible output.
The scanners remain read-only and report in the conversation.

## Search preparation

The two existing validators are explicitly search planners. Their structured
reports retain `validation_metadata` and `patterns`, adding schema version 2.0
and `search_status: "not_run"`. They no longer treat scanner scores as verified.
They prepare source-specific queries, contrary-evidence questions, and date checks.
`prior-art-research` supplies a separate workflow for actual searching or imported
reference analysis. Tools and available sources still determine what can execute.

## Scope and terminology

The conflicting vocabulary bans were replaced by task-specific boundaries:
technical findings, research results, draft language, and legal determinations
are distinguished. Relevant patent vocabulary is necessary in practitioner work.
No skill is authorized to sign, file, publish, or certify a legal result. A short
scope note serves the work; repetitive warnings and promotional output are not
required in every response.

The README no longer claims that a skill configures provider routing from an
environment variable, or that one host's installation command proves compatibility
with every agent. Host-specific discovery remains to be tested in each environment.

## Source coverage

`resource-map.csv` is a reviewed snapshot of published pages on obviouslynot.ai,
patent-scanner.com, patent-actions.com and patentcontinuation.com, read page by
page and mapped on 2026-12-18 for the last three. It maps sources to 22 capabilities; several sources support
multiple skills. Research frequencies are not mandatory filing rules. References
are bundled for task routing, not as a current-law certification.

All 22 packages are intended for public MIT-0 distribution. No private patent
draft, client document, private research corpus, application credential, or
downloadable-program implementation is required by the packages. Synthetic
fixtures are labeled; the mechanical checker was adapted from publicly served
website JavaScript. User-specific material supplied during use remains separate
from these public packages.
