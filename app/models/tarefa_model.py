from dataclasses import dataclass

# DataClass remmove o uso de construtores e getters e setters, tornando o
# código mais limpo e legível, é primeira vez que uso ele.


# Geralmente uso uuid para IDs, vou usar INT aqui por causa do desafio.
@dataclass
class Tarefa:
    id: int
    titulo: str
    concluida: bool = False
