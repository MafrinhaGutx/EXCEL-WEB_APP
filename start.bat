@echo off
title Excel Web App - Inicializador
color 0A

echo.
echo ========================================
echo         EXCEL WEB APP v1.0
echo ========================================
echo.

echo Verificando se o Python esta instalado...
python --version >nul 2>&1
if errorlevel 1 (
    echo.
    echo ERRO: Python nao foi encontrado!
    echo.
    echo Por favor, instale o Python 3.8 ou superior:
    echo 1. Acesse: https://python.org/downloads
    echo 2. Baixe e instale o Python
    echo 3. Execute este script novamente
    echo.
    pause
    exit /b 1
)

echo Python encontrado! Verificando dependencias...
echo.

echo Instalando/atualizando dependencias...
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo ERRO: Falha ao instalar dependencias!
    echo Verifique se voce tem conexao com a internet.
    echo.
    pause
    exit /b 1
)

echo.
echo Dependencias instaladas com sucesso!
echo.
echo Iniciando o Excel Web App...
echo.
echo ========================================
echo    SERVIDOR INICIADO COM SUCESSO!
echo ========================================
echo.
echo Acesse no seu navegador:
echo http://localhost:5000
echo.
echo Para parar o servidor, pressione Ctrl+C
echo.
echo ========================================

python app.py

echo.
echo Servidor parado.
pause 