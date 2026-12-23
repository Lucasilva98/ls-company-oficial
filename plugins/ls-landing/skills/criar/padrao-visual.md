# Padrão visual

O padrão de qualidade da landing. Vale para todos os perfis; o arquivo do perfil escolhido diz como cada regra aparece. Leia inteiro antes da direção de arte e de novo antes de construir.

## O que deixava as páginas amadoras

Medido nas páginas de teste feitas com a 0.2.0 (diagnóstico em `docs/landing-0.3.0-diagnostico.md` no repositório do plugin):

- **Sem nav e sem caminho.** O topo era uma linha com o nome; quem rolava perdia o botão e não sabia o que vinha.
- **Meia página vazia.** Seções com o texto numa coluna estreita à esquerda e nada do lado direito do computador. Não era respiro, era grid não usado.
- **Título gigante, todo o resto pequeno.** Títulos de 70 px e texto de apoio de 15 px, sem os degraus do meio. Hierarquia com dois níveis só.
- **Nenhuma imagem.** Nem foto dela, nem do produto, nem do lugar onde ela trabalha. A página parecia um documento.
- **Seções iguais.** Título, lista, título, lista. Mesmo ritmo do começo ao fim.
- **Rodapé de rascunho.** Nome e e-mail sem link, sem política de privacidade, sem CNPJ, sem prévia com imagem no WhatsApp.

E medido na 0.4.0 (`docs/landing-0.4.0-analise-360.md`), numa página que passou no portão da 0.3.0 sem nenhuma falha:

- **Cara de modelo pronto.** Montserrat pesada em todo título, todos os blocos com o mesmo raio e o mesmo fundo claro, ilustração de banco vetorial (casinha, sol redondo, árvore). Bem feito e igual a mil outras.
- **Gráfico e mapa inventados.** Barras de "conta de luz" e de "geração do ano" sem dado nenhum, e um mapa com as cidades fora do lugar. Parece prova e não é.
- **Título de seis linhas** na abertura do computador, com um buraco entre ele e o botão.

E na 0.5.0 (`docs/landing-0.5.0-design.md`), olhando a página da 0.4.0 ao lado das melhores do mercado (`referencias.md`):

- **Um molde só.** Estilo tirado de um catálogo e os exemplos da seção 8 copiados como layout: faixa escura com a lista de dores, três passos em três colunas, perguntas com o título à esquerda. Nove de dez seções eram texto em colunas, sem imagem.
- **Letra sem papel.** Título correto e nenhum momento em que a letra fosse o desenho.
- **Ninguém dentro da página.** Sem foto, sem rosto, sem mãos, sem obra.
- **O botão perdia para os enfeites.** Desfocada, a primeira tela mostrava o bloco escuro e o calendário laranja antes do botão.

Cada regra abaixo responde a um desses pontos. A direção de arte (conceito, eixos, composições, foto, prova, chamada e movimento) está no `direcao-de-arte.md`.

## 1. Direção de arte antes do código

Nada de HTML antes de `landing/direcao.md` ter estas partes, escritas a partir da marca e da direção escolhida (`direcao-de-arte.md`, seção 10, diz o que vem antes delas: conceito, matéria-prima, os sete eixos e a régua):

1. **Direção e porquê:** a direção escolhida, o conceito, a base técnica (um perfil do `perfis.md`) e a frase que liga tudo ao negócio dela.
2. **Paleta com papéis:** cada cor do `tokens.json` com o papel (fundo, texto, botão, texto do botão, cartão) e os tons derivados que vão ser usados (no máximo quatro), cada um em hex, com o contraste medido de cada par de texto. Nenhum matiz novo.
3. **Par de fontes e escala:** as fontes do `tokens.json` (título e texto) e a escala em px no celular e no computador (veja a seção 2).
4. **Espaçamento:** a escala de espaço derivada da escala do `tokens.json` (veja a seção 3).
5. **Grid:** colunas, largura máxima, calha e margem no celular e no computador.
6. **Imagem:** cada foto real (qual, de onde veio, quem autorizou, tamanho em px, corte, ponto de interesse, tratamento e legenda) ou, sem foto, o que ocupa o lugar dela (`direcao-de-arte.md`, seção 6).
7. **O elemento memorável e os wireframes:** a única coisa ousada da página, e um esboço em ASCII de cada seção em 390 px e em 1440 px.
8. **Seções e composições:** as seções do esqueleto do `secoes.md` que entram, a composição de cada uma (repertório do `direcao-de-arte.md`, seção 5) e por quê, sem duas seguidas iguais.
9. **Busca e medição:** a linha `Palavra-chave: <termo>` (veja `seo.md`) e a linha `Rastreamento: <o que liga e por quê>` (veja `rastreamento.md`).

Depois, a **revisão contra o genérico**: releia o plano e pergunte, parte por parte, se uma página de outro vendedor de outro ramo sairia igual. O que sairia igual, troque por algo que só cabe no negócio dela, e anote no `direcao.md` o que mudou e por quê.

## 2. Tipografia

- **O par é o da marca:** fonte de título e fonte de texto do `tokens.json` (ou o par novo que ela escolheu no passo 4, já gravado na marca), gravadas dentro da página pelo `portao.py --fontes`, só os pesos usados (no máximo três por família), com `font-display: swap`. Sem internet para baixar, Google Fonts com `display=swap` e `preconnect`. Se as duas forem a mesma, a página usa uma família só e cria contraste com peso e tamanho. Nunca uma terceira fonte.
- **Reserva do sistema** parecida com a da marca: `ui-sans-serif, system-ui, sans-serif` para sans, `ui-serif, Georgia, serif` para serifa.
- **Escala com degraus**, em `clamp()` para crescer do celular ao computador. Um ponto de partida que o perfil ajusta:

| Papel | Celular | Computador | Entrelinha |
|---|---|---|---|
| Título da abertura (h1) | 38 a 44 px | 64 a 88 px | 1,0 a 1,1 |
| Título de seção (h2) | 28 a 32 px | 40 a 52 px | 1,1 a 1,15 |
| Título de item (h3) | 20 a 22 px | 22 a 26 px | 1,25 |
| Linha de apoio | 19 a 20 px | 22 a 24 px | 1,45 |
| Texto | 17 px | 18 px | 1,55 a 1,7 |
| Texto pequeno (rodapé, legenda) | 15 px | 15 px | 1,5 |

- O h1 tem pelo menos 2,8 vezes o tamanho do texto no computador, e a linha de apoio fica entre os dois: é o degrau que faltava.
- **A escala muda com o papel da letra** (`direcao-de-arte.md`, seção 3). A tabela acima é a da letra humana e da técnica. Letra **editorial**: h1 de 72 a 112 px no computador, de peso leve ou médio. Letra **monumental**: h1 de 112 a 168 px no computador e de 48 a 64 px no celular, entrelinha de 0,9 a 1,0, frase curta (até oito palavras) e `font-size` com `clamp()` que nunca estoura a tela do celular. Nas duas, a chamada final repete o tamanho do h1 ou chega perto.
- Linha de até 70 caracteres (`max-width: 65ch` no texto). Títulos quebram em pontos de sentido (`text-wrap: balance` nos títulos, `text-wrap: pretty` no texto).
- Nada de uma palavra do título em outra cor ou itálico, nada de rótulo em maiúsculas espaçadas em cima de cada título, nada de "01 / 02 / 03" fora do método.

### As fontes de sempre e o par certo

Montserrat, Poppins, Open Sans, Roboto, Lato, Raleway, Nunito, Inter, Arial e Helvetica são as fontes que aparecem em quase toda página pronta. Com elas, a página pode ficar correta, mas dificilmente fica com cara própria. Se o `tokens.json` dela tem uma dessas no título:

1. No passo 4, cada prévia de perfil sai com **um par desta tabela**, e uma das prévias sai com as fontes dela, para ela comparar.
2. Se ela escolher um par novo, diga em uma frase que isso muda a marca e, com o "pode" dela, grave o par no `marca/tokens.json` e uma linha datada no `marca/identidade-visual.md` ("AAAA-MM-DD: fonte trocada de X para Y, escolhida na landing"). Marca e página continuam iguais.
3. Se ela preferir as fontes dela, siga com elas: o perfil, a escala e o espaçamento fazem o resto.

Todas são do Google Fonts, gratuitas para uso comercial (licença OFL), com acentos do português, e vão para a página pelo `--fontes`:

| Perfil | Título | Texto | Por quê |
|---|---|---|---|
| Minimalism | Hanken Grotesk 600 | Hanken Grotesk 400 | uma família, calma, desenho limpo sem ser a de sempre |
| Minimalism | Manrope 700 | Source Sans 3 400 | geométrica leve com texto muito legível |
| Swiss Design | Archivo 700 a 800 | Archivo 400 | grotesca firme, larguras variáveis para título compacto |
| Swiss Design | Schibsted Grotesk 700 | Schibsted Grotesk 400 | de jornal, precisa, ótima em número |
| Editorial Design | Newsreader 600 | Public Sans 400 | serifa de revista com tamanho óptico, texto neutro |
| Editorial Design | Fraunces 600 | Commissioner 400 | serifa com personalidade, para voz de opinião |
| Luxury Typography | Cormorant 500 | Jost 400 | contraste fino no título, texto geométrico discreto |
| Luxury Typography | Bodoni Moda 500 | Jost 400 | alto contraste clássico, só em tamanho grande |
| Bento Grid | Bricolage Grotesque 700 | Figtree 400 | título com caráter, texto amigável |
| Dark Mode UI | Sora 600 | IBM Plex Sans 400 | técnico sem frieza, lê bem em fundo escuro |
| Glassmorphism | Urbanist 600 | Figtree 400 | arredondada, leve, de produto digital |
| Neo-Brutalism | Archivo Black 400 | Work Sans 400 | bloco pesado com texto simples |

### O par pelo papel da letra

Na direção de arte, o par se escolhe pelo papel que a letra tem na página (`direcao-de-arte.md`, seção 3), não pelo nome do perfil. Os da tabela acima valem, e estes somam, todos conferidos com o `--fontes`:

| Papel da letra | Título | Texto | Quando |
|---|---|---|---|
| Monumental | Big Shoulders Display 800 | Familjen Grotesk 400 | condensada e firme, fica bonita enorme: obra, oficina, indústria, energia |
| Monumental | Archivo Black 400 ou Bricolage Grotesque 800 | Work Sans 400 ou Figtree 400 | pesada e com caráter, para frase curta |
| Editorial | Instrument Serif 400 | Instrument Sans 400 | serifa fina de alto contraste, elegante em tamanho grande: saúde, estética, arquitetura |
| Editorial | Gloock 400 | Hanken Grotesk 400 | serifa forte e séria: advocacia, consultoria, finanças |
| Editorial | Newsreader 500 ou Fraunces 500 | Public Sans 400 ou Commissioner 400 | revista, voz de opinião |
| Humana | Young Serif 400 | Instrument Sans 400 | serifa quente e redonda: comida, cuidado, família |
| Humana | Hanken Grotesk 500 ou Manrope 600 | a mesma, 400 | calma, aberta, muito ar |
| Técnica | Archivo 700 ou Schibsted Grotesk 700 | a mesma, 400 | ficha, número, medida, prazo |

Serifa fina de título (Instrument Serif, Bodoni Moda, Cormorant) só a partir de 40 px: menor que isso, as hastes finas somem no celular.

### Acabamento da letra

- Título grande em sans pesada: `letter-spacing` de -0,01 a -0,03 em; texto corrido: 0. Serifa de título: 0 ou -0,01 em.
- `font-variant-numeric: tabular-nums` em número de ficha, prazo e preço; `font-synthesis: none` (nada de negrito falso: carregue o peso).
- `text-wrap: balance` nos títulos e `text-wrap: pretty` no texto; `hyphens: manual`.
- h1 de no máximo três linhas no computador e cinco no celular. Mais que isso: encurte a frase ou diminua o tamanho.

## 3. Espaçamento e ritmo

- A escala do `tokens.json` (por exemplo 4, 8, 16, 32) vira a base; os degraus maiores são múltiplos dela: 48, 64, 96, 128, 160. Todo espaço da página sai dessa lista, em variáveis CSS (`--e1` a `--e9`).
- Respiro entre seções: 96 a 160 px no computador, 64 a 96 px no celular (o perfil diz quanto). Dentro da seção: título para texto 16 a 24 px, bloco para bloco 32 a 64 px.
- **Ritmo:** duas seções seguidas não repetem o mesmo layout. Alterne densa e aberta, texto à esquerda e à direita, fundo base e tom alternativo.

## 4. Grid

- Computador: 12 colunas, largura máxima de 1120 a 1240 px, calha de 24 a 32 px, margem lateral de 48 a 64 px. Celular: margem de 20 a 24 px, uma coluna.
- Toda seção usa a largura do grid. Texto em 6 a 7 colunas é bom; o resto da linha recebe a imagem, a lateral, a ficha, a citação ou o bloco seguinte. Metade da tela vazia não é respiro.
- Container único: `.grade { width: min(100% - 2*var(--margem), var(--largura)); margin-inline: auto; }`, e `display: grid; grid-template-columns: repeat(12, 1fr)` onde a seção precisa de colunas.

## 5. Imagem

- **Foto real primeiro:** dela trabalhando, do produto, da fábrica, da obra, da equipe (com autorização de quem aparece). Peça no passo da entrevista. Nunca banco de imagens genérico (aperto de mão, pessoa sorrindo para o notebook), nunca pessoa ou cliente gerado por IA, nunca logo de cliente sem autorização.
- **Peça a foto certa.** Quem diz "não tenho foto boa" quase sempre tem o celular. Mande a lista, em uma mensagem: (1) ela trabalhando, de lado para uma janela, sem flash; (2) o trabalho pronto (a obra, o produto, a instalação), de dia; (3) a equipe ou o lugar, se ela quiser. Na horizontal e na vertical, sem filtro. Foto escura ou tremida não entra: é melhor nenhuma.
- **Sem foto, nesta ordem de preferência:**
  1. **A tipografia é a imagem:** a promessa grande, com o corte e o peso do perfil, e um único elemento da marca. É a saída mais elegante e a que menos envelhece.
  2. **O objeto do trabalho, em HTML e CSS:** algo que existe no dia a dia dela, montado com o texto real: a ficha da visita técnica com os itens que ela confere, o cronograma dos três passos, a mensagem pronta do WhatsApp como balão de conversa, o cartão do registro profissional. Só texto e dado reais; nada de número inventado para enfeitar.
  3. **Desenho geométrico da marca:** formas tiradas do vocabulário do negócio (a inclinação de um telhado, a dobra de uma caixa, a linha de uma rota), abstratas, em duas ou três cores da marca, com uma textura leve de grão se o perfil pedir. Nada de cena com casinha, sol redondo, árvore e pessoinha: é o desenho de banco vetorial que todo mundo reconhece.
- **Gráfico, mapa e número só com dado real.** Gráfico de barras "ilustrativo", conta de luz com valores de exemplo e mapa desenhado com as cidades fora do lugar parecem prova e não são: não entram. Se for um esquema que explica (a sobra do verão virando crédito no inverno), ele não tem eixo, número nem escala, e a legenda diz que é um esquema.
- **Ícones:** SVG de linha desenhados no mesmo traço da ilustração, em grade de 24 px, com `aria-hidden="true"` quando o texto ao lado já diz tudo. Nunca emoji.
- **Otimização:** largura máxima de 1600 px na abertura e 900 px nas outras, até 200 KB cada. No Mac: `sips -Z 1600 -s format jpeg -s formatOptions 78 "<foto>" --out "<cofre>/landing/img/<nome>.jpg"`. No Windows, o PowerShell redimensiona com `System.Drawing` (veja `componentes.md`). Sempre `width`, `height`, `alt`, `decoding="async"`; `loading="lazy"` em toda imagem fora da primeira tela e `fetchpriority="high"` na da abertura.

## 6. Proibido

- Emoji como ícone ou enfeite.
- Degradê genérico: roxo para azul, malha colorida, texto em degradê, faixa de degradê atrás da abertura. Degradê só com tons da marca e com função (um brilho atrás do produto, no perfil que pede).
- Cartões iguais em fila só para encher: três ou mais caixas do mesmo tamanho, com ícone, título e duas linhas. Se o conteúdo tem peso igual, é lista; se tem peso diferente, os blocos têm tamanhos diferentes.
- Texto de enchimento: "soluções inovadoras", "somos referência", "excelência", "parceria de sucesso", "lorem ipsum", frase que não veio dela ou do cofre.
- Tudo centralizado em cima de um degradê, sombra cinza igual em tudo, o mesmo raio em todo elemento sem pensar na hierarquia.
- Modo claro e escuro com botão de troca. A página tem um tema, o da marca. Um segundo tema só entra se a marca definir as duas paletas e as duas passarem no contraste.
- **As marcas de página gerada** (o portão avisa das que dá para medir): rótulo pequeno em maiúsculas espaçadas em cima de cada título; seta no fim do botão ou do link (→); informações separadas por ponto no meio (A · B · C); todos os títulos centralizados; a página inteira em cartões com o mesmo raio e a mesma sombra; ícone dentro de círculo colorido em fila; fundo creme com serifa e detalhe terracota quando a marca não pediu isso; a bolinha verde do WhatsApp pulando no canto.
- Pop-up, contador regressivo, "só hoje", "últimas vagas" e qualquer urgência que não é verdade.

## 7. Microinterações

Discretas, só em resposta à ação, e todas dentro de `@media (prefers-reduced-motion: no-preference)`:

- Botão: cor escurece ou clareia 6% a 10% em 120 a 160 ms; no clique, desce 1 px.
- Link: sublinhado que engrossa ou muda de cor.
- Nav: ganha fundo e linha ao rolar, em 200 ms.
- Pergunta frequente: o ícone gira 45 ou 180 graus ao abrir.
- Menu móvel: o painel desce em 200 ms.
- Um único momento na abertura, se o perfil pedir (a promessa entra em 400 a 600 ms, a forma da marca se desenha, a foto aparece). Só CSS, nada de biblioteca. Nada de cada seção subindo ao rolar.
- **Um** efeito ligado à rolagem, se tiver sentido: a linha que liga os passos do método se desenha enquanto o cliente rola. Só em elemento decorativo (linha, forma, fundo), nunca no texto, e só onde o navegador suporta:

```css
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) {
    .passos__linha { transform-origin: left; animation: desenhar linear both; animation-timeline: view(); animation-range: entry 10% cover 45%; }
    @keyframes desenhar { from { transform: scaleX(0); } to { transform: scaleX(1); } }
  }
}
```

Sem JavaScript, tudo aparece: nenhum conteúdo começa com `opacity: 0` esperando um script ou uma rolagem.

## 8. Peças técnicas (não são layout)

Os exemplos mostram a mecânica: variáveis, estrutura do HTML, acessibilidade, a numeração que só aparece em sequência, a pergunta que abre e fecha. **Não são o desenho das seções.** A composição de cada seção vem do `direcao.md` e do repertório do `direcao-de-arte.md`, seção 5; montar a página com estes exemplos como estão é exatamente o molde que deixava as páginas iguais. As classes são sugestão.

### Variáveis no topo do CSS

```css
:root {
  /* do tokens.json */
  --fundo: #ffffff; --texto: #1b2a3a; --botao: #0f6e5c; --texto-botao: #ffffff; --cartao: #eef4f2;
  /* tons derivados, cada um com o contraste anotado no direcao.md */
  --texto-2: color-mix(in srgb, var(--texto) 78%, var(--fundo)); /* 7,9:1 sobre o fundo */
  --fundo-2: color-mix(in srgb, var(--texto) 5%, var(--fundo));
  --fio: color-mix(in srgb, var(--texto) 14%, transparent);
  /* tipografia */
  --f-titulo: "Montserrat", ui-sans-serif, system-ui, sans-serif;
  --f-texto: "Open Sans", ui-sans-serif, system-ui, sans-serif;
  --t-h1: clamp(2.5rem, 1.6rem + 4vw, 5rem);
  --t-h2: clamp(1.85rem, 1.4rem + 2vw, 3.1rem);
  --t-apoio: clamp(1.2rem, 1.1rem + 0.5vw, 1.45rem);
  --t-texto: clamp(1.0625rem, 1rem + 0.2vw, 1.125rem);
  /* espaço, da escala do tokens.json */
  --e1: 4px; --e2: 8px; --e3: 16px; --e4: 32px; --e5: 48px; --e6: 64px; --e7: 96px; --e8: 128px;
  --raio: 12px; --largura: 1200px; --margem: clamp(20px, 5vw, 64px); --altura-nav: 72px;
}
html { scroll-padding-top: calc(var(--altura-nav) + var(--e3)); }
@media (prefers-reduced-motion: no-preference) { html { scroll-behavior: smooth; } }
body { margin: 0; background: var(--fundo); color: var(--texto); font: 400 var(--t-texto)/1.6 var(--f-texto); }
.grade { width: min(100% - 2 * var(--margem), var(--largura)); margin-inline: auto; }
:focus-visible { outline: 2px solid var(--botao); outline-offset: 3px; border-radius: 2px; }
```

### Abertura com foto, assimétrica

```html
<section class="abertura" aria-labelledby="titulo">
  <div class="grade abertura__grade">
    <div class="abertura__texto">
      <h1 id="titulo">Embalagem sob medida para a sua carga chegar inteira e ocupar menos caminhão.</h1>
      <p class="apoio">Antes de falar de preço, eu quero ver a sua expedição.</p>
      <div class="acoes">
        <a class="botao" data-cta="principal" href="https://wa.me/<número>">Chamar no WhatsApp</a>
        <a class="link" href="#como">Ver como eu trabalho</a>
      </div>
    </div>
    <figure class="abertura__foto">
      <img src="img/expedicao.jpg" width="1200" height="1500" alt="Marina conferindo caixas paletizadas na expedição de um cliente" fetchpriority="high" decoding="async">
    </figure>
  </div>
</section>
```

```css
.abertura { padding-block: calc(var(--altura-nav) + var(--e6)) var(--e7); }
.abertura__grade { display: grid; gap: var(--e5); }
.abertura h1 { font: 700 var(--t-h1)/1.05 var(--f-titulo); letter-spacing: -0.02em; margin: 0; text-wrap: balance; max-width: 16ch; }
.apoio { font-size: var(--t-apoio); color: var(--texto-2); margin: var(--e4) 0 0; max-width: 40ch; }
.acoes { display: flex; flex-wrap: wrap; gap: var(--e3) var(--e4); align-items: center; margin-top: var(--e5); }
.abertura__foto { margin: 0; }
.abertura__foto img { width: 100%; height: auto; border-radius: var(--raio); aspect-ratio: 4 / 5; object-fit: cover; }
@media (min-width: 960px) {
  .abertura__grade { grid-template-columns: repeat(12, 1fr); align-items: end; }
  .abertura__texto { grid-column: 1 / span 7; }
  .abertura__foto { grid-column: 9 / span 4; }
}
```

O que importa aqui: a linha de apoio é o degrau do meio; o botão aparece na primeira tela do celular porque a foto vem depois do texto no HTML; a foto tem `width`, `height`, `alt` e `fetchpriority`. A posição de cada coisa no grid é da direção.

### Problema do cliente, sem cartões

```html
<section id="problema" class="problema" aria-labelledby="problema-t">
  <div class="grade problema__grade">
    <h2 id="problema-t">Onde a sua carga quebra hoje</h2>
    <ul class="dores">
      <li><strong>Produto chegando avariado no cliente final.</strong> Vira devolução, reclamação e frete de reposição.</li>
      <li><strong>Caixa de catálogo, grande demais.</strong> Sobra espaço dentro da caixa e você paga frete de ar.</li>
      <li><strong>Fornecedor que atrasa.</strong> E a linha de expedição para.</li>
    </ul>
  </div>
</section>
```

```css
.dores { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--e4); }
.dores li { padding-top: var(--e3); border-top: 1px solid var(--fio); max-width: 52ch; }
.dores strong { display: block; font: 600 1.25rem/1.3 var(--f-titulo); margin-bottom: var(--e2); }
```

Lista sem cartão: o fio e o negrito agrupam. O fundo e a posição da lista vêm da direção (o fundo escuro não é obrigatório).

### Método em três passos (é sequência, então tem número)

```html
<section id="como" aria-labelledby="como-t">
  <div class="grade">
    <h2 id="como-t">Como eu trabalho</h2>
    <ol class="passos">
      <li><h3>Visita técnica na sua expedição</h3><p>Olho como a carga sai hoje, onde quebra e quanto espaço sobra no caminhão.</p></li>
      <li><h3>Projeto e amostra</h3><p>A engenharia desenha a embalagem e mandamos amostra para teste na sua linha.</p></li>
      <li><h3>Fornecimento programado</h3><p>Lote mínimo baixo, entrega por semana e estoque de segurança na fábrica.</p></li>
    </ol>
  </div>
</section>
```

```css
.passos { list-style: none; counter-reset: passo; margin: var(--e6) 0 0; padding: 0; display: grid; gap: var(--e5); }
.passos li { counter-increment: passo; display: grid; grid-template-columns: 3.5rem 1fr; column-gap: var(--e3); }
.passos li::before { content: counter(passo); grid-row: span 2; font: 700 2.25rem/1 var(--f-titulo); color: var(--botao); }
.passos h3 { font: 600 1.375rem/1.25 var(--f-titulo); margin: 0 0 var(--e2); }
.passos p { margin: 0; color: var(--texto-2); max-width: 40ch; }
/* Passos lado a lado, empilhados com o número enorme ou com o título fixo ao lado: a direção decide. */
```

### Perguntas frequentes

```html
<section id="perguntas" aria-labelledby="perguntas-t">
  <div class="grade perguntas__grade">
    <h2 id="perguntas-t">Perguntas que eu sempre ouço</h2>
    <div class="perguntas">
      <details>
        <summary>Já tenho fornecedor.</summary>
        <p>Não peço para trocar tudo. Peço para testar um item, o que mais volta quebrado.</p>
      </details>
    </div>
  </div>
</section>
```

```css
.perguntas details { border-bottom: 1px solid var(--fio); }
.perguntas summary { cursor: pointer; list-style: none; display: flex; justify-content: space-between; gap: var(--e3);
  padding: var(--e4) 0; min-height: 44px; font: 600 1.2rem/1.35 var(--f-titulo); }
.perguntas summary::-webkit-details-marker { display: none; }
.perguntas summary::after { content: "+"; font-size: 1.5rem; line-height: 1; color: var(--botao); }
.perguntas details[open] summary::after { transform: rotate(45deg); }
@media (prefers-reduced-motion: no-preference) { .perguntas summary::after { transition: transform 160ms ease; } }
.perguntas p { margin: 0 0 var(--e4); max-width: 60ch; color: var(--texto-2); }
/* A posição do título e das perguntas no grid vem da direção. */
```

### Botão

```css
.botao { display: inline-flex; align-items: center; gap: var(--e2); min-height: 52px; padding: 0 var(--e4);
  background: var(--botao); color: var(--texto-botao); border-radius: var(--raio); font: 600 1.0625rem/1 var(--f-titulo); text-decoration: none; }
.botao:hover { background: color-mix(in srgb, var(--botao) 88%, #000); }
.botao:active { transform: translateY(1px); }
@media (prefers-reduced-motion: no-preference) { .botao { transition: background-color 140ms ease, transform 80ms ease; } }
```
