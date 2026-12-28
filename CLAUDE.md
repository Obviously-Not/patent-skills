## Working on this project

- The project's existing rules are the owner's decisions. Follow them as written. Don't rewrite, soften or comment on them.
- Do what was asked, at the scope asked. Leave everything else as it is.
- This is a greenfield project: no feature flags or opt-in gates, and keep technical debt low. Extend the existing code and patterns rather than adding parallel ones.
- If a step can be undone (local edits, commits, branches), do it without asking.
- Report plainly: what changed, what's verified, what isn't.
- When a request is unclear, take the most useful reading, do it, and say what you assumed.
- This file holds what every session needs. Everything else a later agent will need goes in `docs/`. Commit both; notes kept on one machine don't reach other devices or agents.
- **A second reader before work others rely on**. Ask: if this is wrong, what will someone have done with it before the mistake shows, if it ever does? Judge by that, not by the size or the kind of the change. If the answer is nothing, your own check is enough. A test makes it nothing only if it would fail on that mistake and does not rest on your own reading. If the answer is something, then before calling the work done, write what would show it wrong and have a reader that did not write it check it against its sources: another maker's model where the content may be sent to one, otherwise a fresh agent. Give it the work and the sources, not your reasoning. Say which reader it was, and what it could not check. Confirm each finding at its source before applying it, then re-read only what the fixes changed.
