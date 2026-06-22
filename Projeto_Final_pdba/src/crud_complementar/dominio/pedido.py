from dataclasses import dataclass

@dataclass
class Pedido:
    id_pedido: int | None
    id_cliente: int
    status_pedido: str
    valor_total: float
