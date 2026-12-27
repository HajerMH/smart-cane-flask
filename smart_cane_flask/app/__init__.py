
import os

from flask import Flask, render_template
from flask_login import login_required, current_user
from flask_migrate import upgrade as run_migrations

from config import Config
from app.extensions import (
    db,
    migrate,
    babel,
    socketio,
    login_manager,
    csrf
)


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)

    # Language selection
    def get_locale():
        if current_user.is_authenticated:
            return (
                current_user.preferred_language
                or app.config["DEFAULT_LANGUAGE"]
            )

        return app.config["DEFAULT_LANGUAGE"]

    app.jinja_env.globals["get_locale"] = get_locale
    babel.init_app(app, locale_selector=get_locale)

    socketio.init_app(app)
    login_manager.init_app(app)

    # Import models
    from app.models import User, Notification
    from app.models.device import Device

    # Import routes
    from app.routes.auth import auth
    from app.routes.device import device
    from app.routes.navigation import navigation
    from app.routes.emergency import emergency
    from app.routes.contacts import contacts
    from app.routes.notifications import notifications
    from app.routes.settings import settings

    # Register blueprints
    app.register_blueprint(auth)
    app.register_blueprint(device)
    app.register_blueprint(navigation)
    app.register_blueprint(emergency)
    app.register_blueprint(contacts)
    app.register_blueprint(notifications)
    app.register_blueprint(settings)

    # User loader
    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    # Notifications context
    @app.context_processor
    def inject_unread_notifications():
        if current_user.is_authenticated:
            unread_count = Notification.query.filter_by(
                user_id=current_user.id,
                is_read=False
            ).count()
        else:
            unread_count = 0

        return {
            "unread_notifications_count": unread_count
        }

    # Dashboard
    @app.route("/")
    @login_required
    def index():
        return render_template("dashboard/index.html")

    # Apply existing migrations automatically on startup
    migrations_dir = os.path.abspath(
        os.path.join(app.root_path, "..", "migrations")
    )

    with app.app_context():
        run_migrations(directory=migrations_dir)

    return app
