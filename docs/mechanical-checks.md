# Mechanical application-text checks

The bundled `skills/application-draft-review/scripts/self_check.js` contains the
non-browser core of Obviously Not's publicly served application self-check.
Source website commit: `01336c92518a572cd576c2a55393656cbdd96f67`.
Upstream file SHA-256:
`902d1f8a7fc5fbbb4c3eed7931b21e84a8972a52c7e25114a300e8b93c96570f`.
It is adapted, not copied: it no longer matches that file's hash. The browser
interface was omitted, and the parsing was changed:

- A heading may carry a leading enumerator ("I.", "2.", "A.") or a trailing colon,
  and a 37 CFR 1.77(b) heading may run past nine words. A section name must match
  the whole heading, so a subheading such as "Description of Figure 2" does not
  change the section, and only a whole Claims or Abstract heading ends the
  description.
- Title case ignores short joining words ("of", "the").
- Figure labels keep suffix letters (1A); a comma list counts only after "FIGS.";
  "-", "to" and "through" are ranges, including "FIG. 1 through FIG. 3"; a number
  after "In FIG. 1," is a part, not a figure. A range wider than 100 figures is
  not expanded, and M4 is then reported as not run.
- M4 also reports figures used when the drawings section lists none.
- A claim may start with an amendment status ("(Currently amended)"), which is not
  claim text; a canceled claim or range ("2. (Canceled)", "3-5. (Canceled)") is
  not a claim; "Claim 1" and "claims 1" are both references. A list or range
  ("claims 1 or 9", "claims 1-3") is read in full, and M5 also reports a reference
  to a claim placed later in the text.
- M7 reads reference numerals with a capital suffix (100A). M8 needs "by
  reference", so "incorporates a reference counter" is not a finding, and its
  message states the review question instead of a website question number.
- M1 asks for a drawings section only when the description refers to a figure,
  and the dependency message says existing earlier claim.

No website checkout is needed to run the bundled helper.

```sh
node skills/application-draft-review/scripts/application_check.cjs input.json
```

The JSON input requires `kind` (`N` or `P`) and string fields `title`, `abstract`,
`claims`, and `description`. The adapter also accepts JSON through standard input.
Exit 0 means the checker ran, not that the application passed. Findings are
printed as JSON; malformed input exits 2.

| Check | What it does | Interpretation |
|---|---|---|
| M1 | Recognized section order and selected missing headings | Headings are heuristic; the quoted section-order rule says should |
| M2 | Title character count above 500 | A count, not a review of title content |
| M3 | Abstract word count above 150 | The source provision says preferably, not an absolute maximum |
| M4 | Figure mentions in drawing-description text versus other description | Does not inspect any drawing sheet |
| M5 | Recognized dependent-claim references | Not a complete dependency or multiple-dependent-claim validator |
| M6 | Selected independent-claim words/stems absent from description | Not semantic support; generic terms and synonyms require review |
| M7 | Repeated two-to-four-digit numeral/name associations | Candidate reading list, including possible synonyms or false positives |
| M8 | Incorporation-by-reference wording | Points to external-dependency review, not legal effectiveness |

M1-M3 are not run for a provisional. Numbered claims, headings, figures, suffixes,
and names outside the parser's recognized forms may be missed. PDF extraction
can break words and locators. The helper exposes `notRun` and reading statistics;
retain them in the report.

The separate figure reconciler compares inventories supplied by the caller. It
does not extract labels from PDFs or recognize images. Visual inspection and
uncertainty records are part of the skill's human/agent workflow, not that script.

Read current primary rules before applying legal consequences. The source guide
is https://obviouslynot.ai/patent-application-self-check .
