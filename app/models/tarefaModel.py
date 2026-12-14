from dataclasses import dataclass

# DataClass remmove o uso de construtores e getters e setters, tornando o
# código mais limpo e legível, é primeira vez que uso ele.
@dataclass
class Tarefa:
    id: int
    titulo: str
    concluida: bool = False
