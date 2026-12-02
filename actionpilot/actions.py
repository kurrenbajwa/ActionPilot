from pathlib import Path
from . import db

WORKSPACE = Path(__file__).resolve().parent.parent / "workspace"
WORKSPACE.mkdir(exist_ok=True)

def safe_path(filename):
    name = Path(str(filename)).name
    if not name or name in {".", ".."}:
        raise ValueError("Please provide a valid filename.")
    path = (WORKSPACE / name).resolve()
    if WORKSPACE.resolve() not in path.parents:
        raise ValueError("That file path is outside the permitted workspace.")
    return path

def execute_action(action, args):
    args = args or {}
    if action == "create_task":
        title = str(args.get("title","")).strip()
        if not title: return "I need a task title before I can create it."
        priority = args.get("priority","medium")
        if priority not in {"low","medium","high"}: priority = "medium"
        task_id = db.create_task(title, str(args.get("description","")), priority)
        return f"Created task **#{task_id}: {title}** with {priority} priority."
    if action == "list_tasks":
        tasks = db.get_tasks()
        if not tasks: return "You don't have any tasks yet."
        return "\n".join([f"- **#{t['id']} {t['title']}** — {t['status']} ({t['priority']})" for t in tasks])
    if action == "complete_task":
        task_id = int(args.get("task_id",0))
        if not db.update_task(task_id, status="completed"): return f"I couldn't find task #{task_id}."
        return f"Marked task **#{task_id}** as completed."
    if action == "update_task":
        task_id = int(args.get("task_id",0))
        if not db.update_task(task_id, title=args.get("title"), description=args.get("description"), priority=args.get("priority")):
            return f"I couldn't find task #{task_id}."
        return f"Updated task **#{task_id}**."
    if action == "delete_task":
        task_id = int(args.get("task_id",0))
        if not db.delete_task(task_id): return f"I couldn't find task #{task_id}."
        return f"Deleted task **#{task_id}**."
    if action == "create_note":
        filename = str(args.get("filename","note.md"))
        if not filename.endswith(".md"): filename += ".md"
        path = safe_path(filename)
        content = str(args.get("content",""))
        path.write_text(content, encoding="utf-8")
        db.log("create_note", f"Saved {path.name}")
        return f"Saved your note as **{path.name}** in the ActionPilot workspace."
    if action == "list_files":
        names = sorted(p.name for p in WORKSPACE.iterdir() if p.is_file())
        return "Workspace files:\n" + ("\n".join(f"- {n}" for n in names) if names else "No files yet.")
    if action == "read_file":
        path = safe_path(args.get("filename",""))
        if not path.exists() or not path.is_file(): return f"I couldn't find **{path.name}**."
        if path.stat().st_size > 100_000: return "That file is too large to display (limit: 100 KB)."
        db.log("read_file", f"Read {path.name}")
        return f"Contents of **{path.name}**:\n\n{path.read_text(encoding='utf-8')}"
    return "I couldn't match that request to a supported action."
