# Eleven Checks of a Draft Disclosure

Use this when the user wants a draft disclosure or application checked against the requirements it has to meet, one check at a time.

## The Law These Checks Rest On

Each rule below is stated from its primary source. State it plainly when it bears on a check.

- **Written description and enablement.** The specification must contain "a written description of the invention, and of the manner and process of making and using it," in terms that enable any person skilled in the art to make and use it. 35 U.S.C. 112(a), https://www.law.cornell.edu/uscode/text/35/112
- **They are two separate requirements.** A draft can meet one and fail the other (Ariad Pharmaceuticals, Inc. v. Eli Lilly & Co., 598 F.3d 1336 (Fed. Cir. 2010) (en banc)).
- **Written description asks about possession.** The test is whether the text reasonably conveys to a person skilled in the art that the inventor had possession of the subject matter as of the filing date (Ariad; MPEP 2163, https://www.uspto.gov/web/offices/pac/mpep/s2163.html).
- **Enablement asks about undue experimentation.** The text must teach a skilled person to make and use the invention without undue experimentation. The factors are listed in In re Wands, 858 F.2d 731 (Fed. Cir. 1988), and MPEP 2164.01(a), https://www.uspto.gov/web/offices/pac/mpep/s2164.html
- **Broad scope needs broad support.** When claims cover a whole class of embodiments, the specification must enable the full scope of what is claimed (Amgen Inc. v. Sanofi, 598 U.S. 594 (2023)).
- **Drawings.** The applicant must furnish a drawing where necessary for the understanding of the subject matter to be patented. 35 U.S.C. 113, https://www.law.cornell.edu/uscode/text/35/113
- **Language about "the present invention" can narrow it.** When a specification describes a feature as part of "the present invention" as a whole, a court may read that description as limiting the scope of the invention (Verizon Services Corp. v. Vonage Holdings Corp., 503 F.3d 1295 (Fed. Cir. 2007)).
- **Joint inventors.** Inventors may apply jointly even if they did not physically work together or at the same time, did not make the same type or amount of contribution, or did not each contribute to every claim. Some collaboration or connection between them is still needed; people who reached the same idea independently are not joint inventors (Kimberly-Clark Corp. v. Procter & Gamble Distrib. Co., 973 F.2d 911 (Fed. Cir. 1992)). 35 U.S.C. 116(a), https://www.law.cornell.edu/uscode/text/35/116
- **Filing abroad from the United States.** For an invention made in the United States, a foreign filing license is required before filing in any other country, including when the first or only filing is abroad, unless a US application on it was filed at least six months earlier and is not under a secrecy order; that exemption covers only subject matter the US application contains. A license is not granted for an invention under a secrecy order without the concurrence of the agencies that caused the order. 35 U.S.C. 184, https://www.law.cornell.edu/uscode/text/35/184, and 37 CFR 5.11(d)-(e)
- **Paris Convention priority.** A first filing in one member country can be claimed as priority in other member countries for twelve months for patents and utility models, and six months for industrial designs (Paris Convention for the Protection of Industrial Property, Article 4C(1); for US design applications, 35 U.S.C. 172).
- **Ownership transfers in writing.** A patent or application is assignable by an instrument in writing. 35 U.S.C. 261, https://www.law.cornell.edu/uscode/text/35/261

The grace period, the provisional's 12 months, other offices' rules on prior disclosure and the rule that inventors are people are in [Rules Worth Knowing](rules.md).

---

## Method

### Step 1: Read the draft

1. Read the whole draft the user named or pasted. If it is a file, note its path. Number nothing; quote locations as the draft gives them: a heading, a paragraph number, or a file line range.
2. Ask for a short title for the report file if the draft has none, or propose one from the draft's own title.
3. Tell the user how the check runs: eleven checks, in order, one question at a time, and nothing written until they say yes to a path.

### Step 2: Work through the checks

For each check below, in order:

1. Say what the draft shows for this check. Quote it and give its location.
2. If the draft answers the check, say so and move on.
3. If the draft does not answer it, ask one clear question and wait for the answer. Ask one question per message. Never answer for the user and never assume an answer.
4. Record the user's answer in their words.
5. Where it bears on the check, or when the user asks, give your own reading with reasons, and say it is your reading. For example: whether a section seems to describe `[component]` well enough for a skilled person to make and use it.
6. Any wording you propose for the draft is marked `[Suggested]`. You never edit the draft itself.

The user can skip a check. Record it as "skipped by the user".

#### Check 1: Enablement

Read the draft as an engineer in the field who must build the invention from it. Could that engineer build it? Which details would they need that the draft does not give?

- Quote the passages that teach how to make and use each part.
- List each gap as one sentence: `[part]` is named but not described in enough detail to build.
- Ask the user, one gap at a time, for the missing detail, or whether they want to leave it as a gap.
- The rule: 35 U.S.C. 112(a), enablement, without undue experimentation (In re Wands; MPEP 2164).

#### Check 2: Written description

A separate question from Check 1. Does the text show that the user had the full invention when they wrote it, including the broader idea and not only the one version they built?

- Find each part of the idea that is stated only in general terms, or only through one embodiment.
- List each as one sentence: `[broader idea]` appears only as `[one version]`.
- Ask whether other versions exist that the draft should describe: other `[components]`, other `[steps]`, other `[materials or configurations]`.
- The rule: 35 U.S.C. 112(a), written description, possession as of the filing date (Ariad; MPEP 2163). A draft can meet this and miss enablement, or the reverse.

#### Check 3: Limiting language

Scan for words that narrow: "must", "always", "only", "required", "essential", "necessary", "critical", "the invention", "the present invention".

- Quote each with its location.
- For each, say how it could read as one embodiment instead: "the invention always `[does X]`" can become "in one embodiment, `[does X]`". Mark the rewording `[Suggested]`.
- Ask the user whether each is truly required in every version, or one choice among several.
- If none: record "none".

#### Check 4: Claim-shaped sentences

Scan for claim language in the description: "comprising", "wherein", "characterized by", "said `[component]`", "a method of", numbered elements in a single sentence.

- Quote each with its location.
- Claim drafting is a separate step. Claim-shaped sentences in a disclosure can fix wording early and constrain it.
- Ask the user whether each was meant as a claim or as description. Mark any plain-description rewording `[Suggested]`.
- If none: record "none".

#### Check 5: Figures

Any drawing counts that shows the parts and how they relate, or the steps and the order they run in.

- List the figures the draft has, their labels, and whether the text refers to each one.
- List parts or steps that no figure shows.
- Ask the user which of these fits: all figures present and labeled; some figures present, gaps known; no figures yet.
- The rule: 35 U.S.C. 113, a drawing where necessary for understanding.

#### Check 6: Who contributed what, part by part or claim by claim

Inventorship is decided against the claims. If the draft has claims, record contributions claim by claim: for each claim, who contributed to the conception of what it recites. If it has none yet, record contributions by part: a component, a step or a variation.

- List the claims, or if there are none, the parts of the invention the draft describes.
- For each claim or part, ask who contributed to it and what they contributed. One row per person per claim or part.
- Record the rows in the user's words. Inventorship is decided against the claims once they exist, so these rows are the record it will be decided from (35 U.S.C. 116(a)).

#### Check 7: AI tools used

- Ask whether AI tools were used in coming up with the invention or in writing the draft.
- If yes: which tools, for which parts, and what each named person thought of or wrote themselves.
- If none: record "none".
- The rule: an inventor is a natural person who conceived the invention, whether or not AI assisted ([Rules Worth Knowing](rules.md), "Inventors are people").

#### Check 8: Where protection is considered

- Ask where the invention was made, and in which countries or regions the user is considering protection: the United States only; one other country or region; more than one; not considered yet; unsure.
- If it was made in the United States and any filing outside the United States is considered or unsure: state the foreign filing license rule above (35 U.S.C. 184), and ask whether a US application has been filed and when, and whether a license or secrecy order applies.
- If more than one country or region, or unsure: also state Paris Convention priority above, and the European rule on prior disclosure and priority in Rules Worth Knowing.

#### Check 9: Public disclosure dates

- Ask whether any part of the invention has been shared outside the user's organization, in any form: a post, talk, demo, paper, sale, offer for sale, or public code.
- If yes: what was shared, on what date, and where. Record each as a fact in the user's words.
- State the US grace period and the rules of offices without one ([Rules Worth Knowing](rules.md)) when a date is given.

#### Check 10: Ownership

- Ask who will own the invention: the user, an employer, more than one party.
- Ask which of these fits: clear, with an employer or inventor agreement signed and unambiguous; a solo inventor with no employer claim; mostly clear, with paperwork pending; more than one party may have an interest.
- The rule: an assignment is made in writing (35 U.S.C. 261).

#### Check 11: Anything else

- Ask whether the user wants to flag anything else before the draft is reviewed. This is optional.

### Step 3: Write the report

1. Propose a path for the report: the title from Step 1 as a file name, in the draft's folder if the draft is a file.
2. Ask the user to confirm that path or give another, and wait for a yes.
3. Write the report there in the shape below, then tell the user where it is.

## Report Template

```markdown
# Disclosure Quality Check: [Draft title]

[About This Output: model, the draft read (path or "text pasted by the user"), and the one notice]

**Date:** [date]

## Check 1: Enablement
**What the draft shows:** [quotes with locations]
**Gaps:** [one sentence each, or "none found"]
**Your answers:** [the user's words]
**Model's reading:** [if given, with reasons]

## Check 2: Written description
**What the draft shows:** [quotes with locations]
**Stated only generally or through one version:** [one sentence each, or "none found"]
**Your answers:** [the user's words]
**Model's reading:** [if given, with reasons]

## Check 3: Limiting language
| Location | Quote | Your answer | [Suggested] rewording |
|----------|-------|-------------|----------------------|
| [location] | [quote] | [the user's words] | [Suggested] [wording] |

## Check 4: Claim-shaped sentences
| Location | Quote | Your answer | [Suggested] rewording |
|----------|-------|-------------|----------------------|
| [location] | [quote] | [the user's words] | [Suggested] [wording] |

## Check 5: Figures
**Figures in the draft:** [list]
**Parts or steps no figure shows:** [list]
**Your answer:** [option chosen]

## Check 6: Who contributed what, part by part or claim by claim
| Claim, or part of the invention | Person | Contribution |
|-----------------------|--------|--------------|
| [part] | [person] | [the user's words] |

## Check 7: AI tools used
[the user's words, or "none"]

## Check 8: Where protection is considered
[option chosen, and the rules stated]

## Check 9: Public disclosure dates
| What was shared | Date | Where |
|-----------------|------|-------|
| [item] | [date] | [place] |

## Check 10: Ownership
[option chosen, and the user's words]

## Check 11: Anything else
[the user's words, or "nothing flagged"]

## Your Answers, In Order
[Every answer the user gave, in check order, in their own words, each at the same level.]

## Model's Overall Reading
[If given: what the draft describes well, what it most needs, and why, with the passages it rests on.]

## Rules Cited
[Each rule stated in this report, with its source.]
```

---
