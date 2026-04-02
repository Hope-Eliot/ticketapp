"""Tests des routes Flask."""
import os
import pytest

TEST_DATA = "/tmp/test_routes_tickets.json"


@pytest.fixture
def app(monkeypatch):
    import app.models as m
    monkeypatch.setattr(m, "DATA_FILE", TEST_DATA)

    from app import create_app
    flask_app = create_app()
    flask_app.config["TESTING"] = True
    flask_app.config["WTF_CSRF_ENABLED"] = False
    yield flask_app

    if os.path.exists(TEST_DATA):
        os.remove(TEST_DATA)


@pytest.fixture
def client(app):
    return app.test_client()


def test_index_vide(client):
    r = client.get("/")
    assert r.status_code == 200
    assert "Aucun ticket" in r.data.decode()


def test_creation_ticket_get(client):
    r = client.get("/ticket/nouveau")
    assert r.status_code == 200
    assert "Créer un ticket" in r.data.decode()


def test_creation_ticket_post(client):
    r = client.post("/ticket/nouveau", data={
        "titre": "Test ticket",
        "description": "Description de test",
        "assigne": "Alice",
        "priorite": "Haute",
    }, follow_redirects=True)
    assert r.status_code == 200
    assert "Test ticket" in r.data.decode()


def test_creation_ticket_champs_manquants(client):
    r = client.post("/ticket/nouveau", data={
        "titre": "",
        "description": "",
        "priorite": "Basse",
    }, follow_redirects=True)
    assert r.status_code == 200
    assert "obligatoire" in r.data.decode()


def test_detail_ticket(client):
    client.post("/ticket/nouveau", data={
        "titre": "Mon ticket",
        "description": "Détail",
        "assigne": "",
        "priorite": "Moyenne",
    })
    r = client.get("/ticket/1")
    assert r.status_code == 200
    assert "Mon ticket" in r.data.decode()


def test_detail_ticket_inexistant(client):
    r = client.get("/ticket/999", follow_redirects=True)
    assert r.status_code == 200
    assert "introuvable" in r.data.decode()


def test_update_statut(client):
    client.post("/ticket/nouveau", data={
        "titre": "Ticket statut",
        "description": "Test",
        "assigne": "",
        "priorite": "Basse",
    })
    r = client.post("/ticket/1/statut", data={"statut": "En cours"}, follow_redirects=True)
    assert r.status_code == 200
    assert "En cours" in r.data.decode()


def test_recherche(client):
    client.post("/ticket/nouveau", data={
        "titre": "Bug critique",
        "description": "Crash au démarrage",
        "assigne": "",
        "priorite": "Haute",
    })
    client.post("/ticket/nouveau", data={
        "titre": "Feature export",
        "description": "Export CSV",
        "assigne": "",
        "priorite": "Basse",
    })
    r = client.get("/?q=bug")
    assert r.status_code == 200
    body = r.data.decode()
    assert "Bug critique" in body
    assert "Feature export" not in body


def test_filtre_statut(client):
    client.post("/ticket/nouveau", data={
        "titre": "T1", "description": "D1", "assigne": "", "priorite": "Basse"
    })
    client.post("/ticket/nouveau", data={
        "titre": "T2", "description": "D2", "assigne": "", "priorite": "Basse"
    })
    client.post("/ticket/1/statut", data={"statut": "Fermé"})
    r = client.get("/?statut=Ouvert")
    body = r.data.decode()
    assert "T2" in body
    assert "T1" not in body
