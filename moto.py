from abc import ABC

class Moto(ABC):
    """Product (abstração) com o atributo `nome` e método `getNome()` conforme o diagrama."""

    def __init__(self, nome: str) -> None:
        if type(self) is Moto:
            raise TypeError("Moto é abstrata e não pode ser instanciada diretamente.")
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("`nome` é obrigatório (string não vazia).")
        self._nome = nome.strip()

    def getNome(self) -> str:
        return self._nome

    def __str__(self) -> str:
        return self.getNome()
