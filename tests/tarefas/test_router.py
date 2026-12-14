from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_listar_tarefas():
    response = client.get("/tarefas/")

    assert response.status_code == 200
    assert response.json() == []


def test_criar_tarefa():
    response = client.post("/tarefas/", json={"titulo": "Estudar FastAPI"})

    assert response.status_code == 201
    assert response.json() == {"id": 1, "titulo": "Estudar FastAPI", "concluida": False}


def test_criar_tarefa_com_titulo_vazio():
    response = client.post("/tarefas/", json={"titulo": "   "})

    assert response.status_code == 400


def test_atualizar_tarefa():
    tarefa = client.post("/tarefas/", json={"titulo": "Estudar FastAPI"})
    assert tarefa.status_code == 201

    response = client.put(
        "/tarefas/1", json={"titulo": "Estudar Python", "concluida": True}
    )

    assert response.status_code == 200
    assert response.json() == {"id": 1, "titulo": "Estudar Python", "concluida": True}


def test_atualizar_tarefa_inexistente():
    response = client.put("/tarefas/999", json={"titulo": "Tarefa inexistente"})

    assert response.status_code == 404
    assert response.json() == {"detail": "Tarefa não encontrada."}


def test_atualizar_somente_concluida():
    tarefa = client.post("/tarefas/", json={"titulo": "Estudar FastAPI"})
    assert tarefa.status_code == 201

    response = client.put("/tarefas/1", json={"concluida": True})

    assert response.status_code == 200
    assert response.json() == {"id": 1, "titulo": "Estudar FastAPI", "concluida": True}


def test_atualizar_tarefa_com_body_vazio():
    tarefa = client.post("/tarefas/", json={"titulo": "Estudar FastAPI"})
    assert tarefa.status_code == 201

    response = client.put("/tarefas/1", json={})
    assert response.status_code == 400


def test_excluir_tarefa():
    tarefa = client.post("/tarefas/", json={"titulo": "Estudar FastAPI"})
    assert tarefa.status_code == 201

    response = client.delete("/tarefas/1")

    assert response.status_code == 200
    assert response.json() == {"id": 1, "titulo": "Estudar FastAPI", "concluida": False}


def test_excluir_tarefa_inexistente():
    response = client.delete("/tarefas/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Tarefa não encontrada."}
