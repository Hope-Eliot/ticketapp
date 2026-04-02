# TicketApp

Application web de gestion de tickets développée avec Flask.

## Groupe 1

| Membre | Rôle |
|--------|------|
| Cadelus Kristopher | Chef de groupe |
| Fleurismat Clawandz | Développeur |
| Cadet Steevy | Développeur |
| Jean-Marie Jordane | Développeur |
| Dantin Yannis | Développeur |

---

## Prérequis

- Python 3.10+
- pip
- Docker & Docker Compose (optionnel)

---

## Installation locale

```bash
# Cloner le dépôt
git clone <url-du-depot>
cd projettest

# Installer les dépendances
pip install -r requirements.txt

# Lancer l'application
python run.py
```

L'application est accessible sur [http://localhost:5000](http://localhost:5000).

---

## Utilisation

### Créer un ticket

1. Cliquer sur le bouton **+ Nouveau ticket** en haut à droite.
2. Remplir les champs :
   - **Titre** *(obligatoire)* : résumé court du problème ou de la demande.
   - **Description** *(obligatoire)* : détail complet.
   - **Assigné à** : nom de la personne responsable.
   - **Priorité** : Basse / Moyenne / Haute.
3. Cliquer sur **Créer le ticket**.

### Consulter et rechercher des tickets

- La page d'accueil liste tous les tickets.
- Utiliser la barre de recherche pour filtrer par **mot-clé** (titre ou description).
- Utiliser les menus déroulants pour filtrer par **statut** ou **priorité**.
- Cliquer sur **Réinitialiser** pour effacer les filtres.

### Modifier le statut d'un ticket

1. Cliquer sur **Voir** dans la liste, ou sur le titre du ticket.
2. Dans la section **Changer le statut**, cliquer sur le statut souhaité :
   - **Ouvert** — ticket signalé, non traité.
   - **En cours** — ticket pris en charge.
   - **Fermé** — ticket résolu.

---

## Tests

```bash
pytest tests/ -v
```

Les tests couvrent :
- Création de tickets (modèle + route)
- Modification de statut
- Recherche et filtrage
- Validation des champs obligatoires
- Routes Flask (codes HTTP, contenu)

---

## Docker

### Mode production

```bash
docker-compose up --build
```

L'application est accessible sur [http://localhost:5000](http://localhost:5000).

### Mode développement (hot-reload)

```bash
docker-compose --profile dev up web-dev --build
```

L'application est accessible sur [http://localhost:5001](http://localhost:5001).

### Arrêter les conteneurs

```bash
docker-compose down
```

---

## Pipeline CI/CD (GitLab)

Le fichier `.gitlab-ci.yml` définit deux étapes :

| Étape | Déclencheur | Action |
|-------|-------------|--------|
| `test` | Chaque push / MR | Installation des dépendances + exécution de `pytest` |
| `build` | Push sur `main` ou MR | Construction de l'image Docker |

---

## Architecture

```
projettest/
├── app/
│   ├── __init__.py      # Factory Flask
│   ├── models.py        # Accès aux données (JSON)
│   └── routes.py        # Routes et logique métier
├── templates/
│   ├── base.html        # Layout commun
│   ├── index.html       # Liste + recherche
│   ├── create.html      # Formulaire de création
│   └── ticket.html      # Détail + changement de statut
├── static/
│   ├── css/style.css
│   └── js/main.js
├── tests/
│   ├── test_tickets.py  # Tests unitaires modèle
│   └── test_routes.py   # Tests routes Flask
├── data/
│   └── tickets.json     # Stockage des tickets
├── .gitlab-ci.yml
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── run.py
```
