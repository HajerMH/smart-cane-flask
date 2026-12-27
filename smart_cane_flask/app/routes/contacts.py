
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user

from app.extensions import db
from app.models import EmergencyContact

contacts = Blueprint("contacts", __name__)


@contacts.route("/emergency/contacts", methods=["GET", "POST"])
@login_required
def manage_contacts():

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        phone_number = request.form.get("phone_number", "").strip()
        relationship = request.form.get("relationship", "").strip()
        is_primary = request.form.get("is_primary") == "on"

        if not name or not phone_number:
            flash("Name and phone number are required.", "error")
            return redirect(url_for("contacts.manage_contacts"))

        if len(name) > 120 or len(phone_number) > 30:
            flash("One or more fields are too long.", "error")
            return redirect(url_for("contacts.manage_contacts"))

        if relationship and len(relationship) > 50:
            flash("Relationship must be 50 characters or fewer.", "error")
            return redirect(url_for("contacts.manage_contacts"))

        # Only one primary contact per user.
        if is_primary:
            EmergencyContact.query.filter_by(
                user_id=current_user.id
            ).update({"is_primary": False})

        contact = EmergencyContact(
            user_id=current_user.id,
            name=name,
            phone_number=phone_number,
            relationship=relationship,
            is_primary=is_primary
        )

        db.session.add(contact)
        db.session.commit()

        flash("Emergency contact added successfully.", "success")
        return redirect(url_for("contacts.manage_contacts"))

    user_contacts = EmergencyContact.query.filter_by(
        user_id=current_user.id
    ).order_by(EmergencyContact.is_primary.desc(), EmergencyContact.name.asc()).all()

    return render_template(
        "dashboard/emergency_contacts.html",
        contacts=user_contacts
    )


@contacts.route("/emergency/contacts/delete/<int:contact_id>", methods=["POST"])
@login_required
def delete_contact(contact_id):
    contact = EmergencyContact.query.filter_by(
        id=contact_id,
        user_id=current_user.id
    ).first_or_404()

    db.session.delete(contact)
    db.session.commit()

    flash("Emergency contact deleted.", "success")
    return redirect(url_for("contacts.manage_contacts"))
