#  vou usar o SQLite3 para banco de dados real

import sqlite3
#  o sqlite3 transforma o arquivo em .db

#  a conexão é como abrir a porta do banco de dados. Mas só abrir a porta não faz nada. Você precisa de alguém para entrar e fazer as coisas lá dentro.
# O cursor é esse alguém — é ele que executa os comandos SQL, busca os dados e traz os resultados para você.
def criar_banco():
    conexao = sqlite3.connect("financeiro.db")
    cursor = conexao.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS gastos (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            descricao   TEXT NOT NULL,
            valor       REAL NOT NULL,
            categoria   TEXT NOT NULL,
            data        TEXT NOT NULL
        )
    ''')
    conexao.commit()
    conexao.close()
# conexao.commit()  #  o commit é como se fosse um "salvar" no banco de dados.

if __name__ == '__main__':
    criar_banco()
    print("Banco de dados criado com sucesso!")
    
    