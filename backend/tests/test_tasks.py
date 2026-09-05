import pytest

@pytest.fixture
def auth_headers(client):
    email = "taskuser@example.com"
    password = "password123"
    client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": password, "full_name": "Task User"},
    )
    login_resp = client.post(
        "/api/v1/auth/login/json",
        json={"email": email, "password": password}
    )
    token = login_resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

def test_async_task_endpoints_unauthorized(client):
    resp = client.get("/api/v1/tasks/active")
    assert resp.status_code == 401

    resp2 = client.post("/api/v1/tokens/analyze-async", json={"address": "0x71C7656EC7ab88b098defB751B7401B5f6d8976F"})
    assert resp2.status_code == 401

def test_token_analyze_async_flow(client, auth_headers):
    # 1. Submit async token audit
    address = "0x71C7656EC7ab88b098defB751B7401B5f6d8976F"
    submit_resp = client.post(
        "/api/v1/tokens/analyze-async",
        json={"address": address},
        headers=auth_headers
    )
    assert submit_resp.status_code == 202
    data = submit_resp.json()
    assert "task_id" in data
    assert data["status"] == "PENDING"
    assert data["task_type"] == "token_audit"
    assert data["target_address"] == address
    task_id = data["task_id"]

    # 2. Poll task status
    status_resp = client.get(f"/api/v1/tasks/{task_id}/status", headers=auth_headers)
    assert status_resp.status_code == 200
    status_data = status_resp.json()
    assert status_data["task_id"] == task_id
    assert status_data["task_type"] == "token_audit"
    assert status_data["status"] in ["PENDING", "PROCESSING", "SUCCESS"]

    # 3. Retrieve user active tasks
    active_resp = client.get("/api/v1/tasks/active", headers=auth_headers)
    assert active_resp.status_code == 200
    active_data = active_resp.json()
    assert active_data["total_count"] >= 1
    task_ids = [t["task_id"] for t in active_data["items"]]
    assert task_id in task_ids

def test_wallet_analyze_async_flow(client, auth_headers):
    # 1. Submit async wallet audit
    address = "0x71C7656EC7ab88b098defB751B7401B5f6d8976F"
    submit_resp = client.post(
        "/api/v1/wallets/analyze-async",
        json={"address": address},
        headers=auth_headers
    )
    assert submit_resp.status_code == 202
    data = submit_resp.json()
    assert "task_id" in data
    assert data["status"] == "PENDING"
    assert data["task_type"] == "wallet_audit"
    task_id = data["task_id"]

    # 2. Poll status
    status_resp = client.get(f"/api/v1/tasks/{task_id}/status", headers=auth_headers)
    assert status_resp.status_code == 200
    status_data = status_resp.json()
    assert status_data["task_id"] == task_id
    assert status_data["task_type"] == "wallet_audit"

def test_task_not_found(client, auth_headers):
    resp = client.get("/api/v1/tasks/task_nonexistent/status", headers=auth_headers)
    assert resp.status_code == 404
