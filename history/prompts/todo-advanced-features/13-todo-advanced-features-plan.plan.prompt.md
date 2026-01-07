---
id: 13
title: Todo Advanced Features Plan
stage: plan
date: 2026-01-05
surface: agent
model: Qwen
feature: todo-advanced-features
branch: 001-todo-advanced-features
user: user
command: /sp.plan
labels: [plan, todo-app, advanced]
links:
  spec: specs/001-todo-advanced-features/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-todo-advanced-features/plan.md
 - specs/001-todo-advanced-features/research.md
 - specs/001-todo-advanced-features/data-model.md
 - specs/001-todo-advanced-features/quickstart.md
 - specs/001-todo-advanced-features/contracts/todo-manager-contract.md
tests:
 - null
---

## Prompt

```
/sp.plan Advanced Level Features Implementation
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
Successfully created the implementation plan for the Todo App Advanced Level Features. The plan includes:

1. Technical Context: Specified Python 3.13+, standard library only (especially datetime module), in-memory storage
2. Constitution Check: All principles validated and confirmed
3. Project Structure: Defined extended src/task.py, src/todo_manager.py, and src/main.py
4. Research: Documented decisions on datetime vs date, recurrence representation, auto-generation timing, recurring task handling, overdue highlighting, and relative time display
5. Data Model: Defined extended Task entity with due_date and recurrence fields, and extended TodoManager entity
6. Quickstart: Provided overview of architecture and usage with backward compatibility notes
7. API Contract: Created detailed contract for extended TodoManager interface with all new methods
8. Agent Context: Updated Qwen Code context with project details
```

## Outcome

- ✅ Impact: Created comprehensive implementation plan for Todo App Advanced Level Features
- 🧪 Tests: N/A for planning phase
- 📁 Files: Created plan.md, research.md, data-model.md, quickstart.md, and contract files
- 🔁 Next prompts: Ready for task breakdown with /sp.tasks
- 🧠 Reflection: The plan comprehensively covers all architectural decisions and provides clear direction for implementation

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Proceed with task breakdown to implement the advanced features
