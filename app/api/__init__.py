# app/api/__init__.py
"""
API package - Flask blueprints
"""
from flask import Blueprint

# Import all blueprints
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


def register_blueprints(app):
    """
    Register all API blueprints

    Args:
        app: Flask application instance
    """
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


__all__ = [
    'members_bp',
    'trainers_bp',
    'admins_bp',
    'plans_bp',
    'subscriptions_bp',
    'payments_bp',
    'classes_bp',
    'enrollments_bp',
    'checkins_bp',
    'workout_bp',
    'register_blueprints',
]