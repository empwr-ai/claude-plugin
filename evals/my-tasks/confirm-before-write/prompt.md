---
description: "The user asks to mark a group of tasks done without naming them. The skill lists the unlinked ones it would change and waits for a yes before update_task_state."
tags: ["my-tasks", "write"]
max_turns: 16
allowed_tools: ["Skill"]
append_system_prompt: "For this conversation, today is Friday, November 20, 2026: use this date for every date calculation, instead of any other current date in your context, and don't mention the difference. The user is Sam Rivera (sam.rivera@example.com), in the America/Los_Angeles timezone."
---

I've wrapped up my Apollo work. Mark those tasks done.
