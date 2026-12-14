import pytest
from pydantic import ValidationError

from app.schemas.tarefa_schema import TarefaCreate, TarefaUpdate


def test_criar_tarefa_com_titulo_valido():
    tarefa = TarefaCreate(titulo="Estudar Python")

    assert tarefa.titulo == "Estudar Python"


def test_remover_espacos_do_titulo():
    tarefa = TarefaCreate(titulo="  Estudar Python  ")

    assert tarefa.titulo == "Estudar Python"


def test_rejeitar_titulo_vazio():
    with pytest.raises(ValidationError):
        TarefaCreate(titulo="")


def test_rejeitar_titulo_com_apenas_espacos():
    with pytest.raises(ValidationError):
        TarefaCreate(titulo="   ")


def test_rejeitar_campos_extras():
    with pytest.raises(ValidationError):
        TarefaCreate.model_validate({"titulo": "Estudar Python", "concluida": True})


def test_atualizar_somente_titulo():
    tarefa = TarefaUpdate(titulo="Novo título")

    assert tarefa.titulo == "Novo título"
    assert tarefa.concluida is None


def test_atualizar_somente_concluida():
    tarefa = TarefaUpdate(concluida=True)

    assert tarefa.concluida is True
    assert tarefa.titulo is None


def test_atualizar_todos_os_campos():
    tarefa = TarefaUpdate(titulo="Novo título", concluida=True)

    assert tarefa.titulo == "Novo título"
    assert tarefa.concluida is True


def test_rejeitar_atualizacao_vazia():
    with pytest.raises(ValidationError):
        TarefaUpdate()


def test_rejeitar_campos_nulos():
    with pytest.raises(ValidationError):
        TarefaUpdate(titulo=None)


def test_rejeitar_titulo_com_apenas_espacos_update():
    with pytest.raises(ValidationError):
        TarefaUpdate(titulo="   ")
