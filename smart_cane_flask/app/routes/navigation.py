from flask import Blueprint, render_template
from flask_login import login_required

navigation = Blueprint("navigation", __name__)


@navigation.route("/navigation")
@login_required
def map_page():
    return render_template("dashboard/navigation.html")