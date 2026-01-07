# Todo Manager API Contract - Advanced Level

## Overview
This contract defines the extended interface for the TodoManager class that manages tasks in-memory with additional intelligent features: Recurring Tasks and Due Dates & Time Reminders.

## Task Model (Extended)
```python
from datetime import datetime
from typing import List, Optional
from enum import IntEnum

class Priority(IntEnum):
    HIGH = 1   # Highest priority level
    MEDIUM = 2 # Medium priority level
    LOW = 3    # Lowest priority level

class Task:
    id: int                  # Unique identifier, auto-incremented
    title: str               # Task title
    description: str         # Task description (optional)
    completed: bool          # Completion status (default: False)
    priority: Priority       # Priority level (default: Priority.LOW)
    tags: List[str]          # List of tags (default: [])
    due_date: Optional[datetime]  # Due date/time (default: None)
    recurrence: Optional[str]     # Recurrence rule (default: None, valid: "daily", "weekly", "monthly")
```

## TodoManager Interface (Extended)

### Constructor
```python
def __init__(self):
    """
    Initialize an empty task list and set next_id to 1
    """
```

### Basic Methods (from Basic + Intermediate Levels)
```python
def add_task(self, title: str, description: str = "", priority: Priority = Priority.LOW, tags: List[str] = None) -> Task:
    """
    Add a new task to the manager
    
    Args:
        title: The task title
        description: The task description (optional)
        priority: The task priority (optional, default: Priority.LOW)
        tags: List of tags for the task (optional, default: [])
    
    Returns:
        Task: The newly created task with assigned ID
    
    Raises:
        ValueError: If title is empty
    """

def list_tasks(self) -> List[Task]:
    """
    Get all tasks in the manager
    
    Returns:
        List[Task]: All tasks in the manager
    """

def update_task(self, task_id: int, title: str = None, description: str = None, priority: Priority = None, tags: List[str] = None) -> Task:
    """
    Update an existing task
    
    Args:
        task_id: ID of the task to update
        title: New title (optional)
        description: New description (optional)
        priority: New priority (optional)
        tags: New tags list (optional)
    
    Returns:
        Task: The updated task
    
    Raises:
        ValueError: If task with given ID doesn't exist
    """

def delete_task(self, task_id: int) -> bool:
    """
    Delete a task by ID
    
    Args:
        task_id: ID of the task to delete
    
    Returns:
        bool: True if task was deleted, False if not found
    """

def mark_complete(self, task_id: int, completed: bool = True) -> Task:
    """
    Mark a task as complete or incomplete
    
    Args:
        task_id: ID of the task to update
        completed: Whether the task is completed (default: True)
    
    Returns:
        Task: The updated task
    
    Raises:
        ValueError: If task with given ID doesn't exist
    """

def _find_task_by_id(self, task_id: int) -> Task:
    """
    Find a task by its ID (private helper method)
    
    Args:
        task_id: ID of the task to find
    
    Returns:
        Task: The task with the given ID
    
    Raises:
        ValueError: If task with given ID doesn't exist
    """
```

### Extended Methods (Intermediate Level)
```python
def set_priority(self, task_id: int, priority: Priority) -> Task:
    """
    Set the priority of a task
    
    Args:
        task_id: ID of the task to update
        priority: The new priority level
    
    Returns:
        Task: The updated task
    
    Raises:
        ValueError: If task with given ID doesn't exist
    """

def add_tag(self, task_id: int, tag: str) -> Task:
    """
    Add a tag to a task
    
    Args:
        task_id: ID of the task to update
        tag: The tag to add (case-insensitive, no duplicates)
    
    Returns:
        Task: The updated task
    
    Raises:
        ValueError: If task with given ID doesn't exist
    """

def remove_tag(self, task_id: int, tag: str) -> Task:
    """
    Remove a tag from a task
    
    Args:
        task_id: ID of the task to update
        tag: The tag to remove
    
    Returns:
        Task: The updated task
    
    Raises:
        ValueError: If task with given ID doesn't exist
    """

def search(self, keyword: str) -> List[Task]:
    """
    Search tasks by keyword in title, description, or tags
    
    Args:
        keyword: The keyword to search for (case-insensitive)
    
    Returns:
        List[Task]: Tasks containing the keyword
    """

def filter_status(self, completed: bool) -> List[Task]:
    """
    Filter tasks by completion status
    
    Args:
        completed: Whether to return completed (True) or incomplete (False) tasks
    
    Returns:
        List[Task]: Filtered tasks
    """

def filter_priority(self, priority: Priority) -> List[Task]:
    """
    Filter tasks by priority level
    
    Args:
        priority: The priority level to filter by
    
    Returns:
        List[Task]: Filtered tasks
    """

def filter_tag(self, tag: str) -> List[Task]:
    """
    Filter tasks by tag
    
    Args:
        tag: The tag to filter by (case-insensitive)
    
    Returns:
        List[Task]: Tasks with the specified tag
    """

def sort_by_priority(self, tasks: List[Task]) -> List[Task]:
    """
    Sort tasks by priority (High → Medium → Low)
    
    Args:
        tasks: List of tasks to sort
    
    Returns:
        List[Task]: Sorted tasks
    """

def sort_by_title(self, tasks: List[Task]) -> List[Task]:
    """
    Sort tasks alphabetically by title
    
    Args:
        tasks: List of tasks to sort
    
    Returns:
        List[Task]: Sorted tasks
    """

def sort_by_id(self, tasks: List[Task]) -> List[Task]:
    """
    Sort tasks by ID
    
    Args:
        tasks: List of tasks to sort
    
    Returns:
        List[Task]: Sorted tasks
    """
```

### Advanced Level Methods (New)

#### Due Date Management
```python
def set_due_date(self, task_id: int, due_str: str | None) -> Task:
    """
    Set the due date of a task
    
    Args:
        task_id: ID of the task to update
        due_str: Due date as string (format: YYYY-MM-DD or YYYY-MM-DD HH:MM) or None to clear
    
    Returns:
        Task: The updated task
    
    Raises:
        ValueError: If task with given ID doesn't exist or due_str is invalid
    """
```

#### Recurrence Management
```python
def set_recurrence(self, task_id: int, rule: str | None) -> Task:
    """
    Set the recurrence rule of a task
    
    Args:
        task_id: ID of the task to update
        rule: Recurrence rule ("daily", "weekly", "monthly") or None to clear
    
    Returns:
        Task: The updated task
    
    Raises:
        ValueError: If task with given ID doesn't exist or rule is invalid
    """
```

#### Recurring Task Generation
```python
def generate_recurring_instances(self, current_time: datetime | None = None) -> List[Task]:
    """
    Generate new instances of recurring tasks that are due
    
    Args:
        current_time: Time to compare against (default: datetime.now())
    
    Returns:
        List[Task]: Newly created task instances
    """

def check_and_generate_recurring(self) -> List[Task]:
    """
    Check and generate recurring tasks - called on startup and before listing
    
    Returns:
        List[Task]: Newly created task instances
    """
```

#### Due Date Display Utilities
```python
def get_relative_due_string(self, due_date: datetime) -> str:
    """
    Get a human-readable string for a due date relative to today
    
    Args:
        due_date: The due date to evaluate
    
    Returns:
        str: Relative time string (e.g., "Due today", "Due in 2 days", "3 days overdue")
    """
```