import pytest
import os

@pytest.fixture
def auth_headers(client):
    # Register and login a user to get headers
    email = "reportuser@example.com"
    password = "password123"
    client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": password, "full_name": "Report User"},
    )
    login_resp = client.post(
        "/api/v1/auth/login/json",
        json={"email": email, "password": password}
    )
    token = login_resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

def test_get_reports_empty(client, auth_headers):
    response = client.get("/api/v1/reports", headers=auth_headers)
    assert response.status_code == 200
    assert response.json() == []

def test_reports_generate_and_delete_flow(client, auth_headers):
    # 1. Trigger token audit to generate report entry
    address = "0x71C7656EC7ab88b098defB751B7401B5f6d8976F"
    audit_resp = client.post(
        "/api/v1/tokens/analyze",
        json={"address": address},
        headers=auth_headers
    )
    assert audit_resp.status_code == 200
    
    # 2. Get list of reports
    list_resp = client.get("/api/v1/reports", headers=auth_headers)
    assert list_resp.status_code == 200
    data = list_resp.json()
    assert len(data) == 1
    report_id = data[0]["id"]
    assert data[0]["target_address"] == address
    assert data[0]["type"] == "token"

    # 3. Stream PDF report
    pdf_resp = client.get(f"/api/v1/reports/{report_id}/pdf", headers=auth_headers)
    assert pdf_resp.status_code == 200
    assert pdf_resp.headers["content-type"] == "application/pdf"
    
    # 4. Stream CSV report
    csv_resp = client.get(f"/api/v1/reports/{report_id}/csv", headers=auth_headers)
    assert csv_resp.status_code == 200
    assert "text/csv" in csv_resp.headers["content-type"]

    # 5. Delete report
    del_resp = client.delete(f"/api/v1/reports/{report_id}", headers=auth_headers)
    assert del_resp.status_code == 200
    assert del_resp.json()["message"] == "Report deleted successfully."

    # 6. Verify list is empty again
    list_resp_2 = client.get("/api/v1/reports", headers=auth_headers)
    assert list_resp_2.json() == []
