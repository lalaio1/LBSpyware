# -=================== Imagem baseada no Windows Server Core
FROM mcr.microsoft.com/windows/servercore:ltsc2019

# -================ Diretirio de trabalho no container 
WORKDIR /app

# -======================== Copia o diretirio do LBSpyware pro container 
COPY ./home/lalaio1/LBSpyware .



# -================== Baixando o python 3.11.9 
RUN powershell -Command `  
    Invoke-WebRequest -Uri https://www.python.org/ftp/python/3.11.9/python-3.11.9-amd64.exe -OutFile python-installer.exe; `
    Start-Process python-installer.exe -ArgumentList '/quiet InstallAllUsers=1 PrependPath=1' -NoNewWindow -Wait; `
    Remove-Item -Force python-installer.exe




# -====================================== Container     -=CMD=-
# Contruir imagem do container : 
    # docker build -t windows-python-runner .

# Executar o container: 
    # docker run -it windows-python-runner