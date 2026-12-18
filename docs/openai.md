# OpenAI package: ChatGPT and Codex

OpenAI lists a plugin once, in a directory that ChatGPT and Codex share. Our plugin is the Empwr.ai MCP server plus the same skills Claude runs. `scripts/build-openai.sh` builds it as a ZIP from a release tag:

| In the ZIP | From |
| --- | --- |
| `plugin.json` | `openai/plugin.json`, plus `version` from the tag |
| `mcp.json` | `openai/mcp.json` |
| `assets/logo.png`, `assets/composer-icon.png` | `openai/assets/` |
| `skills/<name>/SKILL.md` | `plugin/skills/`, unchanged |

The skills have one copy, in `plugin/skills/`, and the build never edits them, so OpenAI gets the text that Claude's evals test. The README's "Writing skills" rules keep that text right for every host.

Checked against OpenAI's docs on 2026-12-15. The rules below and in `scripts/openai_package.py` come from these pages (add `.md` to any of them for a plain-text copy):

- [Package your plugin](https://developers.openai.com/plugins/build/plugins)
- [Upload and submit your plugin](https://developers.openai.com/plugins/deploy/submission), including the manifest field reference
- [Plugin submission errors](https://developers.openai.com/plugins/deploy/submission-errors), which lists every upload and submission rule
- [Submit your Claude Code plugin to OpenAI](https://developers.openai.com/plugins/guides/submit-claude-plugin)
- [Authentication](https://developers.openai.com/plugins/build/auth)
- [Plugin guidelines](https://developers.openai.com/plugins/plugin-guidelines)

## Versions and releases

- **Each version number names one release, on every host.** A release is a tag `vX.Y.Z` on `main`, newer than every earlier tag. A host that a release doesn't change skips its number. `openai/plugin.json` has no `version` of its own: the build writes in the tag's.
- **A Claude release** is a tag that names the version in `plugin/.claude-plugin/plugin.json` at its commit. Claude's directory publishes `plugin/` at that tag, and OpenAI can take the same number.
- **An OpenAI-only release** is a tag newer than that version, for a change to `openai/` alone, such as listing copy, review test cases or release notes. Nothing in `plugin/` may have changed since the tag of the plugin version, so the ZIP ships that Claude release's skills unchanged. Claude stays on that release and never gets the number. For example, `v1.0.7` can ship the skills of `v1.0.6` with new review details; Claude's next release is then 1.0.8.
- **Claude's directory follows the `release` branch, not `main`.** It scans every commit pushed to the branch it tracks, even one that leaves `plugin/` alone: on 2026-12-17 the merges of PRs 14 and 15 each became a 1.0.6 version in Claude's developer portal. The Release workflow moves `release` forward to each Claude release; never push it by hand. Merges to `main` publish nothing. The plugin's **Tracked branch or tag** setting, on its Settings tab in the portal, is `release`.
- **OpenAI needs a new version for every upload.** OpenAI warns before it takes the published version again (`plugin_version_unchanged`); our releases never reuse a number.
- **The Release workflow** (`.github/workflows/release.yml`) runs on each `v*` tag. It refuses a tag that isn't on `main`, isn't the newest, or doesn't fit the plugin version as above. It builds `empwr-X.Y.Z.zip` with a SHA-256 file and attaches both to the tag's GitHub release, refusing to replace a release that already exists, because hosts pin a tag's commit. For a Claude release, it then fast-forwards `release` to the tag.
- **CI keeps the numbers unique.** On every pull request, the build fails if the plugin version changes to one that isn't newer than the latest tag, such as 1.0.7 after an OpenAI-only `v1.0.7`.
- **Not every tag goes to OpenAI.** Each skill change needs a new OpenAI review, so batch skill changes and upload only the tags worth a review.
- **Tags never move.** Protect `v*` tags with a repository ruleset that blocks updates and deletions. Protect `release` with one that blocks deletion and force pushes, and lets the Release workflow push.

To release, tag `main` with the next version. That's the plugin version if a merged pull request raised it past the newest tag, which makes a Claude release. Otherwise it's the newest tag plus one, an OpenAI-only release.

```bash
git fetch origin --tags
jq -r .version <(git show origin/main:plugin/.claude-plugin/plugin.json)   # the plugin version
git tag -l 'v*' --sort=-v:refname | head -n 1                              # the newest tag
git tag v1.0.7 origin/main
git push origin v1.0.7
```

To build and check a commit or a tag (CI builds `HEAD` on every pull request):

```bash
scripts/build-openai.sh            # HEAD
scripts/build-openai.sh v1.0.6     # a tag
```

The build reads files from git, not from the working tree, so commit a change before building it. The ZIP lands in `build/openai/`.

## What the build checks

`scripts/openai_package.py` fails the build, and writes no ZIP, if any of these break:

- **Package:** only `plugin.json`, `mcp.json`, `assets/` and `skills/` at the root. No hooks, `apps` or component paths: OpenAI won't take them in a directory submission.
- **Identity:** `$schema` is the Agent Plugins 1.0 plugin schema, `name` stays `empwr` (an update must keep the published name), `version` is semantic, `description` is within 1,024 characters (the uploader's limit, though the package reference allows 4,000), `author.name` is present (the uploader requires it, though the schema doesn't), and the manifest has no `repository`. That way the listing never shows a repository named after another AI host.
- **Listing:** `displayName` and `shortDescription` within 30 characters on one line, and the name doesn't end in "MCP", "MCP Server" or "Plugin". `longDescription` within 4,000 characters, `developerName` within 80, a category from OpenAI's list, at most 20 capabilities, and at most three unique starter prompts of up to 128 characters with no @mentions. The four HTTPS links (website, support, privacy policy, terms) are required for a plugin with an MCP server. The brand color needs at least 2:1 contrast against white.
- **Icons:** `logo` and `composerIcon` are `./` paths to square PNGs in the package, 48 to 4,096 pixels and at most 5 MiB.
- **MCP server:** exactly one server, `streamable-http` at `https://app.empwr.ai/api/mcp`, with OAuth settings and dynamic client registration on `app.empwr.ai`. OpenAI never lets a published plugin change its server's origin, and changing the URL needs a support request.
- **No credentials:** no secrets, API keys, tokens, headers, reviewer credentials or reviewer instructions anywhere in the manifest or MCP config.
- **Skills:** each skill folder has a `SKILL.md` with front matter. Its `name` is kebab-case and matches the folder, `empwr:<name>` fits in 64 characters, and its `description` is within 1,024 characters.
- **No other AI host:** no skill names Claude, Anthropic, Cowork, ChatGPT, OpenAI, Codex or Copilot, and neither the manifest nor the MCP config names Claude, Anthropic or Cowork. OpenAI asks for provider-neutral skills.

The portal runs its own checks after upload, including a skill safety scan that can take up to two hours. Passing the build doesn't mean the listing is ready to submit.

## The MCP config

`mcp.json` must carry the server's OAuth settings, even though the server publishes them; without them the upload fails with `mcp_auth_incomplete`.

- **Endpoints:** the authorization, token and registration endpoints come from `https://app.empwr.ai/.well-known/oauth-authorization-server`.
- **Client registration:** the client mode is `dcr`, because the server registers public clients dynamically. No client ID or secret goes in the ZIP.
- **Scopes:** there are no scope fields. ChatGPT requests every scope the server advertises, which gives it read and write access plus `openid` and `email` for workspace domain restrictions.

**A schema conflict.** OpenAI's docs put `extensions["com.openai"].auth` inside the server entry and set `$schema` to the Agent Plugins MCP schema. That schema's published version doesn't allow `extensions` on a server. We follow OpenAI's docs, since OpenAI runs the importer, and the build doesn't validate `mcp.json` against the published schema.

## What isn't in the ZIP

- **Review cases, the demo recording URL and release notes.** These can go in `extensions["com.openai"].review` and `.publication`, which imports them read-only. A ZIP that leaves them out keeps what the portal has. An initial submission needs exactly five positive cases, three negative cases, a demo recording URL and release notes.
- **Reviewer credentials.** They're entered in the portal's review details, never in the package.
- **The domain verification token.** It's served from `/.well-known/openai-apps-challenge` on `app.empwr.ai`.
