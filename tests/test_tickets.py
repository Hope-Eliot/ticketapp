"""Tests unitaires du modèle de données (tickets.json)."""
import os
import json
import pytest

# On pointe le fichier de données vers un fichier temporaire pour les tests
TEST_DATA = "/tmp/test_tickets.json"


@pytest.fixture(autouse=True)
def clean_data(monkeypatch):
    """Redirige DATA_FILE vers un fichier temporaire et le supprime après chaque test."""
    import app.models as m
    monkeypatch.setattr(m, "DATA_FILE", TEST_DATA)
    yield
    if os.path.exists(TEST_DATA):
        os.remove(TEST_DATA)


def test_creation_ticket():
    from app.models import create, get_all
    t = create("Bug critique", "Le serveur plante au démarrage", "Alice", "Haute")
    assert t["id"] == 1
    assert t["titre"] == "Bug critique"
    assert t["statut"] == "Ouvert"
    assert t["priorite"] == "Haute"
    assert len(get_all()) == 1


def test_creation_plusieurs_tickets():
    from app.models import create, get_all
    create("Ticket A", "Description A", "Alice", "Basse")
    create("Ticket B", "Description B", "Bob", "Haute")
    tickets = get_all()
    assert len(tickets) == 2
    assert tickets[0]["id"] == 1
    assert tickets[1]["id"] == 2


def test_get_by_id():
    from app.models import create, get_by_id
    create("Mon ticket", "Description", "Alice", "Moyenne")
    t = get_by_id(1)
    assert t is not None
    assert t["titre"] == "Mon ticket"


def test_get_by_id_inexistant():
    from app.models import get_by_id
    assert get_by_id(999) is None


def test_update_statut():
    from app.models import create, update_statut, get_by_id
    create("Ticket", "Desc", "", "Basse")
    updated = update_statut(1, "En cours")
    assert updated["statut"] == "En cours"
    assert get_by_id(1)["statut"] == "En cours"


def test_update_statut_ferme():
    from app.models import create, update_statut, get_by_id
    create("Ticket", "Desc", "", "Basse")
    update_statut(1, "Fermé")
    assert get_by_id(1)["statut"] == "Fermé"


def test_search_par_titre():
    from app.models import create, search
    create("Bug d'affichage", "Problème CSS", "Alice", "Moyenne")
    create("Feature login", "Ajouter OAuth", "Bob", "Haute")
    results = search(query="bug")
    assert len(results) == 1
    assert results[0]["titre"] == "Bug d'affichage"


def test_search_par_statut():
    from app.models import create, update_statut, search
    create("T1", "D1", "", "Basse")
    create("T2", "D2", "", "Basse")
    update_statut(1, "En cours")
    results = search(statut="En cours")
    assert len(results) == 1
    assert results[0]["id"] == 1


def test_search_par_priorite():
    from app.models import create, search
    create("T1", "D1", "", "Haute")
    create("T2", "D2", "", "Basse")
    results = search(priorite="Haute")
    assert len(results) == 1


def test_search_vide_retourne_tout():
    from app.models import create, search
    create("T1", "D1", "", "Basse")
    create("T2", "D2", "", "Haute")
    assert len(search()) == 2
