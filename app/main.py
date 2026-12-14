from fastapi import FastAPI

from app.handlers.exception_handler import registrar_handlers
from app.router import tarefaRouter

app = FastAPI(
    title="Projeto ARA", description="API de gerenciamento de tarefas", version="1.0.0"
)

registrar_handlers(app)

app.include_router(tarefaRouter.router)
