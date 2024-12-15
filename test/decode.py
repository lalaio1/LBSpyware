import base64

def decode_and_save(code, file_path):

    decoded_code = base64.b64decode(code.encode()).decode()


    with open(file_path, 'w') as file:
        file.write(decoded_code)

    print(f"[!] Código decodificado foi salvo em '{file_path}'.")


code = '''
SEtFWV9DTEFTU0VTX1JPT1RcZXhlZmlsZVxzaGVsbFxvcGVuXGNvbW1hbmQ=
'''

file_path = 'decoded_code.txt'

decode_and_save(code, file_path)
