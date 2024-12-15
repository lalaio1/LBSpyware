import base64

while True:
    user_input = input("Digite algo para decodificar em Base64 (ou 'sair' para sair): ")
    
    if user_input.lower() == 'sair':
        break
    
    decoded_text = base64.b64decode(user_input.encode()).decode()
    print(decoded_text)