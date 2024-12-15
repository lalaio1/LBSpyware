import os
import subprocess

def obfuscate_script():
    diretorio_atual = os.getcwd()
    obf_script = os.path.join(diretorio_atual, "OBF", "OBF.py")
    script_path = os.path.join(diretorio_atual, "scripts", "LBSpyware.pyw")
    stub_path = os.path.join(diretorio_atual, "stub", "stub.py")
    if not os.path.exists(obf_script):
        print("[!] Script de OBF.py não encontrado.")
        return
    if not os.path.exists(script_path):
        print("[!] Script LBSpyware.pyw não encontrado.")
        return
    
    subprocess.run(["python", obf_script, script_path, stub_path])

