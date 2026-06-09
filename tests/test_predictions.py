from datetime import date

from backend.models.encounter import Encounter


def test_prediction_lifecycle(client, db_session, user):
    encounter = Encounter(
        id="MATCH_001",
        round_name="Group A",
        match_date=date(2026, 11, 20),
        team_local="Team A",
        team_visitor="Team B",
    )
    db_session.add(encounter)
    db_session.commit()

    login_response = client.post("/auth/login", json={"username": "juan", "password": "secret"})
    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    response = client.post(
        "/predictions",
        json={
            "encounter_id": "MATCH_001",
            "predicted_local_goals": 2,
            "predicted_visitor_goals": 1,
            "predicted_result": "LOCAL",
            "predicted_classified": None,
        },
        headers=headers,
    )
    assert response.status_code == 201
    payload = response.json()
    assert payload["encounter_id"] == "MATCH_001"
    assert payload["predicted_result"] == "LOCAL"

    response = client.get("/predictions/me", headers=headers)
    assert response.status_code == 200
    assert len(response.json()) == 1

    response = client.get("/predictions/MATCH_001", headers=headers)
    assert response.status_code == 200
    assert response.json()["id"] == payload["id"]

    response = client.put(
        "/predictions/MATCH_001",
        json={"predicted_local_goals": 3, "predicted_result": "LOCAL"},
        headers=headers,
    )
    assert response.status_code == 200
    assert response.json()["predicted_local_goals"] == 3
