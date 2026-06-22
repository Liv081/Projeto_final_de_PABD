from dataclasses import dataclass

@dataclass
class ItemPedido:
    id_item: int | None
    id_pedido: int
    id_produto: int
    quantidade: int
    preco_unitario: float
    subtotal: float
