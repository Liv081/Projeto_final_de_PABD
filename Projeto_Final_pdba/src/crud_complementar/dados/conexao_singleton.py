import mysql.connector


class ConexaoSingleton:

    _conexao = None

    @classmethod
    def obter_conexao(cls):

        if cls._conexao is None:

            cls._conexao = mysql.connector.connect(
                host='localhost',
                user='root',
                password='SUA_SENHA',
                database='lanchonete_db'
            )

        return cls._conexao

    @classmethod
    def fechar_conexao(cls):

        if cls._conexao is not None:
            cls._conexao.close()
            cls._conexao = None
