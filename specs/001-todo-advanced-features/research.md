# Research: Todo App Advanced Level Features

## Decision: Due date type
**Rationale**: Using datetime.datetime instead of datetime.date provides support for time-based reminders while keeping input simple. This allows for more granular scheduling if needed in the future while still supporting date-only inputs.
**Alternatives considered**: datetime.date - rejected because it doesn't support time-based features that might be useful for reminders; dateutil.parser - rejected because it requires external libraries which violates the constraint of using only standard library.

## Decision: Recurrence representation
**Rationale**: Using simple string values ("daily", "weekly", "monthly") with None as default provides an easy-to-understand interface for users while keeping implementation simple. This avoids complex RRULE parsing while still providing useful recurrence options.
**Alternatives considered**: More complex structured objects - rejected because it would complicate the user interface; Integer constants - rejected because it's less readable and user-friendly.

## Decision: Auto-generation timing
**Rationale**: Generating recurring instances on app startup and before every "list" command ensures fresh instances are always available without missing any. This provides a good balance between performance and ensuring users see all relevant tasks.
**Alternatives considered**: Timer-based generation - rejected because it's more complex and unnecessary for a console app; Only on startup - rejected because users might miss new instances if they don't restart frequently.

## Decision: Recurring task handling
**Rationale**: Creating new separate tasks with updated due dates preserves the original recurring task while generating new instances. This approach maintains the recurrence rule on the original task while allowing individual instances to be completed without affecting future instances.
**Alternatives considered**: Modifying the original task - rejected because it would lose the recurrence pattern; Linked tasks - rejected because it adds complexity without significant benefits.

## Decision: Overdue highlighting
**Rationale**: Using text prefixes like "[OVERDUE]" is appropriate for a console-only application and doesn't require additional dependencies for color or formatting.
**Alternatives considered**: Color coding - rejected because it requires additional console formatting libraries; Special characters - rejected because text prefixes are clearer.

## Decision: Relative time display
**Rationale**: Manual calculation using datetime and timedelta provides "Due today", "Due tomorrow", "Due in X days", etc., which gives users clear, human-readable information about task deadlines.
**Alternatives considered**: External libraries like arrow or humanize - rejected because they require external dependencies which violates the standard library constraint.