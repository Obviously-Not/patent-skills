# Three Levels of the Idea

Use this to help the inventor describe the idea at three levels: what was built, what it does, and the general principle.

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
| `title` (scanner skills), `name` (Concept Scanner) | Title |
| `implementation`, `source_files` (scanner skills); `components`, file and line references (Concept Scanner) | Specific implementation |
| `mechanism`, `description` (scanner skills); `summary`, `technical_approach` (Concept Scanner) | What it does |
| `invariant_insight` (scanner skills), `key_insight` (Concept Scanner) | The general principle |

Use the fields the finding actually has. Mark every prefilled line `[Suggested]` and name its source, for example `[Suggested] (from technical_approach in [file name])`. Do not treat a prefilled line as the user's answer. In Step 2, show it with its question and ask whether it is right, what to change, or what to replace it with. When the user accepts a line, it is theirs: drop the mark and its source.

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
