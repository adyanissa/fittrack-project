# app/exceptions/error_handlers.py
import logging
from flask import jsonify
from app.exceptions.errors import AppError

logger = logging.getLogger(__name__)

def register_error_handlers(app):

    @app.errorhandler(AppError)
    def handle_app_error(error):
        payload = {
            "success": False,
            "error": error.__class__.__name__,
            "message": error.message
        }
        if getattr(error, "details", None) is not None:
            payload["details"] = error.details

        return jsonify(payload), error.status_code

    @app.errorhandler(Exception)
    def handle_unexpected_error(error):
        logger.exception("Unhandled exception: %s", error)

        return jsonify({
            "success": False,
            "error": "ServerError",
            "message": "Internal server error"
        }), 500
