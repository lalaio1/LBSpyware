import winreg

def open_port(port_number):
  """Opens the specified port on Windows firewall (using win firewall or netsh)."""

  try:
    # Attempt using win firewall (more recent Windows versions)
    key = winreg.ConnectRegistry(winreg.HKEY_LOCAL_MACHINE,
                                 winreg.KEY_SET_VALUE)  # Use KEY_SET_VALUE for write access
    path = "SYSTEM\\CurrentControlSet\\Services\\Tcpip6\\Parameters\\Ports"
    winreg.CreateKey(key, path)
    value_name = str(port_number)
    value_data = "0,0,0,0,0,0,0,0"
    winreg.SetValueEx(key, value_name, 0, winreg.REG_SZ, value_data)
    winreg.CloseKey(key)
  except OSError:
    # Fallback to using netsh (older Windows versions or if winreg fails)
    import subprocess
    command = f"netsh advfirewall firewall add rule name=Open_Port_{port_number} dir=in action=allow protocol=TCP localport={port_number}"
    subprocess.run(command, shell=True)

if __name__ == "__main__":
  open_port(550)  # Replace 550 with the desired port number
