# Data Model: Todo App Intermediate Level Features

## Task Entity (Extended)

### Fields
- **id**: `int` - Unique identifier for the task, auto-incremented starting from 1
- **title**: `str` - Title or name of the task
- **description**: `str` - Detailed description of the task (optional)
- **completed**: `bool` - Status indicating if the task is completed (default: False)
- **priority**: `Priority` - Priority level of the task (default: Priority.Low)
- **tags**: `list[str]` - List of tags associated with the task (default: [])

### Relationships
- The Task entity is contained within the TodoManager's tasks list

### Validation Rules
- id must be a positive integer
- title must not be empty
- completed must be a boolean value
- priority must be one of the Priority enum values (High, Medium, Low)
- tags must be a list of strings (case-insensitive, no duplicates)

### State Transitions
- A task can transition from incomplete (completed=False) to complete (completed=True) and vice versa
- A task's priority can be changed from one level to another
- Tags can be added to or removed from a task

## Priority Enum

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