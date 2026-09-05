import pytest

@pytest.fixture
def auth_headers(client):
    email = "alertuser@example.com"
    password = "password123"
    client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": password, "full_name": "Alert User"},
    )
    login_resp = client.post(
        "/api/v1/auth/login/json",
        json={"email": email, "password": password}
    )
    token = login_resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

def test_get_alerts_unauthorized(client):
    resp = client.get("/api/v1/alerts")
    assert resp.status_code == 401

def test_get_alerts_empty(client, auth_headers):
    resp = client.get("/api/v1/alerts", headers=auth_headers)
    assert resp.status_code == 200
    data = resp.json()
    assert data["unread_count"] == 0
    assert data["total_count"] == 0
    assert data["items"] == []

def test_scan_and_alert_flow(client, auth_headers):
    # 1. Add a favorite token to watchlist
    fav_resp = client.post(
        "/api/v1/search/favorites",
        json={
            "coin_id": "0x71C7656EC7ab88b098defB751B7401B5f6d8976F",
            "name": "Audit Sample Token",
            "symbol": "AST",
            "logo_url": "https://example.com/logo.png"
        },
        headers=auth_headers
    )
    assert fav_resp.status_code == 200

    # 2. Trigger scan
    scan_resp = client.post("/api/v1/alerts/scan", headers=auth_headers)
    assert scan_resp.status_code == 200
    scan_data = scan_resp.json()
    assert scan_data["scanned_count"] >= 1

    # 3. Retrieve alerts
    alerts_resp = client.get("/api/v1/alerts", headers=auth_headers)
    assert alerts_resp.status_code == 200
    alerts_data = alerts_resp.json()
    assert "unread_count" in alerts_data
    assert "items" in alerts_data

    # 4. Mark all read
    read_all_resp = client.post("/api/v1/alerts/read-all", headers=auth_headers)
    assert read_all_resp.status_code == 200
    assert "Marked" in read_all_resp.json()["detail"]

    # 5. Verify unread count is 0
    unread_resp = client.get("/api/v1/alerts?unread_only=true", headers=auth_headers)
    assert unread_resp.status_code == 200
    assert unread_resp.json()["unread_count"] == 0
    assert len(unread_resp.json()["items"]) == 0
