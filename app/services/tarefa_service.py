from app.models.tarefa_model import Tarefa
from app.schemas.tarefa_schema import TarefaCreate, TarefaUpdate

tarefas: dict[int, Tarefa] = {}
proximo_id: int = 1


def listar_tarefas() -> list[Tarefa]:
    return list(tarefas.values())


def criar_tarefa(dados: TarefaCreate) -> Tarefa:
    # o global é pra informar ao python que voce vai atualizar uma variavel global sem o python reclamar.
    # é a primeira vez q uso tbm
    global proximo_id

    tarefa = Tarefa(id=proximo_id, titulo=dados.titulo)

    tarefas[proximo_id] = tarefa
    proximo_id += 1

    return tarefa


def atualizar_tarefa(id: int, dados: TarefaUpdate) -> Tarefa:
    tarefa = tarefas.get(id)

    if tarefa is None:
        raise ValueError("Tarefa não encontrada.")

    if dados.titulo is not None:
        tarefa.titulo = dados.titulo

    if dados.concluida is not None:
        tarefa.concluida = dados.concluida

    return tarefa


def excluir_tarefa(id: int) -> Tarefa:
    tarefa = tarefas.pop(id, None)

    if tarefa is None:
        raise ValueError("Tarefa não encontrada.")

    return tarefa
