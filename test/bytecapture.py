def criar_exe_com_bytes(bytes_arquivo, nome_arquivo_destino):
    with open(nome_arquivo_destino, 'wb') as arquivo_destino:
        arquivo_destino.write(bytes_arquivo)

# Exemplo de uso
nome_arquivo_origem = 'arquivo_origem.exe'
nome_arquivo_destino = 'novo_arquivo.exe'

# Ler o conteúdo do arquivo .exe original
with open(nome_arquivo_origem, 'rb') as arquivo_origem:
    bytes_arquivo = arquivo_origem.read()

# Criar um novo arquivo .exe com os bytes lidos
criar_exe_com_bytes(bytes_arquivo, nome_arquivo_destino)
print("Novo arquivo .exe criado com sucesso!")
