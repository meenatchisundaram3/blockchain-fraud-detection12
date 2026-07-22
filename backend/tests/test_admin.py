import pytest

@pytest.fixture
def admin_headers(client, db):
    email = "adminuser@example.com"
    password = "password123"
    
    client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": password, "full_name": "Admin User"},
    )
    
    # Intercept the database and elevate this user to admin
    from app.models.user import User
    user = db.query(User).filter(User.email == email).first()
    user.role = "admin"
    db.add(user)
    db.commit()

    login_resp = client.post(
        "/api/v1/auth/login/json",
        json={"email": email, "password": password}
    )
    token = login_resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

@pytest.fixture
def normal_user_headers(client):
    email = "regularuser@example.com"
    password = "password123"
    client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": password, "full_name": "Regular User"},
    )
    login_resp = client.post(
        "/api/v1/auth/login/json",
        json={"email": email, "password": password}
    )
    token = login_resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

def test_admin_endpoints_access_denied_for_normal_users(client, normal_user_headers):
    resp = client.get("/api/v1/admin/users", headers=normal_user_headers)
    assert resp.status_code == 403

def test_admin_list_users(client, admin_headers):
    resp = client.get("/api/v1/admin/users", headers=admin_headers)
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, list)
    emails = [u["email"] for u in data]
    assert "adminuser@example.com" in emails

def test_admin_toggle_user_active(client, admin_headers, normal_user_headers, db):
    from app.models.user import User
    reg_user = db.query(User).filter(User.email == "regularuser@example.com").first()
    user_id = str(reg_user.id)

    # Toggle active (should deactivate)
    resp = client.put(f"/api/v1/admin/users/{user_id}/toggle-active", headers=admin_headers)
    assert resp.status_code == 200
    assert resp.json()["is_active"] is False

    # Try logging in with deactivated user -> should fail
    login_resp = client.post(
        "/api/v1/auth/login/json",
        json={"email": "regularuser@example.com", "password": "password123"}
    )
    assert login_resp.status_code == 400
    assert "Inactive user account" in login_resp.json()["detail"]

def test_admin_audit_logs(client, admin_headers):
    resp = client.get("/api/v1/admin/logs", headers=admin_headers)
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, list)

def test_admin_settings_list_and_update(client, admin_headers, db):
    from app.models.admin import SystemSettings
    setting = db.query(SystemSettings).filter(SystemSettings.key == "test_key").first()
    if not setting:
        setting = SystemSettings(key="test_key", value="original_value", description="test description")
        db.add(setting)
        db.commit()

    # List settings
    list_resp = client.get("/api/v1/admin/settings", headers=admin_headers)
    assert list_resp.status_code == 200
    keys = [s["key"] for s in list_resp.json()]
    assert "test_key" in keys

    # Update setting
    up_resp = client.put(
        "/api/v1/admin/settings/test_key",
        json={"value": "updated_value"},
        headers=admin_headers
    )
    assert up_resp.status_code == 200
    assert up_resp.json()["value"] == "updated_value"

def test_admin_ml_models_list(client, admin_headers):
    resp = client.get("/api/v1/admin/ml-models", headers=admin_headers)
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, list)
    assert len(data) >= 1
    assert data[0]["status"] == "Active"
