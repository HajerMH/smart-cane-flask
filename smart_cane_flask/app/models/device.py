from datetime import datetime
from app.extensions import db


class Device(db.Model):
    __tablename__ = "devices"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    device_name = db.Column(
        db.String(100),
        nullable=False,
        default="My Smart Cane"
    )

    device_code = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    api_token_hash = db.Column(
        db.String(255),
        nullable=False
    )

    is_active = db.Column(
        db.Boolean,
        default=True,
        nullable=False
    )

    # Latest sensor readings
    battery_level = db.Column(db.Float)

    obstacle_detected = db.Column(
        db.Boolean,
        default=False,
        nullable=False
    )

    distance_cm = db.Column(db.Float)

    latitude = db.Column(db.Float)

    longitude = db.Column(db.Float)

    gps_available = db.Column(
        db.Boolean,
        default=False,
        nullable=False
    )

    last_seen = db.Column(db.DateTime)

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    user = db.relationship(
        "User",
        backref=db.backref("devices", lazy=True)
    )

    def __repr__(self):
        return f"<Device {self.device_name}>"