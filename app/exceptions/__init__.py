# app/exceptions/__init__.py
"""
Exceptions package - Custom error classes and handlers
"""
from app.exceptions.errors import (
    AppError,
    NotFoundError,
    BadRequestError,
    ForbiddenError,
    ConflictError,
    ServerError
)
from app.exceptions.error_handlers import register_error_handlers

__all__ = [
    'AppError',
    'NotFoundError',
    'BadRequestError',
    'ForbiddenError',
    'ConflictError',
    'ServerError',
    'register_error_handlers',
]