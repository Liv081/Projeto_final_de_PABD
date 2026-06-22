from repositories.produto_repository import ProdutoRepository
from models.produto import Produto


class ProdutoService:

    def __init__(self):
        self.repository = ProdutoRepository()

    def cadastrar_produto(self, nome, preco, estoque):

        if preco <= 0:
            print("Preço inválido.")
            return

        if estoque < 0:
            print("Estoque inválido.")
            return

        produto = Produto(nome, preco, estoque)

        self.repository.inserir(produto)

        print("Produto cadastrado com sucesso!")

    def listar_produtos(self):

        produtos = self.repository.listar()

        if not produtos:
            print("Nenhum produto cadastrado.")
            return

        for produto in produtos:
            print(produto)

    def atualizar_produto(self, id, nome, preco, estoque):

        produto = Produto(nome, preco, estoque, id)

        self.repository.atualizar(produto)

        print("Produto atualizado!")

    def remover_produto(self, id_produto):

        self.repository.remover(id_produto)

        print("Produto removido!")
