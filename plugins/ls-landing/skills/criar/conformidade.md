# Conformidade

O que a página precisa cumprir para ser publicada. O portão (`portao.py`) confere quase tudo; o que ele não mede está marcado aqui como **conferir na captura** ou **conferir no texto**.

## LGPD (Lei 13.709/2018)

- **Responsável identificado.** Rodapé e política dizem quem responde pela página: empresa (razão social, CNPJ, cidade, contato) ou ela (nome profissional, atividade, cidade, contato). Nunca CPF, RG ou endereço de casa.
- **Se ela vende o produto da empresa onde trabalha,** pergunte uma vez se a empresa sabe e autoriza a página com o nome e a marca dela. Sem autorização, a página fala dela como profissional e não usa logo da empresa. **Conferir no texto.**
- **Política de privacidade** em `privacidade.html`, gerada com os dados dela (modelo em `componentes.md`): quem cuida dos dados, que dados e para quê, base legal, cookies, compartilhamento (Vercel, Google Fonts e o que mais a página chamar), prazo, direitos do titular (art. 18) e contato. Link no rodapé e em todo formulário.
- **Formulário só com consentimento explícito:** caixa desmarcada e obrigatória, texto que diz quem usa o dado, para quê e o que não acontece com ele. Só os campos necessários (minimização, art. 6º).
- **A página não guarda dado de visitante.** O formulário abre o WhatsApp dela ou envia para o serviço que ela já usa.
- **Cookies:** sem rastreamento, sem banner (e a política diz que não há cookies de rastreamento). Com rastreamento (Google Analytics, pixel da Meta, Clarity, Hotjar), banner com recusar tão fácil quanto aceitar, nada carregado antes do aceite, escolha que pode ser mudada pelo rodapé.
- **Foto de pessoa** só com autorização de quem aparece; foto sem os dados escondidos do arquivo (o `--foto` do portão tira).

## Acessibilidade (WCAG 2.1 AA)

- **Contraste:** 4,5:1 no texto comum e 3:1 no texto grande (24 px, ou 18,66 px em negrito) e nos componentes (borda de campo, ícone que carrega sentido, contorno de foco). Texto sobre foto ou degradê: **conferir na captura** e anotar o número no `direcao.md`.
- **Texto alternativo:** toda `<img>` com `alt` que diz o que a foto mostra e por que está ali; decorativa com `alt=""`; SVG decorativo com `aria-hidden="true"`; SVG que informa com `role="img"` e `aria-label`.
- **Teclado:** tudo que se clica se alcança com Tab, na ordem da leitura. Primeiro Tab: "Pular para o conteúdo". Foco visível em tudo (`:focus-visible` com contorno de 2 px ou mais, afastado do elemento). Menu móvel com foco preso e Esc.
- **Formulário:** rótulo visível e ligado ao campo (`<label for>`), `autocomplete` certo, erro anunciado (a validação do navegador já anuncia).
- **Idioma:** `lang="pt-BR"` nas duas páginas.
- **Estrutura:** um `<h1>`, títulos em ordem, `<header>`, `<nav>`, `<main>`, `<footer>`, listas como lista, perguntas frequentes com `<details>` e `<summary>`.
- **Menos movimento:** toda animação e a rolagem suave dentro de `@media (prefers-reduced-motion: no-preference)`. Com "menos movimento" ligado no sistema, nada se mexe sozinho.
- **Toque e zoom:** alvos de 44 px ou mais no celular (24 px é o mínimo absoluto), zoom liberado (nada de `user-scalable=no`), texto de 16 px ou mais.
- **Sem JavaScript, a página aparece inteira.** Nenhum conteúdo começa invisível esperando um script.

## Publicidade honesta (Código de Defesa do Consumidor, art. 37, e Código do Conar)

- **Nada inventado:** depoimento, número, cliente, logo, prêmio, selo ou resultado só com prova real que ela forneceu. Sem prova, sai da página. Se ela insistir, recuse numa frase (propaganda enganosa, pode ser denunciada no Procon e no Conar) e ofereça o que existe.
- **Nada de promessa de resultado:** "garantido", "aumente suas vendas em 30%", "o melhor da região" só entram se ela tem como provar e foi ela quem disse. O portão lista as frases suspeitas e os números da página: cada um precisa estar no cofre ou ter vindo dela. **Conferir no texto.**
- **Depoimento real:** com autorização escrita do cliente; primeiro nome, cargo e tipo de empresa, a não ser que o cliente tenha autorizado o nome completo.
- **O que ela não forneceu fica marcado** `[preencher: o que falta]` na prévia, e a página não publica com nenhum "preencher". Conteúdo de venda sem prova não vira "preencher": sai.
- **Preço e condição** só como ela informou, com o que vale (prazo, região, a partir de).
- **Registro profissional** (CRECI, CAU, CRC, CVM, OAB) quando a atividade exige: pergunte e mostre; nunca invente. Advocacia segue o Provimento 205/2021 da OAB: nada de promessa de resultado nem captação de clientela.

## SEO básico

- `<title>` de 15 a 65 caracteres e `description` de 70 a 160, com a oferta e a região.
- Open Graph completo (`og:title`, `og:description`, `og:type` `website`, `og:locale` `pt_BR`, `og:url`, `og:image` 1200x630 com endereço completo, `og:image:alt`) e `twitter:card`.
- `canonical`, `theme-color`, `favicon.svg`, `apple-touch-icon.png`.
- Schema.org da empresa ou da pessoa em JSON-LD, só com dado que ela deu.
- `robots.txt` com a linha do sitemap e `sitemap.xml` com as duas páginas, no mesmo endereço do canonical.

## Desempenho

- Meta: Lighthouse 90 ou mais em Desempenho, Acessibilidade, Boas práticas e SEO, no celular. Se o `lighthouse` não está no computador, o portão mede o equivalente: peso, estabilidade (CLS), tempo do maior bloco (LCP), imagens, fontes e scripts.
- Página inteira até 800 KB no celular (teto de 1.500 KB). Foto da abertura até 200 KB, as outras até 150 KB, em WebP pelo `--foto`.
- Fontes: só as duas da marca, só os pesos usados, `display=swap`, `preconnect`.
- `width` e `height` em toda imagem (a página não pula), `loading="lazy"` fora da primeira tela, `fetchpriority="high"` na foto da abertura.
- Sem biblioteca, sem framework, sem script de fora além do rastreamento aceito.
