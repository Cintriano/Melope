import sqlite3

class TabelaRelacMusicasColecoes:
    def __init__(self, conn):
        self.conn = conn
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS tab_relac_musicas_colecoes (
            id_musica INTEGER,
            id_colecao INTEGER,
            FOREIGN KEY (id_musica) REFERENCES tab_musicas(id_musica),
            FOREIGN KEY (id_colecao) REFERENCES tab_colecoes(id_colecao),
            PRIMARY KEY (id_musica, id_colecao)
        )
        """)
        self.conn.commit()

    def add_music_to_collection(self, id_musica, id_colecao):
        try:
            sql = "INSERT INTO tab_relac_musicas_colecoes (id_musica, id_colecao) VALUES (?, ?)"
            self.cursor.execute(sql, (id_musica, id_colecao))
            self.conn.commit()
        except sqlite3.IntegrityError:
            print("Essa relação já existe.")

    def get_musics_from_collection(self, id_colecao):
        sql = """
        SELECT m.nome, m.artista 
        FROM tab_musicas m
        JOIN tab_relac_musicas_colecoes r ON m.id_musica = r.id_musica
        WHERE r.id_colecao = ?
        """
        self.cursor.execute(sql, (id_colecao,))
        return self.cursor.fetchall()
