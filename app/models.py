import json
import os
from datetime import datetime

DATA_FILE = os.path.join(os.path.dirname(__file__), "../data/tickets.json")

STATUTS = ["Ouvert", "En cours", "Fermé"]


def _load():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def _save(tickets):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tickets, f, ensure_ascii=False, indent=2)


def get_all():
    return _load()


def get_by_id(ticket_id):
    for t in _load():
        if t["id"] == ticket_id:
            return t
    return None


def create(titre, description, assigne, priorite):
    tickets = _load()
    new_id = max((t["id"] for t in tickets), default=0) + 1
    ticket = {
        "id": new_id,
        "titre": titre,
        "description": description,
        "assigne": assigne,
        "priorite": priorite,
        "statut": "Ouvert",
        "date_creation": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "date_modification": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    tickets.append(ticket)
    _save(tickets)
    return ticket


def update_statut(ticket_id, statut):
    tickets = _load()
    for t in tickets:
        if t["id"] == ticket_id:
            t["statut"] = statut
            t["date_modification"] = datetime.now().strftime("%Y-%m-%d %H:%M")
            _save(tickets)
            return t
    return None


def search(query="", statut="", priorite=""):
    tickets = _load()
    query = query.lower().strip()
    results = []
    for t in tickets:
        if statut and t["statut"] != statut:
            continue
        if priorite and t["priorite"] != priorite:
            continue
        if query and query not in t["titre"].lower() and query not in t["description"].lower():
            continue
        results.append(t)
    return results
