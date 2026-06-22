class Produto:

    def __init__(self, nome, preco, estoque, id=None):
        self.id = id
        self.nome = nome
        self.preco = preco
        self.estoque = estoque
