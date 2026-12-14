from fastapi import FastAPI

from app.handlers.exception_handler import registrar_handlers
from app.router import tarefa_router

app = FastAPI(
    title="Projeto ARA", description="API de gerenciamento de tarefas", version="1.0.0"
)

registrar_handlers(app)

app.include_router(tarefa_router.router)


@app.get("/", tags=["Home"])
def home():
    return {"message": "Server on"}
