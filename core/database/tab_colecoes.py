import sqlite3

class TabelaColecoes:
    def __init__(self, conn):
        self.conn = conn
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS tab_colecoes (
            id_colecao INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            poster TEXT,
            capa_fundo TEXT,
            descricao TEXT,
            ordem INTEGER
        )
        """)
        self.conn.commit()

    def create(self, nome, poster, capa, descricao, ordem):
        sql = """
        INSERT INTO tab_colecoes (nome, poster, capa_fundo, descricao, ordem)
        VALUES (?, ?, ?, ?, ?)
        """
        self.cursor.execute(sql, (nome, poster, capa, descricao, ordem))
        self.conn.commit()
        return self.cursor.lastrowid

    def read_all(self):
        self.cursor.execute("SELECT * FROM tab_colecoes")
        return self.cursor.fetchall()
