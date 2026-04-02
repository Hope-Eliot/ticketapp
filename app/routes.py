from flask import Blueprint, render_template, request, redirect, url_for, flash
from . import models

main = Blueprint("main", __name__)

PRIORITES = ["Basse", "Moyenne", "Haute"]


@main.route("/")
def index():
    query = request.args.get("q", "")
    statut = request.args.get("statut", "")
    priorite = request.args.get("priorite", "")
    tickets = models.search(query=query, statut=statut, priorite=priorite)
    return render_template(
        "index.html",
        tickets=tickets,
        statuts=models.STATUTS,
        priorites=PRIORITES,
        q=query,
        filtre_statut=statut,
        filtre_priorite=priorite,
    )


@main.route("/ticket/nouveau", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        titre = request.form.get("titre", "").strip()
        description = request.form.get("description", "").strip()
        assigne = request.form.get("assigne", "").strip()
        priorite = request.form.get("priorite", "Moyenne")

        errors = []
        if not titre:
            errors.append("Le titre est obligatoire.")
        if not description:
            errors.append("La description est obligatoire.")
        if priorite not in PRIORITES:
            errors.append("Priorité invalide.")

        if errors:
            for e in errors:
                flash(e, "danger")
            return render_template("create.html", priorites=PRIORITES,
                                   titre=titre, description=description, assigne=assigne, priorite=priorite)

        models.create(titre, description, assigne, priorite)
        flash("Ticket créé avec succès.", "success")
        return redirect(url_for("main.index"))

    return render_template("create.html", priorites=PRIORITES,
                           titre="", description="", assigne="", priorite="Moyenne")


@main.route("/ticket/<int:ticket_id>")
def detail(ticket_id):
    ticket = models.get_by_id(ticket_id)
    if ticket is None:
        flash("Ticket introuvable.", "danger")
        return redirect(url_for("main.index"))
    return render_template("ticket.html", ticket=ticket, statuts=models.STATUTS)


@main.route("/ticket/<int:ticket_id>/statut", methods=["POST"])
def update_statut(ticket_id):
    statut = request.form.get("statut", "")
    if statut not in models.STATUTS:
        flash("Statut invalide.", "danger")
        return redirect(url_for("main.detail", ticket_id=ticket_id))
    models.update_statut(ticket_id, statut)
    flash(f"Statut mis à jour : {statut}", "success")
    return redirect(url_for("main.detail", ticket_id=ticket_id))
