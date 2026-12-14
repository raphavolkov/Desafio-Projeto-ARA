import pytest

from app.services import tarefa_service


@pytest.fixture(autouse=True)
def limpar_armazenamento():
    tarefa_service.tarefas.clear()
    tarefa_service.proximo_id = 1

    yield

    tarefa_service.tarefas.clear()
    tarefa_service.proximo_id = 1
