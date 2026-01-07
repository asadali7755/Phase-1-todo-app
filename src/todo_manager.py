"""
TodoManager class definition for the Todo In-Memory Console App.

This module defines the TodoManager class that manages a collection of tasks
in-memory, provides methods for CRUD operations on tasks, and handles ID generation.
"""
from typing import List, Optional
from task import Task, Priority
from datetime import datetime, timedelta


class TodoManager:
    """
    Manages the collection of tasks in-memory, provides methods for CRUD operations
    on tasks, and handles ID generation.
    """

    def __init__(self):
        """
        Initialize an empty task list and set next_id to 1.
        """
        self.tasks: List[Task] = []
        self.next_id: int = 1

    def _find_task_by_id(self, task_id: int) -> Task:
        """
        Find a task by its ID (private helper method).

        Args:
            task_id: ID of the task to find

        Returns:
            Task: The task with the given ID

        Raises:
            ValueError: If task with given ID doesn't exist
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        raise ValueError(f"Task with ID {task_id} does not exist")

    def add_task(self, title: str, description: str = "", priority: Priority = Priority.LOW, tags: List[str] = None, due_date: Optional[datetime] = None, recurrence: Optional[str] = None) -> Task:
        """
        Add a new task to the manager

        Args:
            title: The task title
            description: The task description (optional)
            priority: The task priority (optional, default: Priority.LOW)
            tags: List of tags for the task (optional, default: [])
            due_date: The due date for the task (optional, default: None)
            recurrence: The recurrence rule for the task (optional, default: None, valid: "daily", "weekly", "monthly")

        Returns:
            Task: The newly created task with assigned ID

        Raises:
            ValueError: If title is empty
        """
        if not title.strip():
            raise ValueError("Task title cannot be empty")

        if tags is None:
            tags = []

        # Validate recurrence if provided
        if recurrence is not None and recurrence not in ["daily", "weekly", "monthly"]:
            raise ValueError("Recurrence must be 'daily', 'weekly', or 'monthly'")

        task = Task(
            id=self.next_id,
            title=title,
            description=description,
            completed=False,
            priority=priority,
            tags=tags,
            due_date=due_date,
            recurrence=recurrence
        )

        self.tasks.append(task)
        self.next_id += 1

        return task

    def list_tasks(self) -> List[Task]:
        """
        Get all tasks in the manager

        Returns:
            List[Task]: All tasks in the manager
        """
        return self.tasks

    def update_task(self, task_id: int, title: str = None, description: str = None, priority: Priority = None, tags: List[str] = None, due_date: Optional[datetime] = None, recurrence: Optional[str] = None) -> Task:
        """
        Update an existing task

        Args:
            task_id: ID of the task to update
            title: New title (optional)
            description: New description (optional)
            priority: New priority (optional)
            tags: New tags list (optional)
            due_date: New due date (optional)
            recurrence: New recurrence rule (optional)

        Returns:
            Task: The updated task

        Raises:
            ValueError: If task with given ID doesn't exist
        """
        task = self._find_task_by_id(task_id)

        if title is not None:
            if not title.strip():
                raise ValueError("Task title cannot be empty")
            task.title = title

        if description is not None:
            task.description = description

        if priority is not None:
            task.priority = priority

        if tags is not None:
            task.tags = tags

        if due_date is not None:
            task.due_date = due_date

        if recurrence is not None:
            if recurrence not in ["daily", "weekly", "monthly", None]:
                raise ValueError("Recurrence must be 'daily', 'weekly', 'monthly', or None")
            task.recurrence = recurrence

        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by ID

        Args:
            task_id: ID of the task to delete

        Returns:
            bool: True if task was deleted, False if not found
        """
        task = self._find_task_by_id(task_id)
        self.tasks.remove(task)
        return True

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
        task = self._find_task_by_id(task_id)
        task.completed = completed
        return task

    # Intermediate Level Features - Priority Management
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
        task = self._find_task_by_id(task_id)
        task.priority = priority
        return task

    # Intermediate Level Features - Tag Management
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
        task = self._find_task_by_id(task_id)
        tag_lower = tag.lower()
        if tag_lower not in [t.lower() for t in task.tags]:
            task.tags.append(tag)
        return task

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
        task = self._find_task_by_id(task_id)
        task.tags = [t for t in task.tags if t.lower() != tag.lower()]
        return task

    # Intermediate Level Features - Search Functionality
    def search(self, keyword: str) -> List[Task]:
        """
        Search tasks by keyword in title, description, or tags

        Args:
            keyword: The keyword to search for (case-insensitive)

        Returns:
            List[Task]: Tasks containing the keyword
        """
        keyword_lower = keyword.lower()
        matching_tasks = []
        for task in self.tasks:
            if (keyword_lower in task.title.lower() or
                keyword_lower in task.description.lower() or
                keyword_lower in [tag.lower() for tag in task.tags]):
                matching_tasks.append(task)
        return matching_tasks

    # Intermediate Level Features - Filter Functionality
    def filter_status(self, completed: bool) -> List[Task]:
        """
        Filter tasks by completion status

        Args:
            completed: Whether to return completed (True) or incomplete (False) tasks

        Returns:
            List[Task]: Filtered tasks
        """
        return [task for task in self.tasks if task.completed == completed]

    def filter_priority(self, priority: Priority) -> List[Task]:
        """
        Filter tasks by priority level

        Args:
            priority: The priority level to filter by

        Returns:
            List[Task]: Filtered tasks
        """
        return [task for task in self.tasks if task.priority == priority]

    def filter_tag(self, tag: str) -> List[Task]:
        """
        Filter tasks by tag

        Args:
            tag: The tag to filter by (case-insensitive)

        Returns:
            List[Task]: Tasks with the specified tag
        """
        tag_lower = tag.lower()
        return [task for task in self.tasks if tag_lower in [t.lower() for t in task.tags]]

    # Intermediate Level Features - Sort Functionality
    def sort_by_priority(self, tasks: List[Task]) -> List[Task]:
        """
        Sort tasks by priority (High → Medium → Low)

        Args:
            tasks: List of tasks to sort

        Returns:
            List[Task]: Sorted tasks
        """
        return sorted(tasks, key=lambda task: task.priority.value)

    def sort_by_title(self, tasks: List[Task]) -> List[Task]:
        """
        Sort tasks alphabetically by title

        Args:
            tasks: List of tasks to sort

        Returns:
            List[Task]: Sorted tasks
        """
        return sorted(tasks, key=lambda task: task.title.lower())

    def sort_by_id(self, tasks: List[Task]) -> List[Task]:
        """
        Sort tasks by ID

        Args:
            tasks: List of tasks to sort

        Returns:
            List[Task]: Sorted tasks
        """
        return sorted(tasks, key=lambda task: task.id)

    # Advanced Level Features - Due Date Management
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
        task = self._find_task_by_id(task_id)

        if due_str is None:
            task.due_date = None
        else:
            try:
                # Try parsing with time first (YYYY-MM-DD HH:MM)
                task.due_date = datetime.strptime(due_str, "%Y-%m-%d %H:%M")
            except ValueError:
                try:
                    # If that fails, try parsing date only (YYYY-MM-DD)
                    task.due_date = datetime.strptime(due_str, "%Y-%m-%d")
                except ValueError:
                    raise ValueError(f"Invalid date format: {due_str}. Expected YYYY-MM-DD or YYYY-MM-DD HH:MM")

        return task

    # Advanced Level Features - Recurrence Management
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
        task = self._find_task_by_id(task_id)

        if rule is not None and rule not in ["daily", "weekly", "monthly"]:
            raise ValueError("Recurrence rule must be 'daily', 'weekly', 'monthly', or None")

        task.recurrence = rule
        return task

    # Advanced Level Features - Recurring Task Generation
    def generate_recurring_instances(self, current_time: datetime | None = None) -> List[Task]:
        """
        Generate new instances of recurring tasks that are due

        Args:
            current_time: Time to compare against (default: datetime.now())

        Returns:
            List[Task]: Newly created task instances
        """
        if current_time is None:
            current_time = datetime.now()

        new_tasks = []

        # Find all tasks with recurrence that are due or past due
        for task in self.tasks:
            if task.recurrence and task.due_date and task.due_date <= current_time:
                # Create a new task instance with the same properties but updated due date
                new_task = Task(
                    id=self.next_id,
                    title=task.title,
                    description=task.description,
                    completed=False,
                    priority=task.priority,
                    tags=task.tags.copy(),
                    due_date=self._advance_due_date(task.due_date, task.recurrence),
                    recurrence=task.recurrence
                )

                self.tasks.append(new_task)
                self.next_id += 1
                new_tasks.append(new_task)

        return new_tasks

    def _advance_due_date(self, due_date: datetime, recurrence: str) -> datetime:
        """
        Advance a due date based on the recurrence rule.

        Args:
            due_date: The current due date
            recurrence: The recurrence rule ("daily", "weekly", "monthly")

        Returns:
            datetime: The advanced due date
        """
        if recurrence == "daily":
            return due_date + timedelta(days=1)
        elif recurrence == "weekly":
            return due_date + timedelta(weeks=1)
        elif recurrence == "monthly":
            # For monthly, we'll add approximately one month
            # This is a simplified approach that adds 30 days
            return due_date + timedelta(days=30)
        else:
            return due_date  # Should not happen if validation is correct

    def check_and_generate_recurring(self) -> List[Task]:
        """
        Check and generate recurring tasks - called on startup and before listing

        Returns:
            List[Task]: Newly created task instances
        """
        return self.generate_recurring_instances()

    # Advanced Level Features - Due Date Display Utilities
    def get_relative_due_string(self, due_date: datetime) -> str:
        """
        Get a human-readable string for a due date relative to today

        Args:
            due_date: The due date to evaluate

        Returns:
            str: Relative time string (e.g., "Due today", "Due in 2 days", "3 days overdue")
        """
        if due_date is None:
            return ""

        today = datetime.now().date()
        due_date_only = due_date.date()

        days_diff = (due_date_only - today).days

        if days_diff == 0:
            return "Due today"
        elif days_diff == 1:
            return "Due tomorrow"
        elif days_diff > 1:
            return f"Due in {days_diff} days"
        elif days_diff == -1:
            return "1 day overdue"
        else:  # days_diff < -1
            return f"{abs(days_diff)} days overdue"