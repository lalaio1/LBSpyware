import socket
import threading
import pyaudio
import struct
import numpy as np

# Configurações do servidor
SERVER_IP = '0.0.0.0'  # Escuta em todas as interfaces
SERVER_PORT = 4444

def receive_data():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((SERVER_IP, SERVER_PORT))
    server_socket.listen(1)  # Aumente o número de conexões simultâneas se necessário

    print(f"Servidor iniciado em {SERVER_IP}:{SERVER_PORT}")
    conn, addr = server_socket.accept()
    print(f"Conectado a {addr}")

    # Configuração de áudio
    CHUNK = 1024
    FORMAT = pyaudio.paInt16
    CHANNELS = 1
    RATE = 44100
    p = pyaudio.PyAudio()
    stream = p.open(format=FORMAT, channels=CHANNELS, rate=RATE, output=True, frames_per_buffer=CHUNK)

    try:
        while True:
            packed_size = conn.recv(4)
            if not packed_size:
                break
            frame_size = struct.unpack('>L', packed_size)[0]

            frame_data = b''
            while len(frame_data) < frame_size:
                frame_data += conn.recv(frame_size - len(frame_data))

            audio_chunk = conn.recv(CHUNK)
            if audio_chunk:
                stream.write(audio_chunk)
    finally:
        conn.close()
        server_socket.close()

if __name__ == "__main__":
    receive_data()
