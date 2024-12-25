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
[Telegram: https://t.me/lalaio1]                                                                                                                                                          
"""

def print_banner():
    Write.Print(banner, Colors.red_to_purple, interval=0.00000000001)

print_banner()