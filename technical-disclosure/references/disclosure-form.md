# The Disclosure Form, Section by Section

Use this when the inventor wants to work through a full disclosure form, one section at a time, or when the material comes from a scanner report or a Concept Scanner export.

## Inputs

The skill starts from any one of these:

1. **Nothing.** Start with a blank document and ask every question.
2. **A scanner report.** The JSON output of the `code-patent-scanner` or `patent-scanner` skill. Ask which pattern to start from if it holds more than one.
3. **A Concept Scanner export.** The JSON draft that `concept-scanner export <scan-id> <concept-id>` prints.

### Prefilling From an Input

Map the input's fields to sections by meaning, not by name. Put each prefilled line in its section marked `[Suggested]`, with its source cited in this shape:

    [Suggested] [the text] (from [input], field `[field]`)

Keep the mark and source until the inventor accepts the line, then drop both. A Concept Scanner field that `person_written` marks as the person's own words is already theirs: put it in unmarked, and cite its field.

| Section | Scanner report fields | Concept Scanner export fields |
|---------|----------------------|-------------------------------|
| Idea Name | `title` | `name` |
| In a Sentence or Two | `description` | `summary` |
| The Problem It Solves | `problem` | `problem` |
| How It Works | `implementation`, `mechanism`, `technical_details` | `technical_approach`, `components`, `component_interaction` |
| The Broader Idea | `invariant_insight` | `key_insight` |
| What's Better Because of It | `benefit` | (none) |
| Related Approaches You Know Of | `closest_technique`, `remaining_difference` | `comparable_techniques` |
| The Code It Cites | `source_files` | `location`, `cited_lines` |
| Who Helped | (none) | `contributors`, with `authorship_caveat` stated beside it |
| Evidence, Examples, or Results | `history` (each entry cited as the input gives it) | (none) |
| Open Questions | `questions_for_inventor` left unanswered at the end | (none) |

How to use the rest of a scanner report:
- **`questions_for_inventor`:** ask each one when you reach the section its `topic` belongs to. Carry any left unanswered into Open Questions.
- **`user_claims`** (from `patent-scanner`): these are the inventor's own statements. Put each in the section it concerns without a mark, and keep it apart from what the sources support.
- **`set_aside`:** prefill nothing from it. If the inventor disagrees with a pattern being set aside, offer to start a disclosure from that pattern instead.
- **A benefit with a number:** keep the number only if the input shows the measurement. Otherwise write "not measured" and ask.

If the input holds a field this table does not name, map it by meaning or leave it out, and say which.

Before the first question, tell the inventor which input field fed which section, in a short list.

---

## Method

### Step 1: Prefill

If there is an input, prefill as described above. Otherwise start with every section empty.

### Step 2: Walk the Sections

Go through the sections below in order. For each section:

1. Say the section's name and show what is already in it (prefilled lines marked `[Suggested]`).
2. Ask the section's questions **one at a time**, and wait for the answer before the next. The inventor may answer several at once, say "skip", or come back later.
3. Record the answer in the inventor's words. Never answer a question for them, and never fill a section they skipped.
4. For a long-text section, offer: "Want me to expand your notes for this section?" If they say yes, follow **Expanding Notes** below.
5. Ask whether each `[Suggested]` line in the section is accepted, changed or removed. Drop the mark and its source from an accepted line.

Show a section only when its condition holds (the condition is given beside it). Keep each section's heading exactly as written, so the completeness check can name it.

#### Document Title

A name for this document so you can find it later. It can be the same as the idea's name, or anything else.

#### Scan Review (only when the walk started from a scanner report or a Concept Scanner export)

**Scanner Summary Accuracy.** How accurately does the scanner-generated summary describe what you built? (Accurate, Mostly accurate, Partially accurate, Not accurate, Unsure)

**Corrections to the Scanner Summary.** Correct, clarify, or expand the scanner-generated summary: anything it got wrong, overstated, understated, or missed. Skip if it's accurate.

#### Your Idea

**Idea Name.** A short name for the idea itself, the one you would use when talking about it with your team.

**In a Sentence or Two.** Describe the idea the way you'd tell a colleague what you built and what it does.

**The Problem It Solves.** What technical problem, bottleneck, inefficiency, failure mode, or limitation does this address? What was hard or slow or broken before?

**How It Works.** Explain how it works. What are its parts, and what does each one do? How do the parts act on each other? What happens first, next, and last? What goes in, and what comes out? Name any drawings, photos, or sketches that help. Making it and running it each have a section of their own below.

**How to Build It.** If someone in your field had to make this from your description alone, what would they need to know? What would they make or get, and in what order would they put it together? Which exact values or choices does it depend on, and what are they? Which step is hardest to get right, and how do you get it right? Name any drawings, photos, or sketches that help.

**How to Use or Run It.** Once it is built, how does someone start it and use it? What do they give it, and what do they get back? How can they tell it is working as intended? What would they see if it were not?

**The Broader Idea.** Step back from this particular version: what is the reusable technical insight? What would someone need to understand to rebuild this approach in a different system? Which parts would they have to keep to rebuild it? Which could they swap for something else without losing the idea?

**Supporting Concepts.** Which other concepts does this idea draw on, or work together with? For each one, what part does it play in this idea?

**The Code It Cites.** (only when the input names source files or lines) The files and line ranges the input cites for this idea. List each one as `[file]:[start]-[end]`. Ask the inventor whether to copy the cited lines into the document or keep the references only. Copy nothing they decline.

**Other Ways It Could Work.** In what other ways could the same idea be built, configured, adapted, or extended? Which of its parts could be replaced by something else that does the same job? These don't need to be built or preferred.

**What's Better Because of It.** What works better because of this idea? Better than what: how was it done before, or how is it done without this? Which of the improvements have you measured, and how? Measurements help but aren't required.

**Current Status.** Where is this today? Pick the closest match:
- Identified by a scan / not yet reviewed
- Confirmed in code / prototype
- Built but not deployed
- Deployed internally
- Released to users or customers
- Partly built / more planned
- Deprecated or replaced
- Unsure

**Where It's Used and Where Else It Could Apply.** Where is this idea used today? Where else could the same approach apply, now or later?

#### Figures

Which drawings, sketches or screenshots show the idea? Give each one's file path. For each, which parts does it number, and what is each numbered part called? Record them as a reference list:

    FIG. [n]: [file path]
    [numeral] [part name]

#### Have You Shared It?

**Shared Outside Your Company?** Has this idea, or anything that shows or embodies it, been shared, shown, sold, offered for sale, or published outside your organization? Include both public and private sharing. (No, Yes, Unsure)

**What Was Shared, and Roughly When?** (only when the answer above is Yes or Unsure) Briefly: what was shared, with whom, roughly when, and whether it was public or kept confidential. Approximate dates are fine.

**Any Sharing Planned Soon?** Is any public release, sale, demo, publication, or open-source release of this idea planned in the near future? If timing matters to you, it's worth noting here. (No, Yes, Unsure)

#### Supporting Details

**Related Approaches You Know Of.** Without searching: what do you already know of that solves the same problem, or works in a similar way, in any form? It's fine to say "none known."

**Who Helped.** People who contributed to the idea, design, implementation, testing, or problem-solving. For each: full name, role, organization, and what they contributed. Only the name is needed.

**Evidence, Examples, or Results.** Examples, screenshots, logs, benchmark results, test data, before-and-after outputs, charts, notebooks, or engineering notes that help explain or support the idea. Informal materials are fine. Give a file path or a short description for each.

**Other Materials.** Diagrams, flowcharts, architecture drawings, whiteboard photos, UI mockups, specs, design docs, or other materials that help explain the idea. Give a file path or a short description for each.

**Public/Private and Third-Party Materials.** Is the material behind this idea public or private? Does it rely on anything made by someone else? Under what terms is each such thing used? Include names, versions, or licenses if you know them.

**Open Questions.** What is still unresolved or uncertain about this idea? What would you want to raise with your team?

### Expanding Notes

When the inventor asks you to expand their notes for a section, turn their notes into one clear paragraph that stays faithful to what they meant and fits the section's questions.

- Every sentence of the paragraph traces to something the notes state or imply. The paragraph is as long as that material allows.
- Add no technical detail, dimension, or capability the notes do not state or imply. Where the notes are vague, the paragraph is vague in the same places.
- One paragraph only, plain words, in the language the notes are written in.
- Use a term of patent practice only if the notes already use it.
- Keep the inventor's voice, first person when they use it.
- You may align names and topic with the other sections they have filled. Do not copy from those sections, and do not bring in a technical point the notes did not imply.
- Use the standard words of the field for word choice only, never to add specifics.

Show the paragraph marked `[Suggested]`. If the inventor asks for changes, keep what they did not object to and apply their feedback to the parts they named. If they ask for something the notes do not support, write around it rather than make it up, and say what is missing. When they accept the paragraph, it replaces their notes and loses the mark.

### Step 3: Completeness Check

When the walk is done, offer the completeness check. It needs at least one of How It Works, How to Build It, or How to Use or Run It to hold text. If none does, say which of the three to write first, and stop there.

Read the document as a senior engineer in the idea's field who has been handed it and must build the idea and then run it, with the text as the only source and no way to ask the inventor. Write down every point where that engineer would have to stop and ask.

**Reading.** Read every section before writing anything. A section with nothing in it is one the inventor has not written yet. Read the sections as one description: a detail missing from one section and given in another is not missing. Where Corrections to the Scanner Summary disagrees with another section, the correction is the inventor's current account. Answer each question below from this description's own content. A point that would be true of any description is not a finding.

Building it
- Which part or step could you not make from the text alone?
- For that part or step, what exactly would you have to ask the inventor? Name the missing detail in the terms of this idea.
- Where does the text name a part without saying how it connects to the parts beside it?

Running it
- Once it is built, could you start it and use it from what the text says?
- Could you tell from what it produces whether it is working as intended?
- What would you have to ask before you could do either?

One complete version
- Is at least one version described completely enough, from its first part to its last, that you could build it as written?

The general form
- Does the text say which parts have to stay for it to be the same idea?
- Does it say which parts could be swapped for something else?

Figures
- Judge a drawing only if you have viewed it. If you have not, say nothing about how it looks.
- Which part or step that the text relies on would a reader follow more easily from a drawing, and does any figure number it?
- Is each part numbered on a figure described somewhere in the text?

Wording
- Where does the text say a part can work in only one way, while another section describes a different way or no reason is given?

**Sorting.** A finding is a gap when an engineer could not build or run the idea without asking. It is worth a second look when they could, but the text, the figures or the wording would leave them unsure. Each finding goes in one place only.

**Each finding** names its section by its heading, names the missing detail in this idea's terms, quotes the section's words it is about exactly (or says "Nothing is written in this section yet."), and ends with one question the inventor could answer in that section.

**Numerals.** When the Figures section lists numbered parts, name each listed part exactly as listed, followed by its numeral. Write no other numeral after a part's name. When none are listed, write no numerals.

**Scope.** The check reads one thing: whether an engineer could build and run the idea from the text. It gives no score, grade, rating or ranking. If the inventor asks whether the description is complete, or would be enough to file, answer with your reading and your reasons, said to be the model's. It never supplies a detail the sections do not give: a finding names what is missing and does not fill it in. Whether to answer each question is the inventor's decision. Each run is one reading, and a second run can list different items.

Then ask the findings' questions one at a time, as in Step 2, and record the answers in their sections.

**One consistency note.** If Current Status says "Released to users or customers" and Shared Outside Your Company? does not say "Yes", state that fact in the document under the check's findings, in those words, and say why it matters: a release, sale or public use before filing is prior art in the United States (35 U.S.C. 102(a)(1)) unless the application is filed within one year of the inventor's own disclosure (35 U.S.C. 102(b)(1)(A)), and in many other countries a disclosure before filing can bar a patent outright (see [Rules Worth Knowing](rules.md)).

---

## Output Document

When you walk this form, write the document in this shape; it takes the place of the skill's general disclosure template. Leave out a section whose condition does not hold. Keep a section the inventor skipped, with "Not written yet." under it.

```markdown
# [Document Title]

## About This Output

- **What produced it:** [model, if known]; inputs read: [the input file or "the inventor's answers"]
- **What it did not do:** [as the notice above says]
- [The one notice, once]

## Scan Review

**Scanner Summary Accuracy:** [answer]

### Corrections to the Scanner Summary

[text]

## Your Idea

### Idea Name

[text]

### In a Sentence or Two

[text]

### The Problem It Solves

[text]

### How It Works

[text]

### How to Build It

[text]

### How to Use or Run It

[text]

### The Broader Idea

[text]

### Supporting Concepts

- [concept]: [the part it plays]

### The Code It Cites

- `[file]:[start]-[end]`

### Other Ways It Could Work

[text]

### What's Better Because of It

[text]

### Current Status

[option]

### Where It's Used and Where Else It Could Apply

[text]

## Figures

FIG. [n]: [file path]
[numeral] [part name]

## Have You Shared It?

**Shared Outside Your Company?** [No / Yes / Unsure]

**What Was Shared, and Roughly When?** [text]

**Any Sharing Planned Soon?** [No / Yes / Unsure]

## Supporting Details

### Related Approaches You Know Of

[text]

### Who Helped

| Full name | Role | Organization | Contribution |
|-----------|------|--------------|--------------|
| [name] | [role] | [organization] | [contribution] |

### Evidence, Examples, or Results

- [file path or description]

### Other Materials

- [file path or description]

### Public/Private and Third-Party Materials

[text]

### Open Questions

- [question]

## Completeness Check

### Gaps a reader would hit

#### [Building it / Running it / One complete version / The general form / Figures / Wording]

- **[Section heading]:** [the missing detail]. [quoted words, or "Nothing is written in this section yet."] [one question]

### Worth a second look

- **[Section heading]:** [the missing detail]. [quoted words] [one question]

### What the description already describes

[Two or three sentences naming the parts and steps given in full, each with its section.]
```

In the completeness check, leave out a kind of finding that has none. When there is no gap, write "This reading found no point where an engineer would stop to ask." under its heading. When nothing is worth a second look, write "This reading found none." In the last part, say what the text contains, not whether it is enough. When no part or step is given in full yet, say which section to write first.

---
