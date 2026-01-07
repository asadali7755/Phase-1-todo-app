# Todo In-Memory Console App

This is a simple todo application with in-memory storage, built as part of a hackathon project. The application provides basic todo functionality through a command-line interface.

## Features

- Add new tasks with title and description
- List all tasks with their completion status
- Update existing tasks
- Delete tasks
- Mark tasks as complete/incomplete

## Architecture

The application consists of two main components:

1. **Task**: A dataclass representing a single todo item with id, title, description, and completed status fields
2. **TodoManager**: A class that manages a collection of tasks in-memory, provides methods for CRUD operations on tasks, and handles ID generation

## Project Structure

```
src/
├── task.py              # Task dataclass definition
├── todo_manager.py      # TodoManager class with all CRUD operations
└── __init__.py          # Package exports
```

## Setup

1. Make sure you have Python 3.13+ installed
2. Install dependencies: `uv pip install` (if any)
3. Run the application: `python src/main.py`

## Usage

The application provides a command-line interface with the following commands:

- `add`: Add a new task
- `list`: List all tasks
- `update`: Update an existing task
- `delete`: Delete a task
- `mark`: Mark a task as complete/incomplete
- `exit`: Exit the application

## Implementation Details

- Uses Python 3.13+ with only standard library components
- Implements auto-incrementing ID logic starting at 1
- In-memory storage using Python lists
- Proper error handling for invalid operations
- Full type hints and comprehensive docstrings
- Clean code principles following PEP8 standards