from dataclasses import dataclass

@dataclass
class Cliente:
    id_cliente: int | None
    nome: str
    telefone: str
    email: str
    endereco: str
