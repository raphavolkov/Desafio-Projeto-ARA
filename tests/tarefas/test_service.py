import pytest

from app.schemas.tarefaSchema import TarefaCreate, TarefaUpdate
from app.services import tarefaService


def test_listar_tarefas_vazio():
    resultado = tarefaService.listar_tarefas()

    assert resultado == []


def test_criar_tarefa():
    dados = TarefaCreate(titulo="Estudar Python")

    resultado = tarefaService.criar_tarefa(dados)

    assert resultado.id == 1
    assert resultado.titulo == "Estudar Python"
    assert resultado.concluida is False


def test_listar_tarefas():
    dados = TarefaCreate(titulo="Estudar Python")

    tarefaService.criar_tarefa(dados)

    resultado = tarefaService.listar_tarefas()

    assert len(resultado) == 1
    assert resultado[0].titulo == "Estudar Python"


def test_incrementar_id_ao_criar_tarefas():
    primeira = tarefaService.criar_tarefa(TarefaCreate(titulo="Primeira tarefa"))

    segunda = tarefaService.criar_tarefa(TarefaCreate(titulo="Segunda tarefa"))

    assert primeira.id == 1
    assert segunda.id == 2


def test_atualizar_titulo():
    tarefa = tarefaService.criar_tarefa(TarefaCreate(titulo="Estudar Python"))

    dados = TarefaUpdate(titulo="Estudar FastAPI")

    resultado = tarefaService.atualizar_tarefa(tarefa.id, dados)

    assert resultado.titulo == "Estudar FastAPI"


def test_atualizar_concluida():
    tarefa = tarefaService.criar_tarefa(TarefaCreate(titulo="Estudar Python"))

    dados = TarefaUpdate(concluida=True)

    resultado = tarefaService.atualizar_tarefa(tarefa.id, dados)

    assert resultado.concluida is True


def test_atualizar_todos_os_campos():
    tarefa = tarefaService.criar_tarefa(TarefaCreate(titulo="Estudar Python"))

    dados = TarefaUpdate(titulo="Estudar FastAPI", concluida=True)

    resultado = tarefaService.atualizar_tarefa(tarefa.id, dados)

    assert resultado.titulo == "Estudar FastAPI"
    assert resultado.concluida is True


def test_atualizar_tarefa_inexistente():
    dados = TarefaUpdate(titulo="Estudar FastAPI")

    with pytest.raises(ValueError, match="Tarefa não encontrada."):
        tarefaService.atualizar_tarefa(999, dados)


def test_excluir_tarefa():
    tarefa = tarefaService.criar_tarefa(TarefaCreate(titulo="Estudar Python"))

    resultado = tarefaService.excluir_tarefa(tarefa.id)

    assert resultado.id == tarefa.id
    assert resultado.titulo == "Estudar Python"
    assert tarefa.id not in tarefaService.tarefas


def test_excluir_tarefa_inexistente():
    with pytest.raises(ValueError, match="Tarefa não encontrada."):
        tarefaService.excluir_tarefa(999)
