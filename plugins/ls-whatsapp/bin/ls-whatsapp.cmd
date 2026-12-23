@echo off
rem ls-whatsapp no Windows: acha o Node, poe o teto de memoria e roda o programa\ls-whatsapp.mjs.
rem O "instalar" roda antes de existir Node: e o programa\instalar.ps1, no Windows PowerShell.
rem Uso: ls-whatsapp ajuda
setlocal
set "LSW_RAIZ=%~dp0.."
if "%LS_WHATSAPP_PROGRAMA%"=="" (set "LSW_PROGRAMA=%LOCALAPPDATA%\ls-whatsapp") else (set "LSW_PROGRAMA=%LS_WHATSAPP_PROGRAMA%")
rem Teto de memoria do Node (regra da LS: 3.5 GB de RSS, 3328 MB de heap).
set "NODE_OPTIONS=--max-old-space-size=3328"

if /i "%~1"=="instalar" (
  powershell -NoProfile -ExecutionPolicy Bypass -File "%LSW_RAIZ%\programa\instalar.ps1"
  exit /b %ERRORLEVEL%
)

set "LSW_NODE=%LSW_PROGRAMA%\node\node.exe"
if not exist "%LSW_NODE%" (
  where node >nul 2>nul
  if errorlevel 1 (
    echo O programa do WhatsApp ainda nao esta instalado neste computador. Rode: ls-whatsapp instalar
    exit /b 4
  )
  set "LSW_NODE=node"
)

"%LSW_NODE%" "%LSW_RAIZ%\programa\ls-whatsapp.mjs" %*
set "LSW_SAIDA=%ERRORLEVEL%"

rem desconectar --tudo: depois de sair do WhatsApp, apaga tambem o programa (Node e Baileys).
if "%LSW_SAIDA%"=="0" if /i "%~1"=="desconectar" (
  echo %* | findstr /c:"--tudo" >nul && (
    rmdir /s /q "%LSW_PROGRAMA%" 2>nul
    echo Apaguei tambem o programa do WhatsApp: %LSW_PROGRAMA%
  )
)
exit /b %LSW_SAIDA%
