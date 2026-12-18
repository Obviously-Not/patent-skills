# Mechanical application-text checks

The bundled `application-draft-review/scripts/self_check.js` contains the
non-browser core of Obviously Not's publicly served application self-check.
Source website commit: `01336c92518a572cd576c2a55393656cbdd96f67`.
Upstream file SHA-256:
`902d1f8a7fc5fbbb4c3eed7931b21e84a8972a52c7e25114a300e8b93c96570f`.
The browser interface was omitted; the dependency-finding message now says
existing earlier claim. No website checkout is needed to run the bundled helper.

```sh
node application-draft-review/scripts/application_check.cjs input.json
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
