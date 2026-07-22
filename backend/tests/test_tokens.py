import pytest

@pytest.fixture
def auth_headers(client):
    # Register and login a user to get headers
    email = "tokenuser@example.com"
    password = "password123"
    client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": password, "full_name": "Token User"},
    )
    login_resp = client.post(
        "/api/v1/auth/login/json",
        json={"email": email, "password": password}
    )
    token = login_resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

def test_analyze_token_unauthorized(client):
    response = client.post(
        "/api/v1/tokens/analyze",
        json={"address": "0x71C7656EC7ab88b098defB751B7401B5f6d8976F"}
    )
    assert response.status_code == 401

def test_analyze_token_invalid_format(client, auth_headers):
    # Short address
    response = client.post(
        "/api/v1/tokens/analyze",
        json={"address": "0x1234"},
        headers=auth_headers
    )
    assert response.status_code == 400
    assert "Invalid smart contract address format" in response.json()["detail"]

    # Non-hex address
    response2 = client.post(
        "/api/v1/tokens/analyze",
        json={"address": "0xzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz"},
        headers=auth_headers
    )
    assert response2.status_code == 400

def test_analyze_token_success(client, auth_headers):
    address = "0x71C7656EC7ab88b098defB751B7401B5f6d8976F"
    response = client.post(
        "/api/v1/tokens/analyze",
        json={"address": address},
        headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert "risk_score" in data
    assert "rug_pull_probability" in data
    assert "fraud_probability" in data
    assert "check_details" in data
    assert "ai_explanation" in data
    assert "recommendations" in data
    assert data["token"]["address"] == address

def test_get_tokens_history(client, auth_headers):
    # Run analysis
    address = "0x2A65A42D1C1B3A06B92451C2C90312F6C7D1B903"
    client.post(
        "/api/v1/tokens/analyze",
        json={"address": address},
        headers=auth_headers
    )

    # Fetch history
    response = client.get("/api/v1/tokens/history", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1
    addresses = [d["token"]["address"] for d in data]
    assert address in addresses
