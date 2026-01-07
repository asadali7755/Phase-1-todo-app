"""
Main CLI interface for the Todo In-Memory Console App.

This module provides a command-line interface to interact with the TodoManager
and perform all basic todo operations.
"""
from todo_manager import TodoManager
from task import Task


def print_tasks(tasks):
    """Print all tasks in a formatted way."""
    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        status = "[X]" if task.completed else "[ ]"
        priority_abbr = {
            1: "H",  # High
            2: "M",  # Medium
            3: "L"   # Low
        }.get(task.priority.value, "L")

        # Format due date information
        due_info = ""
        if task.due_date:
            # Create a temporary TodoManager to use the get_relative_due_string method
            temp_manager = TodoManager()
            relative_str = temp_manager.get_relative_due_string(task.due_date)
            if "overdue" in relative_str.lower():
                due_info = f" [OVERDUE {relative_str}]"
            else:
                due_info = f" [{relative_str}]"

        # Format recurrence information
        recurrence_info = f" [{task.recurrence}]" if task.recurrence else ""

        tags_str = f" [{', '.join(task.tags)}]" if task.tags else ""
        print(f"{status} [{priority_abbr}]{due_info}{recurrence_info} {task.id}: {task.title} - {task.description}{tags_str}")


def main():
    """Main function to run the CLI interface."""
    print("Welcome to the Todo In-Memory Console App!")
    print("Commands: add, list, update, delete, mark, priority, tag, search, filter, sort, due, recur, exit")

    todo_manager = TodoManager()

    # Generate recurring tasks on startup
    new_tasks = todo_manager.check_and_generate_recurring()
    if new_tasks:
        print(f"Generated {len(new_tasks)} new recurring task(s)")

    while True:
        command = input("\nEnter command: ").strip().lower()

        if command == "exit":
            print("Goodbye!")
            break
        elif command == "add":
            title = input("Enter task title: ")
            description = input("Enter task description (optional): ")
            try:
                task = todo_manager.add_task(title, description)
                print(f"Added task: {task.id}: {task.title}")
            except ValueError as e:
                print(f"Error: {e}")
        elif command == "list":
            # Generate recurring tasks before listing
            new_tasks = todo_manager.check_and_generate_recurring()
            if new_tasks:
                print(f"Generated {len(new_tasks)} new recurring task(s)")

            tasks = todo_manager.list_tasks()
            print("\nYour tasks:")
            print_tasks(tasks)
        elif command.startswith("update"):
            try:
                parts = command.split(" ", 1)
                if len(parts) == 1:
                    task_id = int(input("Enter task ID to update: "))
                else:
                    task_id = int(parts[1])

                task = todo_manager._find_task_by_id(task_id)
                print(f"Current task: {task.id}: {task.title} - {task.description}")

                new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep): ")
                new_description = input(f"Enter new description (current: '{task.description}', press Enter to keep): ")

                # Only update if user provided new values
                title = new_title if new_title.strip() else None
                description = new_description if new_description.strip() else None

                updated_task = todo_manager.update_task(task_id, title, description)
                print(f"Updated task: {updated_task.id}: {updated_task.title}")
            except ValueError as e:
                print(f"Error: {e}")
        elif command.startswith("delete"):
            try:
                parts = command.split(" ", 1)
                if len(parts) == 1:
                    task_id = int(input("Enter task ID to delete: "))
                else:
                    task_id = int(parts[1])

                success = todo_manager.delete_task(task_id)
                if success:
                    print(f"Deleted task with ID: {task_id}")
                else:
                    print(f"Task with ID {task_id} not found")
            except ValueError as e:
                print(f"Error: {e}")
        elif command.startswith("mark"):
            try:
                parts = command.split(" ", 2)
                if len(parts) < 2:
                    task_id = int(input("Enter task ID to mark: "))
                else:
                    task_id = int(parts[1])

                if len(parts) < 3:
                    status = input("Mark as complete (y/n)? ").lower() in ['y', 'yes', 'true', '1']
                else:
                    status = parts[2].lower() in ['y', 'yes', 'true', '1']

                task = todo_manager.mark_complete(task_id, status)
                status_str = "complete" if task.completed else "incomplete"
                print(f"Task {task.id} marked as {status_str}: {task.title}")
            except ValueError as e:
                print(f"Error: {e}")
        elif command.startswith("priority"):
            try:
                parts = command.split(" ", 2)
                if len(parts) < 3:
                    task_id = int(input("Enter task ID: "))
                    priority_str = input("Enter priority (high/medium/low): ").upper()
                else:
                    task_id = int(parts[1])
                    priority_str = parts[2].upper()

                if priority_str not in ["HIGH", "MEDIUM", "LOW"]:
                    print("Invalid priority. Use: high, medium, or low")
                    continue

                from task import Priority
                priority = Priority[priority_str]
                task = todo_manager.set_priority(task_id, priority)
                print(f"Set priority for task {task.id}: {task.title} to {priority.name}")
            except ValueError as e:
                print(f"Error: {e}")
        elif command.startswith("tag"):
            try:
                parts = command.split(" ", 3)
                if len(parts) < 3:
                    print("Usage: tag <id> <add/remove> <tag>")
                    continue

                task_id = int(parts[1])
                action = parts[2]

                if action == "add":
                    if len(parts) < 4:
                        tag = input("Enter tag to add: ")
                    else:
                        tag = parts[3]
                    task = todo_manager.add_tag(task_id, tag)
                    print(f"Added tag '{tag}' to task {task.id}: {task.title}")
                elif action == "remove":
                    if len(parts) < 4:
                        tag = input("Enter tag to remove: ")
                    else:
                        tag = parts[3]
                    task = todo_manager.remove_tag(task_id, tag)
                    print(f"Removed tag '{tag}' from task {task.id}: {task.title}")
                else:
                    print("Invalid action. Use: add or remove")
            except ValueError as e:
                print(f"Error: {e}")
        elif command.startswith("search"):
            try:
                parts = command.split(" ", 1)
                if len(parts) < 2:
                    keyword = input("Enter keyword to search: ")
                else:
                    keyword = parts[1]

                tasks = todo_manager.search(keyword)
                if tasks:
                    print(f"\nSearch results for '{keyword}':")
                    print_tasks(tasks)
                else:
                    print(f"No tasks found containing '{keyword}'")
            except ValueError as e:
                print(f"Error: {e}")
        elif command.startswith("filter"):
            try:
                parts = command.split(" ", 2)
                if len(parts) < 2:
                    filter_type = input("Enter filter type (status/priority/tag): ")
                else:
                    filter_type = parts[1]

                if filter_type == "status":
                    if len(parts) < 3:
                        status_str = input("Enter status (complete/incomplete): ").lower()
                    else:
                        status_str = parts[2].lower()
                    completed = status_str in ["complete", "true", "yes", "1"]
                    tasks = todo_manager.filter_status(completed)
                elif filter_type == "priority":
                    if len(parts) < 3:
                        priority_str = input("Enter priority (high/medium/low): ").upper()
                    else:
                        priority_str = parts[2].upper()
                    from task import Priority
                    priority = Priority[priority_str]
                    tasks = todo_manager.filter_priority(priority)
                elif filter_type == "tag":
                    if len(parts) < 3:
                        tag = input("Enter tag to filter by: ")
                    else:
                        tag = parts[2]
                    tasks = todo_manager.filter_tag(tag)
                else:
                    print("Invalid filter type. Use: status, priority, or tag")
                    continue

                print(f"\nFiltered tasks:")
                print_tasks(tasks)
            except ValueError as e:
                print(f"Error: {e}")
        elif command.startswith("sort"):
            try:
                parts = command.split(" ", 1)
                if len(parts) < 2:
                    sort_type = input("Enter sort type (priority/title/id): ").lower()
                else:
                    sort_type = parts[1].lower()

                tasks = todo_manager.list_tasks()

                if sort_type == "priority":
                    sorted_tasks = todo_manager.sort_by_priority(tasks)
                elif sort_type == "title":
                    sorted_tasks = todo_manager.sort_by_title(tasks)
                elif sort_type == "id":
                    sorted_tasks = todo_manager.sort_by_id(tasks)
                else:
                    print("Invalid sort type. Use: priority, title, or id")
                    continue

                print(f"\nSorted tasks by {sort_type}:")
                print_tasks(sorted_tasks)
            except ValueError as e:
                print(f"Error: {e}")
        elif command.startswith("due"):
            try:
                parts = command.split(" ", 2)
                if len(parts) < 2:
                    task_id = int(input("Enter task ID: "))
                    due_date_str = input("Enter due date (YYYY-MM-DD or YYYY-MM-DD HH:MM) or 'none': ")
                else:
                    task_id = int(parts[1])
                    due_date_str = parts[2] if len(parts) > 2 else input("Enter due date (YYYY-MM-DD or YYYY-MM-DD HH:MM) or 'none': ")

                if due_date_str.lower() == "none":
                    due_date_str = None

                task = todo_manager.set_due_date(task_id, due_date_str)
                due_display = task.due_date.strftime("%Y-%m-%d %H:%M") if task.due_date else "None"
                print(f"Set due date for task {task.id}: {task.title} to {due_display}")
            except ValueError as e:
                print(f"Error: {e}")
        elif command.startswith("recur"):
            try:
                parts = command.split(" ", 2)
                if len(parts) < 2:
                    task_id = int(input("Enter task ID: "))
                    recurrence_rule = input("Enter recurrence rule (daily/weekly/monthly/none): ").lower()
                else:
                    task_id = int(parts[1])
                    recurrence_rule = parts[2].lower() if len(parts) > 2 else input("Enter recurrence rule (daily/weekly/monthly/none): ").lower()

                if recurrence_rule == "none":
                    recurrence_rule = None

                if recurrence_rule and recurrence_rule not in ["daily", "weekly", "monthly", None]:
                    print("Invalid recurrence rule. Use: daily, weekly, monthly, or none")
                    continue

                task = todo_manager.set_recurrence(task_id, recurrence_rule)
                recurrence_display = task.recurrence if task.recurrence else "None"
                print(f"Set recurrence for task {task.id}: {task.title} to {recurrence_display}")
            except ValueError as e:
                print(f"Error: {e}")
        else:
            print("Unknown command. Available commands: add, list, update, delete, mark, priority, tag, search, filter, sort, due, recur, exit")


if __name__ == "__main__":
    main()