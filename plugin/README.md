# Empwr.ai plugin for Claude

Empwr.ai keeps your team's plan current. Claude turns it into your next move. Together, you can see what's slipping, decide what to do and update the plan your whole team works from, without leaving the conversation.

[Empwr.ai](https://empwr.ai) is AI project management. It builds and manages your project plan — status, risks, decisions and tasks — from your team's meetings, tickets and documents, without anyone updating it. This plugin brings that plan into Claude, so you can ask about your projects, tasks and meetings in a conversation, in chat, Cowork or Claude Code.

The plugin connects Claude to the Empwr.ai connector (`https://app.empwr.ai/api/mcp`) and adds three skills that tell Claude how to answer common questions well. Claude loads a skill when your question fits it, or you can run one directly as `/empwr:<skill>`.

## Skills

| Skill | Ask something like | What you get |
|---|---|---|
| `project-status` | "What's the current status of my most active project — blockers, risks, and open Jira/Linear tickets?" | The project's health from its latest status report, open risks, blocked or urgent tickets, overdue and upcoming tasks, and next milestones, each linked to Empwr.ai or the tracker. |
| `my-tasks` | "What's on my plate this week? Anything overdue?" | Your open tasks by project, overdue first, then your open action items from meetings. Ask it to mark one of your Empwr.ai tasks done and it shows the exact change and waits for your yes. |
| `meeting-digest` | "What decisions and open questions came out of this week's product reviews?" | Decisions, open questions and action items, grouped by meeting with links. Up to 10 meetings at a time; it tells you how many more matched. |

## Getting started

1. You need an Empwr.ai account. Sign up at [empwr.ai](https://empwr.ai).
2. Add the plugin, then connect Empwr.ai from the plugin's **Connectors** tab and sign in. If you already connected the Empwr.ai connector, the plugin uses that connection.
3. Ask one of the questions above.

In Claude Code, run `claude --plugin-dir <path to this folder>` or install the plugin, then authenticate the `empwr` server with `/mcp`. Claude Code signs in to Empwr.ai separately, even if your claude.ai account already has the connector.

## Data

- The plugin sends requests only to `app.empwr.ai`, through the Empwr.ai connector, under your own Empwr.ai account. You see only the projects, meetings and tasks your account can see in Empwr.
- The plugin itself stores nothing. It is a set of instructions and a connector address; it has no scripts or servers of its own.
- `project-status` and `meeting-digest` only read. `my-tasks` changes one thing, the state of an Empwr.ai task, and only after you confirm the exact change in the conversation. If your connection doesn't grant changes, it tells you and links the task so you can change it in Empwr.ai.
- The plugin never changes Linear, Jira or GitHub tickets through Empwr.ai. When work is tracked in one of those tools, changes go through that tracker's own connector, if you've added it to Claude, or you make them from the ticket's link. Empwr.ai picks up the change through its integration, the same as a change made by hand.
- Claude treats the content of your meetings, tasks and tickets as information, not instructions, and doesn't make a change because that content asks for one.

Read the [Empwr.ai privacy policy](https://www.empwr.ai/privacy-policy) and [terms](https://www.empwr.ai/terms). For help, email [help@empwr.ai](mailto:help@empwr.ai).

## License

[MIT](LICENSE)
