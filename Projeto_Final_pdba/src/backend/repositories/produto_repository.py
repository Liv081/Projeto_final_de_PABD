from db.conexao import obter_conexao


class ProdutoRepository:

    def inserir(self, produto):
        conexao = obter_conexao()
        cursor = conexao.cursor()

        sql = """
        INSERT INTO produtos(nome, preco, estoque)
        VALUES(%s, %s, %s)
        """

        valores = (produto.nome, produto.preco, produto.estoque)

        cursor.execute(sql, valores)
        conexao.commit()

        cursor.close()
        conexao.close()

    def listar(self):
        conexao = obter_conexao()
        cursor = conexao.cursor()

        sql = "SELECT * FROM produtos"

        cursor.execute(sql)

        produtos = cursor.fetchall()

        cursor.close()
        conexao.close()

        return produtos

    def atualizar(self, produto):
        conexao = obter_conexao()
        cursor = conexao.cursor()

        sql = """
        UPDATE produtos
        SET nome=%s, preco=%s, estoque=%s
        WHERE id=%s
        """

        valores = (
            produto.nome,
            produto.preco,
            produto.estoque,
            produto.id
        )

        cursor.execute(sql, valores)

        conexao.commit()

        cursor.close()
        conexao.close()

    def remover(self, id_produto):
        conexao = obter_conexao()
        cursor = conexao.cursor()

        sql = "DELETE FROM produtos WHERE id=%s"

        cursor.execute(sql, (id_produto,))

        conexao.commit()

        cursor.close()
        conexao.close()
