---

description: "Task list for Todo App Advanced Level Features implementation"
---

# Tasks: Todo App Advanced Level Features

**Input**: Design documents from `/specs/001-todo-advanced-features/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create datetime import in src/task.py
- [x] T002 Verify existing src directory structure per implementation plan

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [x] T003 [P] Extend Task dataclass with due_date and recurrence fields in src/task.py
- [x] T004 [P] Update TodoManager to support new Task fields in src/todo_manager.py
- [x] T005 [P] Add datetime imports to src/todo_manager.py
- [x] T006 Add type hints for Optional datetime in all new methods
- [x] T007 Add docstrings to all new methods per requirements
- [x] T008 Ensure backward compatibility with existing Basic and Intermediate Level functionality

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Set Due Dates for Tasks (Priority: P1) 🎯 MVP

**Goal**: Implement the ability to set due dates for tasks so that users can track deadlines and manage their time effectively.

**Independent Test**: Can be fully tested by adding a task with a due date or updating an existing task's due date and verifying it appears in the task list with the due date information.

### Implementation for User Story 1

- [x] T009 [US1] Implement set_due_date method in src/todo_manager.py with proper signature
- [x] T010 [US1] Add due date parsing from string input in set_due_date method
- [x] T011 [US1] Update add_task method to accept optional due_date parameter in src/todo_manager.py
- [x] T012 [US1] Update update_task method to accept optional due_date parameter in src/todo_manager.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Create Recurring Tasks (Priority: P1)

**Goal**: Implement the ability to create recurring tasks so that users don't have to manually add repetitive tasks like weekly meetings or monthly bills.

**Independent Test**: Can be fully tested by creating a recurring task and verifying that new instances are automatically generated when the previous instance becomes due or past due.

### Implementation for User Story 2

- [x] T013 [US2] Implement set_recurrence method in src/todo_manager.py with proper signature
- [x] T014 [US2] Add validation to ensure recurrence is from allowed values ("daily", "weekly", "monthly") in set_recurrence method
- [x] T015 [US2] Update add_task method to accept optional recurrence parameter in src/todo_manager.py
- [x] T016 [US2] Update update_task method to accept optional recurrence parameter in src/todo_manager.py
- [x] T017 [US2] Implement generate_recurring_instances method in src/todo_manager.py with proper signature

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - View Overdue and Upcoming Tasks (Priority: P2)

**Goal**: Implement the ability to clearly see overdue tasks and upcoming due dates so that users can prioritize their work and meet their deadlines.

**Independent Test**: Can be fully tested by creating tasks with various due dates (past, present, future) and verifying they are displayed with appropriate indicators.

### Implementation for User Story 3

- [x] T018 [US3] Implement get_relative_due_string method in src/todo_manager.py with proper signature
- [x] T019 [US3] Add overdue detection logic in get_relative_due_string method
- [x] T020 [US3] Update list_tasks display to show due date information in src/main.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Manage Task Reminders (Priority: P2)

**Goal**: Implement the ability to receive reminders for tasks approaching their due dates so that users can plan ahead and complete them on time.

**Independent Test**: Can be fully tested by checking that the application displays appropriate warnings for overdue or upcoming tasks when starting up or listing tasks.

### Implementation for User Story 4

- [x] T021 [US4] Implement check_and_generate_recurring method in src/todo_manager.py with proper signature
- [x] T022 [US4] Call check_and_generate_recurring on app startup in src/main.py
- [x] T023 [US4] Call check_and_generate_recurring before list command in src/main.py
- [x] T024 [US4] Implement console warnings for overdue tasks in src/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: CLI Extensions (Priority: P2)

**Goal**: Integrate all new commands seamlessly into existing CLI loop as specified in requirements.

**Independent Test**: Can be fully tested by using new CLI commands and verifying they work as expected.

### Implementation for CLI Extensions

- [x] T025 [US7] Extend main.py CLI loop to support due command
- [x] T026 [US7] Extend main.py CLI loop to support recur command
- [x] T027 [US7] Update help menu to include new commands
- [x] T028 [US7] Add input validation for date format in due command
- [x] T029 [US7] Add input validation for recurrence format in recur command

**Checkpoint**: All features should now be accessible through the CLI

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T030 [P] Add error handling placeholders for invalid operations per requirements
- [x] T031 [P] Verify all code follows PEP8 standards and clean code principles
- [x] T032 [P] Ensure project structure matches constitution with extended files
- [x] T033 [P] Update __init__.py exports for any new classes/functions
- [x] T034 Run quickstart validation to ensure all requirements are met
- [x] T035 Test backward compatibility with Basic and Intermediate Level functionality
- [x] T036 Handle edge cases: prevent infinite loops on recurrence generation, time-zone naive handling, graceful behavior for tasks without due dates

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **CLI Extensions (Phase 7)**: Depends on all user stories being complete
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **CLI Extensions (P2)**: Depends on all user stories (1, 2, 3, 4) being complete

### Within Each User Story

- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, User Stories 1-4 can start in parallel (if team capacity allows)

---

## Parallel Example: User Story 1

```bash
# Launch all implementation tasks for User Story 1:
Task: "Implement set_due_date method in src/todo_manager.py with proper signature"
Task: "Add due date parsing from string input in set_due_date method"
Task: "Update add_task method to accept optional due_date parameter in src/todo_manager.py"
Task: "Update update_task method to accept optional due_date parameter in src/todo_manager.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add CLI Extensions → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
3. Then: Developer E: CLI Extensions
4. Finally: Team: Polish & Cross-Cutting Concerns
5. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence