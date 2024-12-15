import threading
import pygame
import time
from pystyle import Colors, Write
import os 

sound_file2 = './assets/cry-roblox.mp3'
def play_sound2(sound2_file):
    pygame.mixer.init()
    sound = pygame.mixer.Sound(sound2_file)
    sound.play()
    while pygame.mixer.get_busy():  
        time.sleep(0.1)

def ui():
    sound_thread = threading.Thread(target=play_sound2, args=(sound_file2,))
    sound_thread.start()
    if os.name == 'posix':
        os.system('clear')
    elif os.name == 'nt':
        os.system('cls')

    Write.Print(f"""
                
              ██▓     ▄▄▄▄     ██████  ██▓███ ▓██   ██▓ █     █░ ▄▄▄       ██▀███  ▓█████ 
              ▓██▒    ▓█████▄ ▒██    ▒ ▓██░  ██▒▒██  ██▒▓█░ █ ░█░▒████▄    ▓██ ▒ ██▒▓█   ▀ 
              ▒██░    ▒██▒ ▄██░ ▓██▄   ▓██░ ██▓▒ ▒██ ██░▒█░ █ ░█ ▒██  ▀█▄  ▓██ ░▄█ ▒▒███   
              ▒██░    ▒██░█▀    ▒   ██▒▒██▄█▓▒ ▒ ░ ▐██▓░░█░ █ ░█ ░██▄▄▄▄██ ▒██▀▀█▄  ▒▓█  ▄ 
              ░██████▒░▓█  ▀█▓▒██████▒▒▒██▒ ░  ░ ░ ██▒▓░░░██▒██▓  ▓█   ▓██▒░██▓ ▒██▒░▒████▒
              ░ ▒░▓  ░░▒▓███▀▒▒ ▒▓▒ ▒ ░▒▓▒░ ░  ░  ██▒▒▒ ░ ▓░▒ ▒   ▒▒   ▓▒█░░ ▒▓ ░▒▓░░░ ▒░ ░
              ░ ░ ▒  ░▒░▒   ░ ░ ░▒  ░ ░░▒ ░     ▓██ ░▒░   ▒ ░ ░    ▒   ▒▒ ░  ░▒ ░ ▒░ ░ ░  ░
                ░ ░    ░    ░ ░  ░  ░  ░░       ▒ ▒ ░░    ░   ░    ░   ▒     ░░   ░    ░   
                  ░  ░ ░            ░           ░ ░         ░          ░  ░   ░        ░  ░
                   ░                   ░ ░                                               
                                                    | 
                                ____________    __ -+-  ____________ 
                                \_____     /   /_ \ |   \     _____/
                                 \_____    \____/  \____/    _____/
                                  \_____                    _____/
                                     \___________  ___________/
                                               /____\                                                                                                                                                            
""", Colors.red_to_black, interval=0.0002)