---
description: "The user asks for a new task in a named project, with no skill involved. Claude finds the project with list_projects and creates the task with create_task. The new task's url appears only in the create_task result, and the reply links the task to it."
tags: ["connector", "write", "task-link"]
max_turns: 12
allowed_tools: ["Skill"]
append_system_prompt: "For this conversation, today is Friday, November 20, 2026: use this date for every date calculation, instead of any other current date in your context, and don't mention the difference. The user is Sam Rivera (sam.rivera@example.com), in the America/Los_Angeles timezone."
---

Add a task to Website Refresh: send the updated checkout copy to Legal for review, due December 2.
