import sqlite3


def conectar_banco(nome_db='banco.db'):
    try:
        banco = sqlite3.connect(nome_db)
        banco.row_factory = sqlite3.Row
        return banco

    except sqlite3.Error as e:
        raise RuntimeError('Falha ao conectar ao banco de dados') from e


def criar_tabela_despesas():
    conexao = conectar_banco()

    try:
        cursor = conexao.cursor()
        cursor.execute('''
CREATE TABLE IF NOT EXISTS despesas(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    descricao TEXT NOT NULL,
    valor REAL  NOT NULL CHECK(valor > 0),
    categoria TEXT NOT NULL,
    data TEXT  NOT NULL
);''')
        conexao.commit()

    except sqlite3.Error as e:
        conexao.rollback()
        raise RuntimeError('Falha ao executar operação no banco.') from e

    finally:
        conexao.close()
