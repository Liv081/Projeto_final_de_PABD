from services.produto_service import ProdutoService
from services.cliente_service import ClienteService
from services.pedido_service import PedidoService


produto_service = ProdutoService()
cliente_service = ClienteService()
pedido_service = PedidoService()


def menu():

    while True:

        print("\n===== SISTEMA LANCHONETE =====")

        print("1 - Cadastrar Produto")
        print("2 - Listar Produtos")
        print("3 - Atualizar Produto")
        print("4 - Remover Produto")

        print("5 - Cadastrar Cliente")
        print("6 - Listar Clientes")
        print("7 - Atualizar Cliente")
        print("8 - Remover Cliente")

        print("9 - Criar Pedido")
        print("10 - Listar Pedidos")
        print("11 - Remover Pedido")

        print("0 - Sair")

        opcao = input("Escolha: ")

        match opcao:

            case "1":
                nome = input("Nome: ")
                preco = float(input("Preço: "))
                estoque = int(input("Estoque: "))

                produto_service.cadastrar_produto(
                    nome,
                    preco,
                    estoque
                )

            case "2":
                produto_service.listar_produtos()

            case "3":
                id = int(input("ID: "))
                nome = input("Novo nome: ")
                preco = float(input("Novo preço: "))
                estoque = int(input("Novo estoque: "))

                produto_service.atualizar_produto(
                    id,
                    nome,
                    preco,
                    estoque
                )

            case "4":
                id = int(input("ID: "))

                produto_service.remover_produto(id)

            case "5":
                nome = input("Nome: ")
                telefone = input("Telefone: ")

                cliente_service.cadastrar_cliente(
                    nome,
                    telefone
                )

            case "6":
                cliente_service.listar_clientes()

            case "7":
                id = int(input("ID: "))
                nome = input("Novo nome: ")
                telefone = input("Novo telefone: ")

                cliente_service.atualizar_cliente(
                    id,
                    nome,
                    telefone
                )

            case "8":
                id = int(input("ID: "))

                cliente_service.remover_cliente(id)

            case "9":
                cliente_id = int(input("ID Cliente: "))
                produto_id = int(input("ID Produto: "))
                quantidade = int(input("Quantidade: "))

                pedido_service.criar_pedido(
                    cliente_id,
                    produto_id,
                    quantidade
                )

            case "10":
                pedido_service.listar_pedidos()

            case "11":
                id = int(input("ID Pedido: "))

                pedido_service.remover_pedido(id)

            case "0":
                print("Sistema encerrado.")
                break

            case _:
                print("Opção inválida.")


if __name__ == "__main__":
    menu()
