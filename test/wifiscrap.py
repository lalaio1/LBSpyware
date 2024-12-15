import time
from scapy.all import *

def monitor_network(filter, duration, output_file):
    print(f"Iniciando monitoramento de rede por {duration} segundos...")
    
    # Abre o arquivo para escrita
    with open(output_file, 'w') as file:
        start_time = time.time()
        end_time = start_time + duration
        
        # Função de callback para processar cada pacote capturado
        def packet_callback(packet):
            file.write(str(packet) + "\n")  # Escreve o pacote no arquivo
        
        # Captura pacotes e aplica a filtragem especificada
        sniff(filter=filter, prn=packet_callback, timeout=duration)
    
    print(f"Monitoramento concluído. Resultados salvos em {output_file}")

if __name__ == "__main__":
    # Solicita ao usuário as filtragens e a duração do monitoramento
    filter = input("Digite a filtragem desejada (ex: 'tcp'): ")
    duration = int(input("Digite a duração do monitoramento em segundos: "))
    output_file = input("Digite o nome do arquivo para salvar os resultados (.txt): ")
    
    # Inicia o monitoramento de rede
    monitor_network(filter, duration, output_file)
