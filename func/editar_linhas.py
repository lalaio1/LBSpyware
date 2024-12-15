from pystyle import Colors, Write

def editar_linhas(script_path, keyword, new_content):
    try:
        with open(script_path, 'r', encoding='utf-8') as file:
            lines = file.readlines()

        for i, line in enumerate(lines):
            if keyword in line:
                lines[i] = new_content + '\n'
                break

        with open(script_path, 'w', encoding='utf-8') as file:
            file.writelines(lines)

        Write.Print(f"[+] {keyword} editada com sucesso!\n", Colors.red_to_green, interval=0.001)

    except FileNotFoundError:
        Write.Print(f"[!] Arquivo não encontrado em '{script_path}'.\n", Colors.red_to_purple, interval=0.001)
    except Exception as e:
        Write.Print(f"[!] Erro ao editar a variável '{keyword}': {e}\n", Colors.red_to_white, interval=0.001)



        