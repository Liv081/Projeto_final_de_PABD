from repositories.pedido_repository import PedidoRepository
from models.pedido import Pedido
from repositories.produto_repository import ProdutoRepository


class PedidoService:

    def __init__(self):
        self.repository = PedidoRepository()
        self.produto_repository = ProdutoRepository()

    def criar_pedido(self, cliente_id, produto_id, quantidade):

        produtos = self.produto_repository.listar()

        produto_encontrado = None

        for produto in produtos:

            if produto[0] == produto_id:
                produto_encontrado = produto
                break

        if produto_encontrado is None:
            print("Produto não encontrado.")
            return

        preco = produto_encontrado[2]
        estoque = produto_encontrado[3]

        if quantidade > estoque:
            print("Estoque insuficiente.")
            return

        valor_total = preco * quantidade

        pedido = Pedido(
            cliente_id,
            produto_id,
            quantidade,
            valor_total
        )

        self.repository.inserir(pedido)

        print("Pedido criado com sucesso!")

    def listar_pedidos(self):

        pedidos = self.repository.listar()

        for pedido in pedidos:
            print(pedido)

    def remover_pedido(self, id_pedido):

        self.repository.remover(id_pedido)

        print("Pedido removido!")
