"""
Task dataclass definition for the Todo In-Memory Console App.

This module defines the Task dataclass which represents a single todo item
with id, title, description, completed status, priority, tags, due_date, and recurrence fields.
"""
from dataclasses import dataclass
from enum import IntEnum
from typing import List, Optional
from datetime import datetime


class Priority(IntEnum):
    """
    Enum for task priority levels.

    Attributes:
        HIGH: Highest priority level (value: 1)
        MEDIUM: Medium priority level (value: 2)
        LOW: Lowest priority level (value: 3)
    """
    HIGH = 1
    MEDIUM = 2
    LOW = 3


@dataclass
class Task:
    """
    Represents a single todo item.

    Attributes:
        id (int): Unique identifier for the task
        title (str): Title or name of the task
        description (str): Detailed description of the task (optional)
        completed (bool): Status indicating if the task is completed (default: False)
        priority (Priority): Priority level of the task (default: Priority.LOW)
        tags (List[str]): List of tags associated with the task (default: [])
        due_date (Optional[datetime]): Date and time when the task is due (default: None)
        recurrence (Optional[str]): Recurrence rule for the task (default: None, valid values: "daily", "weekly", "monthly")
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False
    priority: Priority = Priority.LOW
    tags: List[str] = None
    due_date: Optional[datetime] = None
    recurrence: Optional[str] = None

    def __post_init__(self):
        """Initialize tags list if not provided."""
        if self.tags is None:
            self.tags = []