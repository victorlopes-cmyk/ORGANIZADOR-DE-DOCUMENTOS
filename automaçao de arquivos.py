
import os 
import shutil
import hashlib
from zipfile import ZipFile

# Pasta principal 
PASTA_ORIGEM = "arquivos"
PASTA_BACKUP =  "backup"

# Criar Backup
def criar_backup():
    if os.path.exists(PASTA_BACKUP):
        shutil.rmtree(PASTA_BACKUP) 


    shutil.copytree(PASTA_ORIGEM, PASTA_BACKUP)
    print("Backup criado com sucesso!")

# Organizar arquivos por extensão
def organizar_arquivos():
    for arquivo in os.listdir(PASTA_ORIGEM):
        caminho = os.path.join(PASTA_ORIGEM, arquivo)

        if os.path.isfile(caminho):
            extensao = os.path.splitext(arquivo)[1].lower()
            pasta_destino = os.path.join(PASTA_ORIGEM, extensao)
            os.makedirs(pasta_destino, exist_ok=True)
            shutil.move(caminho, pasta_destino)
    print("Arquivos organizados por extensão!")

# renomear arquivos
def renomear_arquivos():
    contador = 1 
    for pasta, subpastas, arquivos in os.walk(PASTA_ORIGEM):
        for arquivo in arquivos:
            caminho_antigo = os.path.join(pasta, arquivo)
            extensao = os.path.splitext(arquivo)[1]
            novo_nome = f"arquivo_{contador}.{extensao}"
            caminho_novo = os.path.join(pasta, novo_nome)
            os.rename(caminho_antigo, caminho_novo)
            contador += 1
    print("Arquivos renomeados com sucesso!")

# hash pra remover os arquivos duplicados
def gerar_hash(arquivo):
    hash_md5 = hashlib.md5()
    with open(arquivo, "rb") as f:
        for bloco in iter(lambda: f.read(4096), b""):
            hash_md5.update(bloco)

    return hash_md5.hexdigest()

# Remover as duplicadas
def remover_duplicados():
    hashes = {}
    for pasta, subpastas, arquivos in os.walk(PASTA_ORIGEM):
        for arquivo in arquivos:
            caminho = os.path.join(pasta, arquivo)
            hash_arquivo = gerar_hash(caminho)
            if hash_arquivo in hashes:
                os.remove(caminho)
                print(f"Arquivo duplicado removido: {caminho}")
            else:
                hashes[hash_arquivo] = caminho
    print("Arquivos duplicados removidos com sucesso!")

# compactar os backups
def compactar_backup():
    with ZipFile("backup.zip", "w") as zipf:
        for pasta, subpastas, arquivos in os.walk(PASTA_BACKUP):
            for arquivo in arquivos:
                caminho = os.path.join(pasta, arquivo)
                zipf.write(caminho, os.path.relpath(caminho, PASTA_BACKUP))
    print("Backup compactado com sucesso!")

# executar as funçoes
criar_backup()
organizar_arquivos()
renomear_arquivos()
remover_duplicados()
compactar_backup()

print("automação finalizada com sucesso!")
