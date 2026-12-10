# Empwr.ai plugin for Claude

The plugin is in [`plugin/`](plugin/). Its [README](plugin/README.md) covers what it does and how it handles your data, and links to the setup guide.

## Development

`plugin/` holds only what ships: the manifest and icon, the connector address, the skills, the README and the license. The evals and CI stay outside it, because Claude's directory accepts only Markdown, JSON, YAML, text and images in a submitted plugin.

The directory's policy check also refuses commands, install steps, settings-file names and web addresses in the plugin's text. Web addresses may appear only in `plugin/README.md`, the license and the link fields of the manifest and `.mcp.json`, so setup steps live in the help article that `documentationUrl` points to.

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

CI validates the plugin, checks that `plugin/` holds only file types the directory accepts, and checks that no internal hostnames, internal paths, real IDs or internal email addresses reach this repository. The evals run on pushes to `main`, with a short-lived token from workload identity federation, so the repository stores no API key.

## License

[MIT](LICENSE)
