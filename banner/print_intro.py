import threading
import pygame
import time
from pystyle import System, Center, Anime, Colors, Colorate


sound_file1 = './assets/roblox-woah.mp3'
def play_sound1(sound1_file):
    pygame.mixer.init()
    sound = pygame.mixer.Sound(sound1_file)
    sound.play()
    while pygame.mixer.get_busy():  
        time.sleep(0.1)

def print_intro():
    sound_thread = threading.Thread(target=play_sound1, args=(sound_file1,))
    sound_thread.start()
    banner = '''
                                                     | 
                                ____________    __ -+-  ____________ 
                                \_____     /   /_ \ |   \     _____/
                                 \_____    \____/  \____/    _____/
                                  \_____                    _____/
                                     \___________  ___________/
                                               /____\   

                                     ╦  ╔╗ ╔═╗┌─┐┬ ┬┬ ┬┌─┐┬─┐┌─┐
                                     ║  ╠╩╗╚═╗├─┘└┬┘│││├─┤├┬┘├┤ 
                                     ╩═╝╚═╝╚═╝┴   ┴ └┴┘┴ ┴┴└─└─┘                                                                                                                                                                                                                                                                                                                                                                                                                                                                             
'''
    System.Clear()
    Anime.Fade(Center.Center(banner), Colors.red_to_black,  Colorate.DiagonalBackwards, enter=True)