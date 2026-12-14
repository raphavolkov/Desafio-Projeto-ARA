from fastapi import APIRouter, HTTPException, status

from app.schemas.tarefa_schema import TarefaCreate, TarefaResponse, TarefaUpdate
from app.services import tarefa_service

router = APIRouter(prefix="/tarefas", tags=["Tarefas"])


@router.get("/")
def listar_tarefas():
    return tarefa_service.listar_tarefas()


@router.post("/", response_model=TarefaResponse, status_code=status.HTTP_201_CREATED)
def criar_tarefa(dados: TarefaCreate):
    return tarefa_service.criar_tarefa(dados)


@router.put("/{id}", response_model=TarefaResponse)
def atualizar_tarefa(id: int, dados: TarefaUpdate):
    try:
        return tarefa_service.atualizar_tarefa(id, dados)
    except ValueError as erro:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(erro))


@router.delete("/{id}", response_model=TarefaResponse)
def excluir_tarefa(id: int):
    try:
        return tarefa_service.excluir_tarefa(id)
    except ValueError as erro:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(erro))
