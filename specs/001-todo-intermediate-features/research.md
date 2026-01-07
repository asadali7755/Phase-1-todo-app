# Research: Todo App Intermediate Level Features

## Decision: Priority representation
**Rationale**: Using IntEnum for Priority (High=1, Medium=2, Low=3) provides both readable names and natural numerical sorting, which is essential for the sorting functionality required by the specification.
**Alternatives considered**: Simple string enum ("high"/"medium"/"low") - rejected because it doesn't provide natural sorting without additional logic; Regular Enum - rejected because IntEnum provides the numeric values needed for sorting.

## Decision: Tags storage
**Rationale**: Using list[str] for tags preserves order of addition and allows for potential duplicate handling while maintaining simplicity. Deduplication will be handled when adding tags.
**Alternatives considered**: set[str] - rejected because it doesn't preserve order of tags; tuple[str, ...] - rejected because it's immutable and doesn't allow adding/removing tags after creation.

## Decision: Default priority
**Rationale**: Setting default priority to Low ensures all existing Basic Level tasks remain valid and sortable, maintaining backward compatibility as required by the specification.
**Alternatives considered**: Default None - rejected because it would complicate sorting logic and require special handling for tasks without priorities.

## Decision: Search scope
**Rationale**: Including tags in search scope (in addition to title and description) provides better usability as users would expect to find tasks by searching for their tags.
**Alternatives considered**: Title + description only - rejected because it would limit the usefulness of the tagging system.

## Decision: Sort stability
**Rationale**: Using Python's stable sort (sorted() with key) ensures that when priorities are equal, the relative order of tasks is preserved, making the sorting behavior predictable.
**Alternatives considered**: Unstable sort algorithms - rejected because they could produce inconsistent results for tasks with the same priority.

## Decision: CLI command design
**Rationale**: Using separate commands (e.g., "search keyword", "filter priority high", "sort priority") provides clarity and easier parsing compared to combined commands.
**Alternatives considered**: Combined commands (e.g., "filter priority high") - rejected because separate commands are simpler to implement and understand.