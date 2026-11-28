from __future__ import annotations

from fastapi.testclient import TestClient

from app.main import app


def test_transcription_crud_lifecycle() -> None:
    with TestClient(app) as client:
        # Create
        create_res = client.post(
            "/api/transcriptions",
            json={
                "title": "Hinglish Meeting Note",
                "text": "Kal morning 10 baje architecture review hai.",
                "language": "hi-IN / en-IN",
                "duration": 4.2,
            },
        )
        assert create_res.status_code == 201
        created = create_res.json()
        rec_id = created["id"]
        assert created["title"] == "Hinglish Meeting Note"

        # Read list & single
        list_res = client.get("/api/transcriptions")
        assert list_res.status_code == 200
        assert any(item["id"] == rec_id for item in list_res.json())

        get_res = client.get(f"/api/transcriptions/{rec_id}")
        assert get_res.status_code == 200
        assert "architecture review" in get_res.json()["text"]

        # Update
        upd_res = client.put(
            f"/api/transcriptions/{rec_id}",
            json={"title": "Updated Meeting Note"},
        )
        assert upd_res.status_code == 200
        assert upd_res.json()["title"] == "Updated Meeting Note"

        # Delete
        del_res = client.delete(f"/api/transcriptions/{rec_id}")
        assert del_res.status_code == 200

        missing = client.get(f"/api/transcriptions/{rec_id}")
        assert missing.status_code == 404
