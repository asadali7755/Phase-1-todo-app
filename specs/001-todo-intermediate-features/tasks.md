---

description: "Task list for Todo App Intermediate Level Features implementation"
---

# Tasks: Todo App Intermediate Level Features

**Input**: Design documents from `/specs/001-todo-intermediate-features/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Verify existing src directory structure per implementation plan
- [x] T002 [P] Verify existing task.py, todo_manager.py, and main.py files exist

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [x] T003 [P] Implement Priority enum in src/task.py with High=1, Medium=2, Low=3 values
- [x] T004 [P] Extend Task dataclass with priority and tags fields in src/task.py
- [x] T005 [P] Update TodoManager to support new Task fields in src/todo_manager.py
- [x] T006 Add type hints to all new methods per requirements
- [x] T007 Add docstrings to all new methods per requirements
- [x] T008 Ensure backward compatibility with existing Basic Level functionality

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Assign Priorities to Tasks (Priority: P1) 🎯 MVP

**Goal**: Implement the ability to assign priorities (high, medium, low) to tasks so users can focus on the most important items first.

**Independent Test**: Can be fully tested by adding a task with a priority or updating an existing task's priority and verifying it appears in the task list with the correct priority level.

### Implementation for User Story 1

- [x] T009 [US1] Implement set_priority method in src/todo_manager.py with proper signature
- [x] T010 [US1] Add validation to ensure priority is from Priority enum in set_priority method
- [x] T011 [US1] Update add_task method to accept optional priority parameter in src/todo_manager.py
- [x] T012 [US1] Update update_task method to accept optional priority parameter in src/todo_manager.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Tag Tasks with Categories (Priority: P1)

**Goal**: Implement the ability to tag tasks with categories (e.g., work, personal, urgent) so users can organize and filter them by topic or context.

**Independent Test**: Can be fully tested by adding tags to tasks and then filtering or searching by those tags to verify they work correctly.

### Implementation for User Story 2

- [x] T013 [US2] Implement add_tag method in src/todo_manager.py with proper signature
- [x] T014 [US2] Implement remove_tag method in src/todo_manager.py with proper signature
- [x] T015 [US2] Add validation to ensure tags are case-insensitive and no duplicates in add_tag method
- [x] T016 [US2] Update add_task method to accept optional tags parameter in src/todo_manager.py
- [x] T017 [US2] Update update_task method to accept optional tags parameter in src/todo_manager.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Search Tasks by Keyword (Priority: P2)

**Goal**: Implement the ability to search for tasks containing specific keywords so users can quickly find relevant tasks among many entries.

**Independent Test**: Can be fully tested by creating tasks with specific keywords and then searching for those keywords to verify the correct tasks are returned.

### Implementation for User Story 3

- [x] T018 [US3] Implement search method in src/todo_manager.py with proper signature
- [x] T019 [US3] Add search functionality for keyword in title, description, and tags in search method
- [x] T020 [US3] Ensure search is case-insensitive in search method

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Filter Tasks by Criteria (Priority: P2)

**Goal**: Implement the ability to filter tasks by status, priority, or tags so users can focus on specific subsets of their tasks.

**Independent Test**: Can be fully tested by applying different filters and verifying that only the appropriate tasks are displayed.

### Implementation for User Story 4

- [x] T021 [US4] Implement filter_status method in src/todo_manager.py with proper signature
- [x] T022 [US4] Implement filter_priority method in src/todo_manager.py with proper signature
- [x] T023 [US4] Implement filter_tag method in src/todo_manager.py with proper signature
- [x] T024 [US4] Add validation to ensure filters return appropriate results

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Sort Tasks by Various Criteria (Priority: P2)

**Goal**: Implement the ability to sort tasks by priority, alphabetically, or by ID so users can view them in an order that makes sense for their current needs.

**Independent Test**: Can be fully tested by applying different sorting methods and verifying the tasks appear in the correct order.

### Implementation for User Story 5

- [x] T025 [US5] Implement sort_by_priority method in src/todo_manager.py with proper signature
- [x] T026 [US5] Implement sort_by_title method in src/todo_manager.py with proper signature
- [x] T027 [US5] Implement sort_by_id method in src/todo_manager.py with proper signature
- [x] T028 [US5] Ensure sorting is stable and predictable per requirements

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: CLI Extensions (Priority: P2)

**Goal**: Integrate all new commands seamlessly into existing CLI loop as specified in requirements.

**Independent Test**: Can be fully tested by using new CLI commands and verifying they work as expected.

### Implementation for CLI Extensions

- [x] T029 [US8] Extend main.py CLI loop to support priority command
- [x] T030 [US8] Extend main.py CLI loop to support tag add/remove commands
- [x] T031 [US8] Extend main.py CLI loop to support search command
- [x] T032 [US8] Extend main.py CLI loop to support filter commands
- [x] T033 [US8] Extend main.py CLI loop to support sort commands
- [x] T034 [US8] Update list_tasks display to show priority and tags clearly

**Checkpoint**: All features should now be accessible through the CLI

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T035 [P] Add error handling placeholders for invalid operations per requirements
- [x] T036 [P] Verify all code follows PEP8 standards and clean code principles
- [x] T037 [P] Ensure project structure matches constitution with extended files
- [x] T038 [P] Update __init__.py exports for any new classes/functions
- [x] T039 Run quickstart validation to ensure all requirements are met
- [x] T040 Test backward compatibility with Basic Level functionality

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **CLI Extensions (Phase 8)**: Depends on all user stories being complete
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **CLI Extensions (P2)**: Depends on all user stories (3, 4, 5) being complete

### Within Each User Story

- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, User Stories 1-5 can start in parallel (if team capacity allows)

---

## Parallel Example: User Story 1

```bash
# Launch all implementation tasks for User Story 1:
Task: "Implement set_priority method in src/todo_manager.py with proper signature"
Task: "Add validation to ensure priority is from Priority enum in set_priority method"
Task: "Update add_task method to accept optional priority parameter in src/todo_manager.py"
Task: "Update update_task method to accept optional priority parameter in src/todo_manager.py"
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
7. Add CLI Extensions → Test independently → Deploy/Demo
8. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Then: Developer F: CLI Extensions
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