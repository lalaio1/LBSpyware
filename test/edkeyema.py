import winreg

def get_subkeys(key_path):
    try:
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path)
        
        num_subkeys = winreg.QueryInfoKey(key)[0]
        
        subkeys_list = []
        
        for i in range(num_subkeys):
            subkey_name = winreg.EnumKey(key, i)
            subkeys_list.append(subkey_name)
        
        winreg.CloseKey(key)
        
        return subkeys_list
    
    except Exception as e:
        print("Ops! Algo deu errado:", e)
        return []

def main():
    key_path = r"SOFTWARE\Microsoft\IdentityCRL\UserExtendedProperties"
    subkeys = get_subkeys(key_path)
    if subkeys:
        print("Pastas de registro encontradas dentro de", key_path, ":")
        for subkey in subkeys:
            print("- ", subkey)
    else:
        print("Nenhuma pasta de registro encontrada dentro de", key_path)

main()
