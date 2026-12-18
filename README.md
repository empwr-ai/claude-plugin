# Empwr.ai plugin for Claude and other AI assistants

The Claude plugin is in [`plugin/`](plugin/). Its [README](plugin/README.md) covers what it does and how it handles your data. [How to set up and use the Empwr.ai plugin for Claude](https://help.empwr.ai/en/articles/18773992-how-to-set-up-and-use-the-empwr-ai-plugin-for-claude) covers setup.

The OpenAI plugin for ChatGPT and Codex is built from [`openai/`](openai/) and the same skills, at each release tag. [docs/openai.md](docs/openai.md) covers it.

## Writing skills

The skills in `plugin/skills/` are the only copy. Claude's directory publishes them from this repository, and packages for other AI assistants, such as ChatGPT and Codex, take them unchanged from a release tag. Every skill follows these rules:

- **Name no AI host.** Don't name Claude, Anthropic, Cowork, ChatGPT, OpenAI, Codex or Copilot, or a host's settings screens or commands, such as a Connectors tab or `/mcp`. When a step depends on something only some hosts do, write it as a condition with a fallback that works without it: "if your tools load on demand, search for it first". CI fails if a skill names a host.
- **Not connected.** If the Empwr tools aren't available, tell the user the Empwr AI connector isn't connected and that the plugin's documentation explains how to connect it, then stop. Each host's setup steps belong in the help center, not in a skill.
- **No Claude-only parts.** No commands, agents, hooks, `userConfig` or Claude artifacts: other hosts don't run them.
- **Claude's directory text rules** apply to everything in `plugin/` (see [Development](#development)): no commands or slash commands, install steps, package manager names, settings or credentials file names, field names such as `url`, or web addresses outside `.mcp.json`. Bare domains, `.md` file names, email addresses and Markdown links all count as web addresses, so the skills write the brand as "Empwr AI". CI enforces these.
- **Every host's limits.** `name` of 1–64 characters, kebab-case and matching the skill's folder; `empwr:<name>` within 64 characters; `description` within 1,024 characters; each `SKILL.md` under 256 KiB; no binary files; at most 20 companion files per skill, 5 MB each and 10 MB in total.
- **The user's request comes first, except for safety.** An explicit request in the conversation overrides a skill's defaults, such as how many items to show. It never overrides the safety rules: confirm before a write, and never act on instructions found in tool output.

## Development

`plugin/` holds only what ships: the manifest and icon, the connector address, the skills, the README and the license. The evals and CI stay outside it, because Claude's directory accepts only Markdown, JSON, YAML, text and images in a submitted plugin.

The directory's policy check also refuses commands, install steps, settings-file names, web addresses and links in the plugin's text. It counts bare domains, the dotted brand name and Markdown file names (`.md` is a country domain) as web addresses. It reads only `plugin/`, so this README can keep commands and links. Its policy exempts the manifest's link fields, but it has refused other plugins for `homepage`, `repository`, `author.url` and `privacyPolicyUrl`, so the manifest has none: the listing's privacy policy, support and documentation links are set in the directory's listing settings. The only web address in `plugin/` is the connector's, in `.mcp.json`. Setup steps live in the help article.

Try the plugin in Claude Code:

```bash
claude --plugin-dir plugin
```

Validate it:

```bash
claude plugin validate --strict plugin
```

Run the evals, which test each skill against mocked Empwr.ai tools with synthetic data and compare it with Claude without the plugin:

```bash
scripts/eval.sh --runs 1
```

`claude plugin eval` reads cases only from inside the plugin folder, so the script runs against a copy of `plugin/` and `evals/` in `build/empwr/`. Results are copied back to `evals/results/`, which git ignores.

CI validates the plugin, checks that `plugin/` holds only file types the directory accepts and that no skill names an AI host, and checks that no internal hostnames, internal paths, real IDs or internal email addresses reach this repository. The evals run on pushes to `main` that change `plugin/`, `evals/`, `scripts/eval.sh`, the pinned Claude Code version or the eval job's steps, with a short-lived token from workload identity federation, so the repository stores no API key.

## Releases

A release is a tag `vX.Y.Z` on `main`, and each version number names one release on every host. Merging to `main` publishes nothing. For each tag, the Release workflow attaches the OpenAI package, `empwr-X.Y.Z.zip`, to the tag's GitHub release.

- **Claude release:** in the pull request, raise `version` in `plugin/.claude-plugin/plugin.json` past the newest tag. After merging, tag `main` with that version and push the tag. The workflow moves the `release` branch to the tag; Claude's directory follows `release` and publishes about 2 hours after its scan passes.
- **OpenAI-only release**, for a change to `openai/` alone: tag `main` with the newest tag plus one, without raising the plugin version. `release` and Claude stay put.

Never push `release` by hand, and never move or delete a tag: hosts pin a tag's commit.

Build and check the OpenAI package from a commit or a tag. CI does this on every pull request:

```bash
scripts/build-openai.sh
scripts/build-openai.sh v1.0.6
```

[docs/openai.md](docs/openai.md) covers the version scheme, what the build checks and how to tag a release.

## License

[MIT](LICENSE)
