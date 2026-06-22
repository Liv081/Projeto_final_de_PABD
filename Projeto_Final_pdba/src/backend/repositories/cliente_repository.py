from db.conexao import obter_conexao


class ClienteRepository:

    def inserir(self, cliente):
        conexao = obter_conexao()
        cursor = conexao.cursor()

        sql = """
        INSERT INTO clientes(nome, telefone)
        VALUES(%s, %s)
        """

        valores = (cliente.nome, cliente.telefone)

        cursor.execute(sql, valores)

        conexao.commit()

        cursor.close()
        conexao.close()

    def listar(self):
        conexao = obter_conexao()
        cursor = conexao.cursor()

        sql = "SELECT * FROM clientes"

        cursor.execute(sql)

        clientes = cursor.fetchall()

        cursor.close()
        conexao.close()

        return clientes

    def atualizar(self, cliente):
        conexao = obter_conexao()
        cursor = conexao.cursor()

        sql = """
        UPDATE clientes
        SET nome=%s, telefone=%s
        WHERE id=%s
        """

        valores = (
            cliente.nome,
            cliente.telefone,
            cliente.id
        )

        cursor.execute(sql, valores)

        conexao.commit()

        cursor.close()
        conexao.close()

    def remover(self, id_cliente):
        conexao = obter_conexao()
        cursor = conexao.cursor()

        sql = "DELETE FROM clientes WHERE id=%s"

        cursor.execute(sql, (id_cliente,))

        conexao.commit()

        cursor.close()
        conexao.close()
