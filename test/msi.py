import os
import uuid
import msilib
from msilib import Directory, File, Shortcut

def create_msi(source_directory, msi_output):
    try:
        db = msilib.init_database(msi_output, msilib.schema, 'utf-8')
        ProductCode = str(uuid.uuid4())  
        UpgradeCode = str(uuid.uuid4())  
        ProductName = 'Serviços Alban'
        ProductVersion = '10.0.19041.746'
        Manufacturer = 'Microsoft Corporation'
        msilib.add_data(db, 'Property', ('ProductCode', ProductCode))
        msilib.add_data(db, 'Property', ('UpgradeCode', UpgradeCode))
        msilib.add_data(db, 'Property', ('ProductName', ProductName))
        msilib.add_data(db, 'Property', ('ProductVersion', ProductVersion))
        msilib.add_data(db, 'Property', ('Manufacturer', Manufacturer))
        target_dir = 'TARGETDIR'
        Directory(db, target_dir, parent=None)
        executavel = 'Alban.exe'  
        executavel_file = File(db, target_dir, executavel, os.path.join(source_directory, executavel))
        startmenu = Directory(db, 'ProgramMenuFolder', target_dir)
        Shortcut(db, Directory=startmenu, Name='Serviços Alban', Component='', Target="[{}]|{}".format(target_dir, executavel_file.Filename), WorkingDirectory=target_dir)
        sequence = msilib.Sequence(db, msilib.Sequence.InstallUISequence)
        sequence.InstallWelcome()
        sequence.InstallFiles()
        sequence.InstallFinalize()
        msilib.create_database(db)

        print(f"[!] O arquivo MSI foi criado com sucesso: {msi_output}")
    except Exception as e:
        print(f"[!] Erro ao criar o arquivo MSI: {e}")

if __name__ == "__main__":
    source_directory = "C:\\Users\\vivav\\OneDrive\\Área de Trabalho\\LBSpyware\\dist\\" 
    msi_output = "ServicosAlban.msi"
    create_msi(source_directory, msi_output)
