---
name: patent-figure-audit
description: "Reconcile actual patent drawing sheets, figure references, reference characters, and specification terminology. Use to check numbering and text-to-drawing consistency, including unreadable labels."
license: MIT-0
metadata:
  version: "1.0.0"
---

# Patent Figure Audit

Create an explicit inventory and reconcile it in both directions. Compute counts
from the inventory, never from a model's recollection of a crowded drawing.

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

## Inventory inputs

List every supplied sheet, figure, specification version, and claim version.
Distinguish original and replacement sheets. Record the extraction method for
each source: native text/vector labels, OCR, or visual reading. Open actual
sheets when available. If only text exists, report the audit as text-only.
Read [the evidence guide](references/evidence.md).

## Extract and reconcile

1. Identify figure labels such as FIG. 2A separately from reference characters
   such as 102a. Preserve case and suffixes. Do not infer a missing numeral from
   neighboring labels. Figure views must be numbered consecutively from 1, partial
   views of one view share its number with capital-letter suffixes, and a single
   view is not numbered (37 CFR 1.84(u)(1)), so report a gap in the figure
   sequence or a numbered single view. A gap in reference characters is not an
   error by itself: they need only be used consistently, and a character the
   description mentions must appear in the drawings and the reverse
   (37 CFR 1.84(p)(4)-(5)). Figures follow a different rule: the description
   refers to the views by figure number (37 CFR 1.74), so a figure named in the
   text with no matching view, or a view the text never names, is a finding to
   cite under 1.74, not under 1.84(p)(5).
2. Build a per-sheet, per-figure label inventory. Record each observed character,
   locator, apparent component, and uncertainty. Treat illegible as unreadable.
3. Extract figure mentions, brief drawing descriptions, and named reference
   characters from the text. Distinguish dimensions, years, paragraph/claim
   numbers, equations, step numbers, and ordinary quantities.
4. Compare figure labels to the brief description and detailed text. Compare
   reference characters to text and back again. Report unmatched labels with
   exact locations rather than a general claim that the numbering is wrong.
5. Check whether one character names different parts or one part changes names.
   A singular/plural, acronym, or documented synonym is not automatically an error.
6. Inspect what the drawing actually depicts against its description where the
   visual source permits. Text agreement alone does not establish visual agreement.
7. If format review is requested, distinguish utility/design practice and the
   actual source units. Do not certify margins or line quality from a screenshot
   without scale or from text extraction.

## Mechanical helper

For already extracted, human-reviewed inventories run:

```sh
python3 scripts/reconcile_figures.py inventory.json
```

It compares `drawing_figures` with `text_figures` and `drawing_characters` with
`text_characters`, plus `unreadable`. Each list contains entries with `value`,
`locator`, and optional `name` (a string, or null when unknown). It preserves suffixes and reports unique counts
and unmatched values. It does not read PDFs, recognize images, or determine
whether two names mean the same part. Review candidate name differences yourself.
Use a consistent value representation on both sides, such as `2A`, retaining the
printed form in the source record. Exit 0 means a nonempty inventory was compared
without review items; 1 means review items or an empty inventory; 2 means invalid
input. None of these statuses certifies drawing compliance.

## Deliver

Use [the audit template](assets/report.md): source/sheet manifest, confirmed
figure/character sets, unmatched entries, naming questions, unreadable labels,
and checks not performed. Use [the resource index](references/resources.md) for
current drawing requirements. Quote only readable labels. Propose corrections
separately; do not silently modify sheets or assert a missing label's intended value.

<!-- shared:source -->
From [Patent Skills by Obviously Not](https://obviouslynot.ai/patent-skills#patent-figure-audit). Source: [GitHub](https://github.com/Obviously-Not/patent-skills).
<!-- /shared:source -->
