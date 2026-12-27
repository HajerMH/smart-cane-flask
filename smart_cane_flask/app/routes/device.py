import secrets

from flask import request, jsonify
from flask_login import login_required, current_user
from werkzeug.security import generate_password_hash
from app.extensions import db, csrf
from app.models import Device

from datetime import datetime
from werkzeug.security import check_password_hash

from app.extensions import db, csrf
from app.models import Device

from flask import Blueprint, render_template

from app.services.device_service import get_device_status

device = Blueprint("device", __name__)


@device.route("/monitoring")
@login_required
def monitoring():
    status = get_device_status()

    return render_template(
        "dashboard/monitoring.html",
        status=status
    )



@device.route("/api/device/data", methods=["POST"])
@csrf.exempt
def receive_device_data():

    # 1. Read device credentials
    device_code = request.headers.get("X-Device-Code")
    device_token = request.headers.get("X-Device-Token")

    if not device_code or not device_token:
        return jsonify({
            "success": False,
            "message": "Missing device credentials."
        }), 401

    # 2. Find the registered device
    cane = Device.query.filter_by(
        device_code=device_code,
        is_active=True
    ).first()

    if not cane:
        return jsonify({
            "success": False,
            "message": "Device not found or inactive."
        }), 401

    # 3. Verify its secret token
    if not check_password_hash(
        cane.api_token_hash,
        device_token
    ):
        return jsonify({
            "success": False,
            "message": "Invalid device credentials."
        }), 401

    # 4. Read incoming JSON
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "success": False,
            "message": "A valid JSON object is required."
        }), 400

    # 5. Validate sensor readings
    try:
        battery = data.get("battery_level")
        distance = data.get("distance_cm")
        latitude = data.get("latitude")
        longitude = data.get("longitude")
        obstacle = data.get("obstacle_detected", False)
        gps = data.get("gps_available", False)

        if not isinstance(obstacle, bool):
            raise ValueError("obstacle_detected must be true or false.")

        if not isinstance(gps, bool):
            raise ValueError("gps_available must be true or false.")

        if battery is not None:
            battery = float(battery)
            if not 0 <= battery <= 100:
                raise ValueError("Battery must be between 0 and 100.")

        if distance is not None:
            distance = float(distance)
            if distance < 0:
                raise ValueError("Distance cannot be negative.")

        if latitude is not None:
            latitude = float(latitude)
            if not -90 <= latitude <= 90:
                raise ValueError("Invalid latitude.")

        if longitude is not None:
            longitude = float(longitude)
            if not -180 <= longitude <= 180:
                raise ValueError("Invalid longitude.")

        if gps and (latitude is None or longitude is None):
            raise ValueError("GPS coordinates are required when GPS is available.")

    except (TypeError, ValueError) as error:
        return jsonify({
            "success": False,
            "message": str(error)
        }), 400

    # 6. Save the readings
    cane.battery_level = battery
    cane.distance_cm = distance
    cane.obstacle_detected = obstacle
    cane.gps_available = gps
    cane.latitude = latitude
    cane.longitude = longitude
    cane.last_seen = datetime.utcnow()

    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Sensor data received successfully."
    }), 200

@device.route("/api/device/register", methods=["POST"])
@login_required
def register_device():

    data = request.get_json(silent=True) or {}

    device_name = data.get("device_name", "My Smart Cane")

    if not isinstance(device_name, str):
        return jsonify({
            "success": False,
            "message": "Invalid device name."
        }), 400

    device_name = device_name.strip()

    if not device_name or len(device_name) > 100:
        return jsonify({
            "success": False,
            "message": "Device name must contain 1 to 100 characters."
        }), 400

    # Generate unique device credentials
    device_code = "SC-" + secrets.token_hex(8).upper()
    device_token = secrets.token_urlsafe(32)

    cane = Device(
        user_id=current_user.id,
        device_name=device_name,
        device_code=device_code,
        api_token_hash=generate_password_hash(device_token),
        is_active=True
    )

    db.session.add(cane)
    db.session.commit()

    # The plain token is returned only once.
    return jsonify({
        "success": True,
        "message": "Device registered successfully.",
        "device": {
            "id": cane.id,
            "device_name": cane.device_name,
            "device_code": device_code,
            "device_token": device_token
        }
    }), 201