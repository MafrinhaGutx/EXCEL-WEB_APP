#!/usr/bin/env python3
"""
Script de teste para o Excel Web App
"""

import os
import sys
import tempfile
import pandas as pd
from pathlib import Path

def test_excel_creation():
    """Cria um arquivo Excel de teste"""
    try:
        # Criar dados de teste
        data = {
            'Nome': ['João', 'Maria', 'Pedro', 'Ana'],
            'Idade': [25, 30, 35, 28],
            'Cidade': ['São Paulo', 'Rio de Janeiro', 'Belo Horizonte', 'Salvador'],
            'Salário': [5000, 6000, 7000, 5500]
        }
        
        df = pd.DataFrame(data)
        
        # Criar arquivo temporário
        test_file = Path('teste_planilha.xlsx')
        df.to_excel(test_file, index=False, sheet_name='Funcionários')
        
        print(f"✅ Arquivo de teste criado: {test_file}")
        print(f"   Tamanho: {test_file.stat().st_size} bytes")
        print(f"   Dados: {len(df)} linhas x {len(df.columns)} colunas")
        
        return test_file
        
    except Exception as e:
        print(f"❌ Erro ao criar arquivo de teste: {e}")
        return None

def test_app_import():
    """Testa se a aplicação pode ser importada"""
    try:
        from app import app, get_file_info, read_excel_sheet
        print("✅ Módulos da aplicação importados com sucesso")
        return True
    except Exception as e:
        print(f"❌ Erro ao importar módulos: {e}")
        return False

def test_file_processing():
    """Testa o processamento de arquivos"""
    try:
        from app import get_file_info, read_excel_sheet
        
        # Criar arquivo de teste
        test_file = test_excel_creation()
        if not test_file:
            return False
        
        # Testar get_file_info
        file_info = get_file_info(test_file)
        if file_info:
            print("✅ get_file_info funcionando")
            print(f"   Abas: {file_info['sheets']}")
            print(f"   Total de abas: {file_info['total_sheets']}")
        else:
            print("❌ get_file_info falhou")
            return False
        
        # Testar read_excel_sheet
        df = read_excel_sheet(test_file, 'Funcionários')
        if df is not None and not df.empty:
            print("✅ read_excel_sheet funcionando")
            print(f"   Dados carregados: {len(df)} linhas x {len(df.columns)} colunas")
        else:
            print("❌ read_excel_sheet falhou")
            return False
        
        # Limpar arquivo de teste
        test_file.unlink()
        print("✅ Arquivo de teste removido")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro no teste de processamento: {e}")
        return False

def main():
    """Função principal de teste"""
    print("=" * 50)
    print("    TESTE DO EXCEL WEB APP")
    print("=" * 50)
    print()
    
    # Teste 1: Importação
    print("1. Testando importação de módulos...")
    if not test_app_import():
        print("❌ Falha no teste de importação")
        return False
    print()
    
    # Teste 2: Processamento de arquivos
    print("2. Testando processamento de arquivos...")
    if not test_file_processing():
        print("❌ Falha no teste de processamento")
        return False
    print()
    
    # Teste 3: Verificar dependências
    print("3. Verificando dependências...")
    try:
        import flask
        import pandas
        import openpyxl
        print("✅ Todas as dependências estão disponíveis")
    except ImportError as e:
        print(f"❌ Dependência faltando: {e}")
        return False
    print()
    
    print("=" * 50)
    print("✅ TODOS OS TESTES PASSARAM!")
    print("   O Excel Web App está funcionando corretamente.")
    print("=" * 50)
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 