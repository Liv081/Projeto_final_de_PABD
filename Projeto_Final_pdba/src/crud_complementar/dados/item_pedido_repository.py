from dominio.item_pedido import ItemPedido


class ItemPedidoRepository:

    def __init__(self, conexao):
        self.conexao = conexao

    def inserir(self, item: ItemPedido):

        cursor = self.conexao.cursor()

        sql = '''
        INSERT INTO itens_pedido
        (
            id_pedido,
            id_produto,
            quantidade,
            preco_unitario,
            subtotal
        )
        VALUES (%s, %s, %s, %s, %s)
        '''

        valores = (
            item.id_pedido,
            item.id_produto,
            item.quantidade,
            item.preco_unitario,
            item.subtotal
        )

        cursor.execute(sql, valores)

        self.conexao.commit()

        novo_id = cursor.lastrowid

        cursor.close()

        return novo_id

    def listar_por_pedido(self, id_pedido):

        cursor = self.conexao.cursor(dictionary=True)

        sql = '''
        SELECT
            i.id_item,
            p.nome,
            i.quantidade,
            i.preco_unitario,
            i.subtotal
        FROM itens_pedido i
        INNER JOIN produtos p
            ON i.id_produto = p.id_produto
        WHERE i.id_pedido = %s
        '''

        cursor.execute(sql, (id_pedido,))

        resultados = cursor.fetchall()

        cursor.close()

        return resultados

    def remover(self, id_item):

        cursor = self.conexao.cursor()

        sql = '''
        DELETE FROM itens_pedido
        WHERE id_item = %s
        '''

        cursor.execute(sql, (id_item,))

        self.conexao.commit()

        removido = cursor.rowcount > 0

        cursor.close()

        return removido

    def remover_por_pedido(self, id_pedido):

        cursor = self.conexao.cursor()

        sql = '''
        DELETE FROM itens_pedido
        WHERE id_pedido = %s
        '''

        cursor.execute(sql, (id_pedido,))

        self.conexao.commit()

        removidos = cursor.rowcount > 0

        cursor.close()

        return removidos
