"""Unit tests — Pydantic schemas validation."""
from schemas.schemas import TodoCreate, TodoUpdate, TodoOut


def test_todo_create_defaults():
    todo = TodoCreate(title="Buy milk")
    assert todo.title == "Buy milk"
    assert todo.description is None
    assert todo.status == "pending"


def test_todo_create_full():
    todo = TodoCreate(title="Buy milk", description="2% fat", status="done")
    assert todo.description == "2% fat"
    assert todo.status == "done"


def test_todo_update_all_optional():
    todo = TodoUpdate()
    assert todo.title is None
    assert todo.description is None
    assert todo.status is None


def test_todo_update_partial():
    todo = TodoUpdate(status="done")
    assert todo.status == "done"
    assert todo.title is None


def test_todo_out_has_id():
    todo = TodoOut(id=1, title="Buy milk", description=None, status="pending")
    assert todo.id == 1
