import random
import string

def generate_wxs_file(name, exe, path, silentArgs):
    # Gerar versão aleatória (por exemplo, 3.11.7)
    version = ".".join(str(random.randint(0, 9)) for _ in range(3))

    # Gerar GUID aleatório
    guid = '-'.join(''.join(random.choices(string.ascii_lowercase + string.digits, k=4)) for _ in range(4))

    wxs_content = f"""<?xml version="1.0" encoding="UTF-8"?>
    <Wix xmlns="http://wixtoolset.org/schemas/v4/wxs">
        <Fragment>
            <UIRef Id="WixUI_Mondo" />
            <Property Id="WIXUI_INSTALLDIR" Value="INSTALLLOCATION" />
        </Fragment>

        <Package Name="{name}" Manufacturer="Naoprecisamosdisseovadia" Version="{version}"
                UpgradeCode="{guid}" Scope="perMachine">
            <Media Id="1" Cabinet="setup.cab" EmbedCab="yes" />

            <Feature Id="InstallFeature" Title="Install Feature">
                <ComponentRef Id="file" />
            </Feature>

            <CustomAction Id="run_exe" Return="asyncWait" Execute="commit"
                    ExeCommand="{silentArgs}" HideTarget="yes" Impersonate="no"
                    FileRef="executable" />

            <InstallExecuteSequence>
                <Custom Action="run_exe" After="InstallFiles"
                        Condition="NOT Installed AND NOT REMOVE" />
            </InstallExecuteSequence>

            <StandardDirectory Id="TempFolder">
                <Directory Id="INSTALLLOCATION" Name="{guid}">
                    <Component Id="file" DiskId="1">
                        <File Id="executable" Name="{exe}"
                                Source="{path}\\{exe}" />
                    </Component>
                </Directory>
            </StandardDirectory>
        </Package>
    </Wix>
    """

    return wxs_content

# Exemplo de uso:
name = "Instalador"
exe = "LBStestingMSI.exe"
path = "C:\\Users\\vivav\\OneDrive\\Área de Trabalho\\LBSpyware\\dist"
silentArgs = "/VERYSILENT /NORESTART /SUPPRESSMSGBOXES /MERGETASKS=!runcode"

wxs_content = generate_wxs_file(name, exe, path, silentArgs)

wxs_file_path = "caminho_para_seu_arquivo.wxs"
with open(wxs_file_path, "w") as f:
    f.write(wxs_content)
