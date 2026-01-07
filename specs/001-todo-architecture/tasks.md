---

description: "Task list for Todo In-Memory Console App Architecture implementation"
---

# Tasks: Todo In-Memory Console App Architecture

**Input**: Design documents from `/specs/001-todo-architecture/`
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

- [x] T001 Create src directory structure per implementation plan
- [x] T002 Create src/task.py file for Task dataclass
- [x] T003 Create src/todo_manager.py file for TodoManager class
- [x] T004 [P] Create src/__init__.py file for package exports

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [x] T005 [P] Implement Task dataclass with id, title, description, completed fields in src/task.py
- [x] T006 [P] Implement TodoManager class with tasks list and next_id in src/todo_manager.py
- [x] T007 Add type hints to all methods and attributes per requirements
- [x] T008 Add docstrings to all classes and methods per requirements
- [x] T009 Implement auto-incrementing ID logic starting at 1 per requirements

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Create New Task (Priority: P1) 🎯 MVP

**Goal**: Implement the ability to add new tasks to the todo list with unique IDs

**Independent Test**: Can be fully tested by creating a task with a title and description and verifying it appears in the task list with a unique ID.

### Implementation for User Story 1

- [x] T010 [US1] Implement add_task method in src/todo_manager.py with proper signature
- [x] T011 [US1] Add validation to ensure title is not empty in add_task method
- [x] T012 [US1] Ensure new tasks get unique auto-incrementing IDs in add_task method
- [x] T013 [US1] Mark new tasks as incomplete by default in add_task method

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Implement the ability to see all tasks with their ID, title, and completion status

**Independent Test**: Can be fully tested by adding multiple tasks and then viewing the complete list to verify all tasks are displayed with their status.

### Implementation for User Story 2

- [x] T014 [US2] Implement list_tasks method in src/todo_manager.py with proper signature
- [x] T015 [US2] Return all tasks with their ID, title, and completion status in list_tasks method
- [x] T016 [US2] Handle empty list case in list_tasks method

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Task Details (Priority: P2)

**Goal**: Implement the ability to update the details of an existing task by ID

**Independent Test**: Can be fully tested by updating a task's title or description and verifying the changes are reflected when viewing the task.

### Implementation for User Story 3

- [x] T017 [US3] Implement _find_task_by_id helper method in src/todo_manager.py
- [x] T018 [US3] Implement update_task method in src/todo_manager.py with proper signature
- [x] T019 [US3] Add error handling for non-existent task IDs in update_task method
- [x] T020 [US3] Update title and description fields as specified in update_task method

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Delete Task (Priority: P2)

**Goal**: Implement the ability to remove tasks by ID so that the todo list stays organized

**Independent Test**: Can be fully tested by deleting a task and verifying it no longer appears in the task list.

### Implementation for User Story 4

- [x] T021 [US4] Implement delete_task method in src/todo_manager.py with proper signature
- [x] T022 [US4] Add error handling for non-existent task IDs in delete_task method
- [x] T023 [US4] Remove task from internal list in delete_task method

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Mark Task Complete/Incomplete (Priority: P2)

**Goal**: Implement the ability to mark tasks as complete or incomplete to track progress

**Independent Test**: Can be fully tested by marking a task as complete and verifying its status changes when viewing the task list.

### Implementation for User Story 5

- [x] T024 [US5] Implement mark_complete method in src/todo_manager.py with proper signature
- [x] T025 [US5] Toggle completion status of specified task in mark_complete method
- [x] T026 [US5] Add error handling for non-existent task IDs in mark_complete method

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T027 [P] Add error handling placeholders for invalid operations per requirements
- [x] T028 [P] Verify all code follows PEP8 standards and clean code principles
- [x] T029 [P] Ensure project structure matches constitution with separate files for task.py and todo_manager.py
- [x] T030 [P] Add __init__.py exports for Task and TodoManager classes
- [x] T031 Run quickstart validation to ensure all requirements are met

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)

---

## Parallel Example: User Story 1

```bash
# Launch all implementation tasks for User Story 1:
Task: "Implement add_task method in src/todo_manager.py with proper signature"
Task: "Add validation to ensure title is not empty in add_task method"
Task: "Ensure new tasks get unique auto-incrementing IDs in add_task method"
Task: "Mark new tasks as incomplete by default in add_task method"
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
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence