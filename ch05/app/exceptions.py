"""전역 예외 처리기."""

import logging

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

logger = logging.getLogger("app")


def register_handlers(app: FastAPI) -> None:
    @app.exception_handler(IntegrityError)
    async def integrity_error(request: Request, exc: IntegrityError):
        logger.warning("무결성 위반: %s %s", request.url.path, exc.orig)
        return JSONResponse(
            status_code=409,
            content={"detail": "요청한 자료가 기존 규칙과 충돌합니다"},
        )

    @app.exception_handler(SQLAlchemyError)
    async def database_error(request: Request, exc: SQLAlchemyError):
        logger.error("데이터베이스 오류: %s", exc, exc_info=True)
        return JSONResponse(
            status_code=500,
            content={"detail": "일시적인 오류가 발생했습니다. 잠시 후 다시 시도해 주세요"},
        )
