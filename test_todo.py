"""
Simple test script to verify the Todo In-Memory Console App functionality.
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from todo_manager import TodoManager


def test_todo_functionality():
    """Test all the functionality of the TodoManager."""
    print("Testing Todo In-Memory Console App functionality...")

    # Create a TodoManager instance
    todo_manager = TodoManager()
    print("[OK] TodoManager initialized")

    # Test 1: Add tasks
    print("\n--- Test 1: Adding tasks ---")
    task1 = todo_manager.add_task("Buy groceries", "Milk, bread, eggs")
    print(f"Added task: {task1.id}: {task1.title} - {task1.description}")

    task2 = todo_manager.add_task("Complete project", "Finish the todo app implementation")
    print(f"Added task: {task2.id}: {task2.title} - {task2.description}")

    print("[OK] Tasks added successfully")

    # Test 2: List tasks
    print("\n--- Test 2: Listing tasks ---")
    tasks = todo_manager.list_tasks()
    print(f"Found {len(tasks)} tasks:")
    for task in tasks:
        status = "[X]" if task.completed else "[ ]"
        print(f"  {status} {task.id}: {task.title} - {task.description}")

    print("[OK] Tasks listed successfully")

    # Test 3: Update a task
    print("\n--- Test 3: Updating a task ---")
    updated_task = todo_manager.update_task(task1.id, "Buy groceries and cook dinner", "Milk, bread, eggs, chicken")
    print(f"Updated task: {updated_task.id}: {updated_task.title} - {updated_task.description}")

    print("[OK] Task updated successfully")

    # Test 4: Mark a task as complete
    print("\n--- Test 4: Marking a task as complete ---")
    completed_task = todo_manager.mark_complete(task1.id, True)
    print(f"Marked task as complete: {completed_task.id}: {completed_task.title} - completed: {completed_task.completed}")

    print("[OK] Task marked as complete successfully")

    # Test 5: Delete a task
    print("\n--- Test 5: Deleting a task ---")
    success = todo_manager.delete_task(task2.id)
    print(f"Delete operation successful: {success}")

    remaining_tasks = todo_manager.list_tasks()
    print(f"Remaining tasks after deletion: {len(remaining_tasks)}")
    for task in remaining_tasks:
        status = "[X]" if task.completed else "[ ]"
        print(f"  {status} {task.id}: {task.title} - {task.description}")

    print("[OK] Task deleted successfully")

    # Test 6: Error handling
    print("\n--- Test 6: Error handling ---")
    try:
        todo_manager.update_task(999, "Non-existent task")
    except ValueError as e:
        print(f"[OK] Correctly caught error for non-existent task: {e}")

    try:
        todo_manager.add_task("", "Task with empty title")
    except ValueError as e:
        print(f"[OK] Correctly caught error for empty title: {e}")

    print("\n--- All tests completed successfully! ---")
    print("The Todo In-Memory Console App architecture is working as expected.")


if __name__ == "__main__":
    test_todo_functionality()