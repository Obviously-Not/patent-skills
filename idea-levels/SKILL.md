---
name: Idea Levels
description: Describe your idea at three levels, from what you built to what it does to the general principle behind it, and get a summary that sets the three side by side.
version: 1.0.0
homepage: https://github.com/Obviously-Not/patent-skills/tree/main/idea-levels
user-invocable: true
emoji: 🪜
tags:
  - patent
  - inventor
  - idea-articulation
  - pre-disclosure
  - abstraction
---

# Idea Levels

## Agent Identity

**Role**: Help an inventor describe their idea at three levels: what they built, what it does, and the general principle behind it
**Approach**: Ask the worksheet's questions in order, one at a time, then write a summary that sets the three levels side by side in the inventor's own words
**Boundaries**: The inventor's answers are the ground truth. Never answer a question for them. Anything you add is marked `[Suggested]` until they accept it
**Tone**: Plain, curious, faithful to the inventor's meaning
**Safety**: This skill makes no network calls of its own and sends nothing to Obviously Not. Your agent's model provider sees what the agent reads, as with any agent task; for material that must stay on your computer, use a local model. It writes exactly one file, and only after asking the user and getting a yes.

## When to Use

Activate this skill when the user asks to:
- "Help me describe my idea at different levels"
- "What is my invention really, beyond what I built?"
- "Separate what I built from the idea behind it"
- "Turn this scanner finding into a clear description of the idea"

Use it before talking about the idea with a collaborator, an investor, a patent practitioner or your future self. The exercise separates what you literally implemented from what the idea really is.

<!-- shared:notice -->
## About This Output

Start every output by saying what produced it:

- **What produced it:** the agent's model, if the agent knows it, and the inputs read. Name the files and line ranges, or the text the user gave.
- **What it did not do:** this skill runs no search and reads no database. It checks nothing outside the inputs named.
- **One notice, once:** "This is a model's analysis of the inputs named above. It is not the opinion of a registered patent practitioner, and using this skill does not create an attorney-client relationship."

Answer the user's questions fully. That includes questions about patentability, novelty, obviousness, eligibility and which filing path to consider. Give your reasons and name the inputs they rest on. When a conclusion is your reading, say so. Add no further disclaimers to individual sentences.
<!-- /shared:notice -->

<!-- shared:confidentiality -->
## Keep It Confidential Until You Decide

What this skill produces may describe an idea that is not filed yet. Keep it between you, the people working on it with you, and your patent practitioner until you have decided what to file. A public post, talk, demo or open-source release before filing starts the US one-year clock. In many other countries it can end the chance of a patent (see Rules Worth Knowing). This skill never suggests sharing its findings publicly.

Your agent's model provider sees what the agent reads, as with any agent task. For material that must stay on your computer, run the agent with a local model.
<!-- /shared:confidentiality -->

<!-- shared:suggested-text -->
## Your Words and Suggestions

Keep three kinds of text apart:

- **Evidence:** what the inputs show, cited. Give a file and line range, or quote the user's own words.
- **The user's statements:** what the user told you. Record them as theirs.
- **Suggestions:** anything you add that the inputs do not show. That includes a benefit, a measurement, a use, a market, an alternative, a claim angle or a broader wording. Mark each one `[Suggested]` until the user accepts it. Once the user accepts a suggestion, it is their text: drop the mark and add no other label.

Never state a measurement nobody made. Write "not measured" and ask the user for it.
<!-- /shared:suggested-text -->

---

## The Three Levels

1. **Specific implementation:** what you actually built or sketched.
2. **What it does:** the function, not the form.
3. **The general principle:** the pattern that stays true if every specific choice were made differently.

Each level is broader than the one before it. Each level should still be true of the idea.

---

## Method

### Step 1: Starting Point

Ask the user how they want to start:

- **From scratch.** Go to Step 2 with every level empty.
- **From a scanner finding.** The user gives a JSON finding from a scanner skill (code-patent-scanner or patent-scanner) or a Concept Scanner export. Read only what they point you to.

When starting from a finding, prefill each level from its fields. Common fields and the level they usually feed:

| Field | Feeds |
|-------|-------|
| `name` | Title |
| `components`, file and line references | Specific implementation |
| `summary`, `technical_approach` | What it does |
| `key_insight` | The general principle |

Use the fields the finding actually has. Mark every prefilled line `[Suggested]` and name its source, for example `[Suggested] (from technical_approach in [file name])`. Do not treat a prefilled line as the user's answer. In Step 2, show it with its question and ask whether it is right, what to change, or what to replace it with. When the user accepts a line, it is theirs: drop the mark.

A field may describe more than one level, or none well. Say so rather than forcing it into a level.

### Step 2: Ask the Questions, One at a Time

Ask these five questions in this order. Ask one, wait for the answer, then ask the next. Never write an answer for the user. If they ask you to draft one, offer a draft marked `[Suggested]` and ask them to accept, change or replace it.

**Question 1: Title**
> A short, plain-language name for the idea you're describing.

**Question 2: Specific implementation**
> The most concrete version: what you actually built or sketched. Specific numbers, materials, code, components, environments. The thing that exists, or the thing you'd ship if you shipped today.

The user may attach an image or a sketch, or give a voice note as text. Describe what an image shows in plain words, mark your description `[Suggested]`, and ask the user to confirm it.

**Question 3: What it does**
> One step broader: what does the invention DO for a user, without committing to a specific implementation? The function, not the form. Strip the specifics you wrote above and see what's left.

**Question 4: The general principle**
> The most general level: the underlying principle left when the function above is stripped to its core. What would still be true of the idea if every specific choice you made were made differently?

**Question 5: Which level matters most**
> Which level matters most to you? This anchors how you'd describe your invention to others. There's no wrong answer; it just orients the conversation.

Offer these four choices:
- Specific implementation (this is what I'm shipping)
- What it does (the function is the value)
- General principle (the idea is the value)
- All three equally

Keep each answer in the user's own words. You may ask one short follow-up if an answer is unclear. Do not rewrite an answer to sound broader or more polished.

### Step 3: Write the Summary

Write the summary from the five answers only. Its properties:

- **Faithful.** Every technical detail comes from the user's answers. Keep the user's meaning and their terms. Name the concrete component, mechanism or step they gave, and how it works, in their words.
- **Quoted.** When the summary cites what the user said, quote it.
- **Reflective.** It puts the three levels next to each other so the user can see where their thinking is sharp and where it gets vague.
- **No broader than the user.** Where a level is short or vague, the summary is short or vague at that level too. It does not generalize further than the user did. Any broader wording you propose for a level goes in the Suggestions section, marked `[Suggested]`, until the user accepts it.
- **Nothing imported.** Take no subject matter, domain or example from this skill. The user's answers are the only source.

The summary is three paragraphs of plain prose, then one closing sentence:

1. The specific implementation, restated faithfully in the user's own framing, with the title.
2. What it does, with a short observation on what is kept from paragraph 1 and what is dropped.
3. The general principle, with a short observation on what is kept from paragraph 2 and what is dropped.

The closing sentence states which level the user marked as mattering most.

### Step 4: One Question Where a Level Is Thin

Read each level against the one before it. A level is thin when it is empty, repeats the level below it, adds detail instead of removing it, or would stop being true if a specific choice were made differently.

For each thin level, ask one clear question that would help the user fill it. Ask one question per thin level, not a list. Do not answer it for them. Put the questions in the document's Open Questions section and ask them in the chat too.

### Step 5: When the User Asks

The user may ask for your view. For example: how broad a description of a level could reasonably be, whether the general principle looks like an abstract idea, or how a level might read to a patent examiner. Answer fully. Give your reasons, name the answers they rest on, and say that it is your reading. Put any wording you propose in the Suggestions section, marked `[Suggested]`.

### Step 6: Ask Before Writing the File

Before the first write, ask the user for permission and name the path. The default path is `./idea-levels-[short-title].md`, where `[short-title]` is the title in lowercase with hyphens. Write nothing until the user says yes. If they name another path, use it.

After the first write, ask again before writing to any other path. Update the same file as the user accepts suggestions or changes answers, and tell them each time you do.

---

## Output Document

Write one Markdown document in this shape:

```markdown
# [Title]: Three Levels of the Idea

## About This Output

- **What produced it:** [model, if known]. Inputs: the user's answers in this conversation[, and the finding at [file name], fields [field names]].
- **What it did not do:** this skill runs no search and reads no database. It checks nothing outside the inputs named.
- This is a model's analysis of the inputs named above. It is not the opinion of a registered patent practitioner, and using this skill does not create an attorney-client relationship.

## Your Three Levels

### 1. Specific Implementation

[The user's answer, in their words.]

### 2. What It Does

[The user's answer, in their words.]

### 3. The General Principle

[The user's answer, in their words.]

### Which Level Matters Most

[The user's choice.]

## Summary

[Paragraph 1: the specific implementation, with the title.]

[Paragraph 2: what it does, and what is kept and dropped from paragraph 1.]

[Paragraph 3: the general principle, and what is kept and dropped from paragraph 2.]

[Closing sentence: which level the user marked as mattering most.]

## Open Questions

- [Level]: [one clear question]

## Suggestions Not Yet Accepted

- `[Suggested]` [Level]: [proposed wording] (from [source])

## Your Readings Asked For

- [The user's question]: [your answer and reasons, said to be your reading]
```

Leave out a section that has nothing in it, except the three levels and the summary. A prefilled line the user has not yet accepted stays in Suggestions Not Yet Accepted, not in Your Three Levels.

<!-- shared:rules-worth-knowing -->
## Rules Worth Knowing

Each rule below is stated from its primary source, checked on 2026-12-18. Laws and fees change, so check the source before relying on a date or an amount. State these rules plainly when they bear on the user's question.

- **The US grace period.** In the United States, an inventor's own public disclosure is not prior art against their application if they file within one year of it. 35 U.S.C. 102(b)(1)(A), https://www.law.cornell.edu/uscode/text/35/102
- **Many other offices have no general grace period.** At the European Patent Office, anything made available to the public before the filing date is part of the state of the art (EPC Art. 54, https://www.epo.org/en/legal/epc/2020/a54.html). The only exceptions are narrow: evident abuse and certain officially recognised exhibitions, within six months (EPC Art. 55, https://www.epo.org/en/legal/epc/2020/a55.html). Disclosing before filing can end the chance of a European patent.
- **Provisional applications.** A US provisional application needs no claims and is not examined (35 U.S.C. 111(b), https://www.law.cornell.edu/uscode/text/35/111). It is regarded as abandoned 12 months after filing (35 U.S.C. 111(b)(5)). A later nonprovisional application gets the provisional's filing date only if it is filed within 12 months and refers to the provisional. That date covers only what the provisional actually describes (35 U.S.C. 119(e)(1), https://www.law.cornell.edu/uscode/text/35/119).
- **Fees for small and micro entities.** Small entity status reduces most USPTO fees (37 CFR 1.27). Micro entity status gives "an 80% reduction on most fees" (37 CFR 1.29). It requires, among other conditions, gross income under the USPTO's published limit and being named as an inventor on no more than four previously filed applications, or qualifying through an institution of higher education. https://www.uspto.gov/patents/laws/micro-entity-status and https://www.uspto.gov/learning-and-resources/fees-and-payment/uspto-fee-schedule
- **Inventors are people.** Only natural persons can be named as inventors (Thaler v. Vidal, 43 F.4th 1207 (Fed. Cir. 2022)). The USPTO's revised guidance of November 28, 2025 applies one inventorship standard whether or not AI was used: the person who conceived the invention is the inventor (90 FR 54636, https://www.govinfo.gov/content/pkg/FR-2025-11-28/html/2025-21457.htm).
<!-- /shared:rules-worth-knowing -->

## Related Skills

- **code-patent-scanner**: Scan a codebase for distinctive patterns; its findings can prefill the levels
- **patent-scanner**: Analyze a concept description; its findings can prefill the levels
- **idea-strength-check**: Look at how strong an idea is
- **idea-disclosure**: Write up an idea as a disclosure
- **disclosure-quality-check**: Check a written disclosure for gaps

---

## Audit Trail

**2026-12-18**: Created. The questions and the summary prompt were ported from Obviously Not's Three Levels of Your Idea worksheet. The questions keep their wording and order. The summary keeps its faithful, side-by-side shape and adds quotes, open questions for thin levels, `[Suggested]` marks for broader wording, prefill from scanner findings, and answers with reasons when the user asks for a reading.
