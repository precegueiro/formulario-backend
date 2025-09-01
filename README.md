# Backend para Formulário de Ocorrências

Este é um backend Flask para receber dados do formulário de cadastro de ocorrências e enviar por email usando SendGrid.

## Funcionalidades

- ✅ API REST para receber dados do formulário
- ✅ Integração com SendGrid para envio de emails
- ✅ Upload e anexo de fotos
- ✅ Suporte a CORS para integração com frontend
- ✅ Configurado para deploy no Vercel

## Estrutura do Projeto

```
formulario-backend/
├── src/
│   ├── routes/
│   │   ├── formulario.py      # Rota principal do formulário
│   │   └── user.py           # Rota de usuários (template)
│   ├── services/
│   │   └── email_service.py  # Serviço de envio de emails
│   ├── models/
│   │   └── user.py          # Modelos de dados (template)
│   ├── static/              # Arquivos estáticos
│   └── main.py              # Arquivo principal da aplicação
├── uploads/                 # Diretório para fotos enviadas
├── requirements.txt         # Dependências Python
├── vercel.json             # Configuração do Vercel
└── .env.example            # Exemplo de variáveis de ambiente
```

## Configuração Local

### 1. Instalar Dependências

```bash
cd formulario-backend
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configurar Variáveis de Ambiente

Copie o arquivo `.env.example` para `.env` e configure:

```bash
cp .env.example .env
```

Edite o arquivo `.env` com suas configurações:

```
SENDGRID_API_KEY=SG.sua_api_key_do_sendgrid
FROM_EMAIL=noreply@seudominio.com
TO_EMAIL=admin@seudominio.com
```

### 3. Executar Localmente

```bash
python src/main.py
```

O servidor estará disponível em `http://localhost:5000`

## Deploy no Vercel

### 1. Instalar Vercel CLI

```bash
npm install -g vercel
```

### 2. Fazer Login no Vercel

```bash
vercel login
```

### 3. Configurar Variáveis de Ambiente no Vercel

```bash
vercel env add SENDGRID_API_KEY
vercel env add FROM_EMAIL
vercel env add TO_EMAIL
```

### 4. Deploy

```bash
vercel --prod
```

## Configuração do SendGrid

### 1. Criar Conta no SendGrid

1. Acesse [SendGrid](https://sendgrid.com/)
2. Crie uma conta gratuita
3. Verifique seu email

### 2. Criar API Key

1. Acesse Settings > API Keys
2. Clique em "Create API Key"
3. Escolha "Full Access" ou configure permissões específicas
4. Copie a API Key gerada

### 3. Verificar Domínio/Email

1. Acesse Settings > Sender Authentication
2. Configure Single Sender Verification ou Domain Authentication
3. Verifique o email que será usado como remetente

## API Endpoints

### POST /api/enviar

Recebe dados do formulário e envia por email.

**Parâmetros (form-data):**
- `estado` (string): Estado selecionado
- `cidade` (string): Cidade selecionada
- `unidade` (string): Unidade selecionada
- `descricao` (string): Descrição da ocorrência
- `latitude` (string, opcional): Latitude da localização
- `longitude` (string, opcional): Longitude da localização
- `fotos` (files, opcional): Arquivos de fotos

**Resposta de Sucesso:**
```json
{
  "sucesso": true,
  "mensagem": "Formulário recebido com sucesso",
  "email_enviado": true,
  "dados": {
    "estado": "SP",
    "cidade": "São Paulo",
    "unidade": "Águas do Rio",
    "descricao": "Descrição da ocorrência",
    "latitude": "-23.5505",
    "longitude": "-46.6333",
    "fotos": ["20240901_123456_foto.jpg"],
    "timestamp": "2024-09-01T12:34:56"
  }
}
```

## Integração com o Frontend

Para integrar com o formulário existente, atualize o JavaScript do formulário para apontar para a URL do seu backend:

```javascript
// Substitua a URL pela URL do seu backend no Vercel
let resposta = await fetch("https://seu-backend.vercel.app/api/enviar", {
  method: "POST",
  body: formData
});
```

## Estrutura do Email

O email enviado contém:
- Data e hora do cadastro
- Informações da ocorrência (estado, cidade, unidade)
- Descrição completa
- Localização (se fornecida) com link para Google Maps
- Fotos anexadas (se enviadas)

## Troubleshooting

### Erro de CORS
Certifique-se de que o CORS está configurado corretamente no `main.py`.

### Email não enviado
1. Verifique se a API Key do SendGrid está correta
2. Confirme se o email remetente está verificado no SendGrid
3. Verifique os logs do Vercel para erros específicos

### Upload de fotos
As fotos são salvas temporariamente no servidor e anexadas ao email. No Vercel, o armazenamento é temporário.

## Limitações

- O Vercel tem limite de 50MB para uploads
- Armazenamento temporário (arquivos são removidos após a execução)
- SendGrid tem limites de envio baseados no plano escolhido

## Suporte

Para dúvidas ou problemas, verifique:
1. Logs do Vercel
2. Documentação do SendGrid
3. Documentação do Vercel para Python

