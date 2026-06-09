from backend.core.security import get_password_hash
from backend.models.user import User


def test_login_success(client, db_session, user):
    response = client.post("/auth/login", json={"username": "juan", "password": "secret"})
    assert response.status_code == 200
    payload = response.json()
    assert payload["token_type"] == "bearer"
    assert payload["access_token"]


def test_login_failure(client):
    response = client.post("/auth/login", json={"username": "juan", "password": "wrong"})
    assert response.status_code == 401


def test_change_password(client, db_session, user):
    login_response = client.post("/auth/login", json={"username": "juan", "password": "secret"})
    token = login_response.json()["access_token"]
    response = client.post(
        "/auth/change-password",
        json={"current_password": "secret", "new_password": "newpassword"},
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 200
    updated = db_session.query(User).filter(User.id == user.id).first()
    assert updated is not None
    assert updated.pwd != user.pwd
