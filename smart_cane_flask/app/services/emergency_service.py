
from app.extensions import db
from app.models import EmergencyEvent, Notification


def create_emergency_event(user_id, latitude=None, longitude=None):

    # Create the emergency event.
    event = EmergencyEvent(
        user_id=user_id,
        event_type="SOS",
        message="Emergency SOS activated by the user.",
        latitude=latitude,
        longitude=longitude,
        status="pending"
    )

    db.session.add(event)

    # Automatically create a notification.
    notification = Notification(
        user_id=user_id,
        title="Emergency SOS activated",
        message="An SOS emergency event has been recorded in your account.",
        category="emergency",
        is_read=False
    )

    db.session.add(notification)

    # Save both records together.
    db.session.commit()

    return event
