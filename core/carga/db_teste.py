import os
import sys

# Adiciona o diretório raiz do projeto ao sys.path para permitir importações
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(os.path.dirname(os.path.dirname(current_dir)))
sys.path.append(project_root)

from src.core.database.melope_db import MelopeDB

def visualizar_banco():
    # Define o caminho do banco de dados
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db_path = os.path.join(base_dir, "database", "melope.db")
    
    print(f"Conectando ao banco de dados em: {db_path}")
    db = MelopeDB(db_path)

    print("\n=== TABELA MÚSICAS ===")
    musicas = db.songs.read_all_music()
    if not musicas:
        print("Nenhuma música encontrada.")
    else:
        print(f"{'ID':<5} {'Nome':<30} {'Artista':<20} {'Duração':<10} {'Caminho'}")
        print("-" * 100)
        for m in musicas:
            # id(0), nome(1), artista(2), duracao(3), caminho(4)
            print(f"{m[0]:<5} {str(m[1])[:28]:<30} {str(m[2])[:18]:<20} {str(m[3]):<10} {m[4]}")

    print("\n=== TABELA COLEÇÕES ===")
    colecoes = db.collections.read_all()
    if not colecoes:
        print("Nenhuma coleção encontrada.")
    else:
        print(f"{'ID':<5} {'Nome':<30} {'Descrição'}")
        print("-" * 60)
        for c in colecoes:
            # id(0), nome(1), poster(2), capa(3), descricao(4), ordem(5)
            print(f"{c[0]:<5} {str(c[1])[:28]:<30} {str(c[4])}")

    print("\n=== TABELA RELAÇÃO MÚSICAS-COLEÇÕES ===")
    # Como não há um método read_all na classe de relacionamento, vamos fazer uma consulta direta
    db.relationships.cursor.execute("SELECT * FROM tab_relac_musicas_colecoes")
    relacoes = db.relationships.cursor.fetchall()
    if not relacoes:
        print("Nenhuma relação encontrada.")
    else:
        print(f"{'ID Música':<10} {'ID Coleção':<10}")
        print("-" * 25)
        for r in relacoes:
            print(f"{r[0]:<10} {r[1]:<10}")

    print("\n=== TABELA REGISTRO REPRODUÇÃO ===")
    # Como não há um método read_all na classe de registro, vamos fazer uma consulta direta
    db.playback_log.cursor.execute("SELECT * FROM tab_registro_reproducao")
    registros = db.playback_log.cursor.fetchall()
    if not registros:
        print("Nenhum registro de reprodução encontrado.")
    else:
        print(f"{'ID':<5} {'ID Música':<10} {'Data/Hora':<20} {'Parada (s)':<10} {'Concluído'}")
        print("-" * 60)
        for r in registros:
            # id(0), id_musica(1), data(2), parada(3), concluido(4)
            print(f"{r[0]:<5} {r[1]:<10} {r[2]:<20} {r[3]:<10} {r[4]}")

    db.close()

if __name__ == "__main__":
    visualizar_banco()
