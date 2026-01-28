import sqlite3
import json

class TabelaMusicas:
    def __init__(self, conn):
        self.conn = conn
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS tab_musicas (
            id_musica INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            artista TEXT,
            duracao TEXT NOT NULL,
            caminho TEXT NOT NULL,
            bpm INTEGER,
            tom_musical TEXT,
            brilho_espectral REAL,
            pontos_onda TEXT,
            status BOOLEAN
        )
        """)
        self.conn.commit()

    def create_music(self, nome, artista, duracao, caminho, bpm, tom, status, brilho, pontos_onda):
        pontos_json = json.dumps(pontos_onda)
        sql = """
        INSERT INTO tab_musicas (nome, artista, duracao, caminho, bpm, tom_musical, status, brilho_espectral, pontos_onda)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        self.cursor.execute(sql, (nome, artista, duracao, caminho, bpm, tom, status, brilho, pontos_json))
        self.conn.commit()
        return self.cursor.lastrowid

    def read_all_music(self):
        self.cursor.execute("SELECT * FROM tab_musicas")
        rows = self.cursor.fetchall()
        resultado = []
        for row in rows:
            musica = list(row)
            if musica[-2]: # pontos_onda is at index 8 (0-indexed) or -2? Wait, let's check schema.
                           # id(0), nome(1), artista(2), duracao(3), caminho(4), bpm(5), tom(6), brilho(7), pontos(8), status(9)
                           # Actually in the create table:
                           # id_musica, nome, artista, duracao, caminho, bpm, tom_musical, brilho_espectral, pontos_onda, status
                           # Wait, let's check the order in CREATE TABLE vs INSERT.
                           # CREATE: id, nome, artista, duracao, caminho, bpm, tom, brilho, pontos, status
                           # INSERT: nome, artista, duracao, caminho, bpm, tom, status, brilho, pontos
                           # The INSERT statement has columns specified: (nome, artista, duracao, caminho, bpm, tom_musical, status, brilho_espectral, pontos_onda)
                           # So the order in DB will be as defined in CREATE TABLE.
                           # id(0), nome(1), artista(2), duracao(3), caminho(4), bpm(5), tom(6), brilho(7), pontos(8), status(9)
                try:
                    musica[8] = json.loads(musica[8])
                except:
                    pass
            resultado.append(musica)
        return resultado

    def get_id_by_name(self, nome):
        """
        Busca o ID de uma música pelo nome.
        Retorna o ID da primeira ocorrência encontrada ou None se não existir.
        """
        sql = "SELECT id_musica FROM tab_musicas WHERE nome = ?"
        self.cursor.execute(sql, (nome,))
        resultado = self.cursor.fetchone()
        if resultado:
            return resultado[0]
        return None

    def update_music(self, id_musica, novo_bpm, novo_tom):
        sql = "UPDATE tab_musicas SET bpm = ?, tom_musical = ? WHERE id_musica = ?"
        self.cursor.execute(sql, (novo_bpm, novo_tom, id_musica))
        self.conn.commit()

    def delete_music(self, id_musica):
        self.cursor.execute("DELETE FROM tab_musicas WHERE id_musica = ?", (id_musica,))
        self.conn.commit()
