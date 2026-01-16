# app/exceptions/errors.py

class AppError(Exception):
    def __init__(self, message, status_code=400, details=None):
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.details = details


class NotFoundError(AppError):
    def __init__(self, message="Not found", details=None):
        super().__init__(message, status_code=404, details=details)


class BadRequestError(AppError):
    def __init__(self, message="Bad request", details=None):
        super().__init__(message, status_code=400, details=details)


class ForbiddenError(AppError):
    def __init__(self, message="Forbidden", details=None):
        super().__init__(message, status_code=403, details=details)


class ConflictError(AppError):
    def __init__(self, message="Conflict", details=None):
        super().__init__(message, status_code=409, details=details)


class ServerError(AppError):
    def __init__(self, message="Internal server error", details=None):
        super().__init__(message, status_code=500, details=details)
