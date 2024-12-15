def RemoveMetaData(path: str):
    with open(path, "rb") as file:
        data = file.read()
    
    data = data.replace(b"PyInstaller:", b"PyInstallem:")
    data = data.replace(b"pyi-runtime-tmpdir", b"bye-runtime-tmpdir")
    data = data.replace(b"pyi-windows-manifest-filename", b"bye-windows-manifest-filename")

    start_index = data.find(b"$") + 1
    end_index = data.find(b"PE\x00\x00", start_index) - 1
    data = data[:start_index] + bytes([0] * (end_index - start_index))  + data[end_index:]

    start_index = data.find(b"PE\x00\x00") + 8
    end_index = start_index + 4
    data = data[:start_index] + bytes([0] * (end_index - start_index))  + data[end_index:]
    
    with open(path, "wb") as file:
        file.write(data)

def RemoveMeta(builtFile):
     RemoveMetaData(builtFile)


# Init 

# definir caminho no builtFile em uma variavel
# usar esse caminho com
# 
# RemoveMeta(Variavel do caminho)