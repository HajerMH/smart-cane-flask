
from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required, current_user

from app.services.emergency_service import create_emergency_event

emergency = Blueprint("emergency", __name__)


@emergency.route("/emergency")
@login_required
def emergency_page():
    return render_template("dashboard/emergency.html")


@emergency.route("/emergency/activate", methods=["POST"])
@login_required
def activate_sos():
    data = request.get_json(silent=True) or {}

    latitude = data.get("latitude")
    longitude = data.get("longitude")

    try:
        if latitude is not None:
            latitude = float(latitude)
            if not -90 <= latitude <= 90:
                raise ValueError

        if longitude is not None:
            longitude = float(longitude)
            if not -180 <= longitude <= 180:
                raise ValueError

    except (TypeError, ValueError):
        return jsonify({
            "success": False,
            "message": "Invalid GPS coordinates."
        }), 400

    event = create_emergency_event(
        user_id=current_user.id,
        latitude=latitude,
        longitude=longitude
    )

    return jsonify({
        "success": True,
        "message": "Emergency event recorded successfully.",
        "event_id": event.id
    }), 201


@emergency.route("/emergency/history")
@login_required
def emergency_history():
    from app.models import EmergencyEvent

    events = (
        EmergencyEvent.query
        .filter_by(user_id=current_user.id)
        .order_by(EmergencyEvent.created_at.desc())
        .all()
    )

    return render_template(
        "dashboard/emergency_history.html",
        events=events
    )
