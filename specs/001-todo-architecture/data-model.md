# Data Model: Todo In-Memory Console App

## Task Entity

### Fields
- **id**: `int` - Unique identifier for the task, auto-incremented starting from 1
- **title**: `str` - Title or name of the task
- **description**: `str` - Detailed description of the task (optional)
- **completed**: `bool` - Status indicating if the task is completed (default: False)

### Relationships
- The Task entity is contained within the TodoManager's tasks list

### Validation Rules
- id must be a positive integer
- title must not be empty
- completed must be a boolean value

### State Transitions
- A task can transition from incomplete (completed=False) to complete (completed=True) and vice versa

## TodoManager Entity

### Attributes
- **tasks**: `List[Task]` - List containing all Task objects
- **next_id**: `int` - Counter for generating unique IDs, starts at 1

### Relationships
- Contains multiple Task entities in the tasks list

### Validation Rules
- Each task ID must be unique within the manager
- Task titles should not be empty (validation occurs during creation/update)