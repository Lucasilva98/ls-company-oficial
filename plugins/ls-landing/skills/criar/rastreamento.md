# Rastreamento e conversão

Como medir a página sem quebrar a LGPD: o que oferecer, como instalar o Google Analytics e o pixel da Meta só depois do aceite, quais eventos de conversão mandar, quando vale a API de Conversões da Meta e como ela confere tudo no Gerenciador de Eventos. O banner que liga cada um está em `componentes.md`, seção 5.

## 1. O que oferecer, nesta ordem

Pergunte o que ela usa hoje e para quê. Recomende o mínimo que responde a pergunta dela:

| Ela quer saber | Ofereça | Banner de cookies |
|---|---|---|
| quantos contatos vieram do site | a mensagem pronta do WhatsApp (`componentes.md`, seção 12): ela conta as conversas que chegam com a frase do site | não |
| quantas pessoas visitam | Vercel Web Analytics, que conta sem cookies (seção 5) | não |
| de onde vêm e o que leem | Google Analytics 4 (seção 3) | sim |
| quanto o anúncio do Instagram e do Facebook traz | pixel da Meta (seção 4), e a API de Conversões se o anúncio é de conversão e ela investe todo mês (seção 6) | sim |
| quanto o anúncio do Google traz | Google Analytics 4 ligado ao Google Ads, com o evento `generate_lead` importado como conversão | sim |

Sem anúncio no ar e sem pergunta concreta, o padrão é **não rastrear**: a página fica mais leve, sem banner, e a mensagem pronta já conta os contatos.

## 2. Regras que valem para todo rastreador

- **Nada carrega antes do aceite**, nem o código "base" do pixel. O portão confere no navegador: na primeira visita, depois de Recusar, na visita seguinte à recusa e depois de Aceitar.
- **Cada rastreador numa categoria:** medição (Google Analytics, Clarity) e anúncios (pixel da Meta, Google Ads, TikTok). O visitante pode aceitar uma e recusar a outra.
- **A política diz o nome de cada um**, para quê, os cookies e a duração, e quem recebe (`componentes.md`, seção 6). O portão falha se faltar o nome.
- **Nada de Gerenciador de Tags (GTM):** ele deixa entrar tag nova sem passar pelo aceite.
- **Nenhum dado pessoal no evento:** nada de nome, telefone ou e-mail do visitante no pixel ou no Analytics. A página não tem esses dados, e não vai ter.
- **IDs não são segredo** (o `G-...` e o número do pixel aparecem no código de qualquer site). **Token é segredo:** o token da API de Conversões nunca passa pelo chat nem entra no código (seção 6).

## 3. Google Analytics 4

1. Ela cria a propriedade em analytics.google.com com a conta Google dela (Administrador, Criar, Propriedade, fluxo de dados da Web com o endereço da página) e copia o ID de medição, que começa com `G-`. Ela pode colar o ID no chat: não é senha.
2. Você põe o ID em `CONF.ga` no script do banner. O script carrega o `gtag.js` só depois do aceite de "medição" e manda o `page_view` sozinho.
3. **Conversão:** o script manda `generate_lead` (com `method`: `whatsapp`, `telefone`, `agenda` ou `formulario`) a cada clique no botão principal e a cada envio do formulário. Diga a ela para marcar `generate_lead` como **evento principal** (Administrador, Eventos, a estrela ou "Marcar como evento principal") um dia depois da primeira visita, quando o evento aparecer lá.
4. **Teste:** ela abre a página no celular, aceita, clica no botão e confere em Relatórios, Tempo real, que a visita e o `generate_lead` apareceram.

## 4. Pixel da Meta

1. **Criar ou achar o pixel:** em business.facebook.com, Gerenciador de Eventos, Conectar fontes de dados, Web. Se ela já anuncia, o pixel provavelmente já existe: use o mesmo. Ela copia o número do pixel (só números) e cola no chat.
2. **Instalar:** o número vai em `CONF.pixel` no script do banner. Nada do código que a Meta mostra para "colar no `<head>`": aquele código carrega antes do aceite. O script do banner faz o mesmo que ele, só que depois do aceite de "anúncios".
3. **Eventos padrão** (os nomes são os da Meta, em inglês, e não mudam):

| Evento | Quando | De onde |
|---|---|---|
| `PageView` | toda página aberta, depois do aceite | `ligarMeta()` |
| `Contact` | clique no botão principal (WhatsApp, telefone, agenda) | clique em `[data-cta]` |
| `Lead` | envio do formulário, quando existe | `submit` do formulário |

   Nada de `Purchase`, `CompleteRegistration` ou valor em dinheiro: a página não vende nem cadastra ninguém, e evento falso ensina o anúncio errado.
4. **Links do WhatsApp com `target="_blank" rel="noopener"`:** no computador, o WhatsApp abre em outra aba e a página continua aberta para o evento sair.
5. **Verificar o domínio** (recomendado, e obrigatório para ela editar o texto dos links dos anúncios): no Gerenciador de Negócios, Configurações do negócio, Segurança da marca, Domínios, Adicionar. Precisa de domínio próprio (`dominio.md`): endereço `.vercel.app` não serve. Escolha o método "Atualização da tag meta": a Meta mostra `<meta name="facebook-domain-verification" content="...">`, ela cola no chat (não é senha), você põe no `<head>` do `index.html`, roda o portão, pede o "pode", publica e ela clica em Verificar. Se a Meta pedir para priorizar eventos do domínio, `Contact` (ou `Lead`, com formulário) fica em primeiro.
6. **Testar no Gerenciador de Eventos:** Gerenciador de Eventos, o pixel, aba **Testar eventos**, digitar o endereço da página e Abrir site. Na página que abrir: aceitar os cookies e clicar no botão do WhatsApp. Na aba de teste devem aparecer `PageView` e `Contact`, com "Navegador" como origem. Depois ela recusa (em Preferências de cookies) e recarrega: nada novo pode aparecer. Se ela usar o Chrome no computador, a extensão Meta Pixel Helper mostra o mesmo.

## 5. Vercel Web Analytics (medição sem cookies)

Conta visitas e páginas sem cookie e sem guardar o IP, então não pede banner. Funciona no plano gratuito, com limite mensal de eventos; eventos personalizados (contar cliques no botão) são do plano pago, então o clique continua contado pela mensagem pronta do WhatsApp.

1. Ela liga no painel da Vercel: o projeto, aba **Analytics**, **Enable**.
2. Você acrescenta no fim do `<body>`: `<script defer src="/_vercel/insights/script.js"></script>`, e a frase da Vercel Web Analytics na política (`componentes.md`, seção 6).
3. Publica de novo. Os números aparecem na aba Analytics do projeto.

## 6. API de Conversões da Meta (quando faz sentido)

O pixel perde parte dos eventos (bloqueador de anúncio, navegador que corta cookie). A API de Conversões manda o mesmo evento pelo servidor, e a Meta junta os dois pelo nome do evento e pelo id (`eventID` no pixel, `event_id` no servidor, o mesmo valor, que o script do banner já gera) e descarta a cópia em até 48 horas.

**Faz sentido quando:** ela roda anúncio de conversão (objetivo "Leads" ou "Engajamento" com conversa) todo mês, e o Gerenciador de Eventos mostra o pixel com eventos mas recomenda a API de Conversões. **Não faz sentido** para quem só impulsiona post ou não anuncia: é mais uma peça para manter. Com dúvida, comece só com o pixel.

Como a página só tem o clique (nenhum e-mail ou telefone do visitante), a API manda IP, navegador e os cookies `_fbp` e `_fbc`. A qualidade de correspondência fica média; ainda assim recupera eventos que o pixel perde.

**A peça:** uma função da Vercel em `landing/api/meta-evento.js`, publicada junto com a página. O navegador só chama a função depois do aceite de "anúncios" (o script do banner, com `capi: true`).

```js
// Recebe do navegador o evento que o pixel acabou de mandar (mesmo event_id) e repassa à API de Conversões.
// Só roda depois do aceite de "anúncios". O token fica na Vercel, na variável META_CAPI_TOKEN; nunca aqui.
const VERSAO = "v25.0"; // a versão da Graph API que a documentação da Meta mostrar; cada uma vale dois anos
const EVENTOS = new Set(["Contact", "Lead"]);

module.exports = async (req, res) => {
  if (req.method !== "POST") return res.status(405).end();
  const origem = req.headers.origin || "";
  if (origem && new URL(origem).host !== req.headers.host) return res.status(403).end();
  let corpo = req.body || {};
  if (typeof corpo === "string") { try { corpo = JSON.parse(corpo); } catch { corpo = {}; } }
  const { evento, id, url } = corpo;
  if (!EVENTOS.has(evento) || !id || !process.env.META_PIXEL_ID || !process.env.META_CAPI_TOKEN) return res.status(400).end();
  const cookies = Object.fromEntries((req.headers.cookie || "").split(";").map((c) => c.trim().split("=")).filter((c) => c[0]));
  const dados = {
    data: [{
      event_name: evento, event_time: Math.floor(Date.now() / 1000), event_id: String(id).slice(0, 64),
      action_source: "website", event_source_url: String(url || "").slice(0, 500),
      user_data: { client_ip_address: String(req.headers["x-forwarded-for"] || "").split(",")[0].trim(),
                   client_user_agent: req.headers["user-agent"], fbp: cookies._fbp, fbc: cookies._fbc },
    }],
  };
  if (process.env.META_TEST_CODE) dados.test_event_code = process.env.META_TEST_CODE;
  const r = await fetch(`https://graph.facebook.com/${VERSAO}/${process.env.META_PIXEL_ID}/events?access_token=${process.env.META_CAPI_TOKEN}`,
    { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(dados) });
  return res.status(r.ok ? 204 : 502).end();
};
```

**O passo a passo dela** (você explica, ela faz no navegador):

1. Gerenciador de Eventos, o pixel, **Configurações**, seção API de Conversões, **Gerar token de acesso**. Ela copia o token e **não cola no chat**.
2. No painel da Vercel: o projeto, **Settings**, **Environment Variables**. Ela cria `META_CAPI_TOKEN` (o token) e `META_PIXEL_ID` (o número do pixel), no ambiente Production.
3. Você grava `api/meta-evento.js`, troca `capi: false` por `capi: true` no script do banner, roda o portão (ele falha se achar um token em qualquer arquivo da pasta), pede o "pode" e publica, com a função entre os arquivos.
4. **Teste:** na aba Testar eventos, ela copia o código de teste (`TEST...`), cria na Vercel a variável `META_TEST_CODE` com ele, e você publica de novo. Ela abre a página, aceita e clica no botão: o `Contact` aparece duas vezes, uma do navegador e uma do servidor, marcadas como desduplicadas. Depois ela apaga a `META_TEST_CODE` e você publica de novo.
5. Se o token vazar (foi colado no chat, num e-mail, num arquivo), ela gera outro no mesmo lugar e troca na Vercel.

## 7. O que entra no `direcao.md`

Uma linha `Rastreamento:` com o que foi ligado e por quê ("nenhum, a mensagem pronta conta os contatos", ou "GA4 G-... e pixel ..., porque anuncia no Instagram"), e, com pixel, se a API de Conversões ficou ligada.
