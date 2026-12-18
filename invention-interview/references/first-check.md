# A First Check of the Idea

Use this for a short first pass with the inventor: the problem, the solution, why it is better, what they know of, the path they lean toward, and any public disclosure, with the dates worked out.

## Method

### Step 1: Pick a starting point

Ask the inventor which of these they want:

1. **Start from scratch.** Go to Step 2 with every answer empty.
2. **Start from a scan.** The inventor points you at a scanner skill's JSON output (from code-patent-scanner or patent-scanner) or a Concept Scanner export. Ask which finding or concept to use if there is more than one. Read only that one.

When starting from a scan, prefill these answers from what the scan says:

| Answer | Where it comes from in the scan |
|--------|---------------------------------|
| Title | The finding's or concept's title |
| Problem | The problem the finding states |
| Solution | The solution or mechanism the finding states |
| Comparable techniques | Any existing work or comparable approach the finding names. Leave it empty if the scan names none. |

Mark every prefilled answer `[Suggested]` and cite where it came from (file and field, or file and line range). When you reach that question in Step 2, show the suggestion and ask the inventor to accept it, change it or replace it. When they accept it, drop the mark and its source together. Never prefill why it is better, the path, the disclosure status or any date: those come only from the inventor.

### Step 2: Ask the questions, one at a time

Ask each question below in this order. Ask one, wait for the answer, then ask the next. Do not answer a question for the inventor, and do not offer a sample answer. If an answer is thin, record it as given; you may ask once whether they want to add anything, then move on.

The inventor may answer in any form their agent accepts, such as typed text or a sketch. Record what they give.

1. **Title.** "What is a short, plain-language name for the idea you're screening?"

2. **Problem.** "What problem does this solve? Speak it, sketch it, or type it. Don't worry about precision; capture it in your own words."

3. **Solution.** "How does your idea address that problem? Describe what it *does*, not how you implemented it. The 'what it is' matters more here than the 'how it works.'"

4. **Why better.** "Why is your approach better than what people did before? Cheaper, faster, smaller, safer, more accurate? Be specific."

5. **Comparable techniques.** "Has anyone else built or written about this exact thing? Where would people in your field publish, share, or sell something like it, and what did you find there? If you find something close, that's still useful: note how yours differs."

6. **Path.** "Which protection path are you currently leaning toward? This answer just orients the rest of your journey; you can change it later." Offer these choices:
   - Pursue patent protection
   - Keep as a trade secret
   - Publish it openly (defensive publication)
   - Not pursuing protection
   - Undecided

7. **Public disclosure.** "Have you (or anyone else involved) publicly shared any part of this idea outside your organization, or sold it or offered it for sale, even privately? This matters for timing if you decide to file." Offer these choices:
   - Yes, some of it is already public, sold or offered for sale
   - No, this is still confidential
   - Planned: it will be public soon
   - Unsure

8. **Disclosure month.** Ask only if the answer to question 7 was "Yes" or "Planned". "Roughly when was it (or will it be) made public, by whom, and what did (or will) it show? An approximate time is enough, in any format." If more than one disclosure happened, ask for the earliest. This answer is optional.

9. **Conception month.** "Roughly when did you first conceive of this idea? An approximate time is enough, in any format. Useful context for later inventorship discussions." This answer is optional.

Questions 1 to 7 need an answer. If the inventor skips one, note it as missing and carry on.

### Step 3: Read the dates

Do this when the inventor answered "Yes", "Planned" or "Unsure" to question 7, whether or not they gave a month.

- **Already public.** State the US grace-period rule from [Rules Worth Knowing](rules.md). If no date was given, state the rule and the rule for offices with no general grace period, say that the clock may already be running, and put the earliest date first in Open Questions. Otherwise do the arithmetic and show it:
  - Take the earliest disclosure they gave. If they gave only a month, use the first day of that month, because the earliest possible day is the safe reading. Say that you did this, and that the real date may be later in the month.
  - Add one year. If the exact day is known, that is the last day to file in the US and keep the inventor's own disclosure out of the prior art against them (the next business day if it falls on a weekend or federal holiday). If only the month is known, it is the earliest possible last day, and the true last day falls somewhere up to the end of that month a year later.
  - Compare it with today's date. State how many months and days are left, or that the date has passed. When only the month is known and today falls inside that month a year later, say that the deadline may have passed or may be days away, and that the exact date of the disclosure settles it.
  - The exception covers a disclosure by the inventor, a joint inventor, or someone who got the idea from them. A sale or offer for sale counts even when it was private: it starts the same one-year clock, and the USPTO applies the same exception to the inventor's own sales and offers ([Rules Worth Knowing](rules.md)).
  - State the rule for offices with no general grace period, also from [Rules Worth Knowing](rules.md).
- **Planned.** Say that the one-year US clock starts on the day of the first public disclosure, sale or offer for sale, whichever comes first, even if the sale or offer is confidential, and that filing before then keeps the options open in offices with no general grace period.
- **Unsure.** Ask one clear question that would settle it, such as whether a talk, post, demo, sale or release has happened, and when.

Show the arithmetic in this form:

```
Earliest disclosure: [date given] (read as [YYYY-MM-DD])
Plus one year:       [YYYY-MM-DD] (earliest possible, if only the month is known)
Today:               [YYYY-MM-DD]
Remaining:           [N months, N days] / passed [N months, N days] ago
```

### Step 4: Write the summary

Write the summary from the answers alone. Follow these rules:

- **Faithful.** Keep the inventor's meaning. Mirror their wording. If an answer is vague, the summary stays vague; do not fill a thin answer with content of your own.
- **Quote what you cite.** When the summary leans on a specific phrase, quote it.
- **Reflect the answers back.** Third person, plain prose, organized so the inventor can re-read it and decide.
- **Add nothing unmarked.** No invented numbers, uses, comparisons or scope. Mark anything you add `[Suggested]` until the inventor accepts it, as [the evidence guide](evidence.md#readable-result-first) says; once accepted it is their text, with no mark and no note of where it came from.
- **One question where something is missing.** For each missing or unclear answer, ask one clear question in the Open Questions section.

Write three paragraphs, each as long as the answers make it:

1. What the inventor says they are doing: title, problem, solution.
2. Why the inventor thinks it is distinctive: why better, comparable techniques.
3. Path and timing: the path they lean toward, the disclosure status, and the dates if given. If a disclosure happened or is planned, state it here as a fact.

### Step 5: Give your reading, when it helps

Give your own reading when the inventor asks for it, or when it bears on the path they lean toward. Examples of when it bears on the path: the disclosure dates leave little or no time for a patent filing; the path is trade secret but the solution is visible in a product anyone can inspect; the path is defensive publication and the inventor also mentions wanting to file abroad.

When you give a reading:

- Say it is your reading, once, at the start.
- Give your reasons, and name the answers they rest on.
- Answer what was asked fully, including what you think of the path and how the dates affect it.

Keep the reading in its own section of the document, apart from the summary of the inventor's answers.

## Output Document

```markdown
# First Check: [Title]

## About This Output

- **What produced it:** [model, if known]. Inputs: the inventor's answers in this session[, and [scan file], [finding or concept id]].
- **What it did not do:** no search, no database. It checks nothing outside the inputs named.
- This is a model's analysis of the inputs named above. It is not the opinion of a registered patent practitioner, and using this skill does not create an attorney-client relationship.

Date: [YYYY-MM-DD]

## Your Answers

| # | Question | Answer |
|---|----------|--------|
| 1 | Title | [answer] |
| 2 | Problem | [answer] |
| 3 | Solution | [answer] |
| 4 | Why better | [answer] |
| 5 | Comparable techniques | [answer] |
| 6 | Path you lean toward | [choice] |
| 7 | Public disclosure | [choice] |
| 8 | Disclosure month | [answer, or "not asked" or "not given"] |
| 9 | Conception month | [answer, or "not given"] |

[Any answer still marked [Suggested] keeps its mark and its source.]

## Summary

[Paragraph 1: what the inventor says they are doing.]

[Paragraph 2: why the inventor thinks it is distinctive.]

[Paragraph 3: path and timing.]

## Dates

[Only when something is already public, sold or offered, a disclosure is planned, or the inventor is unsure.]

[The rule, stated plainly with its source.]

    Earliest disclosure: [date given] (read as [YYYY-MM-DD])
    Plus one year:       [YYYY-MM-DD] (earliest possible, if only the month is known)
    Today:               [YYYY-MM-DD]
    Remaining:           [N months, N days] / passed [N months, N days] ago

[The rule for offices with no general grace period.]

## My Reading

[Only when the inventor asked, or it bears on the path they lean toward.]

This is my reading, from the answers above. [Reading, with reasons, naming the answers each reason rests on.]

## Open Questions

1. [One clear question for each missing or unclear answer.]
```

---

---
