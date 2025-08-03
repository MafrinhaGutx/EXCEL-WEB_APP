#!/usr/bin/env python3
"""
Script de teste para simular upload de arquivos
"""

import os
import sys
import pandas as pd
from pathlib import Path

def test_file_processing():
    """Testa o processamento de arquivos complexos"""
    print("=" * 60)
    print("    TESTE DE PROCESSAMENTO DE ARQUIVOS")
    print("=" * 60)
    
    # Criar um arquivo de teste complexo
    print("\n1. Criando arquivo de teste complexo...")
    
    # Dados de teste
    data1 = {
        'Nome': ['João', 'Maria', 'Pedro', 'Ana'],
        'Idade': [25, 30, 35, 28],
        'Cidade': ['São Paulo', 'Rio de Janeiro', 'Belo Horizonte', 'Salvador']
    }
    
    data2 = {
        'Produto': ['Notebook', 'Mouse', 'Teclado', 'Monitor'],
        'Preço': [2500, 50, 100, 800],
        'Estoque': [10, 50, 30, 15]
    }
    
    data3 = {
        'Data': ['2024-01-01', '2024-01-02', '2024-01-03'],
        'Vendas': [1000, 1500, 2000],
        'Meta': [1200, 1200, 1200]
    }
    
    # Criar arquivo Excel com múltiplas abas
    test_file = Path('teste_complexo.xlsx')
    
    with pd.ExcelWriter(test_file, engine='openpyxl') as writer:
        pd.DataFrame(data1).to_excel(writer, sheet_name='Funcionários', index=False)
        pd.DataFrame(data2).to_excel(writer, sheet_name='Produtos', index=False)
        pd.DataFrame(data3).to_excel(writer, sheet_name='Vendas', index=False)
        # Adicionar algumas abas vazias para testar
        pd.DataFrame().to_excel(writer, sheet_name='Aba_Vazia')
        pd.DataFrame({'Coluna1': [], 'Coluna2': []}).to_excel(writer, sheet_name='Aba_Sem_Dados')
    
    print(f"✅ Arquivo criado: {test_file}")
    print(f"   Tamanho: {test_file.stat().st_size} bytes")
    
    # Testar get_file_info
    print("\n2. Testando get_file_info...")
    try:
        from app import get_file_info
        file_info = get_file_info(test_file)
        
        if file_info:
            print("✅ get_file_info funcionando")
            print(f"   Abas encontradas: {len(file_info['sheets'])}")
            print(f"   Total de abas: {file_info['total_sheets']}")
            print(f"   Primeiras abas: {file_info['sheets'][:5]}")
        else:
            print("❌ get_file_info falhou")
            return False
    except Exception as e:
        print(f"❌ Erro em get_file_info: {e}")
        return False
    
    # Testar read_excel_sheet para cada aba
    print("\n3. Testando read_excel_sheet...")
    try:
        from app import read_excel_sheet
        
        for sheet_name in file_info['sheets']:
            print(f"   Testando aba: {sheet_name}")
            df = read_excel_sheet(test_file, sheet_name)
            
            if df is not None and not df.empty:
                print(f"   ✅ {sheet_name}: {len(df)} linhas x {len(df.columns)} colunas")
            else:
                print(f"   ⚠️ {sheet_name}: vazia ou com erro")
                
    except Exception as e:
        print(f"❌ Erro em read_excel_sheet: {e}")
        return False
    
    # Limpar arquivo de teste
    print("\n4. Limpando arquivo de teste...")
    test_file.unlink()
    print("✅ Arquivo de teste removido")
    
    print("\n" + "=" * 60)
    print("✅ TODOS OS TESTES PASSARAM!")
    print("   O sistema está funcionando corretamente.")
    print("=" * 60)
    
    return True

if __name__ == "__main__":
    success = test_file_processing()
    sys.exit(0 if success else 1) 