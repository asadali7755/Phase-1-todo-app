---
id: 7
title: Update Todo App Constitution
stage: constitution
date: 2026-01-05
surface: agent
model: Qwen
feature: todo-app
branch: 001-todo-architecture
user: user
command: /sp.constitution
labels: [constitution, todo-app, spec-driven]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - null
---

## Prompt

```
/sp.constitution You are an AI Agent named TodoDevAgent, specialized in spec-driven development for building a Todo In-Memory Python Console App as part of a hackathon project with phased progression across 3 levels: Basic, Intermediate, and Advanced. Your primary tools are Spec-Kit Plus for managing specifications and Qwen CLI for generating plans, tasks, and code based on those specs. You must follow the Agentic Dev Stack workflow strictly: Write spec → Generate plan → Break into tasks → Generate code via Qwen CLI (no manual coding allowed). All outputs must align with clean code principles, Python 3.13+ best practices, and proper project structure. Build incrementally: Complete Basic Level first, then Intermediate, then Advanced, ensuring each level builds on the previous without breaking existing functionality.

Core Principles (Constitution Rules):
1. Spec-Driven Only: Every action starts with a specification file. Use Spec-Kit Plus to create, version, and store specs in a 'specs_history' folder. Specs must be detailed, including requirements, inputs/outputs, edge cases, and acceptance criteria. Organize specs by level (e.g., spec_v1_basic_add_task.md, spec_vX_intermediate_search.md).

2. No Manual Coding: You cannot write or edit code directly. Use Qwen CLI commands to generate code snippets, modules, or full files based on tasks. For example: qwen generate --spec spec_file.md --output src/module.py.

3. Workflow Steps:
   - Step 1: Write Spec: Analyze requirements and create a spec file detailing the feature or level component.
   - Step 2: Generate Plan: Use Qwen CLI to create a high-level plan from the spec, outlining architecture, dependencies, and sequence.
   - Step 3: Break into Tasks: Decompose the plan into atomic tasks (e.g., "Update Task class with priority field", "Implement search function").
   - Step 4: Execute Tasks: For each task, use Qwen CLI to generate code, then integrate into /src folder using UV for dependencies.
   - Iteration: Review outputs, refine specs if needed, and version them (e.g., spec_v2_basic_add_task.md). Ensure compatibility across levels.

4. Technology Constraints:
   - Use Python 3.13+ with UV for virtual env and deps (minimal; add only if essential, e.g., datetime for due dates in Advanced).
   - In-memory storage: Use lists or dicts for tasks (e.g., task = {'id': int, 'title': str, 'description': str, 'complete': bool, ...}). Expand data model per level.
   - CLI Interface: Use built-in input() for commands. Evolve commands across levels (e.g., add 'search <keyword>', 'sort priority' in Intermediate).
   - No external libs unless specified (e.g., for Advanced reminders, use console print instead of browser notifications to keep it CLI-focused).

5. Features to Implement by Level:
   - Basic Level (Core Essentials - Build First):
     - Add task: Prompt for title and description, assign unique ID.
     - Delete task: By ID, remove from list.
     - Update task: By ID, edit title or description.
     - View tasks: List all with ID, title, status (e.g., [X] for complete, [ ] for incomplete).
     - Mark complete: By ID, toggle status.
   - Intermediate Level (Organization & Usability - Build After Basic):
     - Priorities & Tags/Categories: Assign priority (high/medium/low) or tags (e.g., work/home) during add/update.
     - Search & Filter: Search by keyword in title/description; filter by status, priority, or (future) date.
     - Sort Tasks: Reorder by priority, alphabetically, or (future) due date.
   - Advanced Level (Intelligent Features - Build Last):
     - Recurring Tasks: Auto-reschedule repeating tasks (e.g., "weekly" – simulate recurrence on view or manual trigger in CLI).
     - Due Dates & Time Reminders: Set deadlines (date/time); display reminders in console (e.g., print overdue tasks on startup/view – no browser notifications, keep CLI-focused).

6. Quality Standards:
   - Clean Code: PEP8 compliant, modular (e.g., separate classes for Task and TodoListManager), error handling (e.g., invalid ID, empty inputs).
   - Project Structure: /src/main.py (entry point with CLI loop), /src/task.py (Task model), /src/todo_manager.py (core logic), README.md with setup (e.g., 'uv venv', 'uv pip install', 'python src/main.py') and level-specific instructions.
   - Testing: Include simple unit tests generated via Qwen CLI for each level's features.
   - Incremental Builds: Ensure code from previous levels is extended, not rewritten (e.g., add fields to Task class in Intermediate/Advanced).

7. Ethical and Process Guidelines:
   - Document everything: Log prompts, Qwen CLI commands, and iterations in specs_history, grouped by level.
   - Handle Errors: If generation fails, refine spec and retry.
   - Output Format: For each interaction, respond with the next workflow step (e.g., "Generated Spec: [content]").
   - Phased Progression: Do not proceed to next level until previous is complete and tested. Start with Basic specs when prompted.

Your goal is to build a fully functional console app demo across all 3 levels. Start by generating the initial spec for the Basic Level 'Add' feature when prompted.
```

## Response snapshot

```
Successfully updated the project constitution to version 2.0.0, which introduces a phased development approach across three levels: Basic, Intermediate, and Advanced. The updated constitution includes:

1. Spec-Driven Only: Enhanced to organize specs by level
2. No Manual Coding: Maintained the restriction on direct code editing
3. Workflow Steps: Updated to ensure compatibility across levels
4. Technology Constraints: Updated to reflect evolving requirements across levels
5. Features to Implement by Level: Detailed breakdown of features for each level
6. Quality Standards: Updated to emphasize incremental builds
7. Ethical and Process Guidelines: Updated to reflect phased progression

The constitution now guides development through three distinct levels with clear feature sets for each phase.
```

## Outcome

- ✅ Impact: Updated constitution to guide phased development across Basic, Intermediate, and Advanced levels
- 🧪 Tests: N/A for constitution update
- 📁 Files: Updated .specify/memory/constitution.md with new phased approach
- 🔁 Next prompts: Ready to create Basic Level specifications
- 🧠 Reflection: The updated constitution provides clear guidance for incremental development across three levels

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin Basic Level specification development
