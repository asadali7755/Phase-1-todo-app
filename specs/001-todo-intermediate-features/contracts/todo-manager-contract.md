# Todo Manager API Contract - Intermediate Level

## Overview
This contract defines the extended interface for the TodoManager class that manages tasks in-memory with additional organization features.

## Priority Enum
```python
from enum import IntEnum

class Priority(IntEnum):
    HIGH = 1   # Highest priority level
    MEDIUM = 2 # Medium priority level
    LOW = 3    # Lowest priority level
```

## Task Model (Extended)
```python
class Task:
    id: int              # Unique identifier, auto-incremented
    title: str           # Task title
    description: str     # Task description (optional)
    completed: bool      # Completion status (default: False)
    priority: Priority   # Priority level (default: Priority.LOW)
    tags: list[str]      # List of tags (default: [])
```

## TodoManager Interface (Extended)

### Constructor
```python
def __init__(self):
    """
    Initialize an empty task list and set next_id to 1
    """
```

### Basic Methods (from Basic Level)
```python
def add_task(self, title: str, description: str = "") -> Task:
    """
    Add a new task to the manager
    
    Args:
        title: The task title
        description: The task description (optional)
        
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

def update_task(self, task_id: int, title: str = None, description: str = None) -> Task:
    """
    Update an existing task
    
    Args:
        task_id: ID of the task to update
        title: New title (optional)
        description: New description (optional)
        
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

#### Priority Management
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
```

#### Tag Management
```python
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
```

#### Search Functionality
```python
def search(self, keyword: str) -> List[Task]:
    """
    Search tasks by keyword in title, description, or tags
    
    Args:
        keyword: The keyword to search for (case-insensitive)
        
    Returns:
        List[Task]: Tasks containing the keyword
    """
```

#### Filter Functionality
```python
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
```

#### Sort Functionality
```python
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