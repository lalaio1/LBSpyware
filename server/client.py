import socket
import cv2
import pyautogui
import numpy as np
import pyaudio
import threading
import struct

SERVER_IP = '127.0.0.1'  # Use localhost para teste local
SERVER_PORT = 4444

def send_video(client_socket):
    while True:
        screen = pyautogui.screenshot()
        frame = np.array(screen)
        frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
        _, buffer = cv2.imencode('.jpg', frame)
        size = len(buffer)
        client_socket.sendall(struct.pack('>L', size) + buffer.tobytes())

def send_audio(client_socket):
    CHUNK = 1024
    FORMAT = pyaudio.paInt16
    CHANNELS = 1
    RATE = 44100

    p = pyaudio.PyAudio()
    stream = p.open(format=FORMAT, channels=CHANNELS, rate=RATE, input=True, frames_per_buffer=CHUNK)

    while True:
        data = stream.read(CHUNK)
        client_socket.sendall(data)

def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((SERVER_IP, SERVER_PORT))

    video_thread = threading.Thread(target=send_video, args=(client_socket,))
    audio_thread = threading.Thread(target=send_audio, args=(client_socket,))

    video_thread.start()
    audio_thread.start()

    video_thread.join()
    audio_thread.join()

if __name__ == "__main__":
    start_client()
