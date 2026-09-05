import pytest

def test_register_user(client):
    response = client.post(
        "/api/v1/auth/register",
        json={"email": "test@example.com", "password": "password123", "full_name": "Test User"},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "test@example.com"
    assert data["full_name"] == "Test User"
    assert data["role"] == "user"
    assert "id" in data

def test_register_duplicate_email(client):
    # Register once
    response1 = client.post(
        "/api/v1/auth/register",
        json={"email": "duplicate@example.com", "password": "password123", "full_name": "Test User"},
    )
    assert response1.status_code == 201
    
    # Register duplicate
    response2 = client.post(
        "/api/v1/auth/register",
        json={"email": "duplicate@example.com", "password": "newpassword123", "full_name": "Another User"},
    )
    assert response2.status_code == 400
    assert response2.json()["detail"] == "The user with this email already exists in the system."

def test_login_oauth2_form(client):
    # Register user
    client.post(
        "/api/v1/auth/register",
        json={"email": "loginform@example.com", "password": "password123", "full_name": "Login Form User"},
    )
    
    # Login using form-data (username/password)
    response = client.post(
        "/api/v1/auth/login",
        data={"username": "loginform@example.com", "password": "password123"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

def test_login_json(client):
    # Register user
    client.post(
        "/api/v1/auth/register",
        json={"email": "loginjson@example.com", "password": "password123", "full_name": "Login JSON User"},
    )
    
    # Login using JSON body
    response = client.post(
        "/api/v1/auth/login/json",
        json={"email": "loginjson@example.com", "password": "password123"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

def test_login_invalid_credentials(client):
    response = client.post(
        "/api/v1/auth/login/json",
        json={"email": "nonexistent@example.com", "password": "wrongpassword"}
    )
    assert response.status_code == 400
    assert response.json()["detail"] == "Incorrect email or password"

def test_read_profile(client):
    email = "profile@example.com"
    password = "password123"
    
    # Register and login
    client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": password, "full_name": "Profile User"},
    )
    login_resp = client.post(
        "/api/v1/auth/login/json",
        json={"email": email, "password": password}
    )
    token = login_resp.json()["access_token"]
    
    # Fetch profile without token -> 401
    resp_no_token = client.get("/api/v1/auth/profile")
    assert resp_no_token.status_code == 401
    
    # Fetch profile with token -> 200
    headers = {"Authorization": f"Bearer {token}"}
    resp_with_token = client.get("/api/v1/auth/profile", headers=headers)
    assert resp_with_token.status_code == 200
    data = resp_with_token.json()
    assert data["email"] == email
    assert data["full_name"] == "Profile User"

def test_change_password(client):
    email = "changepass@example.com"
    old_password = "password123"
    new_password = "newpassword123"
    
    # Register and login
    client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": old_password, "full_name": "Change Pass User"},
    )
    login_resp = client.post(
        "/api/v1/auth/login/json",
        json={"email": email, "password": old_password}
    )
    token = login_resp.json()["access_token"]
    
    headers = {"Authorization": f"Bearer {token}"}
    
    # Change password with wrong old password -> 400
    resp_fail = client.post(
        "/api/v1/auth/change-password",
        json={"old_password": "wrongpassword", "new_password": new_password},
        headers=headers
    )
    assert resp_fail.status_code == 400
    
    # Change password successfully -> 200
    resp_success = client.post(
        "/api/v1/auth/change-password",
        json={"old_password": old_password, "new_password": new_password},
        headers=headers
    )
    assert resp_success.status_code == 200
    
    # Login with old password -> 400
    login_old = client.post(
        "/api/v1/auth/login/json",
        json={"email": email, "password": old_password}
    )
    assert login_old.status_code == 400
    
    # Login with new password -> 200
    login_new = client.post(
        "/api/v1/auth/login/json",
        json={"email": email, "password": new_password}
    )
    assert login_new.status_code == 200

def test_refresh_token_flow(client):
    email = "refreshuser@example.com"
    password = "password123"
    client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": password, "full_name": "Refresh User"},
    )
    login_resp = client.post(
        "/api/v1/auth/login/json",
        json={"email": email, "password": password}
    )
    assert login_resp.status_code == 200
    login_data = login_resp.json()
    assert "access_token" in login_data
    assert "refresh_token" in login_data
    refresh_token = login_data["refresh_token"]

    # Call /auth/refresh using request body
    refresh_resp = client.post(
        "/api/v1/auth/refresh",
        json={"refresh_token": refresh_token}
    )
    assert refresh_resp.status_code == 200
    new_data = refresh_resp.json()
    assert "access_token" in new_data
    assert "refresh_token" in new_data
    new_access_token = new_data["access_token"]

    # Test the new access token can query profile
    profile_resp = client.get(
        "/api/v1/auth/profile",
        headers={"Authorization": f"Bearer {new_access_token}"}
    )
    assert profile_resp.status_code == 200
    assert profile_resp.json()["email"] == email

def test_refresh_token_invalid(client):
    resp = client.post(
        "/api/v1/auth/refresh",
        json={"refresh_token": "invalid.jwt.token"}
    )
    assert resp.status_code == 401

    resp_empty = client.post(
        "/api/v1/auth/refresh",
        json={}
    )
    assert resp_empty.status_code == 401

def test_refresh_token_cannot_be_used_as_access_token(client):
    email = "typeduser@example.com"
    password = "password123"
    client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": password, "full_name": "Typed User"},
    )
    login_resp = client.post(
        "/api/v1/auth/login/json",
        json={"email": email, "password": password}
    )
    refresh_token = login_resp.json()["refresh_token"]

    # Using refresh token as bearer access token must fail
    resp = client.get(
        "/api/v1/auth/profile",
        headers={"Authorization": f"Bearer {refresh_token}"}
    )
    assert resp.status_code == 401

def test_logout_flow(client):
    logout_resp = client.post("/api/v1/auth/logout")
    assert logout_resp.status_code == 200
    assert "Successfully logged out" in logout_resp.json()["detail"]
