import subprocess

def get_connected_devices(router_ip):
    try:
        # Executa o comando arp -a para obter a tabela ARP
        result = subprocess.run(['arp', '-a', router_ip], capture_output=True, text=True)

        # Analisa a saída do comando para extrair os IPs dos dispositivos conectados
        connected_ips = []
        lines = result.stdout.split('\n')
        for line in lines:
            if line.strip() != "":
                parts = line.split()
                ip = parts[0]
                connected_ips.append(ip)

        return connected_ips

    except Exception as e:
        print(f"Ocorreu um erro ao obter os dispositivos conectados: {e}")
        return []

if __name__ == "__main__":
    # Endereço IP do gateway/router
    router_ip = '192.168.1.1'  # Substitua pelo IP do seu roteador

    connected_ips = get_connected_devices(router_ip)
    if connected_ips:
        print("Dispositivos conectados à sua rede:")
        for ip in connected_ips:
            print(ip)
    else:
        print("Nenhum dispositivo conectado encontrado.")
