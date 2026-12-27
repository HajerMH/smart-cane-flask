from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required, current_user

from app.extensions import db

settings = Blueprint("settings", __name__)


@settings.route("/settings", methods=["GET", "POST"])
@login_required
def settings_page():

    if request.method == "POST":
        language = request.form.get("preferred_language", "")

        if language not in current_app.config["LANGUAGES"]:
            flash("Please select a supported language.", "error")
        else:
            current_user.preferred_language = language
            db.session.commit()

            flash("Language preference saved successfully.", "success")
            return redirect(url_for("settings.settings_page"))

    return render_template("dashboard/settings.html")