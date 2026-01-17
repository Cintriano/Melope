import sqlite3
from datetime import datetime

class TabelaRegistro:
    def __init__(self, conn):
        self.conn = conn
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS tab_registro_reproducao (
            id_registro INTEGER PRIMARY KEY AUTOINCREMENT,
            id_musica INTEGER,
            data_hora TEXT,
            ponto_parada_segundos REAL,
            concluido BOOLEAN,
            FOREIGN KEY (id_musica) REFERENCES tab_musicas(id_musica)
        )
        """)
        self.conn.commit()

    def register_play(self, id_musica, ponto_parada, concluido):
        data_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        sql = """
        INSERT INTO tab_registro_reproducao (id_musica, data_hora, ponto_parada_segundos, concluido)
        VALUES (?, ?, ?, ?)
        """
        self.cursor.execute(sql, (id_musica, data_hora, ponto_parada, concluido))
        self.conn.commit()
