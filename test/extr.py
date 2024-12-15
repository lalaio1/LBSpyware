import json
import pefile

def extract_version_info(exe_path, output_path):
    try:
        pe = pefile.PE(exe_path)
        version_info = pe.VS_FIXEDFILEINFO
        with open(output_path, 'w') as f:
            json.dump(version_info, f, default=lambda x: hex(x) if isinstance(x, int) else x, indent=4)
        print(f"As informações de versão foram extraídas com sucesso para {output_path}.")
    except Exception as e:
        print(f"Erro ao extrair as informações de versão: {e}")

exe_path = r'C:\Users\vivav\AppData\Roaming\Telegram Desktop\Telegram.exe'
output_path = 'informacoes_de_versao.json'
extract_version_info(exe_path, output_path)
