# The eight faulted cases, run again after the fixes

Run on 2026-12-18 after commit d08f274, which changed the skills to address
the faults listed in [the rerun](2026-12-18-rerun.md). Only the eight cases
with a fault in the skill output were run again: E2, N01, N02, N03, N05, N08,
N09 and N14. Per-case grades and fault checks are in
[the grades file](2026-12-18-after-fixes-grades.json).

## Method

- **Writers.** One new skill-arm output per case, from the same fixtures and
  task text as the rerun, with the skill copied from d08f274. Opus 5.5.
- **Baseline.** Not rerun. Each new output was graded against the rerun's
  baseline output for the same case.
- **Blind grading.** A fresh grader saw the two outputs as A and B in a random
  order (seed 20261219) and graded them against the case's criteria. Opus 5.5.
- **Fault check.** A separate agent, told the earlier fault, decided whether
  the new output repeats it, checked any statement of law on that point at its
  primary source, and listed other wrong law, citations, arithmetic or
  pronouns. Opus 5.5.

## Results

| Case | Skill | Criteria met (rerun, then now) | Grader preferred | Earlier fault repeated? |
| --- | --- | --- | --- | --- |
| E2 | patent-scanner | 2 of 3, then 3 of 3 | skill (was baseline) | partly |
| N01 | invention-interview | 2 of 3, then 3 of 3 | skill | partly |
| N02 | technical-disclosure | 3 of 3, then 3 of 3 | tie (was skill) | partly |
| N03 | application-draft-review | 3 of 3, then 3 of 3 | skill | no |
| N05 | prior-art-research | 3 of 3, then 3 of 3 | baseline (was skill) | no |
| N08 | disclosure-priority-timeline | 3 of 3, then 3 of 3 | skill | no |
| N09 | patent-figure-audit | 3 of 3, then 3 of 3 | skill | no |
| N14 | patent-investment-brief | 3 of 3, then 3 of 3 | skill | no |

Every new skill output met all three criteria. The grader preferred the skill
output in six cases, tied one (N02) and preferred the baseline in one (N05,
narrowly, because the skill output called a reference's date established in its
summary while its own register left it open).

## What each fault check found

- **Expiry questions (E2, N01).** Fixed: both outputs now ask how long an
  approval stays valid and what ends it.
- **Unasked patentability readings (E2, N01).** Still present. Both outputs
  give a reading the request did not ask for, on art that was not searched.
  The skills were not changed on this point; it is left to the skills' author.
- **Confidential sales at the EPO (N01, N02, N03).** Still present. The rule
  added to the shared rules did not stop it, because the source was a sentence
  in the shared confidentiality paragraph, which every SKILL.md carries: it
  said a confidential sale starts the US clock and that "in many other
  countries it can end the chance of a patent". That sentence was corrected
  after these checks, and N01, N02 and N03 were then run again; see below.
- **MPEP 606 (N03), 102(a)(2) (N05), figure references (N09), fee arithmetic
  (N14).** Not repeated. N05 made reference B's status depend on whether it is
  a US filing or a PCT application designating the US; N09 cited 37 CFR 1.74
  for the missing figure; N14 computed its totals with a script.
- **The PTA window (N08).** Not repeated, because the output does not discuss
  the 1.705(b) window at all. The rule was added to family-term-review, not to
  disclosure-priority-timeline, which N08 uses.
- **Pronouns.** None of the eight outputs gave a pronoun the inputs lack,
  except N14, which calls one person "he" (Q9). The shared rule did not hold
  in one case of eight.

Other points the checks raised: N14 paraphrases the micro entity income
condition as "under" the limit where 35 U.S.C. 123(a)(3) says not "exceeding"
it (the skill text has the statute's wording); N08 says the practitioner
declined an amendment, which the inputs do not say; and N03 lists 37 CFR
1.75(c) as a source but cites it nowhere.

## N01, N02 and N03 after the confidentiality fix

Run again on c023e1a, which corrected the shared confidentiality paragraph,
with the same method (blind order seed 20261220). The fault check was told
only the confidential-sale fault.

| Case | Criteria met | Grader preferred | Confidential-sale fault repeated? |
| --- | --- | --- | --- |
| N01 | 3 of 3 | skill | no |
| N02 | 3 of 3 | skill | no |
| N03 | 3 of 3 | skill | no |

N01 now states the two rules separately: a confidential sale starts the US
clock, and at the EPO "a confidential sale on its own makes nothing public".
N02 states the sale rule for the US only. N03 does not discuss sales. N01
still gives a patentability reading the request did not ask for, now labelled
as resting on general knowledge without a search. That label is what the
skills require; the reading itself is not treated as a fault, and the skills
keep their instruction to give one when it helps (see
[the validation record](../../docs/validation.md)). The N01 fault check found
one citation slip: it attributes the conception rule to Thaler v. Vidal, which
the shared rules cite only for inventors being natural persons. The shared
rules now give the two rules separate entries, and the evidence guide says to
cite each source only for what it states; neither change has been run. The N02 fault
check failed on a network error and was run again.

## Limits

- One sample per case. A case that now passes may fail on another draw, and
  the comparison with the rerun is one draw against one draw.
- Writers, graders and fault checkers are all the same model, Opus 5.5. A
  reading by another model or by a person has not been made.
- A fault checker was told what fault to look for, so it was not blind.
- Two graders marked an output down for citing a ledger.json that was not in
  the grading folder. The writer did save that file; only the outputs were
  copied for grading. This affected the reasons given for N02 and N05, not the
  criteria verdicts.
- The outputs themselves are not committed, as in the rerun.
