from db.conexao import obter_conexao


class PedidoRepository:

    def inserir(self, pedido):
        conexao = obter_conexao()
        cursor = conexao.cursor()

        sql = """
        INSERT INTO pedidos(
            cliente_id,
            produto_id,
            quantidade,
            valor_total
        )
        VALUES(%s, %s, %s, %s)
        """

        valores = (
            pedido.cliente_id,
            pedido.produto_id,
            pedido.quantidade,
            pedido.valor_total
        )

        cursor.execute(sql, valores)

        conexao.commit()

        cursor.close()
        conexao.close()

    def listar(self):
        conexao = obter_conexao()
        cursor = conexao.cursor()

        sql = "SELECT * FROM pedidos"

        cursor.execute(sql)

        pedidos = cursor.fetchall()

        cursor.close()
        conexao.close()

        return pedidos

    def remover(self, id_pedido):
        conexao = obter_conexao()
        cursor = conexao.cursor()

        sql = "DELETE FROM pedidos WHERE id=%s"

        cursor.execute(sql, (id_pedido,))

        conexao.commit()

        cursor.close()
        conexao.close()
