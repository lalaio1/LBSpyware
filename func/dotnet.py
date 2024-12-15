from pystyle import Write, Colors
import subprocess
import requests
from tqdm import tqdm
import threading
import os

def download_dotnet_sdk():
    dotnet_download_url = "https://download.visualstudio.microsoft.com/download/pr/1e9f5038-d1c3-4219-94e9-62d6f810e589/c28bb8c8a1a3d01c72f3db1646a983c5/dotnet-sdk-8.0.204-win-x64.exe"
    dotnet_installer_path = "dotnet-sdk-installer.exe"

    def download_thread():
        try:
            response = requests.get(dotnet_download_url, stream=True)
            total_size = int(response.headers.get('content-length', 0))
            bar_format = "{l_bar}{bar}| {n_fmt}/{total_fmt} [{elapsed}<{remaining}, {rate_fmt}]"
            progress_bar = tqdm(total=total_size, unit='B', unit_scale=True, bar_format=bar_format)
            with open(dotnet_installer_path, 'wb') as file:
                for data in response.iter_content(chunk_size=1024):
                    progress_bar.update(len(data))
                    file.write(data)
            progress_bar.close()
            Write.Print("[+] Download concluído.\n", Colors.red_to_green, interval=0.001)
            subprocess.run(['start', f'{dotnet_installer_path}'], shell=True)
        except Exception as e:
            Write.Print(f"[-] Erro ao baixar SDK do .NET: {e}\n", Colors.red_to_purple, interval=0.001)

    download_thread = threading.Thread(target=download_thread)
    download_thread.start()
    download_thread.join()  

    return dotnet_installer_path

def is_wix_installed():
    try:
        subprocess.run(['wix', '--version'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        return True
    except FileNotFoundError:
        return False

def install_wix():
    if is_wix_installed():
        Write.Print("[+] WiX já está instalado.\n", Colors.red_to_green, interval=0.001)
    else:
        Write.Print("[!] Instalando WiX...\n", Colors.red_to_blue, interval=0.001)
        try:
            subprocess.run(['dotnet', 'tool', 'install', '--global', 'wix'], shell=True, check=True)
            Write.Print("[+] WiX instalado com sucesso!\n", Colors.red_to_green, interval=0.001)
        except Exception as e:
            Write.Print(f"[-] Erro ao instalar WiX: {e}\n", Colors.red_to_purple, interval=0.001)


def dotnet():
    try:
        subprocess.run(["dotnet", "--version"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        Write.Print("[+] SDK do .NET já está instalado.\n", Colors.red_to_green, interval=0.001)
        install_wix()
    except FileNotFoundError:
        Write.Print("[!] SDK do .NET não encontrado. Iniciando o processo de instalação...\n", Colors.red_to_purple, interval=0.001)
        installer_path = download_dotnet_sdk()
        if not installer_path:
            Write.Print("[-] Não foi possível baixar o SDK do .NET. Verifique sua conexão com a internet e tente novamente.\n", Colors.red_to_purple, interval=0.001)
            return

        Write.Print(f"[+] Por favor, execute o instalador do .NET SDK manualmente: {installer_path}\n", Colors.red_to_green, interval=0.001)
        Write.Input("[!] Pressione Enter quando a instalação estiver concluída para continuar...\n", Colors.red_to_blue, interval=0.001)
        try:
            subprocess.run(["dotnet", "--version"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
            Write.Print("[+] SDK do .NET instalado com sucesso.", Colors.red_to_green, interval=0.001)
            os.remove(installer_path)  
            install_wix()

        except FileNotFoundError:
            Write.Print("[-] Erro: SDK do .NET não encontrado após a instalação.\n[i] Tente Reiniciar os terminais\n", Colors.red_to_purple, interval=0.001)

