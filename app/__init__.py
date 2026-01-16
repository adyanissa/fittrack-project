# app/__init__.py
"""
Application factory
"""
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import config

db = SQLAlchemy()


def create_app(config_name='development'):
    """
    Create and configure Flask application

    Args:
        config_name: Configuration environment (development, testing, production)

    Returns:
        Flask application instance
    """
    app = Flask(__name__)

    # Load configuration
    app.config.from_object(config[config_name])

    # Initialize extensions
    db.init_app(app)

    # Register error handlers
    from app.exceptions.error_handlers import register_error_handlers
    register_error_handlers(app)

    # Register blueprints
    with app.app_context():
        from app.api.members_api import members_bp
        from app.api.trainers_api import trainers_bp
        from app.api.admin_api import admins_bp
        from app.api.plans_api import plans_bp
        from app.api.subscriptions_api import subscriptions_bp
        from app.api.payments_api import payments_bp
        from app.api.classes_api import classes_bp
        from app.api.enrollments_api import enrollments_bp
        from app.api.checkins_api import checkins_bp
        from app.api.workout_api import workout_bp

        # Register all blueprints
        app.register_blueprint(members_bp, url_prefix='/api')
        app.register_blueprint(trainers_bp, url_prefix='/api')
        app.register_blueprint(admins_bp, url_prefix='/api')
        app.register_blueprint(plans_bp, url_prefix='/api')
        app.register_blueprint(subscriptions_bp, url_prefix='/api')
        app.register_blueprint(payments_bp, url_prefix='/api')
        app.register_blueprint(classes_bp, url_prefix='/api')
        app.register_blueprint(enrollments_bp, url_prefix='/api')
        app.register_blueprint(checkins_bp, url_prefix='/api')
        app.register_blueprint(workout_bp, url_prefix='/api')

    # Root endpoint
    @app.route('/')
    def index():
        return {
            "message": "FitTrack Gym Management API",
            "version": "1.0.0",
            "status": "running",
            "endpoints": {
                "members": "/api/members",
                "trainers": "/api/trainers",
                "admins": "/api/admins",
                "plans": "/api/plans",
                "subscriptions": "/api/subscriptions",
                "payments": "/api/payments",
                "classes": "/api/classes",
                "enrollments": "/api/enrollments",
                "checkins": "/api/checkins",
                "workouts": "/api/workout-plans"
            }
        }

    return app