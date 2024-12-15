from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def open_site_and_run_script(url, script):
    # Opções do navegador para abrir sem interface gráfica
    chrome_options = Options()
    chrome_options.add_argument("--headless")

    # Inicializa o driver do navegador
    driver = webdriver.Chrome(options=chrome_options)

    try:
        # Abre o site desejado
        driver.get(url)

        # Executa o JavaScript no console
        driver.execute_script(script)

    finally:
        # Fecha o navegador após a execução
        driver.quit()

if __name__ == "__main__":
    # URL do site que deseja abrir
    url = "https://www.instagram.com"

    # Script JavaScript que deseja executar no console
    script = "console.log('Hello, world!')"

    open_site_and_run_script(url, script)
