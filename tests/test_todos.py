"""Integration tests — CRUD endpoints via TestClient."""


def test_root(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


# ── CREATE ────────────────────────────────────────────────────────────────────

def test_create_todo(client):
    response = client.post("/todos/", json={"title": "Buy milk"})
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Buy milk"
    assert data["status"] == "pending"
    assert "id" in data


def test_create_todo_with_all_fields(client):
    payload = {"title": "Read book", "description": "Chapter 1", "status": "done"}
    response = client.post("/todos/", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["description"] == "Chapter 1"
    assert data["status"] == "done"


# ── READ LIST ─────────────────────────────────────────────────────────────────

def test_read_todos_empty(client):
    response = client.get("/todos/")
    assert response.status_code == 200
    assert response.json() == []


def test_read_todos_returns_created(client):
    client.post("/todos/", json={"title": "Task A"})
    client.post("/todos/", json={"title": "Task B"})
    response = client.get("/todos/")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_read_todos_pagination(client):
    for i in range(5):
        client.post("/todos/", json={"title": f"Task {i}"})
    response = client.get("/todos/?skip=2&limit=2")
    assert response.status_code == 200
    assert len(response.json()) == 2


# ── READ ONE ──────────────────────────────────────────────────────────────────

def test_read_todo_by_id(client):
    created = client.post("/todos/", json={"title": "Buy milk"}).json()
    response = client.get(f"/todos/{created['id']}")
    assert response.status_code == 200
    assert response.json()["title"] == "Buy milk"


def test_read_todo_not_found(client):
    response = client.get("/todos/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Todo not found"


# ── UPDATE ────────────────────────────────────────────────────────────────────

def test_update_todo(client):
    created = client.post("/todos/", json={"title": "Old title"}).json()
    response = client.put(f"/todos/{created['id']}", json={"title": "New title", "status": "done"})
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "New title"
    assert data["status"] == "done"


def test_update_todo_partial(client):
    created = client.post("/todos/", json={"title": "Task", "status": "pending"}).json()
    response = client.put(f"/todos/{created['id']}", json={"status": "done"})
    assert response.status_code == 200
    assert response.json()["status"] == "done"
    assert response.json()["title"] == "Task"


def test_update_todo_not_found(client):
    response = client.put("/todos/999", json={"title": "X"})
    assert response.status_code == 404


# ── DELETE ────────────────────────────────────────────────────────────────────

def test_delete_todo(client):
    created = client.post("/todos/", json={"title": "To delete"}).json()
    response = client.delete(f"/todos/{created['id']}")
    assert response.status_code == 200
    assert response.json()["detail"] == "Todo deleted"


def test_delete_todo_not_found(client):
    response = client.delete("/todos/999")
    assert response.status_code == 404


def test_delete_todo_then_not_found(client):
    created = client.post("/todos/", json={"title": "To delete"}).json()
    client.delete(f"/todos/{created['id']}")
    response = client.get(f"/todos/{created['id']}")
    assert response.status_code == 404
