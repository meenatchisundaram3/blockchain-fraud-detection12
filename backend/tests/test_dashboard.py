import pytest

@pytest.fixture
def auth_headers(client):
    # Register and login a user to get headers
    email = "dashuser@example.com"
    password = "password123"
    client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": password, "full_name": "Dashboard User"},
    )
    login_resp = client.post(
        "/api/v1/auth/login/json",
        json={"email": email, "password": password}
    )
    token = login_resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

def test_get_dashboard_stats_unauthorized(client):
    response = client.get("/api/v1/dashboard/stats")
    assert response.status_code == 401

def test_get_dashboard_stats(client, auth_headers):
    response = client.get("/api/v1/dashboard/stats", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert "tokens_count" in data
    assert "wallets_count" in data
    assert "threats_count" in data
    assert "reports_count" in data
    assert "avg_risk_score" in data
    
    assert data["tokens_count"] == 0
    assert data["wallets_count"] == 0
    assert data["threats_count"] == 0
    assert data["reports_count"] == 0

def test_get_risk_distribution(client, auth_headers):
    response = client.get("/api/v1/dashboard/risk-distribution", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 3
    categories = [d["category"] for d in data]
    assert "Low Risk" in categories
    assert "Suspicious" in categories
    assert "High Risk" in categories

def test_get_recent_activity(client, auth_headers):
    response = client.get("/api/v1/dashboard/recent-activity", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 0  # No activity seeded yet in this test run
