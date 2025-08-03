# Excel Web App - Inicializador PowerShell
# Versão: 1.0

Write-Host "========================================" -ForegroundColor Green
Write-Host "         EXCEL WEB APP v1.0" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""

# Verificar se o Python está instalado
Write-Host "Verificando se o Python está instalado..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Python encontrado: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ ERRO: Python não foi encontrado!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Por favor, instale o Python 3.8 ou superior:" -ForegroundColor Yellow
    Write-Host "1. Acesse: https://python.org/downloads" -ForegroundColor Cyan
    Write-Host "2. Baixe e instale o Python" -ForegroundColor Cyan
    Write-Host "3. Execute este script novamente" -ForegroundColor Cyan
    Write-Host ""
    Read-Host "Pressione Enter para sair"
    exit 1
}

Write-Host ""
Write-Host "Verificando dependências..." -ForegroundColor Yellow

# Instalar dependências
Write-Host "Instalando/atualizando dependências..." -ForegroundColor Yellow
try {
    pip install -r requirements.txt
    Write-Host "✓ Dependências instaladas com sucesso!" -ForegroundColor Green
} catch {
    Write-Host "❌ ERRO: Falha ao instalar dependências!" -ForegroundColor Red
    Write-Host "Verifique se você tem conexão com a internet." -ForegroundColor Yellow
    Write-Host ""
    Read-Host "Pressione Enter para sair"
    exit 1
}

Write-Host ""
Write-Host "Iniciando o Excel Web App..." -ForegroundColor Yellow
Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "    SERVIDOR INICIADO COM SUCESSO!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Acesse no seu navegador:" -ForegroundColor Cyan
Write-Host "http://localhost:5000" -ForegroundColor White
Write-Host ""
Write-Host "Para parar o servidor, pressione Ctrl+C" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Green
Write-Host ""

# Iniciar a aplicação
try {
    python app.py
} catch {
    Write-Host "❌ Erro ao iniciar o servidor!" -ForegroundColor Red
    Write-Host $_.Exception.Message -ForegroundColor Red
}

Write-Host ""
Write-Host "Servidor parado." -ForegroundColor Yellow
Read-Host "Pressione Enter para sair"