from dataclasses import dataclass

@dataclass
class Produto:
    id_produto: int | None
    nome: str
    descricao: str
    categoria: str
    preco: float
    estoque: int
    ativo: bool
