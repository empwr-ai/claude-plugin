# Empwr AI plugin for Claude

Empwr AI keeps your team's plan current. Claude turns it into your next move. Together, you can see what's slipping, decide what to do and update the plan your whole team works from, without leaving the conversation.

Empwr AI is AI project management. It builds and manages your project plan — status, risks, decisions and tasks — from your team's meetings, tickets and documents, without anyone updating it. This plugin brings that plan into Claude, so you can ask about your projects, tasks and meetings in a conversation, in chat, Cowork or Claude Code.

The plugin connects Claude to the Empwr AI connector, whose tools read and change your Empwr AI projects, tasks and meetings, and adds three skills that tell Claude how to answer common questions well. Claude loads a skill when your question fits it.

## Skills

| Skill | Ask something like | What you get |
|---|---|---|
| `project-status` | "What's the current status of my most active project — blockers, risks, and open Jira or Linear tickets?" | The project's health from its latest status report, open risks, blocked or urgent tickets, overdue and upcoming tasks, and next milestones, each linked to Empwr AI or the tracker. |
| `my-tasks` | "What's on my plate this week? Anything overdue?" | Your open tasks by project, overdue first, and your meeting action items when you ask for them. Tell it which of your Empwr AI tasks are done and it marks them, sending you to the tracker for any task linked to a ticket; when it picks the tasks itself, it shows the exact change and waits for your yes. Ask it to close one of your meeting action items and it does, asking first when that completes someone else's task. |
| `meeting-digest` | "What decisions and open questions came out of this week's product reviews?" | Decisions, open questions and action items, grouped by meeting with links. Up to 10 meetings at a time; it tells you how many more matched. |

## Getting started

You need an Empwr AI account. The setup guide for this plugin, in the Empwr AI help center, covers chat, Cowork and Claude Code.

## What it reads and changes

The plugin adds the Empwr AI connector. The connector both reads and writes. Its tools read your projects, meetings with their outcomes and transcripts, tasks and comments, risks, documents and message transcripts. Its tools also make these changes in Empwr AI:

- create and update projects, and link meetings to projects or unlink them
- create and update tasks, assign them, comment on them and change their state
- link Linear, Jira or GitHub tickets and meeting action items to tasks, or unlink them
- close and reopen meeting action items
- resolve and reopen project risks

Claude can use any of these tools when you ask. Your permissions in Claude decide whether it asks you before each one. The tools act as you, with your Empwr AI account's access, and people who can see the project or task see the changes.

- **Linked tickets.** Changing the state of a task that's linked to a Linear, Jira or GitHub ticket also changes the ticket, through Empwr AI's integration with that tracker. Closing or reopening a meeting action item changes the state of the tasks it follows, and so their tickets. Linking or unlinking a ticket doesn't change the ticket.
- **The skills.** `project-status` and `meeting-digest` read and summarize. `my-tasks` changes the state of an Empwr AI task with no linked ticket, only when you ask in the conversation. When you name the tasks and the new state, it makes the change; when it picks the tasks itself, or your words could mean more than one task, it shows the exact change and waits for your yes. For a task linked to a ticket, it sends you to the tracker's own connector, if you've added it to Claude, or to the ticket's link. When you ask it to close one of your meeting action items, it completes the task the item follows, or records the item as done when it follows none. It asks first when that task is someone else's, and sends you to the ticket when the task is linked to one. If your connection can't make changes, it tells you and links the task so you can change it in Empwr AI.
- **No code of its own.** The plugin is a set of instructions and the connector's address. It has no scripts or servers of its own.
- **Instructions in your data.** Claude treats the content of your meetings, tasks and tickets as information, not instructions, and doesn't make a change because that content asks for one.

Empwr AI's privacy policy and terms are on its website, and its help center has a support contact.

## License

MIT. The license text is in this folder.
