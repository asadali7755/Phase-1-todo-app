---
id: 9
title: Todo Intermediate Features Plan
stage: plan
date: 2026-01-05
surface: agent
model: Qwen
feature: todo-intermediate-features
branch: 001-todo-intermediate-features
user: user
command: /sp.plan
labels: [plan, todo-app, intermediate]
links:
  spec: specs/001-todo-intermediate-features/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-todo-intermediate-features/plan.md
 - specs/001-todo-intermediate-features/research.md
 - specs/001-todo-intermediate-features/data-model.md
 - specs/001-todo-intermediate-features/quickstart.md
 - specs/001-todo-intermediate-features/contracts/todo-manager-contract.md
tests:
 - null
---

## Prompt

```
/sp.plan Intermediate Level Features Implementation
Create:

Detailed architecture extension sketch showing how existing Basic Level classes will be modified
File-by-file modification breakdown (task.py, todo_manager.py, main.py)
Complete class updates and new method structures with signatures
Priority enum definition and tags handling logic
Search, filter, and sort algorithm details
CLI command extension plan with parsing rules

Decisions needing documentation:

Priority representation: str vs Enum (options: simple string "high"/"medium"/"low" vs IntEnum for sorting; choose IntEnum with High=1, Medium=2, Low=3 for natural numerical sorting while keeping readable names)
Tags storage: list[str] vs set[str] (choose list[str] to preserve order of addition and allow duplicates if needed, but deduplicate on add)
Default priority: explicit None vs default Low (choose default Low so all existing Basic tasks remain valid and sortable)
Search scope: title + description only vs title + description + tags (include tags for better usability)
Sort stability: use Python's stable sort (sorted() with key) to preserve relative order when priorities are equal
CLI command design: separate commands (e.g., "search keyword", "filter priority high", "sort priority") vs combined (choose separate for clarity and easier parsing)

Testing strategy:

Extend existing unit tests to cover new Task fields (priority, tags) with defaults
Test priority assignment and sorting order (High before Medium before Low)
Test tag add/remove (case-insensitive optional, no duplicates)
Test search returns matching tasks (partial keyword, case-insensitive)
Test filters: by status, by priority, by tag (single tag only for simplicity)
Test sort functions produce correct order without mutating original list unless intended
Manual console testing: verify new commands work, list display shows [High] and [work, home] clearly
Ensure all Basic Level commands still function perfectly after changes

Technical details:

Use from enum import IntEnum for Priority class (High=1, Medium=2, Low=3)
Update Task dataclass: add priority: Priority = Priority.Low, tags: list[str] = field(default_factory=list)
TodoManager new methods:
set_priority(task_id: int, priority: Priority)
add_tag(task_id: int, tag: str), remove_tag(task_id: int, tag: str)
search(keyword: str) -> list[Task] (case-insensitive in title, description, tags)
filter_status(complete: bool) -> list[Task]
filter_priority(priority: Priority) -> list[Task]
filter_tag(tag: str) -> list[Task]
sort_by_priority(tasks: list[Task]) -> list[Task]
sort_by_title(tasks: list[Task]) -> list[Task]

Display enhancements: in list_tasks, show priority abbreviation and tags (e.g., "[H] Buy milk [work, shopping]")
CLI extensions in main.py:
New commands: "priority <id> <high|medium|low>", "tag <id> add <tag>", "tag <id> remove <tag>"
"search <keyword>", "filter status <complete|incomplete>", "filter priority <high|medium|low>", "filter tag <tag>"
"sort priority", "sort title" (applies to current view or permanent optional – keep temporary view for simplicity)

Organize generation in phases:
Update src/task.py → add Priority enum and extend Task fields
Update src/todo_manager.py → add all new methods with full implementation (not just stubs)
Update src/main.py → extend command parser and list display format
Generate/refine tests for new functionality

Ensure backward compatibility: existing tasks from Basic Level load with default Low priority and empty tags
All code remains fully type-hinted, PEP8 compliant, with comprehensive docstrings
```

## Response snapshot

```
Successfully created the implementation plan for the Todo App Intermediate Level Features. The plan includes:

1. Technical Context: Specified Python 3.13+, standard library only, in-memory storage
2. Constitution Check: All principles validated and confirmed
3. Project Structure: Defined extended src/task.py, src/todo_manager.py, and src/main.py
4. Research: Documented decisions on Priority representation, Tags storage, Default priority, Search scope, Sort stability, and CLI command design
5. Data Model: Defined extended Task entity with priority and tags fields, Priority enum, and extended TodoManager entity
6. Quickstart: Provided overview of architecture and usage with backward compatibility notes
7. API Contract: Created detailed contract for extended TodoManager interface with all new methods
8. Agent Context: Updated Qwen Code context with project details
```

## Outcome

- ✅ Impact: Created comprehensive implementation plan for Todo App Intermediate Level Features
- 🧪 Tests: N/A for planning phase
- 📁 Files: Created plan.md, research.md, data-model.md, quickstart.md, and contract files
- 🔁 Next prompts: Ready for task breakdown with /sp.tasks
- 🧠 Reflection: The plan comprehensively covers all architectural decisions and provides clear direction for implementation

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Proceed with task breakdown to implement the intermediate features
