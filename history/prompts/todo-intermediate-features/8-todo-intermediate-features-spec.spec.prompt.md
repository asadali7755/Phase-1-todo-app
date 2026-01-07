---
id: 8
title: Todo Intermediate Features Spec
stage: spec
date: 2026-01-05
surface: agent
model: Qwen
feature: todo-intermediate-features
branch: 001-todo-intermediate-features
user: user
command: /sp.specify
labels: [specification, todo-app, intermediate]
links:
  spec: specs/001-todo-intermediate-features/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-todo-intermediate-features/spec.md
 - specs/001-todo-intermediate-features/checklists/requirements.md
tests:
 - null
---

## Prompt

```
/sp.specify Intermediate Level Features for Todo In-Memory Console App Target audience: Qwen CLI and Spec-Kit Plus agent executing the Agentic Dev Stack workflow Focus: Extend the existing Basic Level Todo app by adding organization and usability features: Priorities & Tags/Categories, Search & Filter, and Sort Tasks. Build incrementally on the completed Basic Level code without breaking or refactoring existing functionality. Success criteria: Task model extended with priority (high/medium/low) and tags (list of strings, e.g., ["work", "personal"]) Users can assign/edit priority and tags when adding or updating tasks Search command finds tasks containing keyword in title, description, or tags Filter commands available: by status (complete/incomplete), by priority, by tag Sort command supports sorting by: priority (high → medium → low), alphabetically by title, or by ID All new commands integrated seamlessly into existing CLI loop (e.g., priority <id> high, tag <id> add work, search keyword, filter status complete, sort priority) Listing displays priority and tags clearly (e.g., [High] Buy groceries [work, home]) App remains fully functional with all Basic Level features intact Edge cases handled: empty search results show message, invalid filter returns empty list with note, sorting stable Constraints: Python 3.13+, UV only, no external libraries (standard library only) In-memory storage only – extend existing Task model and TodoManager Use existing project structure: modify src/task.py (add fields), src/todo_manager.py (add methods), src/main.py (extend CLI commands) No manual coding – all changes generated via Qwen CLI Code must remain PEP8 compliant, fully type-hinted, modular, and backward compatible Priority: use enum.Enum (IntEnum) with values High=1, Medium=2, Low=3 for proper sorting Tags: list[str], allow multiple, case-insensitive optional No due dates yet (reserved for Advanced Level) – do not add date fields or date-based sorting/filtering Not building: Due dates or time-based features (save for Advanced Level) Recurring tasks Persistent storage GUI or colored output beyond basic formatting Advanced search (regex, fuzzy matching) Subtasks or nested tasks
```

## Response snapshot

```
Successfully created the feature specification for the Todo App Intermediate Level Features. The specification includes:

1. User Stories for all required features:
   - Assign Priorities to Tasks (P1)
   - Tag Tasks with Categories (P1)
   - Search Tasks by Keyword (P2)
   - Filter Tasks by Criteria (P2)
   - Sort Tasks by Various Criteria (P2)

2. Functional Requirements (FR-001 to FR-015) covering:
   - Task model extension with priority and tags
   - Search, filter, and sort functionality
   - CLI integration
   - Backward compatibility
   - Edge case handling

3. Success Criteria (SC-001 to SC-007) defining measurable outcomes

4. Quality checklist confirming specification completeness

The specification is ready for the planning phase.
```

## Outcome

- ✅ Impact: Created comprehensive specification for intermediate level features
- 🧪 Tests: N/A for specification creation
- 📁 Files: Created spec.md and requirements.md in specs/001-todo-intermediate-features/
- 🔁 Next prompts: Ready for planning phase with /sp.plan
- 🧠 Reflection: The specification comprehensively covers all required functionality while maintaining backward compatibility

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Proceed with planning phase to implement the intermediate features
