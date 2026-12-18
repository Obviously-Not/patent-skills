# AI Agent Skills

Open-source skills that help inventors find, check and write up the technical ideas in their code and concepts. Built on the [Agent Skills](https://agentskills.io) standard.

## Repository Status

This repository is **fully standalone**. It has no dependencies on private ObviouslyNot repositories.

For integration with the ObviouslyNot ecosystem, see: https://obviouslynot.ai/skills

## What Are Agent Skills?

Agent skills are portable instructions that extend what AI coding agents can do. Each skill is a `SKILL.md` file — a Markdown document with YAML frontmatter that any compatible agent can read and execute.

The [Agent Skills standard](https://agentskills.io) was originated by Anthropic and adopted by 27+ tools including Claude Code, Gemini CLI, Codex CLI, Cursor, GitHub Copilot, Goose, and more. Write once, use everywhere.

### Format

```
skill-name/
  SKILL.md           # Required — instructions + YAML frontmatter
  scripts/           # Optional — executable code
  references/        # Optional — detailed docs loaded on demand
  assets/            # Optional — templates, data files
```

The `SKILL.md` file contains:

```yaml
---
name: skill-name
description: What this skill does and when to use it.
---

# Instructions

Step-by-step instructions the agent follows...
```

Agents read the `description` field to decide when to activate the skill. The Markdown body contains the full instructions, loaded on demand to keep context usage efficient.

## Installation

### Claude Code / Gemini CLI / Cursor

Clone the repo and copy any skill into your agent's skills directory:

```bash
git clone https://github.com/Obviously-Not/patent-skills
cp -r patent-skills/code-patent-scanner .claude/skills/
```

The skill becomes available as a `/code-patent-scanner` slash command. Claude Code (and other compatible agents) will also auto-invoke it when it detects a relevant task.

**Project-level** (shared with your team via version control):
```
your-project/.claude/skills/code-patent-scanner/SKILL.md
```

**Personal** (available in all your projects):
```
~/.claude/skills/code-patent-scanner/SKILL.md
```

### Any LLM Agent (Copy/Paste)

Open the `SKILL.md` file on GitHub, copy the contents, and paste directly into your agent's chat. The agent will follow the instructions immediately. This works with any LLM — no special setup required.

### OpenClaw

```bash
clawhub install leegitw/code-patent-scanner
```

Skills install to `./skills/` and OpenClaw loads them automatically.

## Skills Catalog

### Find and Compare

| Skill | What It Does | Start Here? |
|-------|-------------|-------------|
| **[Code Patent Scanner](https://github.com/Obviously-Not/patent-skills/tree/main/code-patent-scanner)** | Finds distinctive technical mechanisms in your code, cites each to its lines, argues against each one, and asks you what the code cannot show. | Yes, for code |
| **[Patent Scanner](https://github.com/Obviously-Not/patent-skills/tree/main/patent-scanner)** | The same for a concept you describe in your own words. | Yes, for concepts |
| **[Code Patent Validator](https://github.com/Obviously-Not/patent-skills/tree/main/code-patent-validator)** | Builds search queries for code findings, then compares what you find with each pattern, step by step, with quotes. | After Code Patent Scanner |
| **[Patent Validator](https://github.com/Obviously-Not/patent-skills/tree/main/patent-validator)** | The same for concept findings. | After Patent Scanner |

### The Inventor's Worksheets

Each one asks one question at a time, never answers for you, and writes one Markdown document only after you say yes.

| Skill | What It Does |
|-------|-------------|
| **[Idea Strength Check](https://github.com/Obviously-Not/patent-skills/tree/main/idea-strength-check)** | A short first check: the problem, the solution, why it is better, what you know of, the path you lean toward, and any public disclosure, with the dates worked out. |
| **[Idea Levels](https://github.com/Obviously-Not/patent-skills/tree/main/idea-levels)** | Describes your idea at three levels: what you built, what it does, and the general principle. |
| **[Idea Disclosure](https://github.com/Obviously-Not/patent-skills/tree/main/idea-disclosure)** | Walks you through a full invention disclosure, section by section. It can start from a scanner's output or a Concept Scanner export, and ends by checking the document is complete. |
| **[Disclosure Quality Check](https://github.com/Obviously-Not/patent-skills/tree/main/disclosure-quality-check)** | Reads a draft disclosure and checks it against the requirements it has to meet, quoting the draft for each check. |

**Recommended path:** Scanner, then Idea Strength Check and Idea Levels, then Validator (search and compare), then Idea Disclosure, then Disclosure Quality Check, then a patent practitioner.

Every skill says what produced its answer and what it did not do, marks the model's suggestions until you accept them, and states the patent rules it relies on with their sources. Ask it a legal question and it gives its reading, with reasons, as a model's analysis rather than a practitioner's opinion.

### Principle-Based Extraction

These skills extract and compare the invariant ideas that survive any rephrasing — useful for understanding what's actually distinctive in your work.

| Skill | What It Does | When to Use |
|-------|-------------|------------|
| **[PBE Extractor](https://github.com/live-neon/skills/tree/main/pbd/pbe-extractor)** | Extracts invariant principles from any text. Finds the ideas that survive rephrasing. | First step — extract before comparing or synthesizing |
| **[Principle Comparator](https://github.com/live-neon/skills/tree/main/pbd/principle-comparator)** | Compares two sources to find shared and divergent principles. | After extraction — with 2 sources |
| **[Principle Synthesizer](https://github.com/live-neon/skills/tree/main/pbd/principle-synthesizer)** | Synthesizes invariant principles from 3+ sources. Finds the core that survives across all expressions. | After extraction — with 3+ sources |
| **[Essence Distiller](https://github.com/live-neon/skills/tree/main/pbd/essence-distiller)** | Finds what actually matters in your content. The ideas that survive any rephrasing. | Extract first, then compare or refine |
| **[Pattern Finder](https://github.com/live-neon/skills/tree/main/pbd/pattern-finder)** | Discovers what two sources agree on. Finds the signal in the noise. | After extraction — with 2 sources |

### Advanced

| Skill | What It Does | When to Use |
|-------|-------------|------------|
| **[Core Refinery](https://github.com/live-neon/skills/tree/main/pbd/core-refinery)** | Finds the core that runs through everything. The ideas that survive across all your sources. | After 3+ extractions |
| **[Golden Master](https://github.com/live-neon/skills/tree/main/pbd/golden-master)** | Tracks source-of-truth relationships between files. Knows when derived content becomes stale. | After synthesis — track derivations |

## What These Skills Are

They are a model's analysis of what you give it. They are not the opinion of a registered patent practitioner, and using them does not create an attorney-client relationship.

- They read only what you point them at. They run no searches and make no network calls of their own; you run the searches they suggest.
- They answer your questions fully, including legal ones, and say when an answer is the model's reading.
- They never suggest posting your findings. A public disclosure before filing starts the US one-year clock and can end the chance of a patent in many other countries, so keep an unfiled idea confidential until you have decided.

## Choosing a Model

These skills work with any capable LLM. You don't need a paid subscription to use them.

### Option 1: Local LLM (Privacy-First)

Run the agent's model on your own machine with [Ollama](https://ollama.ai), and point your agent at it:

```bash
# Install Ollama
brew install ollama  # macOS
# or download from https://ollama.ai

# Pull a capable model (32B recommended for patent analysis)
ollama pull qwen2.5:32b

# Run with your agent
# Skills work with any agent that can call local models
```

**System requirements:** 32GB RAM recommended for 32B models, 16GB minimum for 7B models.

**Model recommendations:** For patent analysis, larger models (32B+) produce better results. `qwen2.5:32b` and `llama3.1:70b` work well. See [Ollama's model library](https://ollama.ai/library) for options.

### Option 2: Your Agent's Model

A skill uses whatever model your agent runs. It reads no API key and calls no model itself. Most AI coding agents (Claude Code, Cursor, Copilot) include their own model access, and many can be pointed at a provider of your choice in the agent's own settings. Install the skill and use it; it needs no key of its own.

Your agent's model provider sees what the agent reads. For an unfiled idea, a local model (Option 1) keeps it on your computer.

## Related Projects

- **[concept-scanner](https://github.com/Obviously-Not/concept-scanner-public)** - Local-first engineering concept scanner. Point it at a codebase and it surfaces the distinctive technical mechanisms ("concepts") using a local (Ollama) or any OpenAI-compatible LLM. Available as a CLI, Docker image, and GitHub Action.
- **[Live Neon Skills](https://github.com/live-neon/skills)** - Open-source PBD skills for principle extraction and synthesis. The 7 PBD skills were migrated from this repo to live-neon/skills.
- **[NEON-SOUL](https://github.com/live-neon/neon-soul)** - Soul synthesis for AI agents, using PBD skills for principle extraction and compression.

## Presentations

- **[OpenClaw Meetup - April 2026](slides/2026-04-06-openclaw-meetup-patent-skills.md)** ([View Slides](https://gamma.app/docs/Patent-Skills-for-AI-Agents-o0hwxd7kyc1pj6u)) - Introduction to Patent Skills with live demo of code-patent-scanner on OpenClaw's security code

## Links

- **Skills page:** [obviouslynot.ai/skills](https://obviouslynot.ai/skills)
- **Concept Scanner, the free app that scans a whole codebase:** [patent-scanner.com](https://patent-scanner.com)
- **GitHub:** [github.com/Obviously-Not/patent-skills](https://github.com/Obviously-Not/patent-skills)
- **ClawHub:** [clawhub.ai](https://clawhub.ai) (search "leegitw")
- **Agent Skills standard:** [agentskills.io](https://agentskills.io)
- **ObviouslyNot:** [obviouslynot.ai](https://obviouslynot.ai)

## License

MIT No Attribution (MIT-0): see [LICENSE](LICENSE). It is the license ClawHub applies to every skill it publishes, so a copy installed from ClawHub and a copy from this repository carry the same terms.

---

*Obviously Not - obviouslynot.ai*
