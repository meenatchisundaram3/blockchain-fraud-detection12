import pytest

@pytest.fixture
def auth_headers(client):
    # Register and login a user to get headers
    email = "walletuser@example.com"
    password = "password123"
    client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": password, "full_name": "Wallet User"},
    )
    login_resp = client.post(
        "/api/v1/auth/login/json",
        json={"email": email, "password": password}
    )
    token = login_resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

def test_analyze_wallet_unauthorized(client):
    response = client.post(
        "/api/v1/wallets/analyze",
        json={"address": "0x71C7656EC7ab88b098defB751B7401B5f6d8976F"}
    )
    assert response.status_code == 401

def test_analyze_wallet_invalid_format(client, auth_headers):
    response = client.post(
        "/api/v1/wallets/analyze",
        json={"address": "0x1234"},
        headers=auth_headers
    )
    assert response.status_code == 400
    assert "Invalid wallet address format" in response.json()["detail"]

def test_analyze_wallet_success(client, auth_headers):
    address = "0x9965A42D1C1B3A06B92451C2C90312F6C7D1B904"
    response = client.post(
        "/api/v1/wallets/analyze",
        json={"address": address},
        headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert "risk_score" in data
    assert "wallet_age_days" in data
    assert "tx_count" in data
    assert "behaviors" in data
    assert "balance_eth" in data["behaviors"]
    assert "ai_recommendation" in data
    assert data["wallet"]["address"] == address

def test_get_wallets_history(client, auth_headers):
    # Run analysis
    address = "0x2A65A42D1C1B3A06B92451C2C90312F6C7D1B903"
    client.post(
        "/api/v1/wallets/analyze",
        json={"address": address},
        headers=auth_headers
    )

    # Fetch history
    response = client.get("/api/v1/wallets/history", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1
    addresses = [d["wallet"]["address"] for d in data]
    assert address in addresses
