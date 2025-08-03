# Documentação Técnica - Excel Web App

## Visão Geral

O Excel Web App é uma aplicação web desenvolvida em Flask que permite upload, visualização, edição e download de planilhas Excel (.xlsx e .xls) através de uma interface web moderna e responsiva.

## Arquitetura

### Tecnologias Utilizadas

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Processamento de Dados**: Pandas, OpenPyXL
- **Interface**: DataTables, Font Awesome

### Estrutura do Projeto

```
excel-web-app/
├── app.py                 # Aplicação principal Flask
├── requirements.txt       # Dependências Python
├── templates/            # Templates HTML
│   ├── base.html         # Template base
│   ├── index.html        # Página inicial
│   ├── view_data.html    # Visualização de dados
│   ├── edit_data.html    # Edição de dados
│   └── 404.html          # Página de erro
├── uploads/              # Pasta para arquivos temporários
└── DOCUMENTACAO_TECNICA.md
```

## Funcionalidades

### 1. Upload de Arquivos
- Suporte a formatos .xlsx e .xls
- Validação de tipo e tamanho de arquivo (máx. 16MB)
- Drag & drop para upload
- Geração de nomes únicos para evitar conflitos

### 2. Visualização de Dados
- Suporte a múltiplas abas
- Navegação entre abas
- Tabela responsiva com DataTables
- Informações detalhadas do arquivo

### 3. Edição de Dados
- Edição inline de células
- Validação de tipos de dados
- Controle de alterações
- Atalhos de teclado (Ctrl+S, Esc)

### 4. Busca e Filtros
- Busca em todas as colunas
- Filtros avançados
- Resultados em tempo real

### 5. Download
- Download do arquivo editado
- Preservação de formato original

## API Endpoints

### Rotas Principais

| Método | Rota | Descrição |
|--------|------|-----------|
| GET/POST | `/` | Página inicial e upload |
| GET | `/view` | Visualização de dados |
| GET/POST | `/edit` | Edição de dados |
| GET | `/download` | Download do arquivo |
| GET | `/search` | Busca nos dados |
| GET | `/clear` | Limpar sessão |
| GET | `/api/sheet/<sheet_name>` | API para dados da aba |

### Parâmetros de Query

- `sheet`: Nome da aba para visualizar
- `q`: Termo de busca

## Configurações

### Variáveis de Ambiente

```python
SECRET_KEY = 'sua-chave-secreta-aqui'
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB
```

### Configurações do Sistema

- **Máximo de abas processadas**: 10
- **Tamanho máximo de arquivo**: 16MB
- **Formatos suportados**: .xlsx, .xls
- **Pasta de uploads**: `uploads/`

## Segurança

### Medidas Implementadas

1. **Validação de Arquivos**
   - Verificação de extensão
   - Validação de tamanho
   - Sanitização de nomes

2. **Proteção de Sessão**
   - Chave secreta configurável
   - Limpeza automática de arquivos temporários

3. **Tratamento de Erros**
   - Handlers para erros 404, 413, 500
   - Logging de erros
   - Mensagens de erro amigáveis

## Tratamento de Dados

### Limpeza Automática

```python
# Remove linhas completamente vazias
df = df.dropna(how='all')

# Preenche valores NaN com string vazia
df = df.fillna('')
```

### Conversão de Tipos

- **Números**: Conversão automática para int/float
- **Booleanos**: Conversão de 'true'/'false'
- **Texto**: Preservação de strings
- **Vazios**: Conversão para string vazia

## Interface do Usuário

### Design Responsivo

- Bootstrap 5 para layout responsivo
- Componentes adaptáveis para mobile
- Tabelas com scroll horizontal

### Experiência do Usuário

- Feedback visual para alterações
- Confirmações antes de ações críticas
- Atalhos de teclado
- Loading states

### Componentes Principais

1. **Upload Area**: Drag & drop com validação
2. **Sheet Navigation**: Botões para navegar entre abas
3. **Search Bar**: Busca em tempo real
4. **Data Table**: Tabela editável com DataTables
5. **Action Buttons**: Download, editar, limpar

## Performance

### Otimizações

1. **Processamento de Arquivos**
   - Leitura lazy de abas
   - Limitação de abas processadas
   - Limpeza automática de dados

2. **Interface**
   - DataTables com paginação
   - Carregamento assíncrono
   - Cache de dados na sessão

3. **Memória**
   - Remoção de arquivos temporários
   - Limpeza de sessão
   - Gerenciamento de recursos

## Logging

### Configuração

```python
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
```

### Eventos Logados

- Upload de arquivos
- Erros de processamento
- Operações de edição
- Erros de sistema

## Deploy

### Requisitos do Sistema

- Python 3.8+
- pip
- Acesso à internet (para CDNs)

### Instalação

```bash
# Instalar dependências
pip install -r requirements.txt

# Executar aplicação
python app.py
```

### Configuração de Produção

1. **Variáveis de Ambiente**
   ```bash
   export SECRET_KEY="sua-chave-secreta-muito-segura"
   export FLASK_ENV="production"
   ```

2. **Servidor WSGI**
   ```python
   # wsgi.py
   from app import app
   
   if __name__ == "__main__":
       app.run()
   ```

3. **Proxy Reverso**
   - Nginx ou Apache
   - SSL/TLS
   - Compressão gzip

## Manutenção

### Limpeza de Arquivos

- Arquivos temporários são removidos automaticamente
- Sessão limpa ao sair
- Logs rotacionados

### Monitoramento

- Logs de erro
- Métricas de uso
- Status de saúde da aplicação

## Troubleshooting

### Problemas Comuns

1. **Arquivo muito grande**
   - Verificar limite de 16MB
   - Comprimir arquivo se necessário

2. **Erro de formato**
   - Verificar se é .xlsx ou .xls
   - Tentar salvar em formato diferente

3. **Erro de permissão**
   - Verificar permissões da pasta uploads
   - Executar com privilégios adequados

### Logs de Debug

```python
# Ativar debug
app.run(debug=True)
```

## Roadmap

### Melhorias Futuras

1. **Funcionalidades Avançadas**
   - Exportação para CSV/PDF
   - Gráficos e visualizações
   - Fórmulas Excel

2. **Segurança**
   - Autenticação de usuários
   - Criptografia de arquivos
   - Auditoria de ações

3. **Performance**
   - Cache Redis
   - Processamento assíncrono
   - CDN para assets

4. **Interface**
   - Tema escuro
   - Personalização
   - Acessibilidade

## Suporte

Para suporte técnico ou dúvidas sobre a implementação, consulte:

- Documentação do Flask: https://flask.palletsprojects.com/
- Documentação do Pandas: https://pandas.pydata.org/
- Documentação do Bootstrap: https://getbootstrap.com/ 