import sqlite3
from .tab_musicas import TabelaMusicas
from .tab_colecoes import TabelaColecoes
from .tab_rel_musicas_colecoes import TabelaRelacMusicasColecoes
from .tab_registro_reproducao import TabelaRegistro

class MelopeDB:
    def __init__(self, db_name="melope.db"):
        self.conn = sqlite3.connect(db_name)
        
        # Inicializa as tabelas
        self.songs = TabelaMusicas(self.conn)
        self.collections = TabelaColecoes(self.conn)
        self.relationships = TabelaRelacMusicasColecoes(self.conn)
        self.playback_log = TabelaRegistro(self.conn)

    def close(self):
        self.conn.close()

if __name__ == "__main__":
    db = MelopeDB()

    # 1. Adicionar Música
    pontos_falsos = [0.1, 0.5, 0.9, 0.3]
    id_musica = db.songs.create(
        nome="HELLS BELLS",
        artista="AC/DC",
        duracao="00:03:00",
        caminho="C:/User/Music/HellsBells.mp3",
        bpm=80,
        tom="Cm",
        brilho=3500.5,
        pontos_onda=pontos_falsos,
        status=True
    )
    print(f"Música inserida com ID: {id_musica}")

    # 2. Criar Coleção
    id_colecao = db.collections.create("Rock", "C:/poster.jpg", "C:/fundo.jpg", "Rock pesadão", 1)
    print(f"Coleção inserida com ID: {id_colecao}")

    # 3. Relacionar Música e Coleção
    db.relationships.add_music_to_collection(id_musica, id_colecao)
    print("Música vinculada à coleção.")

    # 4. Registrar Reprodução
    db.playback_log.register_play(id_musica, ponto_parada=120, concluido=True)
    print("Log de reprodução salvo.")

    # 5. Ler dados para conferência
    todas = db.songs.read_all()
    print("\n--- Lista de Músicas no Banco ---")
    for m in todas:
        # m[8] é a lista de pontos de onda
        print(f"ID: {m[0]} | Nome: {m[1]} | Onda: {m[8]}")

    db.close()
