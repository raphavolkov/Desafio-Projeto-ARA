from fastapi import FastAPI, Request
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse


def registrar_handlers(app: FastAPI):

    @app.exception_handler(RequestValidationError)
    async def tratar_erro_validacao(request: Request, exc: RequestValidationError):
        return JSONResponse(
            status_code=400, content=jsonable_encoder({"detail": exc.errors()})
        )
