# Projeto ARA — API de Gerenciamento de Tarefas

API REST desenvolvida com Python e FastAPI para gerenciamento de tarefas, contemplando operações CRUD, validação de dados, tratamento de exceções e testes automatizados.

## Tecnologias utilizadas

- **Python** — linguagem de programação.
- **FastAPI** — construção da API REST.
- **Pydantic** — validação e estruturação dos dados.
- **Uvicorn** — servidor ASGI.
- **Pytest** — testes automatizados.
- **HTTPX** — cliente HTTP para testes de integração.
- **Ruff** — análise estática e padronização do código.

## Funcionalidades

A API disponibiliza as seguintes operações:

| Método | Endpoint | Descrição | Resposta |
|---|---|---|---|
| GET | `/tarefas/` | Lista todas as tarefas | 200 |
| POST | `/tarefas/` | Cria uma nova tarefa | 201 |
| PUT | `/tarefas/{id}` | Atualiza uma tarefa | 200 |
| DELETE | `/tarefas/{id}` | Exclui uma tarefa | 200 |

### Modelo de dados

Cada tarefa possui a seguinte estrutura:

```json
{
  "id": 1,
  "titulo": "Estudar FastAPI",
  "concluida": false
}
```

### Validações

- O título é obrigatório na criação.
- Não são permitidos títulos vazios ou compostos apenas por espaços.
- Espaços desnecessários no início e no final do título são removidos.
- Campos não definidos no schema são rejeitados.
- Atualizações podem modificar apenas os campos desejados.
- Atualizações com corpo vazio ou valores nulos são rejeitadas.
- Identificadores inexistentes retornam erro 404.

Exemplo de resposta para uma tarefa inexistente (404):

```json
{
  "detail": "Tarefa não encontrada."
}
```

## Estrutura do projeto

```text
app/
├── handlers/
│   └── exception_handler.py
├── models/
│   └── tarefa_model.py
├── router/
│   └── tarefa_router.py
├── schemas/
│   └── tarefa_schema.py
├── services/
│   └── tarefa_service.py
└── main.py

tests/
├── conftest.py
└── test_main.py
└── tarefas/
    ├── test_router.py
    ├── test_schema.py
    └── test_service.py
      

requirements.txt
.gitignore
pyproject.toml
```

### Organização da arquitetura

O projeto utiliza separação de responsabilidades:

- **Models:** representam as entidades e estruturas internas da aplicação.
- **Schemas:** definem os formatos de entrada e saída e realizam as validações dos dados.
- **Services:** concentram as regras de negócio e operações sobre as tarefas.
- **Routers:** recebem as requisições HTTP e conectam os endpoints aos serviços.
- **Handlers:** centralizam o tratamento de exceções da aplicação.
- **Tests:** verificam individualmente as regras de negócio, validações e comportamento dos endpoints.

## Como executar o projeto

O projeto pode ser executado em Windows ou Linux, desde que os pré-requisitos estejam instalados.

### Windows

#### 1. Instalar os pré-requisitos

Certifique-se de ter instalado:

- Python 3.10 ou superior.
- Git.

Downloads:

- Python: https://www.python.org/downloads/
- Git: https://git-scm.com/downloads

Verifique as instalações no PowerShell:

```powershell
python --version
git --version
```

Caso o comando `python` não seja reconhecido, tente:

```powershell
py --version
```

#### 2. Clonar o repositório

```powershell
git clone https://github.com/raphavolkov/Desafio-Projeto-ARA.git
cd Desafio-Projeto-ARA
```

#### 3. Criar o ambiente virtual

```powershell
python -m venv venv
```

Caso o comando `python` não seja reconhecido:

```powershell
py -m venv venv
```

#### 4. Ativar o ambiente virtual

No Windows PowerShell:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\venv\Scripts\Activate.ps1
```

No Windows CMD:

```cmd
venv\Scripts\activate.bat
```

Após a ativação, o terminal deverá apresentar `(venv)` antes do caminho atual.

#### 5. Instalar as dependências

Com o ambiente virtual ativado:

```powershell
python -m pip install -r requirements.txt
```

#### 6. Executar a aplicação

```powershell
python -m uvicorn app.main:app --reload
```

A API estará disponível em:

http://127.0.0.1:8000

A documentação interativa (Swagger) estará disponível em:

http://127.0.0.1:8000/docs

---

### Linux (Ubuntu/Debian)

#### 1. Atualizar os pacotes do sistema

Abra o terminal e execute:

```bash
sudo apt update
sudo apt upgrade -y
```

#### 2. Instalar os pré-requisitos

Instale Python, pip, suporte a ambientes virtuais e Git:

```bash
sudo apt install python3 python3-venv python3-pip git -y
```

Verifique as instalações:

```bash
python3 --version
pip3 --version
git --version
```

#### 3. Clonar o repositório

```bash
git clone https://github.com/raphavolkov/Desafio-Projeto-ARA.git
cd Desafio-Projeto-ARA
```

#### 4. Criar o ambiente virtual

```bash
python3 -m venv venv
```

#### 5. Ativar o ambiente virtual

```bash
source venv/bin/activate
```

Após a ativação, o terminal deverá apresentar `(venv)` antes do caminho atual.

#### 6. Instalar as dependências

Com o ambiente virtual ativado:

```bash
python -m pip install -r requirements.txt
```

#### 7. Executar a aplicação

```bash
python -m uvicorn app.main:app --reload
```

A API estará disponível em:

http://127.0.0.1:8000

A documentação interativa (Swagger) estará disponível em:

http://127.0.0.1:8000/docs

---

### Executar os testes

Com o ambiente virtual ativado, em qualquer um dos sistemas operacionais:

Para executar todos os testes:

```bash
python -m pytest
```

Para executar os testes com relatório de cobertura:

```bash
python -m pytest --cov=app --cov-report=term-missing
```

## Testes e cobertura

O projeto utiliza Pytest para automatizar os testes, organizados em três grupos:

- `test_schema.py`: validações dos schemas.
- `test_service.py`: regras de negócio e operações CRUD.
- `test_router.py`: integração e respostas HTTP dos endpoints.

Para executar todos os testes:

```bash
python -m pytest
```

Para executar os testes com relatório de cobertura:

```bash
python -m pytest --cov=app --cov-report=term-missing
```

### Resultados

- **31 testes automatizados.**
- **100% de cobertura de código.**
- **0 linhas não cobertas** nos módulos da aplicação.

A cobertura foi verificada utilizando o `pytest-cov`, garantindo que todos os módulos da aplicação fossem exercitados pelos testes automatizados.

## Decisões técnicas

### Armazenamento em memória

Para atender ao escopo do desafio, foi utilizado um dicionário Python como mecanismo de armazenamento.

Essa abordagem elimina a necessidade de configurar um banco de dados externo e permite concentrar o desenvolvimento nas regras de negócio, organização e comportamento da API.

### Separação de responsabilidades

A aplicação foi dividida em camadas para evitar concentração de responsabilidades nos endpoints e facilitar manutenção, testes e futuras evoluções.

### Tratamento de exceções

Foi implementado um handler global para converter erros de validação do FastAPI/Pydantic em respostas HTTP 400, mantendo um padrão consistente de comunicação de erros.

## Limitações e possíveis melhorias

Por se tratar de uma implementação voltada ao escopo do desafio, algumas funcionalidades foram deliberadamente deixadas de fora.

Possíveis evoluções:

- Persistência dos dados utilizando PostgreSQL.
- Controle de concorrência e integridade das operações.
- Autenticação e autorização de usuários.
- Paginação, filtros e ordenação de tarefas.
- Logging estruturado e monitoramento.
- Testes de carga e concorrência.
- Pipeline de integração e entrega contínua (CI/CD).

**Observação:** como os dados são armazenados em memória, todas as tarefas são perdidas quando a aplicação é reiniciada. O armazenamento atual também não oferece garantias de consistência entre múltiplos processos ou instâncias.

Resultado do desafio: Aprovado 15/12/26

---

Desenvolvido como parte do desafio técnico Projeto ARA.
