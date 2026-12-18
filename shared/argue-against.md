### Argue Against Each Pattern

Before you report a pattern, try to show it is ordinary. For each candidate:

1. List the closest well-known techniques that do the same job: a library, a standard, a textbook method or a common practice (`comparable_techniques`). If you know none, write "none known to the model". Never invent one.
2. State what this pattern does that those techniques do not (`remaining_difference`), cited to the input.
3. If the remaining difference is only a choice of library, language, parameter or name, set the pattern aside. Record it in `set_aside` with its comparable techniques and one sentence of reason, so the user can disagree.
4. If the input shows how the pattern came about, record it in `history`, cited. That can be a commit message, a design note, a comment or the user's account. Otherwise leave `history` empty and ask about it.

Report only what survives. Surviving this step does not show a pattern is new. The user's own search (the validator skills) is the next check.
