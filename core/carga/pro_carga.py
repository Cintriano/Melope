import os
import datetime
from src.core.carga.util_carga import extrair_metadados_mp3
from src.core.database.melope_db import MelopeDB

def processar_pasta_musicas(caminho_pasta):
    """
    Percorre uma pasta e seus subdiretórios buscando arquivos MP3
    e extraindo seus metadados, salvando-os no banco de dados.

    Args:
        caminho_pasta: Caminho da pasta raiz para busca.

    Returns:
        Lista de dicionários com os metadados das músicas processadas.
    """
    lista_musicas = []

    if not os.path.exists(caminho_pasta):
        print(f"Pasta não encontrada: {caminho_pasta}")
        return lista_musicas

    # Define o caminho do banco de dados
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db_path = os.path.join(base_dir, "database", "melope.db")
    
    db = MelopeDB(db_path)

    try:
        for raiz, dirs, arquivos in os.walk(caminho_pasta):
            for arquivo in arquivos:
                if arquivo.lower().endswith(".mp3"):
                    caminho_completo = os.path.join(raiz, arquivo)
                    metadados = extrair_metadados_mp3(caminho_completo)
                    if metadados:
                        # Formata a duração (segundos -> HH:MM:SS)
                        segundos = metadados.get("duracao", 0)
                        duracao_str = str(datetime.timedelta(seconds=segundos))

                        db.songs.create_music(
                            nome=metadados.get("nome_musica", "Desconhecido"),
                            artista=metadados.get("artista", "Desconhecido"),
                            duracao=duracao_str,
                            caminho=metadados.get("caminho", caminho_completo),
                            bpm=0,
                            tom="",
                            status=True,
                            brilho=0.0,
                            pontos_onda=[]
                        )
                        lista_musicas.append(metadados)
    except Exception as e:
        print(f"Erro ao processar músicas: {e}")
    finally:
        db.close()
    
    return lista_musicas

if __name__ == "__main__":
    print(processar_pasta_musicas(r"G:\Meu Drive\05_Arquivos\Audios\Music\Honolulu"))
    pass