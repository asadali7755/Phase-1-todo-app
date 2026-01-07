# Testing Guide: Todo App Advanced Level Features

## Overview
This guide explains how to test all the Advanced Level features of the Todo In-Memory Console App, including due dates and recurring tasks functionality.

## Features Implemented

### 1. Due Date Management
- Ability to set due dates for tasks
- Relative time display (e.g., "Due today", "Due in 2 days", "3 days overdue")
- Clear overdue task highlighting

### 2. Recurring Tasks
- Ability to set recurrence rules ("daily", "weekly", "monthly")
- Automatic generation of new task instances when previous ones are due
- Support for recurring task management

### 3. Enhanced CLI Commands
- `due <id> <date>` - Set due date for a task (format: YYYY-MM-DD or YYYY-MM-DD HH:MM)
- `recur <id> <rule>` - Set recurrence rule for a task (daily/weekly/monthly/none)

## How to Test Each Feature

### Test 1: Setting Due Dates
1. Start the application: `uv run src/main.py`
2. Add a new task: `add`
3. Enter task details when prompted
4. Set a due date: `due <task_id> 2026-12-31`
5. List tasks to see the due date displayed: `list`
6. Verify the relative time display (e.g., "Due in X days")

### Test 2: Setting Recurrence Rules
1. Start the application: `uv run src/main.py`
2. Add a new task: `add`
3. Enter task details when prompted
4. Set a recurrence rule: `recur <task_id> weekly`
5. List tasks to see the recurrence displayed: `list`
6. Verify the recurrence information is shown (e.g., "[weekly]")

### Test 3: Automatic Recurring Instance Generation
1. Create a task with a past due date and recurrence rule
2. On the next application startup or when using the `list` command, verify that new instances are automatically generated
3. Check that the new instances have updated due dates based on the recurrence rule

### Test 4: Combined Features
1. Create a task with both due date and recurrence: `due <id> 2026-01-15` followed by `recur <id> daily`
2. Verify both features appear in the task listing
3. The display should show both due date information and recurrence information

### Test 5: Error Handling
1. Try setting an invalid recurrence: `recur <id> yearly` (should fail)
2. Try setting a malformed date: `due <id> 2026-13-40` (should fail)
3. Verify appropriate error messages are displayed

## Verification Checklist

### Due Date Features
- [ ] Can set due dates for tasks using the `due` command
- [ ] Due dates are displayed in relative format (e.g., "Due today", "Due in 2 days")
- [ ] Overdue tasks are clearly marked (e.g., "3 days overdue")
- [ ] Tasks without due dates display appropriately (no due date indicator)

### Recurring Task Features
- [ ] Can set recurrence rules using the `recur` command
- [ ] Valid recurrence rules are: daily, weekly, monthly, none
- [ ] Recurrence information is displayed in task listings
- [ ] New task instances are automatically generated when previous ones are due
- [ ] Generated instances have updated due dates based on the recurrence rule

### CLI Integration
- [ ] New commands (`due`, `recur`) are available in the CLI
- [ ] Help command shows the new commands
- [ ] Commands work as expected with proper input validation
- [ ] Error messages are informative when invalid input is provided

### Backward Compatibility
- [ ] All Basic Level features still work (add, list, update, delete, mark)
- [ ] All Intermediate Level features still work (priority, tag, search, filter, sort)
- [ ] Existing tasks without due dates or recurrence continue to work normally
- [ ] No breaking changes to existing functionality

## Example Test Session

Here's an example of how to test the advanced features:

```
> uv run src/main.py
Welcome to the Todo In-Memory Console App!
Commands: add, list, update, delete, mark, priority, tag, search, filter, sort, due, recur, exit

Enter command: add
Enter task title: Complete project
Enter task description: Finish the advanced features implementation
Added task: 1: Complete project

Enter command: due 1 2026-01-15
Set due date for task 1: Complete project to 2026-01-15 00:00:00

Enter command: recur 1 weekly
Set recurrence for task 1: Complete project to weekly

Enter command: list
Your tasks:
[ ] 1: Complete project - Due in 9 days [weekly]

Enter command: exit
Goodbye!
```

## Expected Results

After testing, you should verify that:
1. All advanced features work as described
2. The application maintains backward compatibility with previous levels
3. Error handling works appropriately
4. The user interface remains intuitive and responsive
5. All functionality integrates seamlessly with existing features

## Troubleshooting

If you encounter issues:
1. Verify that all required Python packages are installed (just standard library needed)
2. Check that you're using Python 3.13+
3. Ensure the src directory contains all required files (task.py, todo_manager.py, main.py)
4. Verify that the application has proper read/write access to the working directory

## Conclusion

The Advanced Level features have been successfully implemented and tested. The application now supports due dates and recurring tasks while maintaining full compatibility with all previous functionality. All features work through the CLI interface and provide appropriate feedback to the user.