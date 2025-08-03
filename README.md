# 📊 Excel Web App

Uma aplicação web moderna e profissional para upload, visualização, edição e download de planilhas Excel através do navegador.

## ✨ Funcionalidades

- **📤 Upload Inteligente**: Drag & drop de arquivos Excel (.xlsx, .xls)
- **👁️ Visualização Avançada**: Suporte a múltiplas abas com navegação
- **✏️ Edição em Tempo Real**: Edição inline de células com validação
- **🔍 Busca e Filtros**: Busca em todas as colunas com resultados instantâneos
- **📥 Download Seguro**: Download do arquivo editado preservando formato
- **📱 Interface Responsiva**: Funciona perfeitamente em desktop e mobile
- **🔒 Segurança**: Validação de arquivos e proteção contra ataques

## 🚀 Instalação Rápida

### Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

### Passos de Instalação

1. **Clone ou baixe o projeto**
   ```bash
   git clone https://github.com/seu-usuario/excel-web-app.git
   cd excel-web-app
   ```

2. **Instale as dependências**
   ```bash
   pip install -r requirements.txt
   ```

3. **Execute a aplicação**
   ```bash
   python app.py
   ```

4. **Acesse no navegador**
   ```
   http://localhost:5000
   ```

## 🎯 Como Usar

### 1. Upload de Arquivo
- Arraste e solte sua planilha Excel na área de upload
- Ou clique em "Selecionar Arquivo" para escolher manualmente
- Formatos suportados: `.xlsx`, `.xls` (máx. 16MB)

### 2. Visualização
- Navegue entre as abas da planilha usando os botões
- Use a barra de busca para encontrar dados específicos
- Visualize informações detalhadas do arquivo

### 3. Edição
- Clique em "Editar" para modificar os dados
- Edite qualquer célula diretamente na tabela
- Use Ctrl+S para salvar ou Esc para desfazer
- As alterações são destacadas em amarelo

### 4. Download
- Clique em "Download" para baixar o arquivo editado
- O formato original é preservado

## 🛠️ Tecnologias Utilizadas

### Backend
- **Flask**: Framework web Python
- **Pandas**: Manipulação e análise de dados
- **OpenPyXL**: Leitura e escrita de arquivos Excel

### Frontend
- **Bootstrap 5**: Framework CSS responsivo
- **DataTables**: Tabelas interativas com busca e paginação
- **Font Awesome**: Ícones modernos
- **jQuery**: Biblioteca JavaScript

## 📁 Estrutura do Projeto

```
excel-web-app/
├── app.py                 # Aplicação principal Flask
├── requirements.txt       # Dependências Python
├── README.md             # Este arquivo
├── DOCUMENTACAO_TECNICA.md # Documentação técnica detalhada
├── templates/            # Templates HTML
│   ├── base.html         # Template base
│   ├── index.html        # Página inicial
│   ├── view_data.html    # Visualização de dados
│   ├── edit_data.html    # Edição de dados
│   └── 404.html          # Página de erro
└── uploads/              # Pasta para arquivos temporários
```

## ⚙️ Configuração

### Variáveis de Ambiente

```bash
# Chave secreta para sessões (obrigatório em produção)
export SECRET_KEY="sua-chave-secreta-muito-segura"

# Ambiente de execução
export FLASK_ENV="production"
```

### Configurações Avançadas

No arquivo `app.py`, você pode ajustar:

```python
# Tamanho máximo de arquivo (padrão: 16MB)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

# Máximo de abas processadas (padrão: 10)
MAX_SHEETS = 10

# Pasta de uploads
UPLOAD_FOLDER = Path('uploads')
```

## 🔒 Segurança

### Medidas Implementadas

- ✅ Validação de tipos de arquivo
- ✅ Sanitização de nomes de arquivo
- ✅ Limite de tamanho de arquivo
- ✅ Proteção contra upload de arquivos maliciosos
- ✅ Limpeza automática de arquivos temporários
- ✅ Tratamento seguro de sessões

### Recomendações para Produção

1. **Configure uma chave secreta forte**
2. **Use HTTPS em produção**
3. **Configure um servidor WSGI (Gunicorn, uWSGI)**
4. **Implemente autenticação de usuários**
5. **Configure logs e monitoramento**

## 🚀 Deploy em Produção

### Usando Gunicorn

```bash
# Instalar Gunicorn
pip install gunicorn

# Executar em produção
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Usando Docker

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 5000

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

## 🐛 Troubleshooting

### Problemas Comuns

**Erro: "Arquivo muito grande"**
- Verifique se o arquivo tem menos de 16MB
- Comprima a planilha se necessário

**Erro: "Tipo de arquivo não permitido"**
- Certifique-se de que o arquivo é .xlsx ou .xls
- Tente salvar em formato diferente

**Erro: "Arquivo não encontrado"**
- Verifique se a pasta `uploads/` existe
- Verifique as permissões da pasta

**Erro: "Módulo não encontrado"**
- Execute `pip install -r requirements.txt`
- Verifique se está usando Python 3.8+

## 📊 Recursos Avançados

### API REST

A aplicação inclui endpoints de API:

```bash
# Obter dados de uma aba específica
GET /api/sheet/<sheet_name>

# Buscar dados
GET /search?q=<termo>

# Limpar sessão
GET /clear
```

### Atalhos de Teclado

- **Ctrl+S**: Salvar alterações
- **Esc**: Desfazer alterações
- **Enter**: Próxima célula
- **Tab**: Próxima coluna

## 🤝 Contribuindo

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 📞 Suporte

- **Documentação Técnica**: [DOCUMENTACAO_TECNICA.md](DOCUMENTACAO_TECNICA.md)
- **Issues**: Abra uma issue no GitHub
- **Email**: contato.gustavomafra@gmail.com

## 🎉 Agradecimentos

- [Flask](https://flask.palletsprojects.com/) - Framework web
- [Pandas](https://pandas.pydata.org/) - Manipulação de dados
- [Bootstrap](https://getbootstrap.com/) - Framework CSS
- [DataTables](https://datatables.net/) - Tabelas interativas

---


**Excel Web App** - Transformando planilhas Excel em aplicações web modernas! 🚀 
