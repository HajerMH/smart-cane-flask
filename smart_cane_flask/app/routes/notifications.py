

from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user

from app.extensions import db
from app.models import Notification

notifications = Blueprint("notifications", __name__)


@notifications.route("/notifications")
@login_required
def notification_page():
    user_notifications = Notification.query.filter_by(
        user_id=current_user.id
    ).order_by(Notification.created_at.desc()).all()

    unread_count = Notification.query.filter_by(
        user_id=current_user.id,
        is_read=False
    ).count()

    return render_template(
        "dashboard/notifications.html",
        notifications=user_notifications,
        unread_count=unread_count
    )


@notifications.route("/notifications/read/<int:notification_id>", methods=["POST"])
@login_required
def mark_as_read(notification_id):
    notification = Notification.query.filter_by(
        id=notification_id,
        user_id=current_user.id
    ).first_or_404()

    notification.is_read = True
    db.session.commit()

    flash("Notification marked as read.", "success")
    return redirect(url_for("notifications.notification_page"))


@notifications.route("/notifications/read-all", methods=["POST"])
@login_required
def mark_all_as_read():
    Notification.query.filter_by(
        user_id=current_user.id,
        is_read=False
    ).update({"is_read": True})

    db.session.commit()

    flash("All notifications marked as read.", "success")
    return redirect(url_for("notifications.notification_page"))
