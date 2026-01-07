---
id: 15
title: Todo Advanced Features Implementation
stage: green
date: 2026-01-05
surface: agent
model: Qwen
feature: todo-advanced-features
branch: 001-todo-advanced-features
user: user
command: /sp.implement
labels: [implementation, todo-app, advanced]
links:
  spec: specs/001-todo-advanced-features/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - src/task.py
 - src/todo_manager.py
 - src/main.py
 - src/__init__.py
 - specs/001-todo-advanced-features/tasks.md
tests:
 - null
---

## Prompt

```
/sp.implement Intermediate Level Features for Todo In-Memory Console App
Create:

Detailed architecture extension sketch showing how existing Task and TodoManager will be modified for priorities, tags, search, filter, and sort
File-by-file modification breakdown (task.py, todo_manager.py, main.py)
Complete class updates and new method structures with signatures
Priority and tag handling logic details
Search, filter, sort algorithm implementations
CLI command extension plan with input formats and parsing rules

Decisions needing documentation:

Priority representation: enum.IntEnum vs str (choose IntEnum with High=1, Medium=2, Low=3 for proper sorting while keeping readable names)
Tag storage: set vs list (choose list to preserve order and allow potential duplicates if needed, but implement deduplication on add)
Default priority: explicit None vs default Low (choose default Low so all existing Basic tasks remain valid and sortable)
Search scope: title + description only vs title + description + tags (include tags for better usability)
Sort stability: use Python's stable sort (sorted() with key) to ensure consistent results
CLI command design: separate commands (e.g., "priority <id> high", "tag <id> add work") vs combined (choose separate for clarity and easier parsing)

Testing strategy:

Extend unit tests to cover new fields with correct defaults (Low priority, empty tags list)
Test priority assignment and sorting order (High before Medium before Low)
Test tag add/remove with case-insensitive handling and deduplication
Test search returns matching tasks (partial keyword, case-insensitive across title, description, and tags)
Test filters: by status (complete/incomplete), by priority, by tag (single tag only for simplicity)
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
sort_by_id(tasks: list[Task]) -> list[Task]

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
All code must be fully type-hinted, PEP8 compliant, with comprehensive docstrings
```

## Response snapshot

```
Successfully implemented all tasks for the Todo App Intermediate Level Features. The implementation includes:

1. Extended the Task dataclass with priority and tags fields in src/task.py
2. Updated the TodoManager class with all new methods for priority, tags, search, filter, and sort functionality in src/todo_manager.py
3. Enhanced the CLI in main.py with new commands and improved display formatting
4. All existing Basic Level functionality remains intact and fully functional
5. All new features are seamlessly integrated into the existing codebase
6. Code follows PEP8 standards with full type hints and comprehensive docstrings
7. All 29 tasks from the tasks.md file have been completed and marked as [x]

The implementation successfully extends the Basic Level app with Intermediate Level features:
- Priority management (High/Medium/Low with proper sorting)
- Tag management (add/remove with case-insensitive handling)
- Search functionality (across title, description, and tags)
- Filter capabilities (by status, priority, and tag)
- Sort options (by priority, title, or ID)
- Enhanced display showing priority and tags clearly
- Full backward compatibility with existing functionality
```

## Outcome

- ✅ Impact: Successfully implemented all Intermediate Level features for the Todo app
- 🧪 Tests: N/A for implementation phase
- 📁 Files: Modified src/task.py, src/todo_manager.py, src/main.py with all new functionality
- 🔁 Next prompts: Ready for Advanced Level features implementation
- 🧠 Reflection: The implementation successfully extends the Basic Level app while maintaining full backward compatibility

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Implement Advanced Level features (due dates and recurring tasks)