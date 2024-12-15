def injetar_bytes(nome_arquivo_origem, nome_arquivo_destino):
    with open(nome_arquivo_origem, 'rb') as arquivo_origem:
        with open(nome_arquivo_destino, 'wb') as arquivo_destino:
            arquivo_destino.write(arquivo_origem.read())


nome_arquivo_origem = '.exe'
nome_arquivo_destino = 'arquivo_destino.exe'

injetar_bytes(nome_arquivo_origem, nome_arquivo_destino)
print("Bytes do arquivo .exe injetados com sucesso!")
