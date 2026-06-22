from dominio.pedido import Pedido


class PedidoRepository:

    def __init__(self, conexao):
        self.conexao = conexao

    def inserir(self, pedido: Pedido):

        cursor = self.conexao.cursor()

        sql = '''
        INSERT INTO pedidos
        (id_cliente, status_pedido, valor_total)
        VALUES (%s, %s, %s)
        '''

        valores = (
            pedido.id_cliente,
            pedido.status_pedido,
            pedido.valor_total
        )

        cursor.execute(sql, valores)

        self.conexao.commit()

        novo_id = cursor.lastrowid

        cursor.close()

        return novo_id

    def listar(self):

        cursor = self.conexao.cursor(dictionary=True)

        sql = '''
        SELECT
            p.id_pedido,
            c.nome AS cliente,
            p.data_pedido,
            p.status_pedido,
            p.valor_total
        FROM pedidos p
        INNER JOIN clientes c
            ON p.id_cliente = c.id_cliente
        ORDER BY p.id_pedido DESC
        '''

        cursor.execute(sql)

        resultados = cursor.fetchall()

        cursor.close()

        return resultados

    def buscar_por_id(self, id_pedido):

        cursor = self.conexao.cursor(dictionary=True)

        sql = '''
        SELECT * FROM pedidos
        WHERE id_pedido = %s
        '''

        cursor.execute(sql, (id_pedido,))

        resultado = cursor.fetchone()

        cursor.close()

        return resultado

    def buscar_por_status(self, status):

        cursor = self.conexao.cursor(dictionary=True)

        sql = '''
        SELECT * FROM pedidos
        WHERE status_pedido = %s
        '''

        cursor.execute(sql, (status,))

        resultados = cursor.fetchall()

        cursor.close()

        return resultados

    def atualizar(self, pedido: Pedido):

        cursor = self.conexao.cursor()

        sql = '''
        UPDATE pedidos
        SET
            id_cliente = %s,
            status_pedido = %s,
            valor_total = %s
        WHERE id_pedido = %s
        '''

        valores = (
            pedido.id_cliente,
            pedido.status_pedido,
            pedido.valor_total,
            pedido.id_pedido
        )

        cursor.execute(sql, valores)

        self.conexao.commit()

        alterado = cursor.rowcount > 0

        cursor.close()

        return alterado

    def atualizar_status(
        self,
        id_pedido,
        novo_status
    ):

        cursor = self.conexao.cursor()

        sql = '''
        UPDATE pedidos
        SET status_pedido = %s
        WHERE id_pedido = %s
        '''

        cursor.execute(
            sql,
            (novo_status, id_pedido)
        )

        self.conexao.commit()

        alterado = cursor.rowcount > 0

        cursor.close()

        return alterado

    def remover(self, id_pedido):

        cursor = self.conexao.cursor()

        sql = '''
        DELETE FROM pedidos
        WHERE id_pedido = %s
        '''

        cursor.execute(sql, (id_pedido,))

        self.conexao.commit()

        removido = cursor.rowcount > 0

        cursor.close()

        return removido

    def total_vendas(self):

        cursor = self.conexao.cursor()

        cursor.execute(
            'SELECT SUM(valor_total) FROM pedidos'
        )

        total = cursor.fetchone()[0]

        cursor.close()

        return total
