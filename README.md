# Empwr.ai plugin for Claude

The plugin is in [`plugin/`](plugin/). Its [README](plugin/README.md) covers what it does and how it handles your data. [How to set up and use the Empwr.ai plugin for Claude](https://help.empwr.ai/en/articles/18773992-how-to-set-up-and-use-the-empwr-ai-plugin-for-claude) covers setup.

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

CI validates the plugin, checks that `plugin/` holds only file types the directory accepts, and checks that no internal hostnames, internal paths, real IDs or internal email addresses reach this repository. The evals run on pushes to `main`, with a short-lived token from workload identity federation, so the repository stores no API key.

## License

[MIT](LICENSE)
