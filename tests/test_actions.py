import tempfile
from pathlib import Path
from actionpilot import db
from actionpilot.actions import execute_action

def setup_function():
    db.DB_PATH = Path(tempfile.gettempdir()) / "actionpilot_test.db"
    if db.DB_PATH.exists(): db.DB_PATH.unlink()
    db.init_db()

def test_create_and_list_task():
    msg = execute_action("create_task", {"title":"Study networking","priority":"high"})
    assert "Created task" in msg
    assert "Study networking" in execute_action("list_tasks", {})

def test_complete_task():
    db.create_task("Finish assignment")
    assert "completed" in execute_action("complete_task", {"task_id":1})
    assert db.get_task(1)["status"] == "completed"

def test_update_task():
    db.create_task("Old title")
    assert "Updated" in execute_action("update_task", {"task_id":1,"title":"New title"})
    assert db.get_task(1)["title"] == "New title"

def test_delete_task():
    db.create_task("Temporary")
    assert "Deleted" in execute_action("delete_task", {"task_id":1})
    assert db.get_task(1) is None

def test_note_and_read():
    assert "Saved" in execute_action("create_note", {"filename":"test-note","content":"Hello"})
    assert "Hello" in execute_action("read_file", {"filename":"test-note.md"})

def test_unknown_action():
    assert "supported action" in execute_action("not_real", {})
