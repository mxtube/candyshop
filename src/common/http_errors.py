from http import HTTPStatus


class ServiceError(Exception):
    status_code = HTTPStatus.SERVICE_UNAVAILABLE


class UnauthorizedError(ServiceError):
    status_code = HTTPStatus.UNAUTHORIZED


class NotFoundError(ServiceError):
    status_code = HTTPStatus.NOT_FOUND


class ConflictError(ServiceError):
    status_code = HTTPStatus.CONFLICT


class ForbiddenError(ServiceError):
    status_code = HTTPStatus.FORBIDDEN
