# Quickstart: Todo App Advanced Level Features

## Project Setup

This project requires Python 3.13+ with no external dependencies.

## Architecture Overview

The Todo App Advanced Level extends the Basic + Intermediate Levels with intelligent features:

1. **Task** - Extended dataclass with due_date and recurrence fields
2. **TodoManager** - Extended class with recurrence logic, due date handling, and reminder generation
3. **CLI Interface** - Enhanced commands for due dates and recurrence, with auto-generation on startup/list

## File Structure

```
src/
├── task.py              # Extended Task dataclass with due_date and recurrence fields
├── todo_manager.py      # Extended TodoManager with recurrence logic, due date handling, and reminder generation
├── main.py              # Extended CLI with new commands for due dates and recurrence, auto-generation on startup/list
└── __init__.py          # Package exports
```

## Task Class (Extended)

The Task class extends the Basic + Intermediate Levels with:
- due_date: datetime | None with default None
- recurrence: str | None with default None (valid values: "daily", "weekly", "monthly")

## TodoManager Class (Extended)

The TodoManager class provides all Basic + Intermediate Level functionality plus:
- Due date management: set_due_date(task_id, due_str)
- Recurrence management: set_recurrence(task_id, rule)
- Recurring task generation: generate_recurring_instances()
- Relative due string generation: get_relative_due_string(due_date)
- Auto-generation check: check_and_generate_recurring()

## CLI Extensions

The CLI now supports new commands:
- due <id> <YYYY-MM-DD [HH:MM]> - Set due date for task
- due <id> none - Clear due date for task
- recur <id> <daily|weekly|monthly|none> - Set recurrence rule for task
- Automatically generates new instances of recurring tasks on startup and before listing

## Backward Compatibility

All Basic and Intermediate Level functionality remains intact:
- All previous commands continue to work
- Existing tasks without due_date/recurrence are handled with default values
- No breaking changes to existing API or CLI commands