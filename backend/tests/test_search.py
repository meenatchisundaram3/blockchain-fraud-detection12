import pytest

@pytest.fixture
def auth_headers(client):
    email = "searchuser@example.com"
    password = "password123"
    client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": password, "full_name": "Search User"},
    )
    login_resp = client.post(
        "/api/v1/auth/login/json",
        json={"email": email, "password": password}
    )
    token = login_resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

def test_autocomplete_search_unauthorized(client):
    response = client.get("/api/v1/search/autocomplete?query=bit")
    assert response.status_code == 401

def test_autocomplete_search_coin_success(client, auth_headers):
    response = client.get("/api/v1/search/autocomplete?query=bit", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert "coins" in data
    assert len(data["coins"]) >= 1
    assert data["coins"][0]["type"] == "coin"

def test_autocomplete_search_address_success(client, auth_headers):
    address = "0x71C7656EC7ab88b098defB751B7401B5f6d8976F"
    response = client.get(f"/api/v1/search/autocomplete?query={address}", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert len(data["coins"]) == 2
    types = [c["type"] for c in data["coins"]]
    assert "contract" in types
    assert "wallet" in types

def test_get_coin_details(client, auth_headers):
    response = client.get("/api/v1/search/coin/bitcoin", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert "coin_details" in data
    assert "ai_analysis" in data
    assert data["coin_details"]["symbol"] == "BTC"
    assert "risk_score" in data["ai_analysis"]

def test_get_coin_market_chart(client, auth_headers):
    response = client.get("/api/v1/search/coin/bitcoin/chart?days=7", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert "prices" in data
    assert len(data["prices"]) == 7

def test_recent_search_flow(client, auth_headers):
    # Initial list
    response = client.get("/api/v1/search/recent", headers=auth_headers)
    assert response.status_code == 200
    assert len(response.json()) == 0

    # Add search
    payload = {
        "query_term": "Ethereum",
        "category": "coin",
        "target_id": "ethereum"
    }
    add_resp = client.post("/api/v1/search/recent", json=payload, headers=auth_headers)
    assert add_resp.status_code == 200

    # Read again
    response_2 = client.get("/api/v1/search/recent", headers=auth_headers)
    assert len(response_2.json()) == 1
    assert response_2.json()[0]["query_term"] == "Ethereum"

def test_favorites_flow(client, auth_headers):
    # Initial list
    response = client.get("/api/v1/search/favorites", headers=auth_headers)
    assert response.status_code == 200
    assert len(response.json()) == 0

    # Add bookmark
    payload = {
        "coin_id": "solana",
        "name": "Solana",
        "symbol": "SOL",
        "logo_url": "https://example.com/logo.png"
    }
    add_resp = client.post("/api/v1/search/favorites", json=payload, headers=auth_headers)
    assert add_resp.status_code == 200

    # Read
    response_2 = client.get("/api/v1/search/favorites", headers=auth_headers)
    assert len(response_2.json()) == 1
    assert response_2.json()[0]["coin_id"] == "solana"

    # Delete
    del_resp = client.delete("/api/v1/search/favorites/solana", headers=auth_headers)
    assert del_resp.status_code == 200

    # Verify empty
    response_3 = client.get("/api/v1/search/favorites", headers=auth_headers)
    assert len(response_3.json()) == 0
