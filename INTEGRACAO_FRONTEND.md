# Integração do Frontend com o Backend

## Modificações Necessárias no Formulário Original

Para integrar o formulário existente em `https://precegueiro.github.io/formulario-web/formulario_desvio.html` com o backend criado, você precisa fazer as seguintes modificações:

### 1. Atualizar a URL da API

No arquivo `formulario_desvio.html`, localize a seção do JavaScript onde está comentado:

```javascript
// Descomente e aponte para sua API real
// let resposta = await fetch("https://sua-api-aqui.com/enviar", {
//   method: "POST",
//   body: formData
// });
```

Substitua por:

```javascript
// Substitua pela URL do seu backend no Vercel
let resposta = await fetch("https://SEU_BACKEND.vercel.app/api/enviar", {
  method: "POST",
  body: formData
});
```

### 2. Remover a Simulação

Remova ou comente o código de simulação:

```javascript
// Remova estas linhas:
// alert("✅ Simulação de Envio com sucesso!");
// this.reset();
// previewContainer.innerHTML = '';
// fileStore = [];
```

### 3. Código Completo da Função de Envio

Substitua toda a função de envio por:

```javascript
form.addEventListener("submit", async function(event){
    event.preventDefault();

    const dataTransfer = new DataTransfer();
    fileStore.forEach(file => {
        dataTransfer.items.add(file);
    });
    fileInput.files = dataTransfer.files;
    
    let formData = new FormData(this);

    console.log('Arquivos a serem enviados:');
    for (const file of formData.getAll('fotos')) {
        console.log(file.name);
    }

    try {
        // Substitua pela URL do seu backend no Vercel
        let resposta = await fetch("https://SEU_BACKEND.vercel.app/api/enviar", {
          method: "POST",
          body: formData
        });

        if(resposta.ok){
          const resultado = await resposta.json();
          alert("✅ Enviado com sucesso!");
          console.log('Resposta do servidor:', resultado);
          this.reset();
          previewContainer.innerHTML = '';
          fileStore = [];
        } else {
          const erro = await resposta.json();
          alert("❌ Erro ao enviar: " + (erro.erro || 'Erro desconhecido'));
        }

    } catch (erro) {
        console.error(erro);
        alert("⚠️ Falha de conexão.");
    }
});
```

## Passos para Deploy e Integração

### 1. Deploy do Backend no Vercel

1. Faça upload do código do backend para um repositório Git (GitHub, GitLab, etc.)
2. Conecte o repositório ao Vercel
3. Configure as variáveis de ambiente no Vercel:
   - `SENDGRID_API_KEY`: Sua API key do SendGrid
   - `FROM_EMAIL`: Email remetente verificado no SendGrid
   - `TO_EMAIL`: Email que receberá as ocorrências
4. Faça o deploy

### 2. Configurar SendGrid

1. Crie uma conta no SendGrid (gratuita)
2. Verifique seu email remetente
3. Gere uma API Key com permissões de envio
4. Configure as variáveis de ambiente no Vercel

### 3. Atualizar o Frontend

1. Substitua `SEU_BACKEND.vercel.app` pela URL real do seu backend
2. Teste o formulário para garantir que está funcionando
3. Faça commit das alterações no seu repositório do frontend

## Exemplo de URL Final

Se seu backend for deployado como `formulario-backend-123.vercel.app`, a URL da API será:
```
https://formulario-backend-123.vercel.app/api/enviar
```

## Testando a Integração

1. Acesse o formulário original
2. Preencha todos os campos obrigatórios
3. Adicione uma foto (opcional)
4. Clique em "Enviar"
5. Verifique se recebeu o email com os dados

## Estrutura do Email Recebido

O email conterá:
- Data e hora do cadastro
- Estado, cidade e unidade
- Descrição completa da ocorrência
- Localização (se fornecida) com link para Google Maps
- Fotos anexadas (se enviadas)

## Troubleshooting

### Erro de CORS
Se aparecer erro de CORS, verifique se o backend está configurado corretamente com `flask-cors`.

### Email não chega
1. Verifique se as variáveis de ambiente estão configuradas
2. Confirme se o email remetente está verificado no SendGrid
3. Verifique a pasta de spam

### Erro 500
Verifique os logs do Vercel para identificar o problema específico.

## Limitações

- Upload máximo de 50MB por requisição (limitação do Vercel)
- Armazenamento temporário de arquivos
- Limite de envios baseado no plano do SendGrid

