from pystyle import Colors, Write

banner = f"""
                                                    | 
                                ____________    __ -+-  ____________ 
                                \_____     /   /_ \ |   \     _____/
                                 \_____    \____/  \____/    _____/
                                  \_____                    _____/
                                     \___________  ___________/
                                               /____\   

                                        ┬  ┌─┐┌─┐┌┬┐┬┌┐┌┌─┐
                                        │  │ │├─┤ │││││││ ┬
                                        ┴─┘└─┘┴ ┴─┴┘┴┘└┘└─┘                                

                                                                                                                                                          
"""

def print_banner():
    Write.Print(banner, Colors.yellow_to_red, interval=0.00000000001)

print_banner()