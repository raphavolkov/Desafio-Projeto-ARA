from fastapi import APIRouter, HTTPException, status

from app.schemas.tarefaSchema import TarefaCreate, TarefaResponse, TarefaUpdate
from app.services import tarefaService

router = APIRouter(prefix="/tarefas", tags=["Tarefas"])


@router.get("/")
def listar_tarefas():
    return tarefaService.listar_tarefas()


@router.post("/", response_model=TarefaResponse, status_code=status.HTTP_201_CREATED)
def criar_tarefa(dados: TarefaCreate):
    return tarefaService.criar_tarefa(dados)


@router.put("/{id}", response_model=TarefaResponse)
def atualizar_tarefa(id: int, dados: TarefaUpdate):
    try:
        return tarefaService.atualizar_tarefa(id, dados)
    except ValueError as erro:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(erro))


@router.delete("/{id}", response_model=TarefaResponse)
def excluir_tarefa(id: int):
    try:
        return tarefaService.excluir_tarefa(id)
    except ValueError as erro:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(erro))
