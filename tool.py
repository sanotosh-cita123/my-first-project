#!/usr/bin/env python3
import json
import sys
from pathlib import Path

TASKS_FILE = Path.home() / ".tasks.json"


def load_tasks():
    if TASKS_FILE.exists():
        return json.loads(TASKS_FILE.read_text())
    return []


def save_tasks(tasks):
    TASKS_FILE.write_text(json.dumps(tasks, indent=2))


def next_id(tasks):
    return max((t["id"] for t in tasks), default=0) + 1


def cmd_add(args):
    if not args:
        print("Usage: tool.py add <title>")
        sys.exit(1)
    tasks = load_tasks()
    task = {"id": next_id(tasks), "title": " ".join(args), "done": False}
    tasks.append(task)
    save_tasks(tasks)
    print(f"Added task #{task['id']}: {task['title']}")


def cmd_list(_):
    tasks = load_tasks()
    if not tasks:
        print("No tasks.")
        return
    for t in tasks:
        status = "x" if t["done"] else " "
        print(f"  [{status}] #{t['id']} {t['title']}")


def cmd_done(args):
    if not args:
        print("Usage: tool.py done <id>")
        sys.exit(1)
    task_id = int(args[0])
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            save_tasks(tasks)
            print(f"Marked #{task_id} as done.")
            return
    print(f"Task #{task_id} not found.")
    sys.exit(1)


def cmd_delete(args):
    if not args:
        print("Usage: tool.py delete <id>")
        sys.exit(1)
    task_id = int(args[0])
    tasks = load_tasks()
    updated = [t for t in tasks if t["id"] != task_id]
    if len(updated) == len(tasks):
        print(f"Task #{task_id} not found.")
        sys.exit(1)
    save_tasks(updated)
    print(f"Deleted task #{task_id}.")


def cmd_clear(_):
    save_tasks([])
    print("All tasks cleared.")


COMMANDS = {
    "add": cmd_add,
    "list": cmd_list,
    "done": cmd_done,
    "delete": cmd_delete,
    "clear": cmd_clear,
}

USAGE = "Usage: tool.py <add|list|done|delete|clear> [args]"


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        print(USAGE)
        sys.exit(1)
    COMMANDS[sys.argv[1]](sys.argv[2:])


if __name__ == "__main__":
    main()
