import sqlite3


def conectar_banco(nome_db='banco.db'):
    try:
        banco = sqlite3.connect(nome_db)
        banco.row_factory = sqlite3.Row
        return banco

    except sqlite3.Error as e:
        raise RuntimeError('Falha ao conectar ao banco de dados') from e


def criar_tabela_despesas(nome_db: str = 'banco.db'):
    conexao = conectar_banco(nome_db)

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


def inserir_despesa(desc: str, valor:float, categ: str, data: str, nome_db: str = 'banco.db') -> int:
    conexao = conectar_banco(nome_db)

    try:
        cursor = conexao.cursor()
        cursor.execute('''
INSERT INTO despesas (descricao, valor, categoria, data)
VALUES (?, ?, ?, ?);
''', (desc, valor, categ, data))
        conexao.commit()
        return cursor.lastrowid

    except sqlite3.Error as e:
        conexao.rollback()
        raise RuntimeError('Falha ao inserir despesa no banco.') from e

    finally:
        conexao.close()


def listar_despesas(nome_db: str = 'banco.db') -> list[dict]:
    conexao = conectar_banco(nome_db)

    try:
        cursor = conexao.cursor()
        cursor.execute('''
SELECT * FROM despesas
ORDER BY data DESC, id DESC;
        ''')
        linhas = cursor.fetchall()
        return [dict(linha) for linha in linhas]

    except sqlite3.Error as e:
        raise RuntimeError('Falha ao listar as despesas no banco.') from e

    finally:
        conexao.close()


def busar_despesas_por_id(despesa_id:int, nome_db: str = 'banco.db') -> dict | None:
    conexao = conectar_banco(nome_db)

    try:
        cursor = conexao.cursor()
        cursor.execute('''
SELECT * FROM despesas
WHERE ID = ?;
''', (despesa_id,))
        linha = cursor.fetchone()
        return dict(linha) if linha is not None else None

    except sqlite3.Error as e:
        raise RuntimeError('Falha ao Bsucar a despesa por ID.') from e

    finally:
        conexao.close()


def atualizar_despesa(despesa_id: int, desc: str, valor: float, categ: str, data: str, nome_db: str = 'banco.db') -> bool:
    conexao = conectar_banco(nome_db)

    try:
        cursor = conexao.cursor()
        cursor.execute('''
UPDATE despesas
SET descricao = ?, valor = ?, categoria = ?, data = ?
WHERE id = ?;
''', (desc, valor, categ, data, despesa_id))
        conexao.commit()
        return cursor.rowcount > 0

    except sqlite3.Error as e:
        conexao.rollback()
        raise RuntimeError('Falha ao atualizar a despesa no banco.') from e

    finally:
        conexao.close()


def deletar_despesa(despesa_id: int, nome_db:str = 'banco.db') -> bool:
    conexao = conectar_banco(nome_db)

    try:
        cursor = conexao.cursor()
        cursor.execute('''
DELETE FROM despesas
WHERE id = ?;
''', (despesa_id,))
        conexao.commit()
        return cursor.rowcount > 0

    except sqlite3.Error as e:
        conexao.rollback()
        raise RuntimeError('Falha ao deletar a despesa no banco.') from e

    finally:
        conexao.close()

