# Data Model: Todo App Advanced Level Features

## Task Entity (Extended)

### Fields
- **id**: `int` - Unique identifier for the task, auto-incremented starting from 1
- **title**: `str` - Title or name of the task
- **description**: `str` - Detailed description of the task (optional)
- **completed**: `bool` - Status indicating if the task is completed (default: False)
- **priority**: `Priority` - Priority level of the task (default: Priority.Low)
- **tags**: `list[str]` - List of tags associated with the task (default: [])
- **due_date**: `datetime | None` - Date and time when the task is due (default: None)
- **recurrence**: `str | None` - Recurrence rule for the task (default: None, valid values: "daily", "weekly", "monthly")

### Relationships
- The Task entity is contained within the TodoManager's tasks list

### Validation Rules
- id must be a positive integer
- title must not be empty
- completed must be a boolean value
- priority must be one of the Priority enum values (High, Medium, Low)
- tags must be a list of strings (case-insensitive, no duplicates)
- due_date must be a valid datetime object or None
- recurrence must be one of the valid values ("daily", "weekly", "monthly") or None

### State Transitions
- A task can transition from incomplete (completed=False) to complete (completed=True) and vice versa
- A task's priority can be changed from one level to another
- Tags can be added to or removed from a task
- Due date can be set, updated, or cleared
- Recurrence rule can be set, updated, or cleared

## Priority Enum (from Intermediate Level)

### Values
- **High**: `1` - Highest priority level
- **Medium**: `2` - Medium priority level
- **Low**: `3` - Lowest priority level

### Purpose
- Enables natural numerical sorting (High before Medium before Low)
- Provides readable names for priority levels

## TodoManager Entity (Extended)

### Attributes
- **tasks**: `List[Task]` - List containing all Task objects
- **next_id**: `int` - Counter for generating unique IDs, starts at 1

### Relationships
- Contains multiple Task entities in the tasks list

### Validation Rules
- Each task ID must be unique within the manager
- Task titles should not be empty (validation occurs during creation/update)
- Priority values must be from the Priority enum
- Tags should be case-insensitive and duplicates should be avoided
- Due dates must be valid datetime objects or None
- Recurrence values must be from the allowed set ("daily", "weekly", "monthly") or None

### New Methods for Advanced Features
- **set_due_date**: Sets or updates the due date for a task
- **set_recurrence**: Sets or updates the recurrence rule for a task
- **generate_recurring_instances**: Creates new task instances for recurring tasks that are due
- **get_relative_due_string**: Returns human-readable string for due date status
- **check_and_generate_recurring**: Called on startup and before listing to ensure fresh recurring tasks