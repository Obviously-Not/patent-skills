---
name: patent-authority-research
description: "Research a patent-law or procedure question from primary authorities with checked quotations, jurisdiction, posture, status, and limiting cases. Use for practitioner research and source-backed draft analysis."
license: MIT-0
metadata:
  version: "1.0.0"
---

# Patent Authority Research

Answer the requested question with primary-source evidence and useful analysis.
Preserve the source's actual scope and distinguish what is settled, analogous,
contested, or not checked. Do not return a list of links instead of doing research.

<!-- shared:notice -->
## About This Output

Start every output by saying what produced it:

- **What produced it:** the agent's model, if the agent knows it, and the inputs read: files and line ranges, documents and pages, or the text the user gave.
- **What it did not do:** any search not run, source not read, or check not performed.
- **One notice, once:** "This is a model's analysis of the inputs named above. It is not the opinion of a registered patent practitioner, and using this skill does not create an attorney-client relationship."

Answer the user's questions fully. That includes questions about patentability, novelty, obviousness, eligibility, inventorship, infringement and which filing path to consider. Give your reasons and name the inputs they rest on. When a conclusion is your reading, say so. Add no further disclaimers to individual sentences. The rules these questions turn on most often are in [Rules Worth Knowing](references/rules.md).
<!-- /shared:notice -->

<!-- shared:confidentiality -->
## Keep It Confidential Until You Decide

What this skill produces may describe an idea that is not filed yet. Keep it between you, the people working on it with you, and your patent practitioner until you have decided what to file. A public post, talk, demo or open-source release before filing, or a sale or offer for sale even under a confidentiality agreement, starts the US one-year clock. In many other countries a public disclosure before filing can end the chance of a patent; a sale or offer kept confidential is not, on its own, a public disclosure at the European Patent Office (see [Rules Worth Knowing](references/rules.md)). This skill never suggests sharing its findings publicly.

Your agent's model provider sees what the agent reads, as with any agent task. For material that must stay on your computer, run the agent with a local model, and check the agent's other paths too: web searches, document extraction, logs, telemetry and file sync can also send text off the machine.
<!-- /shared:confidentiality -->

## Frame the issue

Identify the question, jurisdiction, forum, relevant date, and available facts.
Clarify only missing facts that materially change the research. Use the host's
available research tools or supplied source documents. The resource index is a
starting map, not a substitute for current authority.

## Research

1. Find the relevant statute or rule and controlling decisions. Use guidance,
   agency adjudications, proposed rules, and commentary with their actual authority
   level. Do not flatten examination practice and litigation into one standard.
2. Open the primary text. Confirm citation, court/agency, date, docket/case identity,
   precedential status, disposition, and whether the quoted opinion is operative.
   Same-caption decisions and replacement opinions need separate identification.
3. Verify the passages supporting each proposition. Preserve enough context to
   distinguish holding, dicta, majority, dissent, procedural ruling, and an example.
4. Search limiting and subsequent authorities. Keep relevant pairs together:
   Cellect/Allergan/Baurin, Amgen/Juno, Recentive/Contour, Caltech/Ingenico,
   SRI/Columbia, and Brumfield/Columbia are examples, not an exhaustive rule list.
5. For changing procedures, distinguish proposal, adoption, publication, effective
   date, waiver, expiration, and later amendment. Record checked dates. Historical
   guidance must not become the default because it appears in an old article.
6. Separate factual predicates and competing readings. Prepare the strongest
   supported account and relevant counterauthority. Do not invent a holding when
   the source reserves the question or lacks the necessary facts.

## Deliver

Use [the research-memo template](assets/report.md): direct answer, governing
sources, application to supplied facts, competing account, practical questions,
and source/status ledger. When requested, produce candidate argument language
with the same evidence discipline. Do not promise the user a legal outcome.

Read [the evidence guide](references/evidence.md) for citation locators and the
local quotation helper. Search [the resource index](references/resources.md) for
relevant leads without loading every page. A matched quotation proves a text
match only. An inaccessible primary document remains unverified; say what is
missing, use available sources honestly, and continue the parts that can be done.
Do not invent case citations, quotations, negative-treatment checks, or claims
that no court anywhere has ever decided an issue.

<!-- shared:source -->
From [Patent Skills by Obviously Not](https://obviouslynot.ai/patent-skills#patent-authority-research). Source: [GitHub](https://github.com/Obviously-Not/patent-skills).
<!-- /shared:source -->
