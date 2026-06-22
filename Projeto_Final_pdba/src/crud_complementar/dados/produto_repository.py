from dominio.produto import Produto


class ProdutoRepository:

    def __init__(self, conexao):
        self.conexao = conexao

    def inserir(self, produto: Produto):

        cursor = self.conexao.cursor()

        sql = '''
        INSERT INTO produtos
        (nome, descricao, categoria, preco, estoque, ativo)
        VALUES (%s, %s, %s, %s, %s, %s)
        '''

        valores = (
            produto.nome,
            produto.descricao,
            produto.categoria,
            produto.preco,
            produto.estoque,
            produto.ativo
        )

        cursor.execute(sql, valores)

        self.conexao.commit()

        novo_id = cursor.lastrowid

        cursor.close()

        return novo_id

    def listar(self):

        cursor = self.conexao.cursor(dictionary=True)

        cursor.execute(
            'SELECT * FROM produtos ORDER BY nome'
        )

        resultados = cursor.fetchall()

        cursor.close()

        return resultados

    def listar_ativos(self):

        cursor = self.conexao.cursor(dictionary=True)

        cursor.execute(
            'SELECT * FROM produtos WHERE ativo = TRUE'
        )

        resultados = cursor.fetchall()

        cursor.close()

        return resultados

    def buscar_por_categoria(self, categoria):

        cursor = self.conexao.cursor(dictionary=True)

        sql = '''
        SELECT * FROM produtos
        WHERE categoria = %s
        '''

        cursor.execute(sql, (categoria,))

        resultados = cursor.fetchall()

        cursor.close()

        return resultados

    def buscar_por_id(self, id_produto):

        cursor = self.conexao.cursor(dictionary=True)

        sql = '''
        SELECT * FROM produtos
        WHERE id_produto = %s
        '''

        cursor.execute(sql, (id_produto,))

        resultado = cursor.fetchone()

        cursor.close()

        return resultado

    def atualizar(self, produto: Produto):

        cursor = self.conexao.cursor()

        sql = '''
        UPDATE produtos
        SET
            nome = %s,
            descricao = %s,
            categoria = %s,
            preco = %s,
            estoque = %s,
            ativo = %s
        WHERE id_produto = %s
        '''

        valores = (
            produto.nome,
            produto.descricao,
            produto.categoria,
            produto.preco,
            produto.estoque,
            produto.ativo,
            produto.id_produto
        )

        cursor.execute(sql, valores)

        self.conexao.commit()

        alterado = cursor.rowcount > 0

        cursor.close()

        return alterado

    def atualizar_estoque(
        self,
        id_produto,
        novo_estoque
    ):

        cursor = self.conexao.cursor()

        sql = '''
        UPDATE produtos
        SET estoque = %s
        WHERE id_produto = %s
        '''

        cursor.execute(
            sql,
            (novo_estoque, id_produto)
        )

        self.conexao.commit()

        alterado = cursor.rowcount > 0

        cursor.close()

        return alterado

    def remover(self, id_produto):

        cursor = self.conexao.cursor()

        sql = '''
        DELETE FROM produtos
        WHERE id_produto = %s
        '''

        cursor.execute(sql, (id_produto,))

        self.conexao.commit()

        removido = cursor.rowcount > 0

        cursor.close()

        return removido
