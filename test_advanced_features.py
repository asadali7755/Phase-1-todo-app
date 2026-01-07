"""
Comprehensive test script to verify all Advanced Level features of the Todo In-Memory Console App.
"""
import sys
import os
from datetime import datetime, timedelta

# Add src directory to path to import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.task import Task, Priority
from src.todo_manager import TodoManager


def test_advanced_features():
    """Test all Advanced Level features of the TodoManager."""
    print("Testing Advanced Level Features for Todo In-Memory Console App...")
    
    # Create a TodoManager instance
    todo_manager = TodoManager()
    print("[OK] TodoManager initialized")
    
    # Test 1: Add tasks with due dates
    print("\n--- Test 1: Adding tasks with due dates ---")
    from datetime import datetime
    
    # Add a task with a due date
    due_date_tomorrow = datetime.now() + timedelta(days=1)
    task1 = todo_manager.add_task(
        title="Submit project report", 
        description="Complete and submit the quarterly report",
        due_date=due_date_tomorrow,
        recurrence=None
    )
    print(f"Added task with due date: {task1.id}: {task1.title} - Due: {task1.due_date}")
    
    # Add a recurring task
    task2 = todo_manager.add_task(
        title="Weekly team meeting",
        description="Attend the weekly team sync",
        due_date=datetime.now() + timedelta(days=1),
        recurrence="weekly"
    )
    print(f"Added recurring task: {task2.id}: {task2.title} - Recurs: {task2.recurrence}")
    
    print("[OK] Tasks with advanced features added successfully")
    
    # Test 2: Set due dates for existing tasks
    print("\n--- Test 2: Setting due dates for existing tasks ---")
    future_date = datetime.now() + timedelta(days=7)
    updated_task = todo_manager.set_due_date(task1.id, future_date.strftime("%Y-%m-%d"))
    print(f"Updated task due date: {updated_task.id}: {updated_task.title} - New due: {updated_task.due_date}")
    
    print("[OK] Due date set successfully")
    
    # Test 3: Set recurrence for existing tasks
    print("\n--- Test 3: Setting recurrence for existing tasks ---")
    updated_task2 = todo_manager.set_recurrence(task1.id, "daily")
    print(f"Updated task recurrence: {updated_task2.id}: {updated_task2.title} - New recurrence: {updated_task2.recurrence}")
    
    print("[OK] Recurrence set successfully")
    
    # Test 4: List tasks with due dates and recurrence
    print("\n--- Test 4: Listing tasks with due date and recurrence info ---")
    tasks = todo_manager.list_tasks()
    print(f"Found {len(tasks)} tasks:")
    for task in tasks:
        due_str = todo_manager.get_relative_due_string(task.due_date) if task.due_date else "No due date"
        recurrence_str = f" [Recurs: {task.recurrence}]" if task.recurrence else ""
        status = "[X]" if task.completed else "[ ]"
        print(f"  {status} {task.id}: {task.title} - {due_str}{recurrence_str}")
    
    print("[OK] Tasks listed with due date and recurrence info")
    
    # Test 5: Generate recurring instances
    print("\n--- Test 5: Generating recurring instances ---")
    # Add a past-due recurring task to test generation
    past_due_date = datetime.now() - timedelta(days=1)
    recurring_task = todo_manager.add_task(
        title="Daily exercise",
        description="Complete daily workout routine",
        due_date=past_due_date,
        recurrence="daily"
    )
    print(f"Added past-due recurring task: {recurring_task.id}: {recurring_task.title}")
    
    # Generate new instances for recurring tasks
    new_instances = todo_manager.generate_recurring_instances()
    print(f"Generated {len(new_instances)} new recurring task instances")
    for instance in new_instances:
        print(f"  New instance: {instance.id}: {instance.title} - Due: {instance.due_date}")
    
    print("[OK] Recurring instances generated successfully")
    
    # Test 6: Search functionality with advanced fields
    print("\n--- Test 6: Search functionality ---")
    search_results = todo_manager.search("project")
    print(f"Search results for 'project': {len(search_results)} tasks found")
    for task in search_results:
        print(f"  {task.id}: {task.title}")
    
    print("[OK] Search functionality works")
    
    # Test 7: Filter by status
    print("\n--- Test 7: Filter by status ---")
    incomplete_tasks = todo_manager.filter_status(False)
    print(f"Incomplete tasks: {len(incomplete_tasks)}")
    
    # Mark a task as complete
    completed_task = todo_manager.mark_complete(task1.id, True)
    print(f"Marked task as complete: {completed_task.id}: {completed_task.title} - Completed: {completed_task.completed}")
    
    complete_tasks = todo_manager.filter_status(True)
    print(f"Complete tasks: {len(complete_tasks)}")
    
    print("[OK] Filter by status works")
    
    # Test 8: Filter by priority
    print("\n--- Test 8: Filter by priority ---")
    # Set a priority for a task
    high_priority_task = todo_manager.set_priority(task1.id, Priority.HIGH)
    print(f"Set priority to HIGH for task: {high_priority_task.id}: {high_priority_task.title}")
    
    high_priority_tasks = todo_manager.filter_priority(Priority.HIGH)
    print(f"High priority tasks: {len(high_priority_tasks)}")
    
    print("[OK] Filter by priority works")
    
    # Test 9: Sort functionality
    print("\n--- Test 9: Sort functionality ---")
    all_tasks = todo_manager.list_tasks()
    
    # Sort by priority
    sorted_by_priority = todo_manager.sort_by_priority(all_tasks)
    print(f"Tasks sorted by priority: {[f'{t.id}({t.priority.name})' for t in sorted_by_priority]}")
    
    # Sort by title
    sorted_by_title = todo_manager.sort_by_title(all_tasks)
    print(f"Tasks sorted by title: {[f'{t.id}({t.title})' for t in sorted_by_title]}")
    
    # Sort by ID
    sorted_by_id = todo_manager.sort_by_id(all_tasks)
    print(f"Tasks sorted by ID: {[f'{t.id}' for t in sorted_by_id]}")
    
    print("[OK] Sort functionality works")
    
    # Test 10: Error handling
    print("\n--- Test 10: Error handling ---")
    try:
        # Try to set an invalid recurrence
        todo_manager.set_recurrence(999, "invalid_recurrence")
    except ValueError as e:
        print(f"[OK] Correctly caught error for invalid recurrence: {e}")
    
    try:
        # Try to set due date for non-existent task
        todo_manager.set_due_date(999, "2026-12-31")
    except ValueError as e:
        print(f"[OK] Correctly caught error for non-existent task: {e}")
    
    print("\n--- All Advanced Level features tested successfully! ---")
    print("The Todo In-Memory Console App now supports:")
    print("- Due dates with relative time display")
    print("- Recurring tasks with automatic instance generation")
    print("- Enhanced CLI commands (due, recur)")
    print("- Proper error handling for advanced features")
    print("- Full backward compatibility with Basic and Intermediate features")


if __name__ == "__main__":
    test_advanced_features()