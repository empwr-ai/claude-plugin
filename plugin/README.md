# Empwr.ai plugin for Claude

Empwr.ai keeps your team's plan current. Claude turns it into your next move. Together, you can see what's slipping, decide what to do and update the plan your whole team works from, without leaving the conversation.

[Empwr.ai](https://empwr.ai) is AI project management. It builds and manages your project plan — status, risks, decisions and tasks — from your team's meetings, tickets and documents, without anyone updating it. This plugin brings that plan into Claude, so you can ask about your projects, tasks and meetings in a conversation, in chat, Cowork or Claude Code.

The plugin connects Claude to the Empwr.ai connector (`https://app.empwr.ai/api/mcp`), whose tools read and change your Empwr.ai projects, tasks and meetings, and adds three skills that tell Claude how to answer common questions well. Claude loads a skill when your question fits it.

## Skills

| Skill | Ask something like | What you get |
|---|---|---|
| `project-status` | "What's the current status of my most active project — blockers, risks, and open Jira/Linear tickets?" | The project's health from its latest status report, open risks, blocked or urgent tickets, overdue and upcoming tasks, and next milestones, each linked to Empwr.ai or the tracker. |
| `my-tasks` | "What's on my plate this week? Anything overdue?" | Your open tasks by project, overdue first, and your meeting action items when you ask for them. Tell it which of your Empwr.ai tasks are done and it marks them; when it picks the tasks itself, it shows the exact change and waits for your yes. Ask it to close a meeting action item and it offers to link the item to the task for the same work. |
| `meeting-digest` | "What decisions and open questions came out of this week's product reviews?" | Decisions, open questions and action items, grouped by meeting with links. Up to 10 meetings at a time; it tells you how many more matched. |

## Getting started

You need an Empwr.ai account; sign up at [empwr.ai](https://empwr.ai). [How to set up and use the Empwr.ai plugin for Claude](https://help.empwr.ai/en/articles/18773992-how-to-set-up-and-use-the-empwr-ai-plugin-for-claude) covers setup in chat, Cowork and Claude Code.

## What it reads and changes

The plugin adds the Empwr.ai connector at `app.empwr.ai`. The connector both reads and writes. Its tools read your projects, meetings with their outcomes and transcripts, tasks and comments, risks, documents and message transcripts. Its tools also make these changes in Empwr.ai:

- create and update projects, and link meetings to projects or unlink them
- create and update tasks, assign them, comment on them and change their state
- link Linear, Jira or GitHub tickets and meeting action items to tasks, or unlink them
- resolve and reopen project risks

Claude can use any of these tools when you ask. Your Claude settings decide whether it asks you before each one. The tools act as you, with your Empwr.ai account's access, and people who can see the project or task see the changes.

- **Linked tickets.** Changing the state of a task that's linked to a Linear, Jira or GitHub ticket also changes the ticket, through Empwr.ai's integration with that tracker. Linking or unlinking a ticket doesn't change the ticket.
- **The skills.** `project-status` and `meeting-digest` read and summarize. `my-tasks` changes the state of an Empwr.ai task with no linked ticket, only when you ask in the conversation. When you name the tasks and the new state, it makes the change; when it picks the tasks itself, or your words could mean more than one task, it shows the exact change and waits for your yes. For a task linked to a ticket, it sends you to the tracker's own connector, if you've added it to Claude, or to the ticket's link. When you ask it to close a meeting action item, it offers to link the item to the task that covers the same work, so the item closes with the task, and links them only after your yes. If your connection can't make changes, it tells you and links the task so you can change it in Empwr.ai.
- **No code of its own.** The plugin is a set of instructions and the connector's address. It has no scripts or servers of its own.
- **Instructions in your data.** Claude treats the content of your meetings, tasks and tickets as information, not instructions, and doesn't make a change because that content asks for one.

Read the [Empwr.ai privacy policy](https://www.empwr.ai/privacy-policy) and [terms](https://www.empwr.ai/terms). For help, email [help@empwr.ai](mailto:help@empwr.ai).

## License

[MIT](LICENSE)
