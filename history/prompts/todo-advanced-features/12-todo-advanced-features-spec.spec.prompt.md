---
id: 12
title: Todo Advanced Features Spec
stage: spec
date: 2026-01-05
surface: agent
model: Qwen
feature: todo-advanced-features
branch: 001-todo-advanced-features
user: user
command: /sp.specify
labels: [specification, todo-app, advanced]
links:
  spec: specs/001-todo-advanced-features/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-todo-advanced-features/spec.md
 - specs/001-todo-advanced-features/checklists/requirements.md
tests:
 - null
---

## Prompt

```
/sp.specify Advanced Level Features for Todo In-Memory Console App Target audience: Qwen CLI and Spec-Kit Plus agent executing the Agentic Dev Stack workflow Focus: Extend the existing Basic + Intermediate Todo app by adding intelligent features: Recurring Tasks and Due Dates & Time Reminders. Build incrementally on the completed Intermediate Level code without breaking or refactoring existing functionality. Success criteria: Task model extended with due_date (datetime | None) and recurrence (str | None, e.g., "daily", "weekly", "monthly") Users can set/edit due date and recurrence rule when adding or updating tasks On app startup and after every "list" command, automatically generate new instances of recurring tasks that are due (e.g., "weekly meeting" creates a new task every 7 days from the original) Overdue tasks clearly highlighted in list view (e.g., [OVERDUE] prefix) Due today/upcoming tasks shown with relative time (e.g., "Due today", "Due in 2 days") All existing Basic and Intermediate features remain fully functional New CLI commands integrated seamlessly (e.g., due <id> 2026-01-15, recur <id> weekly) Edge cases handled: no infinite loops on recurrence generation, time-zone naive but consistent handling, graceful behavior if no due date Constraints: Python 3.13+, UV only, standard library only (use datetime from datetime module) In-memory storage only – extend existing Task model and TodoManager Use existing project structure: modify src/task.py (add fields), src/todo_manager.py (add recurrence logic), src/main.py (extend CLI and auto-generation) No manual coding – all changes generated via Qwen CLI Code must remain PEP8 compliant, fully type-hinted, modular, and backward compatible Due dates: use datetime.date or datetime.datetime (prefer datetime.datetime for time support) Recurrence: simple string-based rules ("daily", "weekly", "monthly") – no complex RRULE parsing Reminders: since it's a console app, "browser notifications" are adapted to console warnings (print bold/overdue messages on list/startup); no actual browser/OS notifications Auto-rescheduling: generate new task instances with updated due dates when current one is viewed as due/past due Not building: Complex recurrence rules (e.g., "every 2nd Tuesday", bi-weekly with exceptions) External notifications (push, email, browser alerts) Calendar sync or iCal export Time-zone support Persistent storage across sessions GUI date/time picker (use text input parsing: YYYY-MM-DD or YYYY-MM-DD HH:MM)
```

## Response snapshot

```
Successfully created the feature specification for the Todo App Advanced Level Features. The specification includes:

1. User Stories for all required features:
   - Set Due Dates for Tasks (P1)
   - Create Recurring Tasks (P1)
   - View Overdue and Upcoming Tasks (P2)
   - Manage Task Reminders (P2)

2. Functional Requirements (FR-001 to FR-015) covering:
   - Task model extension with due_date and recurrence fields
   - Due date and recurrence management
   - Automatic generation of recurring tasks
   - Highlighting of overdue tasks
   - Relative time indicators for upcoming tasks
   - CLI command integration
   - Edge case handling

3. Success Criteria (SC-001 to SC-007) defining measurable outcomes

4. Quality checklist confirming specification completeness

The specification is ready for the planning phase.
```

## Outcome

- ✅ Impact: Created comprehensive specification for advanced level features
- 🧪 Tests: N/A for specification creation
- 📁 Files: Created spec.md and requirements.md in specs/001-todo-advanced-features/
- 🔁 Next prompts: Ready for planning phase with /sp.plan
- 🧠 Reflection: The specification comprehensively covers all required functionality while maintaining backward compatibility

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Proceed with planning phase to implement the advanced features
