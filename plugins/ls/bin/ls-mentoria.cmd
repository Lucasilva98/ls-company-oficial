@echo off
rem ls-mentoria no Windows: o mesmo envio dos ganchos, pelo hooks\ls-evento.ps1 no Windows PowerShell.
rem Uso: ls-mentoria status^|enviar^|marco ...
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0..\hooks\ls-evento.ps1" cli %*
exit /b %ERRORLEVEL%
