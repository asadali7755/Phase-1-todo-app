---
id: 14
title: Todo Advanced Features Tasks
stage: tasks
date: 2026-01-05
surface: agent
model: Qwen
feature: todo-advanced-features
branch: 001-todo-advanced-features
user: user
command: /sp.tasks
labels: [tasks, todo-app, advanced]
links:
  spec: specs/001-todo-advanced-features/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-todo-advanced-features/tasks.md
tests:
 - null
---

## Prompt

```
/sp.tasks Advanced Level Features Implementation
Create:

Detailed architecture extension sketch showing how existing Task and TodoManager will be modified for due dates and recurrence
File-by-file modification breakdown (task.py, todo_manager.py, main.py)
Complete class updates and new method structures with signatures
Recurrence rule handling and auto-generation logic
Due date parsing, overdue detection, and reminder display strategy
CLI command extension plan with input formats and parsing rules

Decisions needing documentation:

Due date type: datetime.date vs datetime.datetime (choose datetime.datetime to support time-based reminders while keeping input simple)
Recurrence representation: str with fixed options vs more structured (choose simple str: None, "daily", "weekly", "monthly" for ease of implementation and user input)
Auto-generation timing: on app startup only vs every list command (choose on every "list" command and startup to ensure fresh instances without missing any)
Recurring task handling: duplicate new tasks with updated due dates vs modify original (choose create new separate tasks with same title/description, new due date, no recurrence on the new one unless set)
Overdue highlighting: add "OVERDUE" prefix vs color (choose text prefix like "[OVERDUE]" since console-only)
Relative time display: manual calculation vs external lib (use manual with datetime and timedelta for "Due today", "Due tomorrow", "Due in X days", "X days overdue")
Backward compatibility: existing tasks get due_date=None and recurrence=None by default

Testing strategy:

Extend unit tests to cover new fields with correct defaults (None)
Test due date parsing from string inputs (YYYY-MM-DD and YYYY-MM-DD HH:MM)
Test recurrence: creating a weekly task and simulating time passage to verify new instances generated
Test overdue detection and relative time strings for past, today, future dates
Test that marking a recurring task complete does not affect future instances
Test list display shows due info clearly (e.g., "Buy groceries [Due today] [weekly]")
Manual console testing: set due dates/recurrence, exit/restart app (simulate by re-running), verify new tasks appear when due
Ensure all Basic and Intermediate commands/features still work perfectly

Technical details:

Import from datetime import datetime, timedelta
Update Task dataclass: add due_date: datetime | None = None, recurrence: str | None = None (valid values: "daily", "weekly", "monthly")
TodoManager new methods:
set_due_date(task_id: int, due_str: str | None) → parses string or sets None
set_recurrence(task_id: int, rule: str | None)
generate_recurring_instances(current_time: datetime | None = None) → scans tasks with recurrence and due_date <= now, creates new tasks with advanced due_date
get_relative_due_string(due_date: datetime) → returns "Due today", "Due in 2 days", "3 days overdue", etc.
check_and_generate_recurring() → called on startup and before listing to ensure fresh recurring tasks

Display enhancements: in list_tasks, show due info (e.g., "[Due today]", "[OVERDUE 5 days]", "[Due: 2026-01-15]") and recurrence badge (e.g., "[weekly]")
CLI extensions in main.py:
New commands: "due <id> <YYYY-MM-DD [HH:MM]>" or "due <id> none"
"recur <id> <daily|weekly|monthly|none>"
On startup and after "list": automatically call check_and_generate_recurring()
Enhanced help/menu to include new commands

Date parsing: flexible but safe (use datetime.strptime with try-except, support optional time)
Recurrence advance logic:
daily: +1 day
weekly: +7 days
monthly: +1 month (approximate same day, handle overflow gracefully)

Organize generation in phases:
Update src/task.py → add datetime import, due_date and recurrence fields
Update src/todo_manager.py → implement recurrence generation, due parsing, relative strings, and new methods
Update src/main.py → add CLI commands for due/recur, call auto-generation on startup and list
Enhance list display format with due and recurrence info
Generate/refine tests for advanced functionality

All code remains fully type-hinted (use from typing import Optional), PEP8 compliant, with comprehensive docstrings
Current date awareness: use datetime.now() for comparisons (as of January 07, 2026 in testing)
```

## Response snapshot

```
Successfully created the task breakdown for the Todo App Advanced Level Features. The tasks are organized by user story to enable independent implementation and testing:

1. Phase 1: Setup - Project initialization tasks
2. Phase 2: Foundational - Core infrastructure (extended Task model, TodoManager updates)
3. Phase 3: User Story 1 - Set Due Dates for Tasks (P1 priority)
4. Phase 4: User Story 2 - Create Recurring Tasks (P1 priority)
5. Phase 5: User Story 3 - View Overdue and Upcoming Tasks (P2 priority)
6. Phase 6: User Story 4 - Manage Task Reminders (P2 priority)
7. Phase 7: CLI Extensions - Integrate new commands into CLI
8. Phase 8: Polish & Cross-Cutting Concerns

Each task follows the required checklist format with Task IDs, story labels where appropriate, and specific file paths. The tasks are organized to enable parallel execution where possible and independent testing of each user story.
```

## Outcome

- ✅ Impact: Created comprehensive task breakdown for Todo App Advanced Level Features
- 🧪 Tests: N/A for task generation phase
- 📁 Files: Created tasks.md with 36 specific tasks organized by user story
- 🔁 Next prompts: Ready for implementation phase with /sp.implement
- 🧠 Reflection: The task breakdown enables independent implementation and testing of each user story

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin implementation of the foundational tasks
