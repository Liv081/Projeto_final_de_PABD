from repositories.cliente_repository import ClienteRepository
from models.cliente import Cliente


class ClienteService:

    def __init__(self):
        self.repository = ClienteRepository()

    def cadastrar_cliente(self, nome, telefone):

        cliente = Cliente(nome, telefone)

        self.repository.inserir(cliente)

        print("Cliente cadastrado!")

    def listar_clientes(self):

        clientes = self.repository.listar()

        for cliente in clientes:
            print(cliente)

    def atualizar_cliente(self, id, nome, telefone):

        cliente = Cliente(nome, telefone, id)

        self.repository.atualizar(cliente)

        print("Cliente atualizado!")

    def remover_cliente(self, id_cliente):

        self.repository.remover(id_cliente)

        print("Cliente removido!")
