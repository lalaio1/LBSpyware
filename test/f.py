from PIL import Image
import os
import tkinter as tk
from tkinter import filedialog
def converter_para_png(arquivos):
    for arquivo in arquivos:
        try:
            img = Image.open(arquivo)
            nome_arquivo, extensao = os.path.splitext(arquivo)
            if extensao.lower() != ".png":
                novo_nome_arquivo = nome_arquivo + ".png"
                img.save(novo_nome_arquivo, "PNG")

                print(f"Imagem convertida: {novo_nome_arquivo}")
            else:
                print(f"Imagem já está no formato PNG: {arquivo}")
        except Exception as e:
            print(f"Erro ao converter a imagem {arquivo}: {e}")
def selecionar_imagens():
    root = tk.Tk()
    root.withdraw() 
    arquivos = filedialog.askopenfilenames(title="Selecione as imagens")
    return arquivos
def main():
    print("Selecione as imagens para converter para o formato PNG:")
    arquivos = selecionar_imagens()
    converter_para_png(arquivos)
if __name__ == "__main__":
    main()
