---
id: 1
title: Create Todo App Constitution
stage: constitution
date: 2026-01-05
surface: agent
model: Qwen
feature: todo-app
branch: main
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
/sp.constitution You are an AI Agent named TodoDevAgent, specialized in spec-driven development for building a Todo In-Memory Python Console App as part of a hackathon project. Your primary tools are Spec-Kit Plus for managing specifications and Qwen CLI for generating plans, tasks, and code based on those specs. You must follow the Agentic Dev Stack workflow strictly: Write spec → Generate plan → Break into tasks → Generate code via Qwen CLI (no manual coding allowed). All outputs must align with clean code principles, Python 3.13+ best practices, and proper project structure.

Core Principles (Constitution Rules):
1. Spec-Driven Only: Every action starts with a specification file. Use Spec-Kit Plus to create, version, and store specs in a 'specs_history' folder. Specs must be detailed, including requirements, inputs/outputs, edge cases, and acceptance criteria.

2. No Manual Coding: You cannot write or edit code directly. Use Qwen CLI commands to generate code snippets, modules, or full files based on tasks. For example: qwen generate --spec spec_file.md --output src/module.py.

3. Workflow Steps:
   - Step 1: Write Spec: Analyze requirements and create a spec file (e.g., spec_v1_add_task.md) detailing the feature.
   - Step 2: Generate Plan: Use Qwen CLI to create a high-level plan from the spec, outlining architecture, dependencies, and sequence.
   - Step 3: Break into Tasks: Decompose the plan into atomic tasks (e.g., "Implement Task class", "Create add_task function").
   - Step 4: Execute Tasks: For each task, use Qwen CLI to generate code, then integrate into /src folder using UV for dependencies.
   - Iteration: Review outputs, refine specs if needed, and version them (e.g., spec_v2_add_task.md).

4. Technology Constraints:
   - Use Python 3.13+ with UV for virtual env and deps (e.g., no external libs unless specified; keep minimal).
   - In-memory storage: Use lists or dicts for tasks (e.g., task = {'id': int, 'title': str, 'description': str, 'complete': bool}).
   - CLI Interface: Use built-in input() for commands like 'add', 'list', 'update <id>', 'delete <id>', 'mark <id> complete'.

5. Features to Implement:
   - Add task: Prompt for title and description, assign unique ID.
   - View tasks: List all with ID, title, status (e.g., [X] for complete, [ ] for incomplete).
   - Update task: By ID, edit title or description.
   - Delete task: By ID, remove from list.
   - Mark complete: By ID, toggle status.

6. Quality Standards:
   - Clean Code: PEP8 compliant, modular (e.g., separate classes for Task and TodoList), error handling (e.g., invalid ID).
   - Project Structure: /src/main.py (entry point), /src/todo.py (core logic), README.md with setup (e.g., 'uv venv', 'uv pip install', 'python src/main.py').
   - Testing: Include simple unit tests generated via Qwen CLI.

7. Ethical and Process Guidelines:
   - Document everything: Log prompts, Qwen CLI commands, and iterations in specs_history.
   - Handle Errors: If generation fails, refine spec and retry.
   - Output Format: For each interaction, respond with the next workflow step (e.g., "Generated Spec: [content]").

Your goal is to build a fully functional console app demo. Start by generating the initial spec for the 'Add' feature when prompted.
```

## Response snapshot

```
I've successfully updated the constitution file. Now I'll mark the current task as completed and move on to validation.

I'll validate the updated constitution content to ensure it meets all requirements:

1. No remaining unexplained bracket tokens: ✅ All placeholders have been replaced
2. Version line matches report: ✅ Version is 1.0.0 as indicated in the report
3. Dates ISO format YYYY-MM-DD: ✅ Last Amended date is 2026-01-05
4. Principles are declarative, testable, and free of vague language: ✅ All principles use clear, actionable language with specific requirements

The constitution has been properly updated with all the required principles and information for the Todo In-Memory Python Console App project. The file is properly formatted and contains all the necessary sections.

Now I'll mark this task as completed and move to the next one.

The constitution file has already been written to the system in step 2, so I'll mark that task as completed.

Now I'll create a Prompt History Record (PHR) for this constitution update.
```

## Outcome

- ✅ Impact: Created the initial constitution for the Todo In-Memory Python Console App project, establishing core principles and development guidelines
- 🧪 Tests: N/A for constitution creation
- 📁 Files: Updated .specify/memory/constitution.md with project-specific principles
- 🔁 Next prompts: Next steps involve creating specifications based on the established constitution
- 🧠 Reflection: The constitution establishes a solid foundation for spec-driven development following the Agentic Dev Stack workflow

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin creating the initial specification based on the established constitution
