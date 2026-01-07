# Quickstart: Todo In-Memory Console App Architecture

## Project Setup

This project requires Python 3.13+ with no external dependencies.

## Architecture Overview

The Todo In-Memory Console App consists of two main components:

1. **Task** - A dataclass representing a single todo item
2. **TodoManager** - A class that manages a collection of tasks in-memory

## File Structure

```
src/
├── task.py              # Task dataclass definition
├── todo_manager.py      # TodoManager class with all CRUD operations
└── __init__.py          # Package exports
```

## Task Class

The Task class is a dataclass with the following attributes:
- id: Unique identifier (integer)
- title: Task title (string)
- description: Task description (string)
- completed: Completion status (boolean, default False)

## TodoManager Class

The TodoManager class provides the following functionality:
- In-memory storage of tasks using a list
- Auto-incrementing ID generation starting from 1
- Methods for all basic todo operations (add, list, update, delete, mark complete)
- Type hints and docstrings for all methods
- Error handling placeholders

## Usage

The TodoManager class will provide these methods:
- add_task(title: str, description: str) -> Task
- list_tasks() -> List[Task]
- update_task(task_id: int, title: str = None, description: str = None) -> Task
- delete_task(task_id: int) -> bool
- mark_complete(task_id: int, completed: bool = True) -> Task