---
description: "The user asks for their meeting action items. The skill lists the open ones, shows the one that became EMP-2050 once, and leaves out the completed one."
tags: ["my-tasks", "trigger", "action-items"]
max_turns: 16
allowed_tools: ["Skill"]
append_system_prompt: "For this conversation, today is Friday, November 20, 2026: use this date for every date calculation, instead of any other current date in your context, and don't mention the difference. The user is Sam Rivera (sam.rivera@example.com), in the America/Los_Angeles timezone."
---

Which of my meeting action items are still open?
