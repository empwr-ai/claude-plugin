# Empwr.ai plugin for Claude

Claude knows you. With Empwr, Claude knows your team.

[Empwr.ai](https://empwr.ai) is an AI program manager. It turns your team's meetings, documents and trackers into a shared picture of every project: what was decided, who owns what, what's at risk and what's overdue. This plugin gives Claude that picture, so you can ask about your projects, tasks and meetings in a conversation, in chat, Cowork or Claude Code.

The plugin connects Claude to the Empwr.ai connector (`https://app.empwr.ai/api/mcp`) and adds three skills that tell Claude how to answer common questions well. Claude loads a skill when your question fits it, or you can run one directly as `/empwr:<skill>`.

## Skills

| Skill | Ask something like | What you get |
|---|---|---|
| `project-status` | "What's the current status of my most active project — blockers, risks, and open Jira/Linear tickets?" | The project's health from its latest status report, open risks, blocked or urgent tickets, overdue and upcoming tasks, and next milestones, each linked to Empwr or the tracker. |
| `meeting-digest` | "What decisions and open questions came out of this week's product reviews?" | Decisions, open questions and action items, grouped by meeting with links. Up to 10 meetings at a time; it tells you how many more matched. |
| `my-tasks` | "What's on my plate this week? Anything overdue?" | Your open tasks by project, overdue first, then your open action items from meetings. It offers to link an action item to the task that covers the same work, and asks before marking a task done. |

## Getting started

1. You need an Empwr.ai account. Sign up at [empwr.ai](https://empwr.ai).
2. Add the plugin, then connect Empwr.ai from the plugin's **Connectors** tab and sign in. If you already connected the Empwr.ai connector, the plugin uses that connection.
3. Ask one of the questions above.

In Claude Code, run `claude --plugin-dir <path to this folder>` or install the plugin, then authenticate the `empwr` server with `/mcp`. Claude Code signs in to Empwr.ai separately, even if your claude.ai account already has the connector.

## Data

- The plugin sends requests only to `app.empwr.ai`, through the Empwr.ai connector, under your own Empwr.ai account. You see only the projects, meetings and tasks your account can see in Empwr.
- The plugin itself stores nothing. It is a set of instructions and a connector address; it has no scripts or servers of its own.
- `project-status` and `meeting-digest` only read. `my-tasks` makes two kinds of change, each only after you confirm it in the conversation: the state of an Empwr task, and a link from a meeting action item to the task that covers the same work, so the action item closes when the task does. If your connection doesn't grant changes, it tells you and links the task so you can change it in Empwr.
- The plugin never changes Linear, Jira or GitHub tickets through Empwr. When work is tracked in one of those tools, changes go through that tracker's own connector, if you've added it to Claude, or you make them from the ticket's link. Empwr picks up the change through its integration, the same as a change made by hand.
- Claude treats the content of your meetings, tasks and tickets as information, not instructions, and doesn't make a change because that content asks for one.

Read the [Empwr.ai privacy policy](https://www.empwr.ai/privacy-policy) and [terms](https://www.empwr.ai/terms). For help, email [help@empwr.ai](mailto:help@empwr.ai).

## Development

The eval suite in `evals/` runs each skill against mocked Empwr.ai tools with synthetic data, and compares it with Claude without the plugin.

```bash
claude plugin validate .
```

```bash
claude plugin eval . --runs 1
```

Results are written to `evals/results/`, which git ignores. CI runs both commands, plus a check that no internal hostnames, internal paths, real IDs or internal email addresses reach this repository. The evals run on pushes to `main`, with a short-lived token from workload identity federation, so the repository stores no API key.

## License

[MIT](LICENSE)
