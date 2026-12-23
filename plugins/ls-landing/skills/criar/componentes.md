# Componentes

Peças que toda landing tem, prontas no que importa: estrutura, acessibilidade, conformidade e comportamento. O visual (cor, tamanho, forma) vem do perfil e da direção de arte: adapte o CSS, não mude o comportamento nem os atributos.

Arquivos que a página publica, todos dentro de `<cofre>/landing/`:

| Arquivo | O que é |
|---|---|
| `index.html` | a página, com o CSS em `<style>` e o pouco de JavaScript em `<script>` no fim |
| `privacidade.html` | a política de privacidade, com o mesmo CSS base |
| `favicon.svg` | o ícone da aba, a inicial dela nas cores dela |
| `apple-touch-icon.png` | 180x180, para quem salva a página no celular |
| `og.png` (ou `og.jpg`) | 1200x630, a imagem da prévia no WhatsApp e no LinkedIn |
| `robots.txt` e `sitemap.xml` | para o Google achar as duas páginas |
| `img/` | as fotos reais, já otimizadas |

Fica no cofre e não vai na publicação: `direcao.md`, `publicacao.md`, `inventario.md`, `perfis/`, `antes/` e `previa/`.

## 1. Cabeça da página

```html
<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Embalagem sob medida para indústria | Marina Exemplo</title>
  <meta name="description" content="Caixa de papelão ondulado sob medida para indústria de SC e PR: visita técnica, amostra na sua linha e entrega programada por semana.">
  <link rel="canonical" href="https://<projeto>.vercel.app/">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="pt_BR">
  <meta property="og:site_name" content="Marina Exemplo">
  <meta property="og:title" content="Embalagem sob medida para a sua carga chegar inteira">
  <meta property="og:description" content="Visita técnica, amostra na sua linha e entrega programada por semana.">
  <meta property="og:url" content="https://<projeto>.vercel.app/">
  <meta property="og:image" content="https://<projeto>.vercel.app/og.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Marina Exemplo, embalagem sob medida para indústria">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#1b2a3a">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700&family=Open+Sans:wght@400;600&display=swap">
  <script type="application/ld+json">
  {"@context": "https://schema.org", "@type": "ProfessionalService", "name": "Marina Exemplo, Embalagens Exemplo",
   "url": "https://<projeto>.vercel.app/", "description": "Embalagem de papelão ondulado sob medida para indústria.",
   "areaServed": ["Santa Catarina", "Paraná"], "email": "comercial@exemplo.com",
   "address": {"@type": "PostalAddress", "addressLocality": "Joinville", "addressRegion": "SC", "addressCountry": "BR"}}
  </script>
  <style>/* CSS da página */</style>
</head>
```

- `<title>` de 15 a 65 caracteres e `description` de 70 a 160, com a oferta e a região, nas palavras dela.
- Schema.org: `ProfessionalService` ou `Organization` quando o responsável é a empresa (com `taxID` só se ela deu o CNPJ), `Person` com `jobTitle` e `worksFor` quando é ela. Nunca CPF. Só dado que ela deu.
- O endereço `https://<projeto>.vercel.app` entra em seis lugares: canonical, `og:url`, `og:image`, schema.org, `robots.txt` e `sitemap.xml`. Use o nome do projeto que ela escolher no passo de publicar; se a Vercel der outro endereço, troque nos seis.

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
    <p><strong>Embalagens Exemplo Ltda.</strong><br>CNPJ <span>[preencher: CNPJ]</span><br>Joinville, SC</p>
    <p>Responsável pela página: Marina Exemplo, executiva comercial.<br>
       <a href="mailto:comercial@exemplo.com">comercial@exemplo.com</a></p>
    <p><a href="privacidade.html">Política de privacidade</a></p>
  </div>
</footer>
```

- Empresa como responsável: razão social, CNPJ, cidade e contato. Ela como responsável: nome profissional, atividade, cidade e contato. Nunca CPF nem endereço residencial.
- O contato é link de verdade (`mailto:`, `https://wa.me/...` ou `tel:`).
- Com rastreamento: link "Preferências de cookies" com `data-cookies-preferencias`.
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

Sem Google Analytics, pixel ou parecido, não existe banner. Com rastreamento, nada carrega antes do aceite, recusar tem o mesmo peso que aceitar, e a escolha pode ser mudada pelo rodapé.

```html
<div class="cookies" data-cookies role="region" aria-label="Aviso de cookies" hidden>
  <p>Posso usar o Google Analytics para contar visitas e saber quais partes da página são lidas? Ele só liga se você aceitar. <a href="privacidade.html#cookies">Saiba mais</a>.</p>
  <div class="cookies__botoes">
    <button type="button" class="cookies__botao" data-cookies-recusar>Recusar</button>
    <button type="button" class="cookies__botao" data-cookies-aceitar>Aceitar</button>
  </div>
</div>
<script>
(() => {
  const ID = "<ID do Google Analytics>", CHAVE = "consentimento-cookies";
  const b = document.querySelector("[data-cookies]");
  if (!b) return;
  function ligar() {
    const s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + ID;
    document.head.append(s);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { dataLayer.push(arguments); };
    gtag("js", new Date());
    gtag("config", ID);
  }
  const escolha = localStorage.getItem(CHAVE);
  if (escolha === "aceito") ligar(); else if (!escolha) b.hidden = false;
  b.querySelector("[data-cookies-aceitar]").addEventListener("click", () => { localStorage.setItem(CHAVE, "aceito"); b.hidden = true; ligar(); });
  b.querySelector("[data-cookies-recusar]").addEventListener("click", () => { localStorage.setItem(CHAVE, "recusado"); b.hidden = true; });
  document.querySelectorAll("[data-cookies-preferencias]").forEach((a) => a.addEventListener("click", (e) => {
    e.preventDefault();
    localStorage.removeItem(CHAVE);
    document.cookie.split(";").map((c) => c.split("=")[0].trim()).filter((n) => n.startsWith("_ga"))
      .forEach((n) => { document.cookie = `${n}=; Max-Age=0; path=/; domain=${location.hostname}`; document.cookie = `${n}=; Max-Age=0; path=/`; });
    location.reload();
  }));
})();
</script>
```

- Os dois botões têm a mesma classe, o mesmo tamanho e a mesma cor. Nada de "Aceitar" grande e "Recusar" em link cinza.
- Nenhuma caixa vem marcada; fechar o banner sem escolher não vale como aceite.
- O banner fica no rodapé da tela, sem cobrir o botão principal da abertura no celular.

## 6. Política de privacidade (`privacidade.html`)

Mesmo CSS base, mesmo nav (só com "Voltar para a página" e o botão principal), `lang="pt-BR"`, title e description próprios. Texto curto, em português simples, gerado com os dados que ela deu. O que ela não deu fica `[preencher: ...]`.

```html
<main id="conteudo" class="grade politica">
  <h1>Política de privacidade</h1>
  <p>Atualizada em <time datetime="AAAA-MM-DD">DD de mês de AAAA</time>.</p>

  <h2>Quem cuida dos dados</h2>
  <p><RESPONSÁVEL: razão social e CNPJ, ou nome profissional e atividade>, de <cidade>, é quem decide sobre os dados tratados nesta página (controlador, na LGPD, Lei 13.709/2018). Contato para qualquer assunto de privacidade: <a href="mailto:...">...</a>.</p>

  <h2>Que dados esta página trata e para quê</h2>
  <ul>
    <li><strong>Visita:</strong> a Vercel, que hospeda a página, registra dados técnicos de acesso (endereço IP, navegador, data e hora) para manter a página no ar e segura. Finalidade: segurança e funcionamento. Base legal: legítimo interesse.</li>
    <li><strong>Fontes:</strong> as letras da página vêm do Google Fonts; para entregar a fonte, o Google recebe o endereço IP do seu navegador.</li>
    <li><strong>Contato:</strong> ao clicar em <nome do botão>, você vai para <WhatsApp, a agenda ou o formulário>, que tem a própria política. Esta página não guarda o que você escreve lá.</li>
    <!-- só com formulário -->
    <li><strong>Formulário:</strong> nome e empresa, usados só para responder o seu contato pelo WhatsApp. Base legal: o seu consentimento, que você pode retirar a qualquer momento pelo contato acima.</li>
  </ul>

  <h2 id="cookies">Cookies</h2>
  <p>Esta página não usa cookies de rastreamento nem de publicidade.</p>
  <!-- com rastreamento, troque pelo parágrafo abaixo -->
  <p>Com o seu aceite, usamos o Google Analytics para contar visitas e entender quais partes da página são lidas. Ele só é carregado depois do aceite. Você pode recusar no aviso ou mudar a escolha em "Preferências de cookies", no rodapé, e a página continua funcionando igual.</p>

  <h2>Com quem os dados são compartilhados</h2>
  <p>Com a Vercel (hospedagem) e o Google (fontes<, e Analytics se você aceitar>), que podem processar dados fora do Brasil, com as garantias previstas na LGPD. Ninguém compra nem recebe lista de contatos desta página.</p>

  <h2>Por quanto tempo</h2>
  <p>Os registros técnicos ficam pelo tempo que a Vercel define para segurança. As conversas de contato ficam enquanto houver relação comercial ou até você pedir para apagar.</p>

  <h2>Seus direitos</h2>
  <p>Você pode pedir a confirmação de que tratamos dados seus, o acesso, a correção, a anonimização, a portabilidade, a eliminação, a informação sobre com quem compartilhamos e a revogação do consentimento (art. 18 da LGPD). É só escrever para o contato acima. Se não for atendido, pode reclamar na Autoridade Nacional de Proteção de Dados (ANPD).</p>

  <p><a href="./">Voltar para a página</a></p>
</main>
```

## 7. Ícone, prévia e arquivos para o Google

`favicon.svg`, com a inicial e as cores da marca:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#1b2a3a"/><text x="32" y="44" text-anchor="middle" font-family="Arial, sans-serif" font-weight="700" font-size="36" fill="#ffffff">M</text></svg>
```

`og.png` e `apple-touch-icon.png`: monte `landing/previa/og.html` (1200x630, a promessa em letra grande, o nome dela, a marca, a foto ou a ilustração da página) e `landing/previa/icone.html` (180x180, a mesma inicial do favicon) e capture:

```bash
uv run --no-project <pasta da skill>/portao.py --capturar "<cofre>/landing/previa/og.html" "<cofre>/landing/og.png" 1200x630
uv run --no-project <pasta da skill>/portao.py --capturar "<cofre>/landing/previa/icone.html" "<cofre>/landing/apple-touch-icon.png" 180x180
```

Se o `og.png` passar de 300 KB (acontece com foto), capture como `og.jpg` e troque o endereço no `og:image`.

`robots.txt`:

```text
User-agent: *
Allow: /
Sitemap: https://<projeto>.vercel.app/sitemap.xml
```

`sitemap.xml`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://<projeto>.vercel.app/</loc><lastmod>AAAA-MM-DD</lastmod></url>
  <url><loc>https://<projeto>.vercel.app/privacidade.html</loc><lastmod>AAAA-MM-DD</lastmod></url>
</urlset>
```

## 8. Foto real

Toda foto passa pelo portão antes de entrar: ele redimensiona, regrava em WebP e tira os dados escondidos do arquivo (inclusive a localização do GPS), usando só o navegador que já está no computador.

```bash
uv run --no-project <pasta da skill>/portao.py --foto "<foto original>" "<cofre>/landing/img/<nome>.webp" 1600
```

Use 1600 para a foto da abertura e 900 para as outras. Foto do iPhone em HEIC: peça para ela exportar como JPEG antes (no Mac, abrir na Pré-Visualização e exportar). Pessoa que não é ela na foto só entra com autorização dessa pessoa; cliente só com autorização do cliente.
