import os
from mutagen.mp3 import MP3
from mutagen.id3 import ID3, TIT2, TPE1, TALB, APIC

def extrair_metadados_mp3(caminho_arquivo):
    """
    Extrai metadados de um arquivo MP3.
    
    Args:
        caminho_arquivo: Caminho do arquivo (str).
        
    Returns:
        Dicionário com:
        - nome_musica
        - duracao (segundos inteiros)
        - artista
        - caminho
    """
    if not os.path.exists(caminho_arquivo) or not os.path.isfile(caminho_arquivo):
        return None

    audio = MP3(caminho_arquivo, ID3=ID3)

    # Nome do arquivo sem extensão como fallback
    nome_arquivo_sem_ext = os.path.splitext(os.path.basename(caminho_arquivo))[0]

    metadados = {
        "nome_musica": nome_arquivo_sem_ext,
        "duracao": int(audio.info.length),
        "artista": "Desconhecido",
        "caminho": caminho_arquivo
    }

    # Tenta ler tags ID3 se existirem
    if audio.tags:
        titulo_tag = audio.tags.get("TIT2")
        if titulo_tag:
            metadados["nome_musica"] = str(titulo_tag)
            
        metadados["artista"] = str(audio.tags.get("TPE1", "Desconhecido"))
            
    return metadados


if __name__ == "__main__":
    print(extrair_metadados_mp3(r"G:\Meu Drive\05_Arquivos\Audios\Music\Honolulu\Aloha Oe.mp3"))
    pass
