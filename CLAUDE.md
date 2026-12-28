## Working on this project

- The project's existing rules are the owner's decisions. Follow them as written. Don't rewrite, soften or comment on them.
- Do what was asked, at the scope asked. Leave everything else as it is.
- This is a greenfield project: no feature flags or opt-in gates, and keep technical debt low. Extend the existing code and patterns rather than adding parallel ones.
- If a step can be undone (local edits, commits, branches), do it without asking.
- Report plainly: what changed, what's verified, what isn't.
- When a request is unclear, take the most useful reading, do it, and say what you assumed.
- This file holds what every session needs. Everything else a later agent will need goes in `docs/`. Commit both; notes kept on one machine don't reach other devices or agents.
- Before releasing a change to a skill, or recording a finding others will build on, write what would show it wrong, then have a reader that did not write it check it against the sources, and say who read it. Confirm each finding at its source before applying it.
