from dominio.cliente import Cliente


class ClienteRepository:

    def __init__(self, conexao):
        self.conexao = conexao

    def inserir(self, cliente: Cliente):

        cursor = self.conexao.cursor()

        sql = '''
        INSERT INTO clientes
        (nome, telefone, email, endereco)
        VALUES (%s, %s, %s, %s)
        '''

        valores = (
            cliente.nome,
            cliente.telefone,
            cliente.email,
            cliente.endereco
        )

        cursor.execute(sql, valores)
        self.conexao.commit()

        novo_id = cursor.lastrowid

        cursor.close()

        return novo_id

    def listar(self):

        cursor = self.conexao.cursor(dictionary=True)

        cursor.execute('SELECT * FROM clientes ORDER BY nome')

        resultados = cursor.fetchall()

        cursor.close()

        return resultados

    def buscar_por_id(self, id_cliente):

        cursor = self.conexao.cursor(dictionary=True)

        sql = 'SELECT * FROM clientes WHERE id_cliente = %s'

        cursor.execute(sql, (id_cliente,))

        resultado = cursor.fetchone()

        cursor.close()

        return resultado

    def buscar_por_nome(self, nome):

        cursor = self.conexao.cursor(dictionary=True)

        sql = '''
        SELECT * FROM clientes
        WHERE nome LIKE %s
        '''

        cursor.execute(sql, (f'%{nome}%',))

        resultados = cursor.fetchall()

        cursor.close()

        return resultados

    def atualizar(self, cliente: Cliente):

        cursor = self.conexao.cursor()

        sql = '''
        UPDATE clientes
        SET
            nome = %s,
            telefone = %s,
            email = %s,
            endereco = %s
        WHERE id_cliente = %s
        '''

        valores = (
            cliente.nome,
            cliente.telefone,
            cliente.email,
            cliente.endereco,
            cliente.id_cliente
        )

        cursor.execute(sql, valores)

        self.conexao.commit()

        alterado = cursor.rowcount > 0

        cursor.close()

        return alterado

    def remover(self, id_cliente):

        cursor = self.conexao.cursor()

        sql = '''
        DELETE FROM clientes
        WHERE id_cliente = %s
        '''

        cursor.execute(sql, (id_cliente,))

        self.conexao.commit()

        removido = cursor.rowcount > 0

        cursor.close()

        return removido

    def total_clientes(self):

        cursor = self.conexao.cursor()

        cursor.execute(
            'SELECT COUNT(*) FROM clientes'
        )

        total = cursor.fetchone()[0]

        cursor.close()

        return total
