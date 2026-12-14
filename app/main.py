from fastapi import FastAPI

from app.router import tarefaRouter

app = FastAPI(
    title="Projeto ARA", description="API de gerenciamento de tarefas", version="1.0.0"
)

app.include_router(tarefaRouter.router)
