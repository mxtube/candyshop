import http
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from api.v1.user import router as user_router
from common.http_errors import ServiceError
from config import settings
from database.helper import db


def make_http_exception_response(status_code: int, more_information: str = '') -> JSONResponse:
    content = {
        'http_code': status_code,
        'http_message': http.HTTPStatus(status_code).phrase,
        'more_information': more_information,
    }
    return JSONResponse(status_code=status_code, content=content)


tags_metadata = [
    {'name': 'Auth', 'description': 'Управление пользователями'},
]


@asynccontextmanager
async def lifespan(app: FastAPI):
    await db.initialize()
    yield
    await db.dispose()


app = FastAPI(
    title=settings.APP_NAME.capitalize(),
    description='WorldSkills Russia 09 ITSB - Task API',
    openapi_tags=tags_metadata,
)


app.include_router(user_router, prefix='/api/v1/users')


@app.exception_handler(ServiceError)
async def service_error_exception_handler(request: Request, exc: ServiceError):
    """Универсальный handler для всех ошибок, наследуется от ServiceError."""
    return make_http_exception_response(status_code=exc.status_code, more_information=str(exc))
