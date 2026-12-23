# Componentes

Peças que toda landing tem, prontas no que importa: estrutura, acessibilidade, conformidade e comportamento. O visual (cor, tamanho, forma) vem do perfil e da direção de arte: adapte o CSS, não mude o comportamento nem os atributos.

Arquivos que a página publica, todos dentro de `<cofre>/landing/`:

| Arquivo | O que é |
|---|---|
| `index.html` | a página, com o CSS em `<style>` e o pouco de JavaScript em `<script>` no fim |
| `privacidade.html` | a política de privacidade, com o mesmo CSS base |
| `termos.html` | os termos de uso: quem responde, uso do conteúdo, links e foro |
| `404.html` | a página de erro, com a marca e o botão principal |
| `favicon.svg` | o ícone da aba, a inicial dela nas cores dela |
| `apple-touch-icon.png` | 180x180, para quem salva a página no celular |
| `og.png`, `og-privacidade.png`, `og-termos.png`, `og-404.png` | 1200x630, a imagem da prévia de cada página no WhatsApp, no LinkedIn e no Facebook: uma por página, cada uma com o título daquela página (`og-<página>.png` para qualquer outra página; `.jpg` quando passa de 300 KB) |
| `robots.txt` e `sitemap.xml` | para o Google achar as páginas |
| `vercel.json` | cabeçalhos de segurança e cache das fontes e imagens |
| `fonts/` | as fontes da marca em woff2, gravadas pelo `portao.py --fontes` |
| `img/` | as fotos reais, já otimizadas |
| `api/meta-evento.js` | só com a API de Conversões da Meta (`rastreamento.md`) |

Fica no cofre e não vai na publicação: `direcao.md`, `publicacao.md`, `inventario.md`, `perfis/`, `antes/` e `previa/`.

## 1. Cabeça da página

```html
<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Energia solar em Chapecó e região | Solar Exemplo</title>
  <meta name="description" content="Projeto, homologação na Celesc e instalação de energia solar para casa, comércio e aviário no oeste de SC. Comece mandando a sua conta de luz.">
  <link rel="canonical" href="https://<projeto>.vercel.app/">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="pt_BR">
  <meta property="og:site_name" content="Solar Exemplo">
  <meta property="og:title" content="Energia solar instalada por quem é daqui">
  <meta property="og:description" content="Visita, projeto, homologação e instalação em um ou dois dias, no oeste de SC.">
  <meta property="og:url" content="https://<projeto>.vercel.app/">
  <meta property="og:image" content="https://<projeto>.vercel.app/og.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Solar Exemplo, energia solar em Chapecó">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#1f2a24">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="apple-touch-icon.png">
  <link rel="preload" href="fonts/<arquivo da fonte do título>.woff2" as="font" type="font/woff2" crossorigin>
  <script type="application/ld+json">{ ... veja abaixo ... }</script>
  <style>/* @font-face que o portao.py --fontes imprimiu, depois o CSS da página */</style>
</head>
```

- `<title>` de 15 a 65 caracteres e `description` de 70 a 160, com a palavra-chave do `direcao.md` (veja `seo.md`), nas palavras dela.
- Fontes: dentro da página, pelo `portao.py --fontes` (seção 10). O `<link rel="preload">` vai só para a fonte do título, no peso do h1, subconjunto `latin`. Se não deu para baixar as fontes, use o Google Fonts com `display=swap` e `preconnect`, e a política diz que o Google recebe o IP do visitante.
- O endereço `https://<projeto>.vercel.app` entra em seis lugares: canonical, `og:url`, `og:image`, schema.org, `robots.txt` e `sitemap.xml`, **em todas as páginas** (a principal, a política, os termos, a 404 e qualquer outra). Com domínio próprio (`dominio.md`), o domínio entra nos mesmos seis, em todas as páginas.

### A prévia de cada página

Quem manda o link da política, dos termos ou de um endereço errado no WhatsApp vê a prévia daquela página, não a da principal. Por isso **toda página tem a prévia própria**: `og:title`, `og:description`, `og:url`, `og:image` (1200x630, endereço completo, imagem só dela), `og:image:width` e `og:image:height`, `og:image:alt` e `twitter:card`, além de `og:type`, `og:locale` e `og:site_name`, iguais aos da principal. O portão confere cada `.html` da pasta e barra a publicação se faltar imagem, se o tamanho estiver errado, se o endereço não for completo ou se duas páginas usarem a mesma imagem (ou o mesmo título).

`privacidade.html` (`termos.html` é igual, com `termos.html` e `og-termos.png`):

```html
  <title>Política de privacidade | Solar Exemplo</title>
  <meta name="description" content="Como a página da Solar Exemplo trata os seus dados: o que é registrado, para quê, por quanto tempo e os seus direitos na LGPD.">
  <link rel="canonical" href="https://<projeto>.vercel.app/privacidade.html">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="pt_BR">
  <meta property="og:site_name" content="Solar Exemplo">
  <meta property="og:title" content="Política de privacidade da Solar Exemplo">
  <meta property="og:description" content="O que a página registra, para quê e como pedir os seus dados.">
  <meta property="og:url" content="https://<projeto>.vercel.app/privacidade.html">
  <meta property="og:image" content="https://<projeto>.vercel.app/og-privacidade.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Política de privacidade da Solar Exemplo, energia solar em Chapecó">
  <meta name="twitter:card" content="summary_large_image">
```

`404.html`, a página de erro, é diferente em três pontos, porque a Vercel a mostra em **qualquer endereço errado**:

```html
  <title>Página não encontrada | Solar Exemplo</title>
  <meta name="description" content="Este endereço não existe na página da Solar Exemplo. A página principal continua no ar.">
  <meta name="robots" content="noindex">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="pt_BR">
  <meta property="og:site_name" content="Solar Exemplo">
  <meta property="og:title" content="Esta página não existe mais">
  <meta property="og:description" content="O endereço está errado, mas a Solar Exemplo continua aqui. Volte para a página principal.">
  <meta property="og:image" content="https://<projeto>.vercel.app/og-404.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Página não encontrada, Solar Exemplo">
  <meta name="twitter:card" content="summary_large_image">
```

- **`noindex`:** a página de erro não aparece no Google. As outras páginas nunca levam `noindex`.
- **Sem `canonical`:** o canonical diz ao Google qual é o endereço certo de uma página; na 404 o endereço é o que a pessoa errou, e um canonical para a principal faria o Google ler o erro como cópia dela.
- **Sem `og:url`:** o WhatsApp, o LinkedIn e o Facebook trocam o link pelo `og:url`. Na 404, quem mandou um endereço errado veria a prévia da principal e não perceberia o erro; sem ele, a prévia mostra que a página não existe.
- A `og-404.png` é própria, com a frase da 404 na voz dela, e a 404 fica fora do `sitemap.xml`.

### schema.org, em `@graph`

Uma empresa local (atende numa cidade ou região) usa o subtipo de `LocalBusiness` mais perto do ramo dela (lista em `seo.md`). Um B2B sem atendimento local usa `ProfessionalService` ou `Organization`. Ela como pessoa, sem empresa, usa `Person`. Só dado que ela deu; nunca CPF.

```html
<script type="application/ld+json">
{"@context": "https://schema.org", "@graph": [
  {"@type": "Electrician", "@id": "https://<projeto>.vercel.app/#empresa",
   "name": "Solar Exemplo", "legalName": "Solar Exemplo Energia Ltda",
   "url": "https://<projeto>.vercel.app/", "image": "https://<projeto>.vercel.app/og.png", "logo": "https://<projeto>.vercel.app/apple-touch-icon.png",
   "description": "Projeto, homologação e instalação de energia solar para casa, comércio e aviário no oeste de SC.",
   "telephone": "+55<DDD e número>", "email": "contato@exemplo.com",
   "address": {"@type": "PostalAddress", "streetAddress": "<rua e número comercial>", "addressLocality": "Chapecó",
               "addressRegion": "SC", "postalCode": "<CEP>", "addressCountry": "BR"},
   "areaServed": [{"@type": "City", "name": "Chapecó"}, {"@type": "City", "name": "Xaxim"}],
   "openingHoursSpecification": [
     {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "opens": "08:00", "closes": "18:00"},
     {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "08:00", "closes": "12:00"}],
   "sameAs": ["<link do perfil no Google>", "<link do Instagram>"]},
  {"@type": "WebSite", "@id": "https://<projeto>.vercel.app/#site", "url": "https://<projeto>.vercel.app/",
   "name": "Solar Exemplo", "inLanguage": "pt-BR", "publisher": {"@id": "https://<projeto>.vercel.app/#empresa"}},
  {"@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": "E em dia nublado?", "acceptedAnswer": {"@type": "Answer", "text": "<a resposta dela, igual à da página>"}}]}
]}
</script>
```

- `address` só com endereço comercial que ela autorizou. Quem atende em casa ou só na rua fica sem `address` e com `areaServed`.
- `telephone` no formato `+55` com DDD. `taxID` só se ela deu o CNPJ.
- **Nada de `aggregateRating` nem `review`** com as avaliações do Google dela: o Google não aceita a empresa marcando as próprias avaliações. A nota aparece no texto da página, com o link para o perfil.
- O `FAQPage` repete as perguntas da página, palavra por palavra. Não prometa a ela estrela ou destaque no Google por isso: serve para o Google e os assistentes de IA entenderem a página.

## 2. Nav superior

Fixo no topo, com fundo ao rolar, logo, âncoras e o botão principal. No celular, um botão abre o menu: `aria-expanded`, foco preso dentro dele, Esc fecha e devolve o foco ao botão. Sem JavaScript, os links aparecem em linha e a página funciona.

```html
<body>
<a class="pular" href="#conteudo">Pular para o conteúdo</a>
<header class="nav" data-nav>
  <div class="grade nav__grade">
    <a class="nav__marca" href="#topo">Marina Exemplo</a>
    <button class="nav__botao" type="button" aria-expanded="false" aria-controls="menu">
      <span class="nav__icone" aria-hidden="true"></span><span class="nav__rotulo">Menu</span>
    </button>
    <nav id="menu" class="nav__menu" aria-label="Seções da página">
      <ul>
        <li><a href="#problema">O problema</a></li>
        <li><a href="#como">Como funciona</a></li>
        <li><a href="#sobre">Quem sou</a></li>
        <li><a href="#perguntas">Perguntas</a></li>
      </ul>
      <a class="botao botao--nav" data-cta="principal" href="https://wa.me/<número>">Chamar no WhatsApp</a>
    </nav>
  </div>
</header>
<main id="conteudo" tabindex="-1">
  <section id="topo" class="abertura">...</section>
```

```css
.pular { position: absolute; left: var(--e3); top: var(--e3); transform: translateY(-200%); z-index: 100;
  background: var(--texto); color: var(--fundo); padding: var(--e2) var(--e3); border-radius: var(--raio); }
.pular:focus { transform: none; }
.nav { position: sticky; top: 0; z-index: 50; background: var(--fundo); border-bottom: 1px solid transparent; }
.nav--rolou { background: color-mix(in srgb, var(--fundo) 94%, transparent); border-bottom-color: var(--fio); }
/* O desfoque fica num pseudo-elemento: no próprio nav, backdrop-filter (como transform e filter) prende o
   painel fixo do menu móvel dentro da barra, e os links vazam por cima da página. */
.nav--rolou::before { content: ""; position: absolute; inset: 0; z-index: -1;
  -webkit-backdrop-filter: blur(10px); backdrop-filter: blur(10px); }
@media (prefers-reduced-motion: no-preference) { .nav { transition: background-color 200ms ease, border-color 200ms ease; } }
.nav__grade { display: flex; align-items: center; gap: var(--e4); min-height: var(--altura-nav); flex-wrap: wrap; }
.nav__marca { font: 700 1.125rem/1 var(--f-titulo); color: var(--texto); text-decoration: none; margin-right: auto; padding-block: var(--e3); }
.nav__menu { display: flex; flex-wrap: wrap; align-items: center; gap: var(--e3) var(--e4); }
.nav__menu ul { display: flex; flex-wrap: wrap; gap: var(--e1) var(--e4); list-style: none; margin: 0; padding: 0; }
.nav__menu ul a { display: inline-block; padding: var(--e2) 0; min-height: 44px; line-height: 28px; color: var(--texto); text-decoration: none; }
.nav__menu ul a:hover { text-decoration: underline; text-underline-offset: 6px; }
.nav__botao { display: none; }
/* com JavaScript e tela pequena: menu recolhido atrás do botão */
@media (max-width: 959px) {
  .js .nav__botao { display: inline-flex; align-items: center; gap: var(--e2); min-height: 44px; min-width: 44px;
    padding: 0 var(--e3); background: transparent; color: var(--texto); border: 1px solid var(--fio); border-radius: var(--raio); font: inherit; }
  .js .nav__menu { display: none; }
  .js .nav__menu.aberto { display: flex; flex-direction: column; align-items: stretch; position: fixed; inset: var(--altura-nav) 0 0 0;
    background: var(--fundo); padding: var(--e5) var(--margem); overflow-y: auto; gap: var(--e4); }
  .js .nav__menu.aberto ul { flex-direction: column; gap: 0; }
  .js .nav__menu.aberto ul a { display: block; padding: var(--e3) 0; font-size: 1.25rem; border-bottom: 1px solid var(--fio); }
  .menu-aberto { overflow: hidden; }
}
.nav__icone, .nav__icone::before, .nav__icone::after { display: block; width: 18px; height: 2px; background: currentColor; position: relative; }
.nav__icone::before, .nav__icone::after { content: ""; position: absolute; left: 0; }
.nav__icone::before { top: -6px; } .nav__icone::after { top: 6px; }
[aria-expanded="true"] .nav__icone { background: transparent; }
[aria-expanded="true"] .nav__icone::before { top: 0; transform: rotate(45deg); }
[aria-expanded="true"] .nav__icone::after { top: 0; transform: rotate(-45deg); }
```

```html
<script>
document.documentElement.classList.add("js");
(() => {
  const nav = document.querySelector("[data-nav]");
  if (!nav) return;
  const botao = nav.querySelector(".nav__botao");
  const menu = document.getElementById(botao.getAttribute("aria-controls"));
  const largo = matchMedia("(min-width: 960px)");
  const rolou = () => nav.classList.toggle("nav--rolou", scrollY > 8);
  addEventListener("scroll", rolou, { passive: true });
  rolou();
  const focaveis = () => [botao, ...menu.querySelectorAll("a[href], button")];
  const aberto = () => botao.getAttribute("aria-expanded") === "true";
  function abrir(sim) {
    botao.setAttribute("aria-expanded", String(sim));
    menu.classList.toggle("aberto", sim);
    document.body.classList.toggle("menu-aberto", sim);
    if (sim) menu.querySelector("a").focus();
  }
  botao.addEventListener("click", () => abrir(!aberto()));
  menu.addEventListener("click", (e) => { if (e.target.closest("a") && aberto()) abrir(false); });
  document.addEventListener("keydown", (e) => {
    if (!aberto()) return;
    if (e.key === "Escape") { abrir(false); botao.focus(); return; }
    if (e.key !== "Tab") return;
    const f = focaveis();
    const i = f.indexOf(document.activeElement);
    if (e.shiftKey && i <= 0) { e.preventDefault(); f[f.length - 1].focus(); }
    else if (!e.shiftKey && (i === -1 || i === f.length - 1)) { e.preventDefault(); f[0].focus(); }
  });
  largo.addEventListener("change", () => { if (aberto()) abrir(false); });
})();
</script>
```

- Nunca ponha `transform`, `filter` ou `backdrop-filter` no `.nav` nem no `.nav__grade`: eles prendem o painel `position: fixed` do menu dentro da barra. Desfoque, só no `::before`.
- Âncoras só para seções da própria página, com rótulos curtos que dizem o que tem lá. Nenhum link para fora no nav além do botão principal.
- A rolagem suave fica no CSS, dentro de `prefers-reduced-motion: no-preference`, e a altura do nav é compensada por `scroll-padding-top` no `html` (ver `padrao-visual.md`).
- Perfil com o nav sobre a foto da abertura (Luxury Typography, às vezes Dark Mode UI): troque `position: sticky` por `fixed`, comece transparente e dê à abertura `padding-top` com a altura do nav. O fundo ao rolar continua obrigatório.
- No celular, se o botão principal não couber ao lado do botão do menu, ele fica dentro do menu; a abertura já mostra o mesmo botão na primeira tela.

## 3. Rodapé

```html
<footer class="rodape">
  <div class="grade rodape__grade">
    <p><strong>Solar Exemplo Energia Ltda.</strong><br>CNPJ <span>[preencher: CNPJ]</span><br>
       <a href="<link do perfil no Google ou do mapa>">Rua Exemplo, 100, sala 2, Centro, Chapecó, SC</a></p>
    <p>Atendimento de segunda a sexta, das 8h às 18h, e sábado, das 8h às 12h.<br>
       <a href="https://wa.me/<número>">WhatsApp comercial</a><br><a href="mailto:contato@exemplo.com">contato@exemplo.com</a></p>
    <p>Responsável técnica: Eng. Ana Exemplo, CREA-SC <span>[preencher: registro]</span></p>
    <ul class="rodape__links">
      <li><a href="privacidade.html">Política de privacidade</a></li>
      <li><a href="termos.html">Termos de uso</a></li>
      <li><a href="#" data-cookies-preferencias>Preferências de cookies</a></li>
      <li><a href="<link do Instagram>">Instagram da Solar Exemplo</a></li>
    </ul>
  </div>
</footer>
```

- Empresa como responsável: razão social, CNPJ, cidade e contato; endereço comercial se ela atende no local ou quer aparecer no Google da cidade. Ela como responsável: nome profissional, atividade, cidade e contato. Nunca CPF nem endereço residencial.
- **Nome, endereço e telefone escritos igual** no rodapé, no schema.org e no perfil dela no Google (o Google confere essa coincidência na busca local).
- Atividade regulamentada: o nome e o número do registro do responsável (CREA, CAU, CRECI, CRM, CRO, OAB, CRC; tabela em `conformidade.md`).
- O contato é link de verdade (`mailto:`, `https://wa.me/...` ou `tel:`), no mesmo lugar em todas as páginas (`index`, `privacidade`, `termos`, `404`).
- "Preferências de cookies" só existe com rastreamento. Redes sociais entram como texto que diz o destino ("Instagram da Solar Exemplo"), nunca só o ícone.
- Dado que ela não deu fica como `[preencher: ...]`. O portão aceita na prévia e bloqueia na publicação.

## 4. Formulário com consentimento (só se ela quiser)

A página não guarda dado de ninguém. O formulário monta a mensagem e abre o WhatsApp dela, ou envia para o serviço de formulário que ela já usa. Peça só o que precisa para responder: o WhatsApp do visitante não entra, porque a mensagem já sai do WhatsApp dele.

```html
<form class="contato" data-whatsapp="<número com DDI e DDD>" aria-labelledby="contato-t">
  <h2 id="contato-t">Quer que eu veja a sua manhã?</h2>
  <div class="campo">
    <label for="nome">Seu nome</label>
    <input id="nome" name="nome" autocomplete="name" required>
  </div>
  <div class="campo">
    <label for="empresa">Distribuidora</label>
    <input id="empresa" name="empresa" autocomplete="organization" required>
  </div>
  <div class="consentimento">
    <input type="checkbox" id="aceite" name="aceite" required>
    <label for="aceite">Concordo que o Diego Exemplo use meu nome e o da minha empresa só para responder este contato pelo WhatsApp. Nada vai para lista de e-mail nem para outra empresa.</label>
  </div>
  <p class="consentimento__mais">Como os dados são tratados: <a href="privacidade.html">política de privacidade</a>.</p>
  <button class="botao" type="submit">Mandar pelo WhatsApp</button>
  <noscript><p>Sem JavaScript, fale direto: <a href="https://wa.me/<número>">abrir o WhatsApp</a>.</p></noscript>
</form>
<script>
document.querySelectorAll("form[data-whatsapp]").forEach((f) => f.addEventListener("submit", (e) => {
  e.preventDefault();
  if (!f.reportValidity()) return;
  const d = new FormData(f);
  const texto = `Olá! Sou ${d.get("nome")}, da ${d.get("empresa")}. Vi a sua página e quero conversar.`;
  location.href = `https://wa.me/${f.dataset.whatsapp}?text=${encodeURIComponent(texto)}`;
}));
</script>
```

```css
.campo { display: grid; gap: var(--e2); margin-bottom: var(--e4); }
.campo label { font-weight: 600; }
.campo input { min-height: 48px; padding: 0 var(--e3); font: inherit; color: var(--texto); background: var(--fundo);
  border: 1.5px solid color-mix(in srgb, var(--texto) 55%, var(--fundo)); border-radius: var(--raio); }
.consentimento { display: grid; grid-template-columns: 24px 1fr; gap: var(--e3); align-items: start; }
.consentimento input { width: 24px; height: 24px; margin: 2px 0 0; accent-color: var(--botao); }
```

- Rótulo visível em cada campo (placeholder não é rótulo), borda com 3:1 contra o fundo, erro dito pelo navegador.
- A caixa de consentimento vem desmarcada, é obrigatória, e o texto diz quem usa, para quê e o que não acontece com o dado.
- Formulário de serviço (Google Forms, RD Station): prefira o link para o formulário dela. Se o envio for daqui, o mesmo consentimento entra, e a política cita o serviço.

## 5. Banner de cookies (só se houver rastreamento)

Sem Google Analytics, pixel ou parecido, não existe banner. Com rastreamento, segue o guia de cookies da ANPD: nada carrega antes do aceite, recusar tem o mesmo peso que aceitar e fica na primeira tela do aviso, cada finalidade (medição, anúncios) se escolhe separada, nenhuma caixa vem marcada, a escolha fica registrada com data e pode ser mudada pelo rodapé a qualquer hora. Como instalar cada rastreador, os eventos de conversão e o teste no Gerenciador de Eventos estão em `rastreamento.md`.

```html
<div class="cookies" data-cookies role="region" aria-label="Aviso de cookies" hidden>
  <div class="grade cookies__grade">
    <p class="cookies__texto">Posso usar cookies para contar as visitas (Google Analytics) e para medir os anúncios no Instagram e no Facebook (pixel da Meta)? Nada disso liga sem o seu aceite, e a página funciona igual se você recusar. <a href="privacidade.html#cookies">Ler a política de cookies</a>.</p>
    <fieldset class="cookies__escolha" data-cookies-painel hidden>
      <legend>Escolha o que pode ligar</legend>
      <label><input type="checkbox" data-categoria="medicao"> Medição de visitas (Google Analytics)</label>
      <label><input type="checkbox" data-categoria="publicidade"> Medição de anúncios (pixel da Meta)</label>
    </fieldset>
    <div class="cookies__botoes">
      <button type="button" class="cookies__botao" data-cookies-recusar>Recusar</button>
      <button type="button" class="cookies__botao" data-cookies-escolher aria-expanded="false">Escolher</button>
      <button type="button" class="cookies__botao" data-cookies-aceitar>Aceitar</button>
    </div>
  </div>
</div>
```

Só entram as categorias que a página usa: sem pixel, a caixa "anúncios" e a menção à Meta saem do texto.

```css
.cookies { position: fixed; inset: auto 0 0 0; z-index: 60; background: var(--fundo); color: var(--texto);
  border-top: 1px solid var(--fio); padding: var(--e3) 0 calc(var(--e3) + env(safe-area-inset-bottom)); }
.cookies__grade { display: grid; gap: var(--e3); }
.cookies__texto { margin: 0; max-width: 70ch; font-size: 0.9375rem; }
.cookies__escolha { border: 0; margin: 0; padding: 0; display: grid; gap: var(--e2); }
/* O display: grid passa por cima do hidden: sem esta linha, as caixas aparecem antes de ela clicar em Escolher. */
.cookies [hidden] { display: none; }
.cookies__escolha label { display: flex; gap: var(--e2); align-items: center; min-height: 44px; }
.cookies__escolha input { width: 22px; height: 22px; accent-color: var(--botao); }
.cookies__botoes { display: grid; grid-template-columns: repeat(3, 1fr); gap: var(--e2); }
.cookies__botao { min-height: 44px; padding: 0 var(--e3); font: 600 1rem/1 var(--f-texto); color: var(--texto);
  background: var(--fundo); border: 1.5px solid var(--texto); border-radius: var(--raio); cursor: pointer; }
@media (min-width: 960px) { .cookies__grade { grid-template-columns: 1fr auto; align-items: center; }
  .cookies__escolha { grid-column: 1 / -1; grid-row: 2; } .cookies__botoes { grid-template-columns: repeat(3, minmax(120px, auto)); } }
/* O que está com o foco nunca fica embaixo do banner nem da barra do WhatsApp (WCAG 2.4.11): o scroll-padding
   para no meio da página, e o padding do body deixa o rodapé rolar para cima do banner no fim dela. */
html { scroll-padding-bottom: calc(max(var(--cookies, 0px), var(--barra, 0px)) + 16px); }
body { padding-bottom: max(var(--cookies, 0px), var(--barra, 0px)); }
```

```html
<script>
(() => {
  // Troque pelos IDs dela. capi: true só com a função api/meta-evento.js publicada (rastreamento.md).
  const CONF = { versao: 1, ga: "<ID do Google Analytics, G-...>", pixel: "<ID do pixel da Meta>", capi: false };
  const CHAVE = "consentimento-cookies", VALIDADE = 365 * 24 * 3600 * 1000;
  const b = document.querySelector("[data-cookies]");
  if (!b) return;
  const painel = b.querySelector("[data-cookies-painel]");
  const escolher = b.querySelector("[data-cookies-escolher]");
  const caixas = [...b.querySelectorAll("[data-categoria]")];
  const usa = (c) => caixas.some((x) => x.dataset.categoria === c);
  const ligado = { medicao: false, publicidade: false };
  const ler = () => {
    try {
      const e = JSON.parse(localStorage.getItem(CHAVE));
      return e && e.versao === CONF.versao && Date.now() - Date.parse(e.data) < VALIDADE ? e : null;
    } catch { return null; }
  };
  function mostrar(sim) {
    b.hidden = !sim;
    document.documentElement.style.setProperty("--cookies", sim ? b.offsetHeight + "px" : "0px");
    document.dispatchEvent(new Event("cookies:mudou"));
  }
  function ligarGA() {
    if (!CONF.ga || ligado.medicao) return;
    ligado.medicao = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { dataLayer.push(arguments); };
    gtag("consent", "default", { analytics_storage: "granted", ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied" });
    gtag("js", new Date());
    gtag("config", CONF.ga);
    const s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + CONF.ga;
    document.head.append(s);
  }
  function ligarMeta() {
    if (!CONF.pixel || ligado.publicidade) return;
    ligado.publicidade = true;
    const f = window.fbq = function () { f.callMethod ? f.callMethod.apply(f, arguments) : f.queue.push(arguments); };
    if (!window._fbq) window._fbq = f;
    f.push = f; f.loaded = true; f.version = "2.0"; f.queue = [];
    const s = document.createElement("script");
    s.async = true;
    s.src = "https://connect.facebook.net/pt_BR/fbevents.js";
    document.head.append(s);
    fbq("init", CONF.pixel);
    fbq("track", "PageView");
  }
  function aplicar(e) { if (e.medicao) ligarGA(); if (e.publicidade) ligarMeta(); }
  function apagar() {
    const dominios = ["", location.hostname, "." + location.hostname.split(".").slice(-2).join(".")];
    document.cookie.split(";").map((c) => c.split("=")[0].trim()).filter((n) => /^(_ga|_gid|_gcl|_fbp|_fbc)/.test(n))
      .forEach((n) => dominios.forEach((d) => { document.cookie = `${n}=; Max-Age=0; path=/` + (d ? `; domain=${d}` : ""); }));
  }
  function gravar(medicao, publicidade) {
    const antes = ler();
    const e = { versao: CONF.versao, data: new Date().toISOString(), medicao, publicidade };
    try { localStorage.setItem(CHAVE, JSON.stringify(e)); } catch {}
    painel.hidden = true;
    escolher.setAttribute("aria-expanded", "false");
    escolher.textContent = "Escolher";
    mostrar(false);
    if (antes && ((antes.medicao && !medicao) || (antes.publicidade && !publicidade))) { apagar(); location.reload(); return; }
    aplicar(e);
  }
  b.querySelector("[data-cookies-recusar]").addEventListener("click", () => gravar(false, false));
  b.querySelector("[data-cookies-aceitar]").addEventListener("click", () => gravar(usa("medicao"), usa("publicidade")));
  escolher.addEventListener("click", () => {
    if (painel.hidden) {
      painel.hidden = false;
      escolher.setAttribute("aria-expanded", "true");
      escolher.textContent = "Salvar escolha";
      mostrar(true);
      caixas[0].focus();
      return;
    }
    const marcada = (c) => caixas.some((x) => x.dataset.categoria === c && x.checked);
    gravar(marcada("medicao"), marcada("publicidade"));
  });
  document.querySelectorAll("[data-cookies-preferencias]").forEach((a) => a.addEventListener("click", (ev) => {
    ev.preventDefault();
    const e = ler() || {};
    caixas.forEach((x) => { x.checked = !!e[x.dataset.categoria]; });
    painel.hidden = true;
    escolher.click();
  }));
  // Conversões: o clique no botão principal e o envio do formulário, só para o que ela aceitou.
  const novoId = () => (window.crypto && crypto.randomUUID ? crypto.randomUUID() : Date.now() + "-" + Math.random().toString(16).slice(2));
  function converter(evMeta, evGoogle, metodo) {
    if (ligado.medicao) gtag("event", evGoogle, { method: metodo, transport_type: "beacon" });
    if (ligado.publicidade) {
      const id = novoId();
      fbq("track", evMeta, { content_name: metodo }, { eventID: id });
      if (CONF.capi && navigator.sendBeacon) navigator.sendBeacon("/api/meta-evento", JSON.stringify({ evento: evMeta, id, url: location.href }));
    }
  }
  document.addEventListener("click", (ev) => {
    const a = ev.target.closest("[data-cta]");
    if (!a) return;
    const h = a.getAttribute("href") || "";
    converter("Contact", "generate_lead", h.includes("wa.me") ? "whatsapp" : h.startsWith("tel:") ? "telefone" : "agenda");
  });
  document.addEventListener("submit", (ev) => { if (ev.target.matches("form")) converter("Lead", "generate_lead", "formulario"); });
  const e = ler();
  if (e) aplicar(e); else mostrar(true);
})();
</script>
```

- Os três botões têm a mesma classe, o mesmo tamanho e a mesma cor. Nada de "Aceitar" grande e "Recusar" em link cinza, nada de caixa já marcada, e fechar a página sem escolher não vale como aceite.
- A escolha vale por 12 meses (`VALIDADE`) e volta a ser perguntada se a página passar a usar outro rastreador: aumente `versao`.
- Os cookies estritamente necessários não pedem aceite, mas esta página não tem nenhum: ela não tem login nem carrinho.
- O banner fica no pé da tela, sem cobrir a promessa e o botão da abertura no celular, e empurra o foco do teclado para cima dele (`--cookies` no `scroll-padding-bottom`).
- Nada de Gerenciador de Tags (GTM) para carregar os rastreadores: com ele, qualquer tag nova entra sem passar pelo aceite nem pelo portão.

## 6. Política de privacidade (`privacidade.html`)

Mesmo CSS base, mesmo nav (só com "Voltar para a página" e o botão principal), mesmo rodapé, `lang="pt-BR"`, title e description próprios. Texto curto, em português simples, gerado com os dados que ela deu. O que ela não deu fica `[preencher: ...]`. Cada serviço que a página chama aparece pelo nome.

```html
<main id="conteudo" class="grade politica">
  <h1>Política de privacidade</h1>
  <p>Atualizada em <time datetime="AAAA-MM-DD">DD de mês de AAAA</time>.</p>

  <h2>Quem cuida dos dados</h2>
  <p><RESPONSÁVEL: razão social e CNPJ, ou nome profissional e atividade>, de <cidade>, é quem decide sobre os dados tratados nesta página (controlador, na LGPD, Lei 13.709/2018). Canal para qualquer assunto de privacidade, inclusive os pedidos do titular: <a href="mailto:...">...</a>.</p>

  <h2>Que dados esta página trata e para quê</h2>
  <ul>
    <li><strong>Visita:</strong> a Vercel, que hospeda a página, registra dados técnicos de acesso (endereço IP, navegador, data e hora). Finalidade: manter a página no ar e segura. Base legal: legítimo interesse.</li>
    <li><strong>Contato:</strong> ao clicar em <nome do botão>, você vai para <WhatsApp, a agenda ou o formulário>, que tem a própria política. O que você escrever lá é usado só para responder o seu contato e fazer a proposta. Base legal: procedimentos preliminares de um contrato, a seu pedido.</li>
    <!-- só com formulário -->
    <li><strong>Formulário:</strong> nome e empresa, usados só para responder o seu contato pelo WhatsApp. Base legal: o seu consentimento, que você pode retirar a qualquer momento pelo canal acima.</li>
    <!-- só se as fontes vierem do Google Fonts (sem --fontes) -->
    <li><strong>Fontes:</strong> as letras da página vêm do Google Fonts; para entregar a fonte, o Google recebe o endereço IP do seu navegador.</li>
  </ul>

  <h2 id="cookies">Cookies</h2>
  <p>Esta página não usa cookies de rastreamento nem de publicidade.</p>
  <!-- com rastreamento, troque pelo trecho abaixo, só com os serviços que a página usa -->
  <p>Com o seu aceite, e só com ele, a página liga:</p>
  <table>
    <thead><tr><th scope="col">Serviço</th><th scope="col">Para quê</th><th scope="col">Cookies e duração</th><th scope="col">Quem recebe</th></tr></thead>
    <tbody>
      <tr><td>Google Analytics (medição)</td><td>contar visitas e saber quais partes da página são lidas e quantos clicam no botão</td><td><code>_ga</code> e <code>_ga_&lt;ID&gt;</code>, até 2 anos</td><td>Google</td></tr>
      <tr><td>Pixel da Meta (anúncios)</td><td>medir quem chegou pelos anúncios no Instagram e no Facebook e quantos chamaram no WhatsApp</td><td><code>_fbp</code>, 90 dias, e <code>_fbc</code> quando você vem de um anúncio</td><td>Meta</td></tr>
    </tbody>
  </table>
  <p>Base legal: o seu consentimento. Você pode recusar no aviso, escolher só uma das finalidades ou mudar a escolha em "Preferências de cookies", no rodapé, quando quiser; a página continua funcionando igual. A sua escolha fica guardada no seu navegador por 12 meses.</p>

  <h2>Com quem os dados são compartilhados</h2>
  <p>Com a Vercel (hospedagem)<, o Google (Analytics, se você aceitar) e a Meta (pixel, se você aceitar)>. Esses serviços podem processar dados fora do Brasil, com as garantias previstas na LGPD (art. 33). Ninguém compra nem recebe lista de contatos desta página.</p>

  <h2>Por quanto tempo</h2>
  <p>Os registros técnicos ficam pelo tempo que a Vercel define para segurança. Os cookies, pelo tempo da tabela acima. As conversas de contato ficam enquanto houver relação comercial ou até você pedir para apagar.</p>

  <h2>Segurança</h2>
  <p>A página é servida só por conexão segura (https) e não guarda o que você escreve.</p>

  <h2>Seus direitos</h2>
  <p>Você pode pedir a confirmação de que tratamos dados seus, o acesso, a correção, a anonimização, a portabilidade, a eliminação, a informação sobre com quem compartilhamos e a revogação do consentimento (art. 18 da LGPD). É só escrever para o canal acima; a resposta vem em até 15 dias. Se não for atendido, pode reclamar na Autoridade Nacional de Proteção de Dados (ANPD).</p>

  <h2>Mudanças</h2>
  <p>Se esta política mudar, a data lá em cima muda junto.</p>

  <p><a href="./">Voltar para a página</a></p>
</main>
```

- Empresa pequena (microempresa, MEI ou empresa de pequeno porte) não precisa nomear um encarregado de dados (Resolução CD/ANPD nº 2/2022), mas precisa do canal de contato, que é o do texto. Empresa maior: pergunte o nome do encarregado e ponha no lugar do canal.
- Com o Vercel Web Analytics (medição sem cookies, `rastreamento.md`), acrescente: "A Vercel conta as visitas sem cookies e sem guardar o endereço IP (Vercel Web Analytics). Base legal: legítimo interesse."

## 7. Termos de uso (`termos.html`)

Mesmo CSS, nav e rodapé da política. Curto, sem juridiquês, e nunca contra o Código de Defesa do Consumidor: a informação da página vale como oferta (art. 30), então os termos não dizem que o conteúdo "não vincula".

```html
<main id="conteudo" class="grade politica">
  <h1>Termos de uso</h1>
  <p>Atualizados em <time datetime="AAAA-MM-DD">DD de mês de AAAA</time>.</p>
  <h2>Quem responde por esta página</h2>
  <p><razão social, CNPJ e endereço comercial, ou nome profissional, atividade e cidade>. Contato: <a href="mailto:...">...</a>.</p>
  <h2>Para que serve</h2>
  <p>Esta página apresenta <o serviço dela> e o caminho para falar com a gente. Preço, prazo e condições valem como estão escritos aqui; o que não está aqui é combinado na proposta, por escrito, antes de qualquer contratação.</p>
  <h2>Conteúdo</h2>
  <p>Textos, fotos e marca são de <responsável> ou usados com autorização. Para usar em outro lugar, peça antes.</p>
  <h2>Links para outros sites</h2>
  <p>O WhatsApp, o Instagram e o perfil no Google têm as próprias regras e políticas.</p>
  <h2>Privacidade</h2>
  <p>O que acontece com os seus dados está na <a href="privacidade.html">política de privacidade</a>.</p>
  <h2>Lei e foro</h2>
  <p>Valem as leis do Brasil. Se você é consumidor, pode usar o foro da sua cidade, como garante o Código de Defesa do Consumidor.</p>
  <p><a href="./">Voltar para a página</a></p>
</main>
```

## 8. Ícone, prévia, Google, página de erro e Vercel

`favicon.svg`, com a inicial e as cores da marca:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#1f2a24"/><text x="32" y="44" text-anchor="middle" font-family="Arial, sans-serif" font-weight="700" font-size="36" fill="#ffffff">S</text></svg>
```

`apple-touch-icon.png`: monte `landing/previa/icone.html` (180x180, a mesma inicial do favicon) e capture:

```bash
uv run --no-project <pasta da skill>/portao.py --capturar "<cofre>/landing/previa/icone.html" "<cofre>/landing/apple-touch-icon.png" 180x180
```

**A imagem de prévia de cada página.** Para cada página, monte o desenho em `landing/previa/og/<página>.html`, 1200x630: `index.html`, `privacidade.html`, `termos.html`, `404.html` e um para cada página a mais. Todas na marca dela e na direção do `direcao.md`: as cores do `tokens.json`, o par de fontes (com o `@font-face` da página, apontando `../../fonts/`), o elemento memorável e a mesma composição, como uma família. Muda o que cada página é:

| Página | O que a imagem diz |
|---|---|
| principal (`og.png`) | a promessa em letra grande, o nome dela e a foto ou a imagem da abertura |
| política (`og-privacidade.png`) | "Política de privacidade" e o nome dela, sem foto de pessoa |
| termos (`og-termos.png`) | "Termos de uso" e o nome dela |
| 404 (`og-404.png`) | a frase da 404 na voz dela ("Esta página não existe mais") e o nome dela |

Texto grande (o título com 64 px ou mais), com margem de 64 px em volta: o WhatsApp e o LinkedIn cortam as bordas e mostram a prévia pequena no celular. Contraste AA, como na página. Nada de print da página nem de texto miúdo. Depois capture todas de uma vez:

```bash
uv run --no-project <pasta da skill>/portao.py --og "<cofre>/landing"
```

O `--og` grava `og.png` (principal) e `og-<página>.png` (as outras) na pasta da landing, em JPEG quando o PNG passa de 300 KB (acontece com foto); nesse caso, ele diz para trocar o `og:image` daquela página para o `.jpg`. Ele também grava `landing/previa/compartilhamento.png`, com a prévia de todas as páginas como aparecem numa conversa do WhatsApp. **Olhe essa imagem**: cada prévia se lê no tamanho do celular, e nenhuma repete a outra.

`robots.txt`:

```text
User-agent: *
Allow: /
Sitemap: https://<projeto>.vercel.app/sitemap.xml
```

`sitemap.xml`, com as três páginas (a 404 não entra):

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://<projeto>.vercel.app/</loc><lastmod>AAAA-MM-DD</lastmod></url>
  <url><loc>https://<projeto>.vercel.app/privacidade.html</loc><lastmod>AAAA-MM-DD</lastmod></url>
  <url><loc>https://<projeto>.vercel.app/termos.html</loc><lastmod>AAAA-MM-DD</lastmod></url>
</urlset>
```

`404.html`: mesmo CSS, nav e rodapé, a cabeça da seção 1 (`noindex`, sem `canonical` e sem `og:url`, com a `og-404.png`), um h1 ("Esta página não existe mais"), uma frase na voz dela e dois caminhos: "Voltar para a página principal" e o botão principal. A Vercel mostra esse arquivo sozinha quando alguém erra o endereço.

`vercel.json`, sem mudar nada além disto:

```json
{
  "headers": [
    {"source": "/(.*)", "headers": [
      {"key": "X-Content-Type-Options", "value": "nosniff"},
      {"key": "Referrer-Policy", "value": "strict-origin-when-cross-origin"},
      {"key": "X-Frame-Options", "value": "SAMEORIGIN"},
      {"key": "Permissions-Policy", "value": "camera=(), microphone=(), geolocation=(), payment=()"}
    ]},
    {"source": "/fonts/(.*)", "headers": [{"key": "Cache-Control", "value": "public, max-age=31536000, immutable"}]},
    {"source": "/img/(.*)", "headers": [{"key": "Cache-Control", "value": "public, max-age=2592000"}]}
  ]
}
```

O cache longo das fontes é seguro porque o `--fontes` grava cada arquivo com um nome que muda quando a fonte muda. Nada de Content-Security-Policy aqui: um erro nela apaga o Analytics ou o pixel sem aviso.

## 9. Foto real

Toda foto passa pelo portão antes de entrar: ele redimensiona, regrava em WebP e tira os dados escondidos do arquivo (inclusive a localização do GPS), usando só o navegador que já está no computador.

```bash
uv run --no-project <pasta da skill>/portao.py --foto "<foto original>" "<cofre>/landing/img/<nome>.webp" 1600
uv run --no-project <pasta da skill>/portao.py --foto "<foto original>" "<cofre>/landing/img/<nome>-900.webp" 900
```

A foto da abertura vai nos dois tamanhos, para o celular baixar a menor:

```html
<img src="img/obra-900.webp" srcset="img/obra-900.webp 900w, img/obra.webp 1600w"
     sizes="(min-width: 960px) 45vw, 100vw" width="1600" height="1200"
     alt="Equipe da Solar Exemplo instalando placas no telhado de um mercado em Xaxim" fetchpriority="high" decoding="async">
```

Se a foto original tem menos de 1600 px de largura, o `--foto` não aumenta: grave no tamanho que ela tem e use a foto em meia largura ou menos no computador (`direcao-de-arte.md`, seção 6).

**A foto como peça de design**, com o ponto de interesse e a legenda (o corte do celular muda, então confira o `object-position` na captura de 390 px):

```html
<figure class="foto foto--retrato">
  <img src="img/plaina-900.webp" width="900" height="1125" loading="lazy" decoding="async"
       alt="Mãos do Tiago passando a plaina na borda de uma porta de armário">
  <figcaption>Acabamento de porta de armário, na oficina do Prado.</figcaption>
</figure>
```

```css
.foto { margin: 0; }
.foto img { display: block; width: 100%; height: auto; aspect-ratio: 4 / 5; object-fit: cover; object-position: 60% 40%;
  filter: saturate(0.92) contrast(1.04); }
.foto figcaption { margin-top: var(--e2); font-size: 0.9375rem; color: var(--texto-2); max-width: 40ch; }
```

O `alt` descreve o que a foto mostra para quem não vê; a legenda conta o que é e onde, para quem vê. Não repita um no outro.

As outras fotos, só em 900, com `loading="lazy"`. Foto do iPhone em HEIC: peça para ela exportar como JPEG antes (no Mac, abrir na Pré-Visualização e exportar). Pessoa que não é ela na foto só entra com autorização dessa pessoa; cliente só com autorização do cliente. Como pedir a foto certa está em `padrao-visual.md`, seção 5.

## 10. Fontes dentro da página

As fontes da marca vão junto com a página: abre mais rápido (sem ir ao Google a cada visita) e o IP do visitante não vai para o Google. O portão baixa uma vez, só os subconjuntos do português (`latin` e `latin-ext`), e grava em `landing/fonts/`:

```bash
uv run --no-project <pasta da skill>/portao.py --fontes "<cofre>/landing" "<fonte do título>:<pesos>" "<fonte do texto>:<pesos>"
```

Por exemplo `"Archivo:700,800" "Source Sans 3:400,600"`: só os pesos que a página usa, no máximo três por família. O comando imprime o `@font-face` para colar no começo do `<style>` e a linha do `<link rel="preload">` da fonte do título. Se ele disser que não conseguiu baixar (sem internet, rede da empresa), use o Google Fonts com `display=swap` e acrescente o item "Fontes" na política.

## 11. Barra do WhatsApp no celular

Com o WhatsApp como objetivo, uma barra fixa no pé da tela do celular leva o botão principal depois que a abertura sai da tela, e some na chamada final, no computador e enquanto o aviso de cookies está aberto. Nada de bolinha verde pulando no canto: a barra é da marca, parada, e não cobre conteúdo.

```html
<div class="barra" data-barra hidden>
  <a class="botao botao--barra" data-cta="principal" href="https://wa.me/<número>?text=<mensagem>" target="_blank" rel="noopener">Chamar no WhatsApp</a>
</div>
```

```css
.barra { position: fixed; inset: auto 0 0 0; z-index: 40; background: var(--fundo); border-top: 1px solid var(--fio);
  padding: var(--e2) var(--margem) calc(var(--e2) + env(safe-area-inset-bottom)); }
.botao--barra { width: 100%; justify-content: center; }
/* o padding do body que deixa espaço para a barra está no CSS do banner (seção 5); sem banner, copie a linha de lá */
@media (min-width: 960px) { .barra { display: none; } }
```

```html
<script>
(() => {
  const barra = document.querySelector("[data-barra]");
  const abertura = document.querySelector("#topo [data-cta]");
  const final = document.querySelector("#contato");
  if (!barra || !abertura || !("IntersectionObserver" in window)) return;
  let passou = false, noFinal = false;
  const celular = matchMedia("(max-width: 959px)");
  function atualizar() {
    const cookies = document.querySelector("[data-cookies]:not([hidden])");
    const ver = passou && !noFinal && !cookies && celular.matches;
    barra.hidden = !ver;
    document.documentElement.style.setProperty("--barra", ver ? barra.offsetHeight + "px" : "0px");
  }
  new IntersectionObserver(([e]) => { passou = !e.isIntersecting && e.boundingClientRect.top < 0; atualizar(); }).observe(abertura);
  if (final) new IntersectionObserver(([e]) => { noFinal = e.isIntersecting; atualizar(); }).observe(final);
  celular.addEventListener("change", atualizar);
  document.addEventListener("cookies:mudou", atualizar);
})();
</script>
```

- O link é o mesmo do botão principal (mesmo `href`, mesmo texto, `data-cta="principal"`).
- `--barra` entra no `scroll-padding-bottom` e no `padding-bottom` do `body` (as duas linhas do fim do CSS da seção 5; sem banner, copie as duas): o que tem foco nunca fica embaixo da barra, nem no fim da página.
- Sem JavaScript, a barra não aparece, e a página tem o botão na abertura e na chamada final.

## 12. Mensagem pronta do WhatsApp

O link do botão já leva a primeira frase do visitante, na voz dela, para ele não travar na conversa vazia e para ela saber que o contato veio do site:

```text
https://wa.me/55<DDD><número>?text=Ol%C3%A1%2C%20Rafael!%20Vi%20o%20site%20da%20Solar%20Exemplo%20e%20quero%20mandar%20a%20minha%20conta%20de%20luz.
```

A frase é curta, em primeira pessoa do visitante, com o nome dela e o próximo passo que ela pede (`secoes.md`). Codifique com `encodeURIComponent`. Com anúncio no ar, ela pode ter uma frase diferente para cada campanha, se pedir: é assim que ela sabe de onde veio cada conversa sem rastreamento nenhum.
