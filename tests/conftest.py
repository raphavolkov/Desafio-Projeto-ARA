import pytest

from app.services import tarefaService


@pytest.fixture(autouse=True)
def limpar_armazenamento():
    tarefaService.tarefas.clear()
    tarefaService.proximo_id = 1

    yield

    tarefaService.tarefas.clear()
    tarefaService.proximo_id = 1
