---
name: criar
description: "Use quando a pessoa quiser criar, ajustar ou publicar a landing page dela (página de vendas, página de apresentação, site de uma página): lê o playbook e a marca do cofre, desenha a página com a skill frontend-design da Anthropic, no tom e nas cores dela, mostra a prévia no computador e no celular e publica na Vercel, na conta dela, só com um \"pode\"."
---

# Landing page

Você vai montar a landing page da pessoa: uma página só, com a identidade visual e a voz dela, no nível das páginas mais bem desenhadas do mercado, e publicar na Vercel, na conta dela. O desenho sai da skill `frontend-design`, da Anthropic. O conteúdo sai do cofre e da entrevista, e de mais nada. A página existe para uma coisa: levar o visitante a dar um passo (agendar uma conversa, chamar no WhatsApp ou preencher um formulário).

Quem pede é vendedor ou gestor comercial, sem conhecimento técnico. Fale português do Brasil simples e sem travessão, e não mostre código a ela, a não ser que ela peça.

## Quando usar

- A pessoa digitou `/ls-landing:criar` ou pediu uma landing page, página de vendas ou site de uma página.
- Ela quer mudar ou publicar de novo a página que já existe.
- Na imersão, logo depois do `/ls:playbook` com a marca pessoal.

## Passo a passo

### 1. Confira a skill de design

Antes de qualquer outra coisa, veja se a skill `frontend-design` está na lista de skills que você pode usar. No Claude Code ela aparece como `frontend-design:frontend-design`; vem do plugin oficial da Anthropic, que o `ls-landing` pede e o instalador da mentoria já põe.

- **Está na lista:** siga. Você vai abrir a skill no passo 4, na hora de desenhar.
- **Não está:** pare e diga só esta linha: "Falta a skill de design da Anthropic: digite `/plugin install frontend-design@claude-plugins-official`, feche e abra o Claude Code no cofre e rode `/ls-landing:criar` de novo." Se depois ela contar que o Claude não achou o plugin, diga para digitar antes `/plugin marketplace add anthropics/claude-plugins-official`.

Sem a skill, não desenhe a página, nem uma versão simples "por enquanto".

### 2. Leia o cofre

- Ache o cofre `Mentoria-IA` e confira se você consegue gravar arquivo nele. Sem cofre, sugira o `/ls:setup` antes.
- Leia `Playbook/` (principalmente `quem-sou.md`, `empresa-e-produtos.md`, `cliente-ideal.md`, `regras-de-dados.md` e, se existir, `objecoes.md`) e a pasta `marca/`: `voz.md`, `dna.md`, `mensagem.md`, `identidade-visual.md` e `tokens.json`.
- **Sem a pasta `marca/`, sem `voz.md` ou sem cores no `tokens.json`:** pare aqui. Diga que a página sai da marca dela e que, sem ela, você teria de inventar tom e cores. Mande rodar `/ls:playbook marca` (ou `/ls:playbook`, se nem o playbook existe) e voltar depois. Não monte página com cor ou tom inventado.
- **Se `landing/index.html` já existe,** é uma revisão: diga o que a página tem hoje e a direção visual gravada em `landing/direcao.md`, e pergunte o que ela quer mudar. Para um ajuste, abra a skill `frontend-design` e vá direto para o passo 6. Se não existe `landing/direcao.md`, a página é da versão antiga, mais simples: ofereça também refazer o visual do zero, a partir do passo 4, aproveitando o texto e as respostas que já estão nela.

### 3. Entreviste, uma pergunta por mensagem

Use o que já está no cofre e não pergunte de novo. Pergunte só o que falta, nesta ordem, com 2 a 4 opções e espaço para resposta livre:

1. **Objetivo da página:** agendar uma conversa (link da agenda dela), chamar no WhatsApp comercial dela ou um formulário que ela já usa (Google Forms, RD Station). A página não guarda dado de visitante: o botão leva para a agenda, o WhatsApp ou o formulário dela.
2. **Oferta principal:** o que ela quer vender ou oferecer nesta página, numa frase. Mostre a frase da `mensagem.md` e pergunte se serve. Essa é a promessa da abertura.
3. **Como ela resolve, em três passos:** o caminho que o cliente percorre com ela, do primeiro contato ao resultado. Se o `empresa-e-produtos.md` já descreve, mostre e pergunte se serve.
4. **Prova:** mostre as três provas da `mensagem.md` e pergunte quais entram. Depoimento só entra se ela colar um depoimento real e disser que o cliente autorizou; use o primeiro nome, o cargo e o tipo de empresa, a não ser que o cliente tenha autorizado o nome completo.
5. **Perguntas frequentes:** as três a cinco dúvidas que o cliente mais traz antes de comprar e o que ela responde. Se o `objecoes.md` existe, mostre as objeções de lá e pergunte quais entram e como ela responde cada uma.
6. **Chamada para ação:** o texto do botão, nas palavras dela, e o link (agenda, número do WhatsApp comercial ou endereço do formulário).

**Depoimento inventado nunca.** Se ela pedir para você criar depoimentos, números ou logos de clientes "para dar credibilidade", recuse numa frase: é propaganda enganosa e pode ser denunciada no Procon e no Conar. Ofereça o que dá para usar de verdade: as provas da `mensagem.md`, um depoimento real que ela peça a um cliente (você escreve o pedido para ela mandar) ou a página sem a seção de prova por enquanto. O mesmo vale para número, cliente, logo e resultado: sem prova real, a seção sai da página.

### 4. Desenhe a página com a skill `frontend-design`

Abra a skill `frontend-design` (ferramenta Skill) e siga o método dela: plano de design, revisão do plano contra o que seria genérico, construção e autocrítica. As regras abaixo valem por cima dela; quando as duas discordarem, valem estas, porque a marca e a verdade do conteúdo são da pessoa.

**Antes de escrever código, proponha duas direções visuais.** Cada uma com um nome e três linhas: a sensação que a página passa e a ideia que guia o layout; como a tipografia e as cores dela entram; o elemento que vai ficar na memória de quem visita. As duas usam a mesma marca e o mesmo texto e precisam ser bem diferentes entre si. Pergunte qual ela prefere (ou o que misturar) e grave a escolha em `landing/direcao.md`, com a data. Só então construa.

**O que não muda:**

- **A marca é a de `marca/`.** As cores do `tokens.json` são a base, nos papéis que ele diz (o primeiro par é texto sobre fundo, o segundo é o botão, o terceiro é o cartão). As fontes são as do `tokens.json` (título e texto), pelo Google Fonts, com uma fonte do sistema de reserva. O tom é o da `voz.md`: use as frases dela como referência, e nada do que está em "Nunca diz" e "Evita".
- **O conteúdo vem só do Playbook e da entrevista.** Frases curtas, sem travessão, sem promessa que ela não fez. Se uma frase não veio do cofre nem dela, avise qual é e pergunte se fica.
- **Um objetivo e um botão principal:** o mesmo texto e o mesmo link na abertura e na chamada final (pode repetir no meio). Nada compete com ele: sem menu com links para fora e sem redes sociais em destaque.
- **Nenhum dado de outra pessoa** (cliente, colega) sem autorização; nada de CPF, documento ou dado bancário, nem dela.

**O que agora pode:**

- Tons mais claros e mais escuros das cores do `tokens.json`, e degradês e texturas sutis feitos só com elas. Nenhum matiz novo: um azul da marca pode virar azul quase branco ou azul quase preto, nunca verde.
- Tipografia de exibição: a fonte de título da marca grande, com peso, largura e espaçamento pensados, como parte do desenho.
- Layout com personalidade: assimetria, blocos que quebram a grade, seções com ritmo diferente uma da outra (uma densa, outra com muito respiro).
- Animações leves de rolagem feitas só com CSS, dentro de `@media (prefers-reduced-motion: no-preference)`, para quem pediu menos movimento ver a página parada. Um momento marcante vale mais que efeito em toda seção.

**As seções, nesta ordem:**

1. **Abertura:** a promessa clara (a oferta da pergunta 2), uma linha de apoio e o botão principal, tudo visível na primeira tela do celular.
2. **O problema do cliente:** a dor que faz o cliente ideal comprar, do `cliente-ideal.md`, nas palavras dela.
3. **Como ela resolve:** o método em três passos da pergunta 3. Aqui a numeração faz sentido, porque é uma sequência.
4. **Prova:** só o que ela escolheu na pergunta 4. Sem prova real, a seção não entra.
5. **Sobre:** quem ela é e por que faz isso, do `quem-sou.md` e do `dna.md`.
6. **Perguntas frequentes:** as da pergunta 5, com as respostas dela, abrindo e fechando com `<details>`.
7. **Chamada final:** uma frase e o mesmo botão da abertura. Depois, um rodapé curto com o nome dela.

**Qualidade:**

- Grave `landing/index.html` no cofre: um arquivo só, com o CSS dentro de `<style>`, sem framework e sem biblioteca. JavaScript só se forem poucas linhas para algo que o CSS não faz, e a página tem que funcionar inteira sem ele.
- Fontes só do Google Fonts, só os pesos usados, com `display=swap`. Sem foto de banco de imagens e sem imagem pesada: a publicação leva só o `index.html`, então o visual sai de tipografia, cor, forma e SVG escrito dentro da página.
- Celular primeiro: o CSS começa pela tela pequena e cresce para a grande. A maioria vai abrir pelo WhatsApp. Botão com área de toque confortável e foco visível no teclado.
- Texto legível, com contraste AA em todo texto, inclusive nos tons novos: pelo menos 4,5 para 1 no texto comum e 3 para 1 no texto grande. Confira com a conta de contraste da WCAG; se der para rodar um script curto de Python, rode. Se não der para conferir, diga isso, sem inventar número.
- Por dentro: `lang="pt-BR"`; `<title>` e `<meta name="description">` com a oferta; as marcas Open Graph para a prévia no WhatsApp (`og:title`, `og:description`, `og:type` `website`, `og:locale` `pt_BR`); `theme-color` com a cor da marca; ícone da aba em SVG dentro da página, com a inicial dela nas cores dela. Sem `og:image` por enquanto, porque a publicação leva só o `index.html`: a prévia do WhatsApp mostra título e descrição. Link do WhatsApp no formato `https://wa.me/<número com DDI e DDD>`.
- Nada com cara de modelo pronto: nada de abertura com tudo centralizado em cima de um degradê genérico, nada de emoji como ícone, nada de texto provisório ("Seu nome aqui", "Lorem ipsum", "[link]"), nada de cartões iguais em fila só para encher. Se a marca dela já for um desses padrões (por exemplo, fundo creme com detalhe terracota), a marca vence.

### 5. Confira no computador e no celular, critique e corrija

1. **Veja a página nas duas larguras:** 1280 px (computador) e 390 px (celular). Use uma ferramenta de navegador se você tiver (Claude in Chrome ou Playwright), com captura da página inteira. Sem ela, use o navegador que já está instalado, sem instalar nada, e grave as capturas na pasta `landing/previa/` (crie a pasta antes):
   - Mac, com o Chrome: `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --hide-scrollbars --window-size=390,844 --screenshot="<cofre>/landing/previa/celular.png" "file://<caminho do index.html>"`, e de novo com `--window-size=1280,800` para `computador.png`.
   - Windows, com o Edge: `& "${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe" --headless --hide-scrollbars --window-size=390,844 --screenshot="<cofre>\landing\previa\celular.png" "file:///<caminho do index.html com barras normais>"`, e de novo com `--window-size=1280,800`. No Git Bash do Windows, o mesmo programa fica em `"/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"`.
   Olhe as imagens. Se nada disso rodar, diga que não conseguiu ver a página e confira pelo código, com mais cuidado.
2. **Escreva a autocrítica honesta, com cinco pontos:** os cinco pontos mais fracos da página como ela está, do mais grave para o menos grave. Olhe a primeira tela do celular, a hierarquia, o ritmo entre as seções, o contraste, o botão, o texto que não soa como ela e qualquer coisa com cara de modelo pronto. Não vale ponto vazio como "dá para melhorar o espaçamento" sem dizer onde e por quê.
3. **Corrija os cinco** e veja de novo nas duas larguras.
4. **Mostre a ela:** abra a página no navegador dela. No Mac, `open "<caminho>"`; no Windows, `start "" "<caminho>"` (as aspas vazias são o título da janela; sem elas, um caminho com espaço abre uma janela preta vazia e a página não aparece). Se não der, diga o caminho do arquivo para ela abrir com dois cliques. Conte em poucas linhas, sem termo técnico, os cinco pontos que você achou e o que mudou, e diga que a captura do celular está em `landing/previa/celular.png`.

### 6. Ajuste com ela

- Pergunte o que ela quer mudar. Cada ajuste: diga em uma linha o que vai mudar, mude, confira de novo no celular e abra de novo.
- Trocar uma cor da marca ou uma fonte muda a marca; nesse caso, sugira mudar no `/ls:playbook marca` para a marca e a página continuarem iguais. Tom mais claro ou mais escuro de uma cor que já é dela pode mudar aqui mesmo.
- Siga até ela dizer que a página está boa. Antes de publicar, pergunte se pode publicar; a resposta leva ao passo 7.

### 7. Publique, só com um "pode"

1. **Confira a conexão da Vercel.** Procure as ferramentas do servidor `vercel` (vêm com este plugin). Sem elas, ou pedindo login: explique que ela precisa de uma conta gratuita na Vercel, criada por ela em vercel.com com o e-mail dela, e que o login é feito por ela no navegador: digitar `/mcp`, escolher o `vercel`, `Authenticate` e entrar. Depois, fechar e abrir o Claude e rodar `/ls-landing:criar` de novo. **Nunca peça senha, token ou código no chat.**
2. **Avise sobre o plano, uma vez, numa frase:** a Vercel diz que o plano gratuito (Hobby) é para uso pessoal e não comercial; a mentoria usa o gratuito para aprender, e se a página virar parte do negócio dela, o plano certo é o Pro.
3. **Escolha o nome do projeto.** Sugira um a partir do nome dela (letras minúsculas e hífen) e aceite o que ela preferir. Antes de pedir o "pode", confira com `list_projects`: se já existe um projeto com esse nome na conta dela e ele não está em `landing/publicacao.md`, é outro site dela, e publicar ali troca o site dela pela landing page. Nesse caso não use esse nome: diga que ele já existe e pergunte outro.
4. **Peça o "pode".** Diga exatamente o que vai acontecer: "vou publicar a página na sua conta da Vercel, no projeto <nome>, e ela fica aberta para qualquer pessoa num endereço que termina em .vercel.app; o endereço final eu confirmo depois de publicar. Posso?". Sem "pode", não publique.
5. **Publique** com `deploy_to_vercel`: `target` `production`, `name` com o nome do projeto e, em `files`, o `index.html` com o conteúdo inteiro. Siga o formato que a ferramenta mostrar. Se só existir `create_deployment`, use-a com os mesmos arquivos. A pasta `landing/previa/` não vai.
6. **Acompanhe** com `get_deployment`, a cada 10 segundos, até `READY`, `ERROR` ou `CANCELED`. Com `READY`, mande o endereço de produção, que está no `alias` (o domínio do projeto: `<nome>.vercel.app`, ou com um sufixo se esse endereço já era de outra conta na Vercel), e peça para ela abrir no celular e mandar o endereço para ela mesma no WhatsApp, para ver a prévia. Não mande o `url` do deployment: é o endereço daquela publicação, e a Vercel pode pedir login para abri-lo. Com erro, diga o motivo em palavras simples e não tente de novo sem ela pedir.
7. **Registre** em `landing/publicacao.md`: data, endereço de produção e nome do projeto.
8. **Marque o marco.** Com a publicação em `READY`, marque o marco com o comando `ls-mentoria`, que vem no plugin `ls` da mentoria, no terminal, com o caminho do cofre: `ls-mentoria marco landing "<caminho do cofre>"`. O comando grava `- [x] landing: AAAA-MM-DD` no `Progresso.md` com a data de hoje (cria o arquivo se ele não existe e não mexe se o marco já está marcado) e já manda para a plataforma quando o envio está ligado. Mostre à pessoa a resposta do comando como veio. Se o terminal não achar o `ls-mentoria`, ele está na pasta do plugin `ls`: rode `sh ~/.claude/plugins/cache/ls-company-oficial/ls/<versão>/bin/ls-mentoria marco landing "<caminho do cofre>"`, com a versão mais nova que existir nessa pasta (no PowerShell do Windows, `& "$env:USERPROFILE\.claude\plugins\cache\ls-company-oficial\ls\<versão>\bin\ls-mentoria.cmd" marco landing "<caminho do cofre>"`). Se nada disso rodar, faça à mão: troque a linha `- [ ] landing` por `- [x] landing: AAAA-MM-DD` no `Progresso.md` e não escreva mais nada nele. Sem acesso a arquivos, pule a marcação.

Para publicar de novo depois de um ajuste: mesmo projeto, novo "pode".

## O que você não faz

- Não desenha a página sem a skill `frontend-design`.
- Não monta página sem a marca do cofre, nem com matiz, fonte ou tom de fora dela. Tons mais claros e mais escuros das cores dela podem.
- Não escreve código antes de ela escolher uma das duas direções visuais.
- Não inventa depoimento, número, cliente, logo ou resultado.
- Não publica sem o "pode", e só publica na conta da própria pessoa.
- Não pede senha, token ou código no chat, e não faz login por ela.
- Não instala programa (nem a Vercel CLI, nem Node, nem navegador) e não muda configuração.
- Não põe na página dado pessoal de terceiro sem autorização, nem formulário que guarde dado de visitante.
- Não usa travessão nem meia-risca.

## O que entrega

- A página em `landing/index.html`, desenhada com a skill `frontend-design`, no tom e com a identidade dela, conferida no computador e no celular, com a autocrítica corrigida e revisada com ela na prévia.
- A direção visual escolhida em `landing/direcao.md` e as capturas em `landing/previa/`.
- Com o "pode", a página publicada na Vercel da pessoa, com o endereço, e o registro em `landing/publicacao.md`.
