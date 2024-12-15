import threading
import pygame
import time
from pystyle import System, Center, Anime, Colors, Colorate

sound_file3 = './assets/roblox-bye.mp3'
def play_sound3(sound3_file):
    pygame.mixer.init()
    sound = pygame.mixer.Sound(sound3_file)
    sound.play()
    while pygame.mixer.get_busy():  
        time.sleep(0.1)

def print_deintro():
    sound_thread = threading.Thread(target=play_sound3, args=(sound_file3,))
    sound_thread.start()    
    banner = '''
                                                    | 
                                ____________    __ -+-  ____________ 
                                \_____     /   /_ \ |   \     _____/
                                 \_____    \____/  \____/    _____/
                                  \_____                    _____/
                                     \___________  ___________/
                                               /____\   

                                      ┌─┐┬ ┬┌─┐┌─┐┌─┐┌─┐┌─┐
                                      └─┐│ ││  ├┤ └─┐└─┐│ │
                                      └─┘└─┘└─┘└─┘└─┘└─┘└─┘                                 



                                                                                                                                                            
                      [Discord: https://discordapp.com/users/940247333231280128]        
                      [github: https://github.com/lalaio1] 
                      [repositorio: https://github.com/lalaio1/LBSpyware]  
                                                                                                                                                                                                                                                                                                                                                                                                                              
'''
    System.Clear()
    Anime.Fade(Center.Center(banner), Colors.red_to_blue,  Colorate.DiagonalBackwards, enter=True)