from flask import Flask, render_template, request, redirect, url_for, send_file, session, flash, jsonify
import pandas as pd
import os
import uuid
import json
from datetime import datetime
from werkzeug.utils import secure_filename
import logging
from pathlib import Path

# Configuração de logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Configurações
UPLOAD_FOLDER = Path('uploads')
ALLOWED_EXTENSIONS = {'xls', 'xlsx'}
MAX_SHEETS = 50  # Máximo de abas para processar

# Criar pasta de uploads se não existir
UPLOAD_FOLDER.mkdir(exist_ok=True)

# Verificar permissões da pasta
if not os.access(UPLOAD_FOLDER, os.W_OK):
    logger.error(f"Sem permissão de escrita na pasta {UPLOAD_FOLDER}")
    raise PermissionError(f"Sem permissão de escrita na pasta {UPLOAD_FOLDER}")

def allowed_file(filename):
    """Verifica se o arquivo tem extensão permitida"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_file_info(filepath):
    """Obtém informações sobre o arquivo Excel"""
    try:
        # Tentar com openpyxl primeiro
        try:
            excel_file = pd.ExcelFile(filepath, engine='openpyxl')
        except Exception as e1:
            logger.warning(f"Tentando com engine padrão: {e1}")
            excel_file = pd.ExcelFile(filepath)
        
        sheets = excel_file.sheet_names[:MAX_SHEETS]  # Limitar número de abas
        return {
            'sheets': sheets,
            'total_sheets': len(excel_file.sheet_names),
            'file_size': os.path.getsize(filepath),
            'last_modified': datetime.fromtimestamp(os.path.getmtime(filepath)).strftime('%Y-%m-%d %H:%M:%S')
        }
    except Exception as e:
        logger.error(f"Erro ao ler arquivo Excel: {e}")
        return None

def read_excel_sheet(filepath, sheet_name=None):
    """Lê uma aba específica do Excel com tratamento de erros"""
    try:
        if sheet_name:
            # Tentar ler com diferentes engines se necessário
            try:
                df = pd.read_excel(filepath, sheet_name=sheet_name, engine='openpyxl')
            except Exception as e1:
                logger.warning(f"Tentando com engine xlrd: {e1}")
                try:
                    df = pd.read_excel(filepath, sheet_name=sheet_name, engine='xlrd')
                except Exception as e2:
                    logger.error(f"Falha com ambos os engines: {e2}")
                    df = pd.read_excel(filepath, sheet_name=sheet_name)
        else:
            df = pd.read_excel(filepath, engine='openpyxl')
        
        # Verificar se o DataFrame está vazio
        if df.empty:
            # Criar um DataFrame vazio com pelo menos uma coluna
            df = pd.DataFrame({'Dados': ['Nenhum dado encontrado']})
        
        # Limpar dados
        df = df.dropna(how='all')  # Remove linhas vazias
        df = df.fillna('')  # Preenche valores NaN
        
        # Garantir que temos pelo menos uma linha
        if df.empty:
            df = pd.DataFrame({'Dados': ['Nenhum dado encontrado']})
        
        return df
    except Exception as e:
        logger.error(f"Erro ao ler aba {sheet_name}: {e}")
        # Retornar DataFrame vazio em caso de erro
        return pd.DataFrame({'Erro': [f'Erro ao carregar dados: {str(e)}']})

@app.route('/', methods=['GET', 'POST'])
def index():
    """Página inicial com upload de arquivo"""
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('❌ Nenhum arquivo foi enviado!', 'error')
            return redirect(request.url)
        
        file = request.files['file']
        if file.filename == '':
            flash('❌ Nenhum arquivo foi selecionado!', 'error')
            return redirect(request.url)
        
        if not allowed_file(file.filename):
            flash('❌ Tipo de arquivo não permitido! Use apenas .xlsx ou .xls', 'error')
            return redirect(request.url)
        
        try:
            # Gerar nome único para o arquivo
            filename = secure_filename(file.filename)
            unique_id = str(uuid.uuid4())[:8]
            safe_filename = f"{unique_id}_{filename}"
            filepath = UPLOAD_FOLDER / safe_filename
            
            # Salvar arquivo
            file.save(filepath)
            
            # Verificar se o arquivo foi salvo corretamente
            if not os.path.exists(filepath):
                flash('❌ Erro ao salvar o arquivo!', 'error')
                return redirect(request.url)
            
            # Verificar se o arquivo é válido
            file_info = get_file_info(filepath)
            if not file_info:
                # Remover arquivo inválido
                try:
                    os.remove(filepath)
                except:
                    pass
                flash('❌ Arquivo Excel inválido ou corrompido! Verifique se o arquivo não está danificado.', 'error')
                return redirect(request.url)
            
            # Verificar se há abas no arquivo
            if not file_info['sheets']:
                try:
                    os.remove(filepath)
                except:
                    pass
                flash('❌ O arquivo Excel não contém abas válidas!', 'error')
                return redirect(request.url)
            
            # Salvar informações na sessão
            session['filepath'] = str(filepath)
            session['filename'] = filename
            session['file_info'] = file_info
            session['current_sheet'] = file_info['sheets'][0]
            
            flash(f'✅ Arquivo "{filename}" carregado com sucesso! {len(file_info["sheets"])} aba(s) encontrada(s).', 'success')
            return redirect(url_for('view_data'))
            
        except Exception as e:
            logger.error(f"Erro no upload: {e}")
            # Tentar remover arquivo em caso de erro
            try:
                if 'filepath' in locals() and os.path.exists(filepath):
                    os.remove(filepath)
            except:
                pass
            flash('❌ Erro ao processar o arquivo! Verifique se o arquivo não está corrompido.', 'error')
            return redirect(request.url)
    
    return render_template('index.html')

@app.route('/view')
def view_data():
    """Visualização dos dados da planilha"""
    filepath = session.get('filepath')
    if not filepath or not os.path.exists(filepath):
        flash('❌ Arquivo não encontrado! Faça upload de uma planilha.', 'error')
        return redirect(url_for('index'))
    
    try:
        file_info = session.get('file_info', {})
        current_sheet = request.args.get('sheet', session.get('current_sheet'))
        
        if not current_sheet and file_info.get('sheets'):
            current_sheet = file_info['sheets'][0]
        
        if not current_sheet:
            flash('❌ Nenhuma aba encontrada no arquivo!', 'error')
            return redirect(url_for('index'))
        
        # Ler dados da aba atual
        df = read_excel_sheet(filepath, current_sheet)
        if df is None or df.empty:
            flash('❌ Erro ao ler os dados da planilha!', 'error')
            return redirect(url_for('index'))
        
        # Atualizar aba atual na sessão
        session['current_sheet'] = current_sheet
        
        # Preparar dados para template
        table_data = {
            'html': df.to_html(classes='table table-striped table-hover', 
                              header=True, index=False, escape=False),
            'columns': df.columns.tolist(),
            'rows': len(df),
            'shape': df.shape
        }
        
        return render_template('view_data.html', 
                             table_data=table_data,
                             file_info=file_info,
                             current_sheet=current_sheet,
                             filename=session.get('filename'))
    
    except Exception as e:
        logger.error(f"Erro na visualização: {e}")
        flash('❌ Erro ao carregar os dados!', 'error')
        return redirect(url_for('index'))

@app.route('/edit', methods=['GET', 'POST'])
def edit_data():
    """Edição dos dados da planilha"""
    filepath = session.get('filepath')
    if not filepath or not os.path.exists(filepath):
        flash('❌ Arquivo não encontrado!', 'error')
        return redirect(url_for('index'))
    
    try:
        current_sheet = session.get('current_sheet')
        if not current_sheet:
            flash('❌ Nenhuma aba selecionada!', 'error')
            return redirect(url_for('view_data'))
        
        df = read_excel_sheet(filepath, current_sheet)
        if df is None:
            flash('❌ Erro ao ler os dados!', 'error')
            return redirect(url_for('view_data'))
        
        if request.method == 'POST':
            # Processar edições
            changes_made = False
            for i in range(len(df)):
                for col in df.columns:
                    key = f'cell_{i}_{col}'
                    if key in request.form:
                        new_value = request.form[key].strip()
                        old_value = str(df.at[i, col]) if pd.notna(df.at[i, col]) else ''
                        
                        if new_value != old_value:
                            # Converter para tipo apropriado
                            try:
                                if new_value == '':
                                    df.at[i, col] = ''
                                elif new_value.lower() in ['true', 'false']:
                                    df.at[i, col] = new_value.lower() == 'true'
                                elif new_value.replace('.', '').replace('-', '').isdigit():
                                    if '.' in new_value:
                                        df.at[i, col] = float(new_value)
                                    else:
                                        df.at[i, col] = int(new_value)
                                else:
                                    df.at[i, col] = new_value
                                changes_made = True
                            except ValueError:
                                df.at[i, col] = new_value
                                changes_made = True
            
            if changes_made:
                # Salvar alterações
                with pd.ExcelWriter(filepath, engine='openpyxl', mode='a', if_sheet_exists='replace') as writer:
                    df.to_excel(writer, sheet_name=current_sheet, index=False)
                
                flash('✅ Alterações salvas com sucesso!', 'success')
                return redirect(url_for('view_data'))
            else:
                flash('ℹ️ Nenhuma alteração foi feita.', 'info')
        
        return render_template('edit_data.html', 
                             df=df, 
                             filename=session.get('filename'),
                             current_sheet=current_sheet)
    
    except Exception as e:
        logger.error(f"Erro na edição: {e}")
        flash('❌ Erro ao processar as alterações!', 'error')
        return redirect(url_for('view_data'))

@app.route('/download')
def download():
    """Download do arquivo Excel"""
    filepath = session.get('filepath')
    filename = session.get('filename')
    
    if not filepath or not os.path.exists(filepath):
        flash('❌ Arquivo não encontrado!', 'error')
        return redirect(url_for('index'))
    
    try:
        return send_file(filepath, 
                        as_attachment=True, 
                        download_name=filename,
                        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    except Exception as e:
        logger.error(f"Erro no download: {e}")
        flash('❌ Erro ao fazer download do arquivo!', 'error')
        return redirect(url_for('view_data'))

@app.route('/api/sheet/<sheet_name>')
def api_get_sheet(sheet_name):
    """API para obter dados de uma aba específica"""
    filepath = session.get('filepath')
    if not filepath or not os.path.exists(filepath):
        return jsonify({'error': 'Arquivo não encontrado'}), 404
    
    try:
        df = read_excel_sheet(filepath, sheet_name)
        if df is None:
            return jsonify({'error': 'Erro ao ler aba'}), 500
        
        return jsonify({
            'data': df.to_dict('records'),
            'columns': df.columns.tolist(),
            'shape': df.shape
        })
    except Exception as e:
        logger.error(f"Erro na API: {e}")
        return jsonify({'error': 'Erro interno'}), 500

@app.route('/search')
def search_data():
    """Busca nos dados da planilha"""
    filepath = session.get('filepath')
    if not filepath or not os.path.exists(filepath):
        flash('❌ Arquivo não encontrado!', 'error')
        return redirect(url_for('index'))
    
    query = request.args.get('q', '').strip()
    if not query:
        return redirect(url_for('view_data'))
    
    try:
        current_sheet = session.get('current_sheet')
        df = read_excel_sheet(filepath, current_sheet)
        if df is None:
            flash('❌ Erro ao ler os dados!', 'error')
            return redirect(url_for('view_data'))
        
        # Buscar em todas as colunas
        mask = df.astype(str).apply(lambda x: x.str.contains(query, case=False, na=False)).any(axis=1)
        filtered_df = df[mask]
        
        table_data = {
            'html': filtered_df.to_html(classes='table table-striped table-hover', 
                                       header=True, index=False, escape=False),
            'columns': filtered_df.columns.tolist(),
            'rows': len(filtered_df),
            'total_rows': len(df),
            'query': query
        }
        
        return render_template('view_data.html', 
                             table_data=table_data,
                             file_info=session.get('file_info'),
                             current_sheet=current_sheet,
                             filename=session.get('filename'),
                             search_mode=True)
    
    except Exception as e:
        logger.error(f"Erro na busca: {e}")
        flash('❌ Erro ao realizar a busca!', 'error')
        return redirect(url_for('view_data'))

@app.route('/clear')
def clear_session():
    """Limpa a sessão e remove arquivos temporários"""
    filepath = session.get('filepath')
    if filepath and os.path.exists(filepath):
        try:
            os.remove(filepath)
        except Exception as e:
            logger.error(f"Erro ao remover arquivo: {e}")
    
    session.clear()
    flash('✅ Sessão limpa com sucesso!', 'success')
    return redirect(url_for('index'))

@app.errorhandler(413)
def too_large(e):
    """Handler para arquivos muito grandes"""
    flash('❌ Arquivo muito grande! Tamanho máximo: 16MB', 'error')
    return redirect(url_for('index'))

@app.errorhandler(404)
def not_found(e):
    """Handler para páginas não encontradas"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(e):
    """Handler para erros internos"""
    logger.error(f"Erro interno: {e}")
    flash('❌ Erro interno do servidor!', 'error')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)