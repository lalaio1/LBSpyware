@echo off
cd /d %~dp0
cls
echo [+] Esperando pyton 
echo                                                   /   /
echo                                ____________    __/-+-/ ____________ 
echo                                \_____     /   /_ \  /  \     _____/
echo                                 \_____    \____/  \/___/    _____/
echo                                  \_____                    _____/
echo                                     \___________  ___________/
echo                                              / /____\  
echo.
title Verificando Python...                  
echo [!] Verificando Python... 

REM Verifica se o Python está instalado e obtém a versão
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [x] Python não está instalado. Por favor, baixe e instale o Python 3.11.9 manualmente.
    start https://www.python.org/ftp/python/3.11.9/python-3.11.9-amd64.exe
    exit /b 1
) else (
    for /f "tokens=2 delims= " %%i in ('python --version') do set PYTHON_VERSION=%%i
    echo [+] Python versão %PYTHON_VERSION% já está instalado.
)

REM Verifica se a versão instalada é 3.11.9
for /f "tokens=1,2 delims=." %%a in ("%PYTHON_VERSION%") do (
    set MAJOR_VERSION=%%a
    set MINOR_VERSION=%%b
)

if "%MAJOR_VERSION%.%MINOR_VERSION%" neq "3.11" (
    echo [x] Versão do Python instalada não é 3.11.9. Por favor, baixe e instale a versão correta.
    start https://www.python.org/ftp/python/3.11.9/python-3.11.9-amd64.exe
    exit /b 1
) else (
    echo [+] Versão do Python é 3.11.x.
)
cls
echo [+] Esperando pip 
echo                                                   /   /
echo                                ____________    __/-+-/ ____________ 
echo                                \_____     /   /_ \  /  \     _____/
echo                                 \_____    \____/  \/___/    _____/
echo                                  \_____                    _____/
echo                                     \___________  ___________/
echo                                              / /____\ 
title Verificando pip...
echo [!] Verificando pip...

REM Verifica se o pip está instalado
python -m pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [x] pip não está instalado. Iniciando instalação...
    powershell -Command "(New-Object System.Net.WebClient).DownloadFile('https://bootstrap.pypa.io/get-pip.py', 'get-pip.py')"
    if exist get-pip.py (
        echo [i] Script get-pip.py baixado com sucesso.
        python get-pip.py
        python -m pip --version >nul 2>&1
        if %errorlevel% neq 0 (
            echo [x] Falha na instalação do pip.
            exit /b 1
        ) else (
            echo [+] pip instalado com sucesso.
        )
        del /q get-pip.py
    ) else (
        echo [x] Falha ao baixar o script get-pip.py.
        exit /b 1
    )
) else (
    echo [+] pip já está instalado.
)

REM Verifica se a versão do pip é a mais recente
echo [!] Verificando se o pip está atualizado...
python -m pip install --upgrade pip >nul 2>&1
if %errorlevel% neq 0 (
    echo [x] Falha ao atualizar o pip.
    exit /b 1
) else (
    echo [+] pip está atualizado.
)
cls
echo [+] Esperando PATH 
echo                                                   /   /
echo                                ____________    __/-+-/ ____________ 
echo                                \_____     /   /_ \  /  \     _____/
echo                                 \_____    \____/  \/___/    _____/
echo                                  \_____                    _____/
echo                                     \___________  ___________/
echo                                              / /____\ 
set "PYTHON_PATH=C:\Python3117"
set "CURRENT_PATH=%PATH%"
echo %CURRENT_PATH% | findstr /i /c:"%PYTHON_PATH%" >nul 2>&1
if %errorlevel% neq 0 (
    echo [i] Python não está no PATH. Adicionando...
    set "NEW_PATH=%CURRENT_PATH%;%PYTHON_PATH%"
    reg add HKCU\Environment /v PATH /t REG_EXPAND_SZ /d "%NEW_PATH%" /f >nul 2>&1
    setx PATH "%NEW_PATH%" >nul 2>&1
    
    echo [+] Python adicionado ao PATH com sucesso.
) else (
    echo [+] Python já está no PATH.
)
echo [+] Python adicionado ao PATH do sistema do usuário.
echo [!] Todas as configurações foram aplicadas.
cls 


cd banner
python startb.py 
cd ..
echo [!] Verificando ambiente virtual
if exist "venv\Scripts\activate.bat" (
    echo [+] Ambiente virtual encontrado.
    echo [!] Ativando ambiente virtual
    call venv\Scripts\activate.bat
    echo [+] Ambiente virtual ativado!
) else (
    echo [!] Criando ambiente virtual 
    python -m venv venv
    if not exist "venv" (
        echo [!] Falha ao criar o ambiente virtual. entre em contato com https://t.me/lalaio1 
        pause
        exit /b
    )
    echo [!] Ativando ambiente virtual
    call venv\Scripts\activate.bat
    echo [+] Ambiente virtual ativado!
)

cd banner
python startb.py 
cd ..
echo [!] Verificando bibliotecas...
cls
cd banner
python startb.py 
cd ..
title Verificando pystyle... 
echo [!] Verificando pystyle...
python -c "import pystyle" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca pystyle nao encontrada.
    echo [+] Instalando pystyle...
    python -m pip install pystyle > nul
    echo [+] Biblioteca pystyle instalada com sucesso.
) else (
    echo [+] Biblioteca pystyle encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando shutil... 
title Verificando shutil...
python -c "import shutil" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca shutil nao encontrada.
    echo [+] Instalando shutil...
    python -m pip install shutil > nul
    echo [+] Biblioteca shutil instalada com sucesso.
) else (
    echo [+] Biblioteca shutil encontrada.
)
cls
cd banner
python start.py 
cd ..
echo [!] Verificando pyinstaller... 
title Verificando pyinstaller...
pyinstaller -h > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca pyinstaller nao encontrada.
    echo [+] Instalando pyinstaller...
    python -m pip install pyinstaller > nul
    echo [+] Biblioteca pyinstaller instalada com sucesso.
) else (
    echo [+] Biblioteca pyinstaller encontrada.
)

cls
cd banner
python start.py
cd ..
echo [!] Verificando pygame... 
title Verificando pygame...
python -c "import pygame" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca pygame nao encontrada.
    echo [+] Instalando pygame...
    python -m pip install pygame > nul
    echo [+] Biblioteca pygame instalada com sucesso.
) else (
    echo [+] Biblioteca pygame encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando mss... 
title Verificando mss...
python -c "import mss" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca mss nao encontrada.
    echo [+] Instalando mss...
    python -m pip install mss > nul
    echo [+] Biblioteca mss instalada com sucesso.
) else (
    echo [+] Biblioteca mss encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando discord... 
title Verificando discord...
python -c "import discord" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca discord nao encontrada.
    echo [+] Instalando discord...
    python -m pip install discord > nul
    echo [+] Biblioteca discord instalada com sucesso.
) else (
    echo [+] Biblioteca discord encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando tempfile... 
title Verificando tempfile...
python -c "import tempfile" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca tempfile nao encontrada.
    echo [+] Instalando tempfile...
    python -m pip install tempfile > nul
    echo [+] Biblioteca tempfile instalada com sucesso.
) else (
    echo [+] Biblioteca tempfile encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando opencv-python... 
title Verificando opencv-python...
python -c "import cv2" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca opencv-python nao encontrada.
    echo [+] Instalando opencv-python...
    python -m pip install opencv-python-headless > nul
    echo [+] Biblioteca opencv-python instalada com sucesso.
) else (
    echo [+] Biblioteca opencv-python encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando pyperclip... 
title Verificando pyperclip...
python -c "import pyperclip" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca pyperclip nao encontrada.
    echo [+] Instalando pyperclip...
    python -m pip install pyperclip > nul
    echo [+] Biblioteca pyperclip instalada com sucesso.
) else (
    echo [+] Biblioteca pyperclip encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando aiohttp... 
title Verificando aiohttp...
python -c "import aiohttp" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca aiohttp nao encontrada.
    echo [+] Instalando aiohttp...
    python -m pip install aiohttp > nul
    echo [+] Biblioteca aiohttp instalada com sucesso.
) else (
    echo [+] Biblioteca aiohttp encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando pyautogui... 
title Verificando pyautogui...
python -c "import pyautogui" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca pyautogui nao encontrada.
    echo [+] Instalando pyautogui...
    python -m pip install pyautogui > nul
    echo [+] Biblioteca pyautogui instalada com sucesso.
) else (
    echo [+] Biblioteca pyautogui encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando a biblioteca qrcode...
title Verificando a biblioteca qrcode...
python -c "import qrcode" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca qrcode não encontrada.
    echo [+] Instalando a biblioteca qrcode...
    python -m pip install qrcode > nul
    echo [+] Biblioteca qrcode instalada com sucesso.
) else (
    echo [+] Biblioteca qrcode encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando a biblioteca psutil...
title Verificando a biblioteca psutil...
python -c "import psutil" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca psutil não encontrada.
    echo [+] Instalando a biblioteca psutil...
    python -m pip install psutil > nul
    echo [+] Biblioteca psutil instalada com sucesso.
) else (
    echo [+] Biblioteca psutil encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando a biblioteca imageio...
title Verificando a biblioteca imageio...
python -c "import imageio" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca imageio não encontrada.
    echo [+] Instalando a biblioteca imageio...
    python -m pip install imageio > nul
    echo [+] Biblioteca imageio instalada com sucesso.
) else (
    echo [+] Biblioteca imageio encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando a biblioteca getmac...
title Verificando a biblioteca getmac...
python -c "import getmac" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca getmac não encontrada.
    echo [+] Instalando a biblioteca getmac...
    python -m pip install getmac > nul
    echo [+] Biblioteca getmac instalada com sucesso.
) else (
    echo [+] Biblioteca getmac encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando a biblioteca OpenSSL...
title Verificando a biblioteca OpenSSL...
python -c "import OpenSSL" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca OpenSSL não encontrada.
    echo [+] Instalando a biblioteca OpenSSL...
    python -m pip install pyOpenSSL > nul
    echo [+] Biblioteca OpenSSL instalada com sucesso.
) else (
    echo [+] Biblioteca OpenSSL encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando a biblioteca appdirs...
title Verificando a biblioteca appdirs...
python -c "import appdirs" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca appdirs não encontrada.
    echo [+] Instalando appdirs...
    python -m pip install appdirs > nul
    echo [+] Biblioteca appdirs instalada com sucesso.
) else (
    echo [+] Biblioteca appdirs encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando a biblioteca pyttsx3...
title Verificando a biblioteca pyttsx3...
python -c "import pyttsx3" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca pyttsx3 não encontrada.
    echo [+] Instalando pyttsx3...
    python -m pip install pyttsx3 > nul
    echo [+] Biblioteca pyttsx3 instalada com sucesso.
) else (
    echo [+] Biblioteca pyttsx3 encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando a biblioteca pygetwindow...
title Verificando a biblioteca pygetwindow...
python -c "import pygetwindow" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca pygetwindow não encontrada.
    echo [+] Instalando pygetwindow...
    python -m pip install pygetwindow > nul
    echo [+] Biblioteca pygetwindow instalada com sucesso.
) else (
    echo [+] Biblioteca pygetwindow encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando a biblioteca NumPy...
title Verificando a biblioteca NumPy...
python -c "import numpy" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca NumPy não encontrada.
    echo [+] Instalando NumPy...
    python -m pip install numpy > nul
    echo [+] Biblioteca NumPy instalada com sucesso.
) else (
    echo [+] Biblioteca NumPy encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando a biblioteca pynput...
title Verificando a biblioteca pynput...
python -c "import pynput" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca pynput não encontrada.
    echo [+] Instalando pynput...
    python -m pip install pynput > nul
    echo [+] Biblioteca pynput instalada com sucesso.
) else (
    echo [+] Biblioteca pynput encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando a biblioteca Pillow...
title Verificando a biblioteca Pillow...
python -c "import PIL" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca Pillow não encontrada.
    echo [+] Instalando Pillow...
    python -m pip install pillow > nul
    echo [+] Biblioteca Pillow instalada com sucesso.
) else (
    echo [+] Biblioteca Pillow encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando a biblioteca cryptography...
title Verificando a biblioteca cryptography...
python -c "import cryptography" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca cryptography não encontrada.
    echo [+] Instalando cryptography...
    python -m pip install cryptography > nul
    echo [+] Biblioteca cryptography instalada com sucesso.
) else (
    echo [+] Biblioteca cryptography encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando a biblioteca pycaw...
title Verificando a biblioteca pycaw...
python -c "import pywintypes" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca pywintypes não encontrada.
    echo [+] Instalando pycaw...
    python -m pip install pycaw > nul
    echo [+] Biblioteca pycaw instalada com sucesso.
) else (
    echo [+] Biblioteca pycaw encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando a biblioteca pywin32...
title Verificando a biblioteca pywin32...
python -c "from win32crypt import CryptUnprotectData" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca pywin32 não encontrada.
    echo [+] Instalando pywin32...
    python -m pip install pywin32 > nul
    echo [+] Biblioteca pywin32 instalada com sucesso.
) else (
    echo [+] Biblioteca pywin32 encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando a biblioteca pywin32crypt...
title Verificando a biblioteca pywin32crypt...
python -c "import win32crypt" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca pywin32crypt não encontrada.
    echo [+] Instalando pywin32...
    python -m pip install pywin32 > nul
    echo [+] Biblioteca pywin32crypt instalada com sucesso.
) else (
    echo [+] Biblioteca pywin32crypt encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando a biblioteca urllib3...
title Verificando a biblioteca urllib3...
python -c "from urllib3.util.retry import Retry" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca urllib3 não encontrada.
    echo [+] Instalando urllib3...
    python -m pip install urllib3 > nul
    echo [+] Biblioteca urllib3 instalada com sucesso.
) else (
    echo [+] Biblioteca urllib3 encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando a biblioteca pycryptodome...
title Verificando a biblioteca pycryptodome...
python -c "from Cryptodome.Cipher import AES" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca pycryptodome não encontrada.
    echo [+] Instalando pycryptodome...
    python -m pip install pycryptodome > nul
    if %errorlevel% neq 0 (
        echo [x] Falha ao instalar a biblioteca pycryptodome.
        exit /b 1
    ) else (
        echo [+] Biblioteca pycryptodome instalada com sucesso.
    )
) else (
    echo [+] Biblioteca pycryptodome encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando a biblioteca tqdm...
title Verificando a biblioteca tqdm...
python -c "import tqdm" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca tqdm não encontrada.
    echo [+] Instalando tqdm...
    python -m pip install tqdm > nul
    echo [+] Biblioteca tqdm instalada com sucesso.
) else (
    echo [+] Biblioteca tqdm encontrada.
)
cls 
cd banner
python start.py
cd ..
echo [!] Verificando a bibilhoteca requests...
title Verificando a bibilhoteca requests...
python -c "import requests" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca requests não encontrada.
    echo [+] Instalando requests...
    python -m pip install requests > nul
    echo [+] Biblioteca requests instalada com sucesso.
) else (
    echo [+] Biblioteca requests encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando a bibilhoteca pycaw...
title Verificando a bibilhoteca pycaw...
python -c "from pycaw.pycaw import AudioUtilities" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca pycaw não encontrada.
    echo [+] Instalando pycaw...
    python -m pip install pycaw > nul
    echo [+] Biblioteca pycaw instalada com sucesso.
) else (
    echo [+] Biblioteca pycaw encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando a bibilhoteca pyinput...
title Verificando a bibilhoteca pyinput...
python -c "import pyinput" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca pyinput não encontrada.
    echo [+] Instalando pyinput...
    python -m pip install pyinput > nul
    echo [+] Biblioteca pyinput instalada com sucesso.
) else (
    echo [+] Biblioteca pyinput encontrada.
)      
cls
cd banner
python start.py
cd ..
echo [!] Verificando a biblioteca gputil...
title Verificando a biblioteca gputil...
python -c "import GPUtil" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca gputil não encontrada.
    echo [+] Instalando gputil...
    python -m pip install gputil > nul
    if %errorlevel% neq 0 (
        echo [x] Falha ao instalar a biblioteca gputil.
        exit /b 1
    ) else (
        echo [+] Biblioteca gputil instalada com sucesso.
    )
) else (
    echo [+] Biblioteca gputil encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Verificando a bibilhoteca win10toast...
title Verificando a bibilhoteca win10toast...
python -c "import win10toast" > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Biblioteca win10toast não encontrada.
    echo [+] Instalando win10toast...
    python -m pip install win10toast > nul
    echo [+] Biblioteca win10toast instalada com sucesso.
) else (
    echo [+] Biblioteca win10toast encontrada.
)
cls
cd banner
python start.py
cd ..
echo [!] Todas as bibliotecas verificadas.
cls
cd banner
python start.py
cd ..
title [Builder]
echo [!] Builder iniciado...
title LBSpyware [Builder] By: lalaio1
python builder.py
if %errorlevel% neq 0 goto ERROR
exit
:ERROR
color 4 && title [Error]
cd banner
python error.py
if %errorlevel% neq 0 (
    echo                                                   /   /
    echo                                ____________    __/-+-/ ____________ 
    echo                                \_____     /   /_ \  /  \     _____/
    echo                                 \_____    \____/  \/___/    _____/
    echo                                  \_____                    _____/
    echo                                     \___________  ___________/
    echo                                              / /____\ 
)
cd ..
echo.
echo.
echo                                                                     [x] Ocorreu um erro.
echo [1] Reiniciar o builder
echo [2] Instalar biblioteca separada
echo [3] Atualizar dependências
echo [4] Limpar arquivos temporários
echo [5] Visualizar informações do ambiente
echo [6] Reinstalação de bibilhotecas
echo [7] Reiniciar start.bat 
echo [0] Sair
echo.

set /p opcao=Digite a opção desejada:

if "%opcao%" == "1" goto option1
if "%opcao%" == "2" goto option2
if "%opcao%" == "3" goto option3
if "%opcao%" == "4" goto option4
if "%opcao%" == "5" goto option5
if "%opcao%" == "6" goto option6
if "%opcao%" == "7" goto option7
if "%opcao%" == "0" goto option0

:option7
echo @echo off > temp_script.bat
echo start start.bat >> temp_script.bat
echo exit >> temp_script.bat
start temp_script.bat
del temp_script.bat
exit 

:option1
title [Builder]
echo [!] Builder iniciado...
title LBSpyware [Builder] By: lalaio1
python builder.py
if %errorlevel% neq 0 goto ERROR
goto :EOF

:option2
echo.
echo [2] Instalar biblioteca separada
set /p LIBRARY_NAME=Insira o nome da biblioteca:

echo.
echo Instalando %LIBRARY_NAME%...
pip install %LIBRARY_NAME%

if %errorlevel%==0 (
    echo.
    echo Sucesso! A biblioteca %LIBRARY_NAME% foi instalada com sucesso.
) else (
    echo.
    echo Falha na instalação da biblioteca %LIBRARY_NAME%. Verifique a mensagem de erro acima.
)
if %errorlevel% neq 0 goto ERROR
goto :EOF

:option3
echo.
echo [3] Atualizando dependências...
pip freeze > requirements.txt
pip install -r requirements.txt --upgrade

if %errorlevel%==0 (
    echo.
    echo Sucesso! Dependências atualizadas.
) else (
    echo.
    echo Falha na atualização das dependências. Verifique a mensagem de erro acima.
)
if %errorlevel% neq 0 goto ERROR
goto :EOF

:option4
echo.
echo [4] Limpando arquivos temporários...
del /q /s build
del /q /s dist
del /q /s __pycache__

if %errorlevel%==0 (
    echo.
    echo Sucesso! Arquivos temporários limpos.
) else (
    echo.
    echo Falha ao limpar arquivos temporários. Verifique a mensagem de erro acima.
)
if %errorlevel% neq 0 goto ERROR
goto :EOF

:option5
echo.
echo [5] Informações do ambiente:
python --version
pip list
echo.
pause
goto :EOF


:option6
echo.
echo [7] Reinstalando dependências...
pip freeze > requirements.txt
pip uninstall -r requirements.txt -y
pip install -r requirements.txt

if %errorlevel%==0 (
    echo.
    echo Sucesso! Dependências reinstaladas.
) else (
    echo.
    echo Falha na reinstalação das dependências. Verifique a mensagem de erro acima.
)
if %errorlevel% neq 0 goto ERROR
goto :EOF

:option0
exit