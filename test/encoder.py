import base64


code = '''

'''

encoded_code = base64.b64encode(code.encode()).decode()

with open('encoded.txt', 'w') as file:
    file.write(encoded_code)

print("[!] Código codificado foi salvo em 'encoded.txt'.")
