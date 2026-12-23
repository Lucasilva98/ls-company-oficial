# Conformidade

O que a página precisa cumprir para ser publicada. O portão (`portao.py`) confere quase tudo; o que ele não mede está marcado aqui como **conferir na captura** ou **conferir no texto**.

## LGPD (Lei 13.709/2018)

- **Responsável identificado.** Rodapé e política dizem quem responde pela página: empresa (razão social, CNPJ, cidade, contato) ou ela (nome profissional, atividade, cidade, contato). Nunca CPF, RG ou endereço de casa.
- **Se ela vende o produto da empresa onde trabalha,** pergunte uma vez se a empresa sabe e autoriza a página com o nome e a marca dela. Sem autorização, a página fala dela como profissional e não usa logo da empresa. **Conferir no texto.**
- **Política de privacidade** em `privacidade.html`, gerada com os dados dela (modelo em `componentes.md`): quem cuida dos dados, que dados e para quê, base legal, cookies, compartilhamento (Vercel, Google Fonts e o que mais a página chamar), prazo, direitos do titular (art. 18) e contato. Link no rodapé e em todo formulário.
- **Formulário só com consentimento explícito:** caixa desmarcada e obrigatória, texto que diz quem usa o dado, para quê e o que não acontece com ele. Só os campos necessários (minimização, art. 6º).
- **A página não guarda dado de visitante.** O formulário abre o WhatsApp dela ou envia para o serviço que ela já usa.
- **Cookies:** sem rastreamento, sem banner (e a política diz que não há cookies de rastreamento). Com rastreamento (Google Analytics, pixel da Meta, Clarity, Hotjar), segue o Guia Orientativo de Cookies da ANPD: banner com recusar tão fácil quanto aceitar já na primeira camada, nada carregado antes do aceite, uma escolha por finalidade (medição e anúncios), nenhuma caixa marcada, a escolha registrada com data e que pode ser mudada pelo rodapé, e a política com o nome de cada serviço, os cookies, a duração e quem recebe. Detalhes em `rastreamento.md` e `componentes.md`, seção 5.
- **Base legal certa para cada dado:** visita técnica da hospedagem, legítimo interesse; contato que o visitante inicia, procedimentos preliminares de contrato a pedido dele; formulário com finalidade além de responder, e cookies de medição e anúncio, consentimento.
- **Canal do titular:** a política traz o canal para pedidos de privacidade. Microempresa, MEI e empresa de pequeno porte não precisam nomear encarregado (Resolução CD/ANPD nº 2/2022), mas precisam do canal.
- **Transferência internacional:** Vercel, Google e Meta processam dados fora do Brasil; a política diz isso (art. 33).
- **Nenhum segredo na página:** token, chave de API ou senha nunca entram em arquivo da landing; o portão falha se achar um token da Meta.
- **Foto de pessoa** só com autorização de quem aparece; foto sem os dados escondidos do arquivo (o `--foto` do portão tira).

## Acessibilidade (WCAG 2.2 AA)

- **Contraste:** 4,5:1 no texto comum e 3:1 no texto grande (24 px, ou 18,66 px em negrito) e nos componentes (borda de campo, ícone que carrega sentido, contorno de foco). Texto sobre foto ou degradê: **conferir na captura** e anotar o número no `direcao.md`.
- **Texto alternativo:** toda `<img>` com `alt` que diz o que a foto mostra e por que está ali; decorativa com `alt=""`; SVG decorativo com `aria-hidden="true"`; SVG que informa com `role="img"` e `aria-label`.
- **Teclado:** tudo que se clica se alcança com Tab, na ordem da leitura. Primeiro Tab: "Pular para o conteúdo". Foco visível em tudo (`:focus-visible` com contorno de 2 px ou mais, afastado do elemento). Menu móvel com foco preso e Esc.
- **Formulário:** rótulo visível e ligado ao campo (`<label for>`), `autocomplete` certo, erro anunciado (a validação do navegador já anuncia).
- **Idioma:** `lang="pt-BR"` nas duas páginas.
- **Estrutura:** um `<h1>`, títulos em ordem, `<header>`, `<nav>`, `<main>`, `<footer>`, listas como lista, perguntas frequentes com `<details>` e `<summary>`.
- **Menos movimento:** toda animação e a rolagem suave dentro de `@media (prefers-reduced-motion: no-preference)`. Com "menos movimento" ligado no sistema, nada se mexe sozinho.
- **Toque e zoom:** alvos de 44 px ou mais no celular (24 px é o mínimo absoluto), zoom liberado (nada de `user-scalable=no`), texto de 16 px ou mais.
- **Sem JavaScript, a página aparece inteira.** Nenhum conteúdo começa invisível esperando um script.
- **O que a 2.2 acrescentou e vale aqui:** o foco do teclado nunca fica inteiro embaixo do nav fixo, da barra do WhatsApp ou do banner de cookies (2.4.11; o portão testa com o Tab no celular e no computador, e o `scroll-padding` resolve); alvo de toque de 24 px no mínimo (2.5.8); o contato no mesmo lugar em todas as páginas (3.2.6, o rodapé); formulário que não pede de novo o que já pediu (3.3.7).
- **Link diz aonde leva:** "Ler a política de cookies", não "Saiba mais" (2.4.4).

## Publicidade honesta (Código de Defesa do Consumidor, art. 37, e Código do Conar)

- **Nada inventado:** depoimento, número, cliente, logo, prêmio, selo ou resultado só com prova real que ela forneceu. Sem prova, sai da página. Se ela insistir, recuse numa frase (propaganda enganosa, pode ser denunciada no Procon e no Conar) e ofereça o que existe.
- **Nada de promessa de resultado:** "garantido", "aumente suas vendas em 30%", "o melhor da região" só entram se ela tem como provar e foi ela quem disse. O portão lista as frases suspeitas e os números da página: cada um precisa estar no cofre ou ter vindo dela. **Conferir no texto.**
- **Depoimento real:** com autorização escrita do cliente; primeiro nome, cargo e tipo de empresa, a não ser que o cliente tenha autorizado o nome completo.
- **O que ela não forneceu fica marcado** `[preencher: o que falta]` na prévia, e a página não publica com nenhum "preencher". Conteúdo de venda sem prova não vira "preencher": sai.
- **Preço e condição** só como ela informou, com o que vale (prazo, região, a partir de).
- **A oferta vale como está escrita** (Código de Defesa do Consumidor, art. 30): preço, prazo, garantia e condição de pagamento na página obrigam a empresa. Só entra o que ela confirmou, com o que vale ("a partir de", "depende da análise de crédito", "para a região de...").
- **Quem vende se identifica** (art. 31; e, para quem vende pela internet, Decreto 7.962/2013): nome empresarial, CNPJ, endereço e contato fáceis de achar. É o rodapé.
- **Avaliação do Google:** só como está no perfil, com a nota média, o número de avaliações e o link; nunca escolher as boas e apresentar como média, nunca avaliação comprada ou escrita por ela.
- **Atividade regulamentada:** pergunte e mostre o que o conselho exige; nunca invente número de registro.

| Atividade | O que a página mostra | O que não pode |
|---|---|---|
| engenharia, energia solar, elétrica | nome e número do CREA do responsável técnico | dizer que é engenheiro quem não é |
| arquitetura | nome e número do CAU | |
| imobiliária, corretor | número do CRECI (pessoa ou empresa) | anunciar imóvel sem o CRECI |
| contabilidade | número do CRC | |
| advocacia | nome e OAB; Provimento 205/2021 | promessa de resultado, captação de clientela, preço como chamariz |
| medicina | nome, CRM e, se cita especialidade, o RQE (Resolução CFM 2.336/2023) | promessa de resultado, foto de paciente fora das regras do conselho |
| odontologia | nome e CRO (Resolução CFO 196/2019) | o mesmo da medicina |
| investimentos | registro na CVM ou certificação, como o caso pede | promessa de rentabilidade |

- **Política de anúncios:** Meta e Google recusam anúncio que leva a página sem responsável, sem contato, sem política de privacidade ou com promessa enganosa. Seguindo este arquivo, a página passa.

## SEO básico (o resto em `seo.md`)

- `<title>` de 15 a 65 caracteres e `description` de 70 a 160, com a oferta e a região.
- Open Graph completo **em todas as páginas** (`og:title`, `og:description`, `og:type` `website`, `og:locale` `pt_BR`, `og:url`, `og:image` 1200x630 com endereço completo, `og:image:alt`) e `twitter:card` `summary_large_image`, com título, descrição e imagem próprios de cada página (`og.png`, `og-privacidade.png`, `og-termos.png`, `og-404.png`). Na 404: `noindex`, sem `canonical` e sem `og:url` (`componentes.md`, seção 1).
- `canonical` em cada página (menos a 404), `theme-color`, `favicon.svg`, `apple-touch-icon.png`.
- Schema.org da empresa ou da pessoa em JSON-LD (`@graph` com a empresa, o site e as perguntas), só com dado que ela deu, sem `aggregateRating` próprio.
- `robots.txt` com a linha do sitemap e `sitemap.xml` com as páginas, no mesmo endereço do canonical; `404.html` com `noindex`.
- A palavra-chave do `direcao.md` no title, na description e no topo da página.
- Depois de publicar: Search Console e perfil da empresa no Google (`seo.md`).

## Desempenho

- Meta: Lighthouse 90 ou mais em Desempenho, Acessibilidade, Boas práticas e SEO, no celular. Se o `lighthouse` não está no computador, o portão mede o equivalente: peso, estabilidade (CLS), tempo do maior bloco (LCP), imagens, fontes e scripts.
- Página inteira até 800 KB no celular (teto de 1.500 KB). Foto da abertura até 200 KB, as outras até 150 KB, em WebP pelo `--foto`.
- Core Web Vitals, no celular: LCP (o maior bloco aparece) até 2,5 s, INP (a página responde ao toque) até 200 ms, CLS (a página não pula) até 0,1.
- Fontes: só as duas da marca, só os pesos usados, gravadas na página (`--fontes`), com `font-display: swap` e `preload` da fonte do título.
- Foto da abertura com `srcset` (900 e 1600 px): o celular baixa a menor.
- `vercel.json` com cache longo nas fontes e nas imagens e os cabeçalhos de segurança.
- `width` e `height` em toda imagem (a página não pula), `loading="lazy"` fora da primeira tela, `fetchpriority="high"` na foto da abertura.
- Sem biblioteca, sem framework, sem script de fora além do rastreamento aceito.
