import os
import random
import time
from pystyle import Colors, Write

def search_scripts(extensions):
    # Define o diretório raiz onde a busca será iniciada
    root_dir = os.path.expanduser('~')

    # Lista para armazenar todos os caminhos dos scripts encontrados
    script_paths = []

    # Percorre recursivamente o diretório raiz em busca de scripts com as extensões fornecidas
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            for extension in extensions:
                if file.endswith(extension):
                    script_paths.append(os.path.join(root, file))

    return script_paths

def print_random_script_path(extensions):
    start_time = time.time()  # Registra o tempo de início

    # Busca os caminhos dos scripts com as extensões fornecidas
    script_paths = search_scripts(extensions)

    end_time = time.time()  # Registra o tempo de término

    # Se houverem scripts encontrados, escolhe aleatoriamente um e imprime seu caminho
    if script_paths:
        random_script_path = random.choice(script_paths)
        print("Caminho do script encontrado: {}".format(random_script_path))
    else:
        print("Nenhum script encontrado com as extensões fornecidas.")

    # Calcula e imprime o tempo gasto
    print("Tempo gasto: {:.2f} segundos".format(end_time - start_time))


print_random_script_path(['.vbs', '.ps1'])