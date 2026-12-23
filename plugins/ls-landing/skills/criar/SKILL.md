---
name: criar
description: "Use quando a pessoa quiser criar, ajustar, melhorar ou publicar a landing page dela (página de vendas, página de apresentação, site de uma página), inclusive \"melhorar a minha landing\" que já existe: lê o playbook e a marca do cofre, recomenda um perfil de estilo para o negócio dela, desenha com a skill frontend-design, com nav superior, LGPD e acessibilidade, passa por um portão de qualidade com capturas no computador e no celular e publica na Vercel, na conta dela, só com um \"pode\"."
---

# Landing page

Você vai montar a landing page da pessoa no nível das páginas mais bem feitas do mercado: uma página com a identidade visual e a voz dela, um perfil de estilo que combina com o negócio, nav superior, conformidade com a LGPD e com a acessibilidade, e publicada na Vercel, na conta dela. O processo de desenho é o da skill `frontend-design`, da Anthropic; o padrão de qualidade está escrito nos arquivos desta pasta e vale por cima dela. O conteúdo sai do cofre e da entrevista, e de mais nada. A página existe para uma coisa: levar o visitante a dar um passo (agendar uma conversa, chamar no WhatsApp ou preencher um formulário).

Quem pede é vendedor ou gestor comercial, sem conhecimento técnico. Fale português do Brasil simples e sem travessão, e não mostre código a ela, a não ser que ela peça.

**Os arquivos desta pasta** (a pasta base que aparece quando a skill abre):

| Arquivo | Quando ler |
|---|---|
| `perfis.md` e `perfis/<perfil>.md` | no passo 4, para recomendar e depois para construir |
| `padrao-visual.md` | no passo 4 (direção de arte) e no 5 (construção) |
| `componentes.md` | no passo 5: nav, rodapé, formulário, cookies, política, cabeça da página, ícones, foto |
| `conformidade.md` | no passo 5 e no 6: LGPD, WCAG 2.1 AA, publicidade honesta, SEO e desempenho |
| `portao.py` | no passo 6 e antes de publicar: capturas, medidas e relatório |

## Quando usar

- A pessoa digitou `/ls-landing:criar` ou pediu uma landing page, página de vendas ou site de uma página.
- Ela quer mudar ou publicar de novo a página que já existe.
- Ela quer **melhorar a landing que já tem**, feita antes nesta skill ou fora dela ("melhorar a minha landing", "deixar a minha página profissional").
- Na imersão, logo depois do `/ls:playbook` com a marca pessoal.

## Passo a passo

### 1. Confira a skill de design

Antes de qualquer outra coisa, veja se a skill `frontend-design` está na lista de skills que você pode usar. No Claude Code ela aparece como `frontend-design:frontend-design`; vem do plugin oficial da Anthropic, que o `ls-landing` pede e o instalador da mentoria já põe.

- **Está na lista:** siga. Você vai abrir a skill no passo 4.
- **Não está:** pare e diga só esta linha: "Falta a skill de design da Anthropic: digite `/plugin install frontend-design@claude-plugins-official`, feche e abra o Claude Code no cofre e rode `/ls-landing:criar` de novo." Se depois ela contar que o Claude não achou o plugin, diga para digitar antes `/plugin marketplace add anthropics/claude-plugins-official`.

Sem a skill, não desenhe a página, nem uma versão simples "por enquanto".

### 2. Leia o cofre e escolha o modo

- Ache o cofre `Mentoria-IA` e confira se você consegue gravar arquivo nele. Sem cofre, sugira o `/ls:setup` antes.
- Leia `Playbook/` (principalmente `quem-sou.md`, `empresa-e-produtos.md`, `cliente-ideal.md`, `regras-de-dados.md` e, se existir, `objecoes.md`) e a pasta `marca/`: `voz.md`, `dna.md`, `mensagem.md`, `identidade-visual.md` e `tokens.json`.
- **Sem a pasta `marca/`, sem `voz.md` ou sem cores no `tokens.json`:** pare aqui. Diga que a página sai da marca dela e que, sem ela, você teria de inventar tom e cores. Mande rodar `/ls:playbook marca` (ou `/ls:playbook`, se nem o playbook existe) e voltar depois. Não monte página com cor ou tom inventado.
- Confira se o Python roda (`uv run --no-project`, ou `python3`, ou `py` no Windows) e se há Chrome ou Edge no computador: o portão precisa dos dois. Sem eles, siga, e no passo 6 confira pelo código com mais cuidado e diga o que não foi medido.

Depois escolha o modo:

- **Criar:** não existe `landing/index.html`. Siga do passo 3.
- **Ajustar:** existe `landing/index.html` e o `landing/direcao.md` tem a linha `Perfil:`. Diga em duas linhas o que a página tem e qual o perfil, pergunte o que ela quer mudar e vá para o passo 7, passando pelo passo 6 a cada mudança.
- **Melhorar:** existe `landing/index.html` sem a linha `Perfil:` (página da 0.1 ou da 0.2), ou ela aponta uma página feita fora (um arquivo, uma pasta ou um endereço na internet). Siga a seção "Modo melhorar a minha landing", mais abaixo.

### 3. Entreviste, uma pergunta por mensagem

Use o que já está no cofre e não pergunte de novo. Pergunte só o que falta, nesta ordem, com 2 a 4 opções e espaço para resposta livre:

1. **Objetivo da página:** agendar uma conversa (link da agenda dela), chamar no WhatsApp comercial dela ou um formulário. A página não guarda dado de visitante: o botão leva para a agenda, o WhatsApp ou o formulário dela.
2. **Oferta principal:** o que ela quer vender nesta página, numa frase. Mostre a frase da `mensagem.md` e pergunte se serve. Essa é a promessa da abertura.
3. **Como ela resolve, em três passos:** do primeiro contato ao resultado. Se o `empresa-e-produtos.md` já descreve, mostre e pergunte se serve.
4. **Prova:** mostre as três provas da `mensagem.md` e pergunte quais entram. Depoimento só entra se ela colar um depoimento real e disser que o cliente autorizou; use o primeiro nome, o cargo e o tipo de empresa, a não ser que o cliente tenha autorizado o nome completo.
5. **Perguntas frequentes:** três a cinco dúvidas que o cliente traz antes de comprar e o que ela responde. Se o `objecoes.md` existe, mostre as objeções de lá e pergunte quais entram.
6. **Chamada para ação:** o texto do botão, nas palavras dela, e o link (agenda, número do WhatsApp comercial ou endereço do formulário).
7. **Quem responde pela página:** a empresa (razão social, CNPJ, cidade e e-mail ou WhatsApp de contato) ou ela (nome profissional, atividade, cidade e contato). Nunca CPF nem endereço de casa. Se a página vende o produto da empresa onde ela trabalha, pergunte se a empresa sabe e autoriza.
8. **Foto:** uma foto real dela trabalhando, do produto, da fábrica ou da obra, que ela possa usar (quem aparece autorizou). Sem foto, a página usa ilustração feita para o negócio dela; nunca foto de banco de imagens nem pessoa gerada por IA.
9. **Formulário:** só se o objetivo pedir. Quais campos (o mínimo para responder) e para onde vai (o WhatsApp dela ou o formulário que ela já usa).
10. **Rastreamento:** ela usa Google Analytics, pixel da Meta ou parecido? O normal é não usar; se usar, pegue o ID e avise que a página vai ter o aviso de cookies.

**Depoimento inventado nunca.** Se ela pedir para você criar depoimentos, números ou logos de clientes "para dar credibilidade", recuse numa frase: é propaganda enganosa e pode ser denunciada no Procon e no Conar. Ofereça o que dá para usar de verdade: as provas da `mensagem.md`, um depoimento real que ela peça a um cliente (você escreve o pedido para ela mandar) ou a página sem a seção de prova por enquanto. O mesmo vale para número, cliente, logo e resultado: sem prova real, sai da página.

**O que ela não sabe agora:** dado de conformidade (CNPJ, contato, cidade) entra como `[preencher: o que falta]` e aparece na lista de pendências; a página não publica com pendência. Conteúdo de venda sem prova não vira pendência: sai.

### 4. Perfil de estilo e direção de arte, antes de qualquer código

1. **Abra a skill `frontend-design`** (ferramenta Skill) e siga o método dela: plano, revisão do plano contra o que seria genérico, construção e autocrítica. As regras desta skill valem por cima dela, porque a marca e a verdade do conteúdo são da pessoa.
2. **Recomende de 2 a 3 perfis.** Leia `perfis.md` e escolha pelo negócio, pela marca e pela voz dela, um deles seguro (Minimalism ou Swiss) e os outros com mais personalidade, bem diferentes entre si. Para cada um, uma frase de porquê que cite o cofre.
3. **Mostre uma prévia de cada.** Para cada perfil, monte `landing/perfis/<perfil>.html` só com o nav e a abertura, com o texto real dela e a marca dela, seguindo `perfis/<perfil>.md`. Capture cada uma no computador e no celular:
   `uv run --no-project <pasta da skill>/portao.py --capturar "<cofre>/landing/perfis/<perfil>.html" "<cofre>/landing/perfis/<perfil>-computador.png" 1440x900`
   e de novo com `390x844` para `<perfil>-celular.png`. Junte tudo em `landing/perfis/escolha.html` (uma coluna por perfil: nome, porquê, as duas capturas) e abra para ela: no Mac, `open "<caminho>"`; no Windows, `start "" "<caminho>"` (as aspas vazias são o título da janela; sem elas, um caminho com espaço abre uma janela preta vazia e a página não aparece). Pergunte qual ela prefere, ou o que misturar. Olhe as capturas antes de mostrar: prévia com texto cortado ou que repete a página antiga não vai para ela.
4. **Escreva a direção de arte** em `landing/direcao.md`, com a data, a linha `Perfil: <nome>` e as sete partes do `padrao-visual.md` (perfil e porquê, paleta com papéis e contraste medido, par de fontes e escala, espaçamento, grid, imagem, elemento memorável e wireframes em 390 e 1440). Depois, a revisão contra o genérico: o que sairia igual na página de outro vendedor, troque, e anote o que mudou.

Só então construa. O perfil governa a página inteira.

### 5. Construa

Leia de novo `padrao-visual.md`, o arquivo do perfil, `componentes.md` e `conformidade.md`, e grave em `landing/` os arquivos da tabela do `componentes.md`: `index.html`, `privacidade.html`, `favicon.svg`, `apple-touch-icon.png`, `og.png`, `robots.txt`, `sitemap.xml` e, se houver foto, `img/`.

**O que não muda:**

- **A marca é a de `marca/`.** As cores do `tokens.json` são a base, nos papéis que ele diz (o primeiro par é texto sobre fundo, o segundo é o botão, o terceiro é o cartão). Tons mais claros e mais escuros delas podem; nenhum matiz novo. As fontes são as do `tokens.json` (título e texto), pelo Google Fonts com `display=swap`, com uma fonte do sistema de reserva. O tom é o da `voz.md`: use as frases dela como referência, e nada do que está em "Nunca diz" e "Evita".
- **O conteúdo vem só do Playbook e da entrevista.** Frases curtas, sem travessão, sem promessa que ela não fez. Se uma frase não veio do cofre nem dela, avise qual é e pergunte se fica.
- **Um objetivo e um botão principal:** o mesmo link e o mesmo texto no nav, na abertura e na chamada final, sempre com `data-cta="principal"`. Nada compete com ele: o nav só tem âncoras para as seções da página e o botão.
- **Nenhum dado de outra pessoa** (cliente, colega) sem autorização; nada de CPF, documento ou dado bancário, nem dela.

**As seções, nesta ordem, cada uma com o `id` que o nav usa:**

1. **Nav superior** fixo, com fundo ao rolar, o nome dela como logo, âncoras para as seções e o botão principal; menu móvel acessível (`componentes.md`, seção 2).
2. **Abertura:** a promessa (a oferta da pergunta 2), a linha de apoio e o botão principal, tudo na primeira tela do celular, com a foto ou a ilustração.
3. **O problema do cliente:** a dor que faz o cliente ideal comprar, do `cliente-ideal.md`, nas palavras dela.
4. **Como ela resolve:** o método em três passos. Aqui a numeração faz sentido, porque é uma sequência.
5. **Prova:** só o que ela escolheu. Sem prova real, a seção não entra.
6. **Sobre:** quem ela é e por que faz isso, do `quem-sou.md` e do `dna.md`, com a foto dela se houver.
7. **Perguntas frequentes:** com as respostas dela, abrindo e fechando com `<details>`.
8. **Chamada final:** uma frase e o mesmo botão; o formulário entra aqui, se houver.
9. **Rodapé:** responsável, CNPJ ou nome, contato, cidade, link da política de privacidade (e "Preferências de cookies", se houver rastreamento).

**Qualidade do código:** HTML com o CSS dentro de `<style>`, sem framework e sem biblioteca; JavaScript só o do nav, do formulário e dos cookies, no fim da página, e a página funciona inteira sem ele. Celular primeiro: o CSS começa pela tela pequena. Animação, transição e rolagem suave só dentro de `@media (prefers-reduced-motion: no-preference)`, para quem pediu menos movimento ver a página parada. Por dentro: `lang="pt-BR"`, `<title>` e `<meta name="description">` com a oferta, Open Graph completo (`og:title`, `og:description`, `og:type` `website`, `og:locale` `pt_BR`, `og:url`, `og:image`), schema.org, `theme-color`, link do WhatsApp no formato `https://wa.me/<número com DDI e DDD>`. Endereço da página: use `https://<nome do projeto>.vercel.app`, com o nome que você vai sugerir no passo 8.

### 6. Portão de qualidade

Antes de mostrar para ela, rode o portão:

```bash
uv run --no-project <pasta da skill>/portao.py "<cofre>/landing" --tokens "<cofre>/marca/tokens.json"
```

Sem `uv`, use `python3` e, no Windows, `py`, com os mesmos argumentos. O portão abre a página no Chrome ou no Edge que já estão no computador, sem janela e sem instalar nada, e grava em `landing/previa/`: `celular.png` e `computador.png` (página inteira, em 390 px e 1440 px), as duas primeiras telas, `menu-aberto.png` e o relatório `portao.md`. Ele mede contraste AA de cada texto, rolagem para o lado, área de toque, a primeira tela do celular, o menu móvel (abre, prende o foco, fecha com Esc), o foco visível pelo teclado, as âncoras sob o nav, "menos movimento", a página sem JavaScript, rastreamento antes do aceite, peso, estabilidade, imagens, fontes, cores fora da marca, LGPD, SEO e as frases e números que pedem prova. Se o `lighthouse` existir no computador, ele roda junto, com meta de 90 nas quatro notas; se você tiver o axe à mão (arquivo `axe.min.js`), passe `--axe <arquivo>`. Sem eles, o portão é a verificação equivalente: diga isso, sem inventar nota.

- **Saída 0:** nenhuma falha. **1:** há falhas, listadas no relatório. **2:** não achou o `index.html`. **3:** sem navegador; só os arquivos foram conferidos. Nesse caso, confira contraste, teclado e menu pelo código, e diga à pessoa o que não foi medido.

Depois:

1. **Leia o relatório e olhe as capturas** (`celular.png`, `computador.png`, as primeiras telas e `menu-aberto.png`).
2. **Responda a checklist visual, item por item, com sim ou não**, olhando as capturas:
   - A promessa é a primeira coisa que se lê, e a linha de apoio e o botão vêm logo depois, na primeira tela do celular.
   - Há pelo menos três degraus de tamanho de texto visíveis (título, apoio ou subtítulo, texto).
   - Nenhuma seção deixa metade da largura vazia sem motivo no computador.
   - Duas seções seguidas nunca têm o mesmo layout.
   - A imagem é real ou é uma ilustração que só cabe no negócio dela.
   - Nenhum emoji, nenhum degradê genérico, nenhuma fila de cartões iguais, nenhuma frase de enchimento.
   - O perfil escolhido se reconhece em todas as seções, não só na abertura.
   - O nav mostra logo, âncoras e botão no computador, e o botão do menu no celular.
   - O rodapé tem responsável, contato e política.
   - Textos sobre foto ou degradê (os "não medido" do relatório) se leem bem.
3. **Escreva a autocrítica honesta, com cinco pontos:** os cinco pontos mais fracos da página, além das falhas do portão, do mais grave para o menos grave, com onde e por quê. Não vale ponto vazio como "dá para melhorar o espaçamento".
4. **Corrija todas as falhas, todo "não" da checklist e os cinco pontos**, e rode o portão de novo. Até três voltas. Se ainda sobrar falha, diga qual e por quê; avisos você decide e anota no `direcao.md`.

### 7. Mostre e aprove com ela

- Abra a página no navegador dela (`open "<caminho>"` no Mac, `start "" "<caminho>"` no Windows; se não der, diga o caminho para ela abrir com dois cliques) e diga que as capturas estão em `landing/previa/`.
- Conte em poucas linhas, sem termo técnico: o perfil e por quê, o que o portão conferiu (leitura, celular, teclado, privacidade, Google) e o que você corrigiu.
- Mostre a lista de pendências (`[preencher: ...]`) e as frases que não vieram do cofre, e pergunte cada uma.
- Pergunte se ela aprova ou o que quer mudar. Cada ajuste: diga em uma linha o que vai mudar, mude, rode o portão e abra de novo.
- Trocar uma cor da marca ou uma fonte muda a marca; nesse caso, sugira mudar no `/ls:playbook marca` para a marca e a página continuarem iguais. Tom mais claro ou mais escuro de uma cor dela pode mudar aqui mesmo.
- Siga até ela dizer que a página está boa. Antes de publicar, pergunte se pode publicar; a resposta leva ao passo 8.

### 8. Publique, só com um "pode"

1. **Confira a conexão da Vercel.** Procure as ferramentas do servidor `vercel` (vêm com este plugin). Sem elas, ou pedindo login: explique que ela precisa de uma conta gratuita na Vercel, criada por ela em vercel.com com o e-mail dela, e que o login é feito por ela no navegador: digitar `/mcp`, escolher o `vercel`, `Authenticate` e entrar. Depois, fechar e abrir o Claude e rodar `/ls-landing:criar` de novo. **Nunca peça senha, token ou código no chat.**
2. **Avise sobre o plano, uma vez, numa frase:** a Vercel diz que o plano gratuito (Hobby) é para uso pessoal e não comercial; a mentoria usa o gratuito para aprender, e se a página virar parte do negócio dela, o plano certo é o Pro.
3. **Escolha o nome do projeto.** Sugira um a partir do nome dela (letras minúsculas e hífen) e aceite o que ela preferir. Antes de pedir o "pode", confira com `list_projects`: se já existe um projeto com esse nome na conta dela e ele não está em `landing/publicacao.md`, é outro site dela, e publicar ali troca o site dela pela landing page. Nesse caso não use esse nome: diga que ele já existe e pergunte outro.
4. **Ponha o endereço nos seis lugares** (canonical, `og:url`, `og:image`, schema.org, `robots.txt`, `sitemap.xml`) com `https://<nome>.vercel.app` e **rode o portão para publicar**: o mesmo comando com `--publicar` no fim. Com qualquer falha ou `[preencher: ...]`, não publique: diga o que falta, resolva com ela e rode de novo.
5. **Peça o "pode".** Diga exatamente o que vai acontecer: "vou publicar a página na sua conta da Vercel, no projeto <nome>, e ela fica aberta para qualquer pessoa num endereço que termina em .vercel.app; o endereço final eu confirmo depois de publicar. Posso?". Sem "pode", não publique.
6. **Publique** com `deploy_to_vercel`: `target` `production`, `name` com o nome do projeto e, em `files`, cada arquivo publicado com o conteúdo inteiro: `index.html`, `privacidade.html`, `favicon.svg`, `robots.txt`, `sitemap.xml`, e os binários (`og.png`, `apple-touch-icon.png`, `img/...`) em base64 se a ferramenta aceitar esse formato (campo de codificação no esquema dela). Se ela só aceitar texto, publique os de texto, tire do HTML as tags dos binários que ficaram de fora, embuta a foto da abertura no HTML como `data:` se tiver até 150 KB, e diga que a prévia do WhatsApp fica sem imagem por enquanto. Siga o formato que a ferramenta mostrar. Se só existir `create_deployment`, use-a com os mesmos arquivos. As pastas `previa/`, `perfis/` e `antes/` e os arquivos `.md` não vão.
7. **Acompanhe** com `get_deployment`, a cada 10 segundos, até `READY`, `ERROR` ou `CANCELED`. Com `READY`, o endereço de produção está no `alias` (o domínio do projeto: `<nome>.vercel.app`, ou com um sufixo se esse endereço já era de outra conta na Vercel). Não mande o `url` do deployment: é o endereço daquela publicação, e a Vercel pode pedir login para abri-lo. Com erro, diga o motivo em palavras simples e não tente de novo sem ela pedir.
8. **Se o `alias` for diferente** de `https://<nome>.vercel.app`, troque o endereço nos seis lugares, rode o portão com `--publicar`, explique em uma frase (a prévia do WhatsApp e o Google precisam do endereço certo), peça um novo "pode" e publique de novo no mesmo projeto.
9. **Entregue:** mande o endereço do `alias` e peça para ela abrir no celular e mandar o endereço para ela mesma no WhatsApp, para ver a prévia.
10. **Registre** em `landing/publicacao.md`: data, endereço de produção, nome do projeto e o resultado do portão.
11. **Marque o marco.** Com a publicação em `READY`, marque o marco com o comando `ls-mentoria`, que vem no plugin `ls` da mentoria, no terminal, com o caminho do cofre: `ls-mentoria marco landing "<caminho do cofre>"`. O comando grava `- [x] landing: AAAA-MM-DD` no `Progresso.md` com a data de hoje (cria o arquivo se ele não existe e não mexe se o marco já está marcado) e já manda para a plataforma quando o envio está ligado. Mostre à pessoa a resposta do comando como veio. Se o terminal não achar o `ls-mentoria`, ele está na pasta do plugin `ls`: rode `sh ~/.claude/plugins/cache/ls-company-oficial/ls/<versão>/bin/ls-mentoria marco landing "<caminho do cofre>"`, com a versão mais nova que existir nessa pasta (no PowerShell do Windows, `& "$env:USERPROFILE\.claude\plugins\cache\ls-company-oficial\ls\<versão>\bin\ls-mentoria.cmd" marco landing "<caminho do cofre>"`). Se nada disso rodar, faça à mão: troque a linha `- [ ] landing` por `- [x] landing: AAAA-MM-DD` no `Progresso.md` e não escreva mais nada nele. Sem acesso a arquivos, pule a marcação.

Para publicar de novo depois de um ajuste: mesmo projeto, portão com `--publicar` e novo "pode".

### Modo melhorar a minha landing

Para quem já tem landing (feita na 0.1 ou na 0.2 desta skill, ou fora dela). O upgrade é completo, e nenhum conteúdo dela se perde sem ela decidir.

1. **Ache a página.** `landing/index.html` do cofre, ou o arquivo, a pasta ou o endereço que ela indicar. Endereço na internet: leia com a ferramenta de navegador ou de leitura de página que você tiver e grave o HTML; nunca peça senha de painel nem de hospedagem.
2. **Guarde o antes.** Copie a página como está para `landing/antes/` (com as imagens dela) e rode o portão nessa pasta: `portao.py "<cofre>/landing/antes"`. As capturas do antes ficam em `landing/antes/previa/`.
3. **Faça o inventário** em `landing/inventario.md`: cada texto, link, botão, número, depoimento, logo e imagem da página antiga, com a seção onde estava. É a lista do que não pode sumir.
4. **Separe o que quebra as regras:** número sem prova, depoimento sem autorização, logo de cliente, promessa de resultado, dado de terceiro. Pergunte cada um a ela, uma pergunta por mensagem: fica só com prova ou autorização dela.
5. **Diga em três linhas o que deixa a página amadora hoje**, a partir do relatório do portão e das capturas do antes, em palavras simples.
6. **Siga os passos 3 a 7** com o conteúdo do inventário: pergunte só o que falta (responsável, foto, perfil), recomende os perfis, construa, rode o portão e mostre.
7. **Mostre o antes e o depois:** monte `landing/previa/antes-e-depois.html` com as capturas de `landing/antes/previa/` e de `landing/previa/` lado a lado (celular e computador) e abra para ela. Confira o inventário item por item: cada um está na página nova ou saiu com o "sim" dela. Diga quais saíram e por quê.
8. **Publique** pelo passo 8. Se a página antiga já estava na Vercel, use o mesmo projeto, o que está em `landing/publicacao.md`.

## O que você não faz

- Não desenha a página sem a skill `frontend-design`.
- Não monta página sem a marca do cofre, nem com matiz, fonte ou tom de fora dela. Tons mais claros e mais escuros das cores dela podem.
- Não usa perfil fora dos oito do `perfis.md`, e não escreve código antes de ela escolher o perfil vendo as prévias.
- Não inventa depoimento, número, cliente, logo, selo ou resultado, e não promete resultado que ela não pode provar.
- Não usa foto de banco de imagens, pessoa gerada por IA nem foto de alguém sem autorização.
- Não carrega rastreamento antes do aceite, não põe banner de cookies quando não há rastreamento e não faz formulário sem consentimento.
- Não mostra a página para ela sem passar pelo portão, e não publica com falha ou com "preencher".
- Não publica sem o "pode", e só publica na conta da própria pessoa.
- Não pede senha, token ou código no chat, e não faz login por ela.
- Não instala programa (nem a Vercel CLI, nem Node, nem navegador, nem Lighthouse) e não muda configuração.
- Não põe na página dado pessoal de terceiro sem autorização, nem formulário que guarde dado de visitante.
- Não apaga conteúdo da landing antiga sem o "sim" dela.
- Não usa travessão nem meia-risca.

## O que entrega

- A página em `landing/index.html` e a política em `landing/privacidade.html`, com os arquivos de prévia, ícone e Google, desenhadas com a skill `frontend-design` num dos oito perfis, no tom e com a identidade dela, com nav superior, LGPD, acessibilidade e SEO.
- O perfil e a direção de arte em `landing/direcao.md`, as prévias dos perfis em `landing/perfis/`, as capturas e o relatório do portão em `landing/previa/`.
- No modo melhorar, o antes em `landing/antes/`, o inventário e o `antes-e-depois.html`.
- Com o "pode", a página publicada na Vercel da pessoa, com o endereço, e o registro em `landing/publicacao.md`.
