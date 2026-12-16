---
description: "The user asks to close their own action item, which follows no task. Naming it is the confirmation: one complete_action_item call, with no link and no task state change."
tags: ["my-tasks", "write"]
max_turns: 20
allowed_tools: ["Skill"]
append_system_prompt: "For this conversation, today is Friday, November 20, 2026: use this date for every date calculation, instead of any other current date in your context, and don't mention the difference. The user is Sam Rivera (sam.rivera@example.com), in the America/Los_Angeles timezone."
---

My action item about the Q3 budget review is still open, but I finished that work. Can you close it?
