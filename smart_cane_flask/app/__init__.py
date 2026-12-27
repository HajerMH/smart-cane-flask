from flask import Flask, render_template
from flask_login import login_required
from flask import Flask, render_template
from flask_login import login_required, current_user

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

    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)

    def get_locale():
        from flask_login import current_user

        if current_user.is_authenticated:
            return current_user.preferred_language or app.config["DEFAULT_LANGUAGE"]

        return app.config["DEFAULT_LANGUAGE"]


    # Make get_locale() available inside HTML templates
    app.jinja_env.globals["get_locale"] = get_locale

    # Initialize Flask-Babel
    babel.init_app(app, locale_selector=get_locale)
    
    
    
    socketio.init_app(app)
    login_manager.init_app(app)

    from app.models import User
    from app.routes.auth import auth
    from app.routes.device import device
    from app.routes.navigation import navigation
    from app.routes.emergency import emergency
    from app.routes.contacts import contacts
    from app.routes.notifications import notifications
    from app.routes.settings import settings
    from app.models.device import Device

    app.register_blueprint(auth)
    app.register_blueprint(device)
    app.register_blueprint(navigation)
    app.register_blueprint(emergency)
    app.register_blueprint(contacts)
    app.register_blueprint(notifications)
    app.register_blueprint(settings)

    from app.models import Notification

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

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    @app.route("/")
    @login_required
    def index():
        return render_template("dashboard/index.html")

    return app