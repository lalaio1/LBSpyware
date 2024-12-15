from pystyle import Colors, Write

banner = f"""
                                                    | 
                                ____________    __ -+-  ____________ 
                                \_____     /   /_ \ |   \     _____/
                                 \_____    \____/  \____/    _____/
                                  \_____                    _____/
                                     \___________  ___________/
                                               /____\   

                                            ╔═╗╦═╗╦═╗╔═╗
                                            ║╣ ╠╦╝╠╦╝║ ║
                                            ╚═╝╩╚═╩╚═╚═╝                                

Contact:                                            
[Discord: https://discordapp.com/users/940247333231280128]                                                                                                                                                          
"""

def print_banner():
    Write.Print(banner, Colors.red_to_purple, interval=0.00000000001)

print_banner()