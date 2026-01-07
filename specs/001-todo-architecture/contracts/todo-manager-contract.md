# Todo Manager API Contract

## Overview
This contract defines the interface for the TodoManager class that manages tasks in-memory.

## Task Model
```python
class Task:
    id: int          # Unique identifier, auto-incremented
    title: str       # Task title
    description: str # Task description (optional)
    completed: bool  # Completion status (default: False)
```

## TodoManager Interface

### Constructor
```python
def __init__(self):
    """
    Initialize an empty task list and set next_id to 1
    """
```

### Methods

#### add_task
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
```

#### list_tasks
```python
def list_tasks(self) -> List[Task]:
    """
    Get all tasks in the manager
    
    Returns:
        List[Task]: All tasks in the manager
    """
```

#### update_task
```python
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
```

#### delete_task
```python
def delete_task(self, task_id: int) -> bool:
    """
    Delete a task by ID
    
    Args:
        task_id: ID of the task to delete
        
    Returns:
        bool: True if task was deleted, False if not found
    """
```

#### mark_complete
```python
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
```

#### find_task_by_id (private helper)
```python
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