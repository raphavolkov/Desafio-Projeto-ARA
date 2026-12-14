from pydantic import BaseModel, ConfigDict, field_validator, model_validator


class TarefaCreate(BaseModel):
    titulo: str

    model_config = ConfigDict(extra="forbid")

    @field_validator("titulo")
    @classmethod
    def validar_titulo(cls, valor: str) -> str:
        valor = valor.strip()

        if not valor:
            raise ValueError("O título não pode estar vazio.")

        return valor


class TarefaUpdate(BaseModel):
    titulo: str | None = None
    concluida: bool | None = None

    model_config = ConfigDict(extra="forbid")

    @field_validator("titulo")
    @classmethod
    def validar_titulo(cls, valor: str | None) -> str | None:
        if valor is not None:
            valor = valor.strip()

            if not valor:
                raise ValueError("O título não pode estar vazio.")

        return valor

    @model_validator(mode="after")
    def validar_atualizacao(self):
        if not self.model_fields_set:
            raise ValueError("Pelo menos um campo deve ser fornecido para atualização.")

        if any(getattr(self, campo) is None for campo in self.model_fields_set):
            raise ValueError("Os campos fornecidos não podem ser nulos.")

        return self


class TarefaResponse(BaseModel):
    id: int
    titulo: str
    concluida: bool

    model_config = ConfigDict(from_attributes=True)
