# Quickstart: Todo App Intermediate Level Features

## Project Setup

This project requires Python 3.13+ with no external dependencies.

## Architecture Overview

The Todo App Intermediate Level extends the Basic Level with organization and usability features:

1. **Task** - Extended dataclass with priority and tags fields
2. **TodoManager** - Extended class with search, filter, and sort functionality
3. **CLI Interface** - Enhanced commands for priority, tags, search, filter, and sort

## File Structure

```
src/
├── task.py              # Extended Task dataclass with priority and tags
├── todo_manager.py      # Extended TodoManager with search, filter, sort methods
├── main.py              # Extended CLI with new commands for priority, tags, search, filter, sort
└── __init__.py          # Package exports
```

## Task Class (Extended)

The Task class extends the Basic Level with:
- priority: Priority enum (High=1, Medium=2, Low=3) with default Low
- tags: list[str] with default empty list

## TodoManager Class (Extended)

The TodoManager class provides all Basic Level functionality plus:
- Priority management: set_priority(task_id, priority)
- Tag management: add_tag(task_id, tag), remove_tag(task_id, tag)
- Search functionality: search(keyword) returning matching tasks
- Filter functionality: filter_status(complete), filter_priority(priority), filter_tag(tag)
- Sort functionality: sort_by_priority(tasks), sort_by_title(tasks)

## CLI Extensions

The CLI now supports new commands:
- priority <id> <high|medium|low> - Set task priority
- tag <id> add <tag> - Add tag to task
- tag <id> remove <tag> - Remove tag from task
- search <keyword> - Search tasks by keyword
- filter status <complete|incomplete> - Filter by completion status
- filter priority <high|medium|low> - Filter by priority
- filter tag <tag> - Filter by tag
- sort priority - Sort tasks by priority
- sort title - Sort tasks by title

## Backward Compatibility

All Basic Level functionality remains intact:
- add, list, update, delete, mark complete commands continue to work
- Existing tasks without priority/tags are handled with default values
- No breaking changes to existing API or CLI commands