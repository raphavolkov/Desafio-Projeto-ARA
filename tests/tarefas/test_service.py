import pytest

from app.schemas.tarefa_schema import TarefaCreate, TarefaUpdate
from app.services import tarefa_service


def test_listar_tarefas_vazio():
    resultado = tarefa_service.listar_tarefas()

    assert resultado == []


def test_criar_tarefa():
    dados = TarefaCreate(titulo="Estudar Python")

    resultado = tarefa_service.criar_tarefa(dados)

    assert resultado.id == 1
    assert resultado.titulo == "Estudar Python"
    assert resultado.concluida is False


def test_listar_tarefas():
    dados = TarefaCreate(titulo="Estudar Python")

    tarefa_service.criar_tarefa(dados)

    resultado = tarefa_service.listar_tarefas()

    assert len(resultado) == 1
    assert resultado[0].titulo == "Estudar Python"


def test_incrementar_id_ao_criar_tarefas():
    primeira = tarefa_service.criar_tarefa(TarefaCreate(titulo="Primeira tarefa"))

    segunda = tarefa_service.criar_tarefa(TarefaCreate(titulo="Segunda tarefa"))

    assert primeira.id == 1
    assert segunda.id == 2


def test_atualizar_titulo():
    tarefa = tarefa_service.criar_tarefa(TarefaCreate(titulo="Estudar Python"))

    dados = TarefaUpdate(titulo="Estudar FastAPI")

    resultado = tarefa_service.atualizar_tarefa(tarefa.id, dados)

    assert resultado.titulo == "Estudar FastAPI"


def test_atualizar_concluida():
    tarefa = tarefa_service.criar_tarefa(TarefaCreate(titulo="Estudar Python"))

    dados = TarefaUpdate(concluida=True)

    resultado = tarefa_service.atualizar_tarefa(tarefa.id, dados)

    assert resultado.concluida is True


def test_atualizar_todos_os_campos():
    tarefa = tarefa_service.criar_tarefa(TarefaCreate(titulo="Estudar Python"))

    dados = TarefaUpdate(titulo="Estudar FastAPI", concluida=True)

    resultado = tarefa_service.atualizar_tarefa(tarefa.id, dados)

    assert resultado.titulo == "Estudar FastAPI"
    assert resultado.concluida is True


def test_atualizar_tarefa_inexistente():
    dados = TarefaUpdate(titulo="Estudar FastAPI")

    with pytest.raises(ValueError, match="Tarefa não encontrada."):
        tarefa_service.atualizar_tarefa(999, dados)


def test_excluir_tarefa():
    tarefa = tarefa_service.criar_tarefa(TarefaCreate(titulo="Estudar Python"))

    resultado = tarefa_service.excluir_tarefa(tarefa.id)

    assert resultado.id == tarefa.id
    assert resultado.titulo == "Estudar Python"
    assert tarefa.id not in tarefa_service.tarefas


def test_excluir_tarefa_inexistente():
    with pytest.raises(ValueError, match="Tarefa não encontrada."):
        tarefa_service.excluir_tarefa(999)
