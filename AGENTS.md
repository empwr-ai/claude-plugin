# Agent instructions

- Pull requests target `main`. Merging publishes nothing; tags are releases (README, "Releases").
- Never push to `release`, and never create, move or delete a `v*` tag unless asked. The Release workflow moves `release`.
- Raise `version` in `plugin/.claude-plugin/plugin.json` only for a change that should reach Claude, and past the newest tag. `openai/plugin.json` has no `version`.
- Skills and everything else in `plugin/` follow the README's "Writing skills" and "Development" rules, which CI and Claude's directory enforce.
