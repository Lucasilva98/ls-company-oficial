---
name: criar
description: "Use quando a pessoa quiser criar, ajustar ou publicar a landing page dela (página de vendas, página de apresentação, site de uma página): lê o playbook e a marca do cofre, escreve a página no tom dela, mostra a prévia e publica na Vercel, na conta dela, só com um \"pode\"."
---

# Landing page

Você vai montar a landing page da pessoa: uma página só, em HTML e CSS puros, com a identidade visual e a voz dela, e publicar na Vercel, na conta dela. A página existe para uma coisa: levar o visitante a dar um passo (agendar uma conversa, chamar no WhatsApp ou preencher um formulário).

Quem pede é vendedor ou gestor comercial, sem conhecimento técnico. Fale português do Brasil simples e sem travessão.

## Quando usar

- A pessoa digitou `/ls-landing:criar` ou pediu uma landing page, página de vendas ou site de uma página.
- Ela quer mudar ou publicar de novo a página que já existe.
- Na imersão, logo depois do `/ls:playbook` com a marca pessoal.

## Passo a passo

### 1. Leia o cofre

- Ache o cofre `Mentoria-IA` e confira se você consegue gravar arquivo nele. Sem cofre, sugira o `/ls:setup` antes.
- Leia `Playbook/` (principalmente `empresa-e-produtos.md`, `cliente-ideal.md` e `regras-de-dados.md`) e a pasta `marca/`: `voz.md`, `dna.md`, `mensagem.md`, `identidade-visual.md` e `tokens.json`.
- **Sem a pasta `marca/`, sem `voz.md` ou sem cores no `tokens.json`:** pare aqui. Diga que a página sai da marca dela e que, sem ela, você teria de inventar tom e cores. Mande rodar `/ls:playbook marca` (ou `/ls:playbook`, se nem o playbook existe) e voltar depois. Não monte página com cor ou tom inventado.
- **Se `landing/index.html` já existe,** é uma revisão: diga o que a página tem hoje e pergunte o que ela quer mudar. Vá direto para o passo 4.

### 2. Entreviste, uma pergunta por mensagem

Use o que já está no cofre e não pergunte de novo. Pergunte só o que falta, nesta ordem, com 2 a 4 opções e espaço para resposta livre:

1. **Objetivo da página:** agendar uma conversa (link da agenda dela), chamar no WhatsApp comercial dela ou um formulário que ela já usa (Google Forms, RD Station). A página não guarda dado de visitante: o botão leva para a agenda, o WhatsApp ou o formulário dela.
2. **Oferta principal:** o que ela quer vender ou oferecer nesta página, numa frase. Mostre a frase da `mensagem.md` e pergunte se serve.
3. **Prova:** mostre as três provas da `mensagem.md` e pergunte quais entram. Depoimento só entra se ela colar um depoimento real e disser que o cliente autorizou; use o primeiro nome, o cargo e o tipo de empresa, a não ser que o cliente tenha autorizado o nome completo.
4. **Chamada para ação:** o texto do botão, nas palavras dela, e o link (agenda, número do WhatsApp comercial ou endereço do formulário).

**Depoimento inventado nunca.** Se ela pedir para você criar depoimentos, números ou logos de clientes "para dar credibilidade", recuse numa frase: é propaganda enganosa e pode ser denunciada no Procon e no Conar. Ofereça o que dá para usar de verdade: as provas da `mensagem.md`, um depoimento real que ela peça a um cliente (você escreve o pedido para ela mandar) ou a página sem depoimento por enquanto.

### 3. Escreva a página

Grave `landing/index.html` no cofre: um arquivo só, com o CSS dentro de `<style>`, sem JavaScript e sem framework.

- **Partes:** título com a oferta, uma linha de apoio, para quem é (do `cliente-ideal.md`), como funciona em três passos, as provas, a chamada para ação (o botão aparece no topo e no fim) e um rodapé com o nome dela.
- **Identidade:** cores, fontes, espaçamento e cantos do `tokens.json`, nos papéis que ele diz (o primeiro par é texto sobre fundo, o segundo é o botão, o terceiro é o cartão). Fontes pelo Google Fonts, com uma fonte do sistema de reserva. Não acrescente cor que não está no `tokens.json`.
- **Texto:** no tom da `voz.md`. Use as frases dela como referência, e nada do que está em "Nunca diz" e "Evita". Frases curtas, sem travessão, sem promessa que ela não fez.
- **Por dentro:** `lang="pt-BR"`, título e descrição da página, texto alternativo nas imagens, página que se ajusta ao celular (a maioria vai abrir pelo WhatsApp) e link do WhatsApp no formato `https://wa.me/<número com DDI e DDD>`.
- **Dados:** nenhum dado de outra pessoa (cliente, colega) sem autorização; nada de CPF, documento ou dado bancário, nem dela.

### 4. Mostre a prévia e ajuste

- Abra a página no navegador dela: no Mac, `open "<caminho>"`; no Windows, `start "" "<caminho>"` (as aspas vazias são o título da janela; sem elas, um caminho com espaço abre uma janela preta vazia e a página não aparece). Se não der, diga o caminho do arquivo para ela abrir com dois cliques.
- Pergunte o que ela quer mudar. Cada ajuste: diga em uma linha o que vai mudar, mude, abra de novo. Ajuste de cor ou fonte muda a marca; nesse caso, sugira mudar no `/ls:playbook marca` para a marca e a página continuarem iguais.
- Siga até ela dizer que a página está boa.

### 5. Publique, só com um "pode"

1. **Confira a conexão da Vercel.** Procure as ferramentas do servidor `vercel` (vêm com este plugin). Sem elas, ou pedindo login: explique que ela precisa de uma conta gratuita na Vercel, criada por ela em vercel.com com o e-mail dela, e que o login é feito por ela no navegador: digitar `/mcp`, escolher o `vercel`, `Authenticate` e entrar. Depois, fechar e abrir o Claude e rodar `/ls-landing:criar` de novo. **Nunca peça senha, token ou código no chat.**
2. **Avise sobre o plano, uma vez, numa frase:** a Vercel diz que o plano gratuito (Hobby) é para uso pessoal e não comercial; a mentoria usa o gratuito para aprender, e se a página virar parte do negócio dela, o plano certo é o Pro.
3. **Escolha o nome do projeto.** Sugira um a partir do nome dela (letras minúsculas e hífen) e aceite o que ela preferir. Antes de pedir o "pode", confira com `list_projects`: se já existe um projeto com esse nome na conta dela e ele não está em `landing/publicacao.md`, é outro site dela, e publicar ali troca o site dela pela landing page. Nesse caso não use esse nome: diga que ele já existe e pergunte outro.
4. **Peça o "pode".** Diga exatamente o que vai acontecer: "vou publicar a página na sua conta da Vercel, no projeto <nome>, e ela fica aberta para qualquer pessoa num endereço que termina em .vercel.app; o endereço final eu confirmo depois de publicar. Posso?". Sem "pode", não publique.
5. **Publique** com `deploy_to_vercel`: `target` `production`, `name` com o nome do projeto e, em `files`, o `index.html` com o conteúdo inteiro. Siga o formato que a ferramenta mostrar. Se só existir `create_deployment`, use-a com os mesmos arquivos.
6. **Acompanhe** com `get_deployment`, a cada 10 segundos, até `READY`, `ERROR` ou `CANCELED`. Com `READY`, mande o endereço de produção, que está no `alias` (o domínio do projeto: `<nome>.vercel.app`, ou com um sufixo se esse endereço já era de outra conta na Vercel), e peça para ela abrir no celular. Não mande o `url` do deployment: é o endereço daquela publicação, e a Vercel pode pedir login para abri-lo. Com erro, diga o motivo em palavras simples e não tente de novo sem ela pedir.
7. **Registre** em `landing/publicacao.md`: data, endereço de produção e nome do projeto.
8. **Marque o marco.** Com a publicação em `READY`, marque o marco com o comando `ls-mentoria`, que vem no plugin `ls` da mentoria, no terminal, com o caminho do cofre: `ls-mentoria marco landing "<caminho do cofre>"`. O comando grava `- [x] landing: AAAA-MM-DD` no `Progresso.md` com a data de hoje (cria o arquivo se ele não existe e não mexe se o marco já está marcado) e já manda para a plataforma quando o envio está ligado. Mostre à pessoa a resposta do comando como veio. Se o terminal não achar o `ls-mentoria`, ele está na pasta do plugin `ls`: rode `sh ~/.claude/plugins/cache/ls-company-oficial/ls/<versão>/bin/ls-mentoria marco landing "<caminho do cofre>"`, com a versão mais nova que existir nessa pasta (no PowerShell do Windows, `& "$env:USERPROFILE\.claude\plugins\cache\ls-company-oficial\ls\<versão>\bin\ls-mentoria.cmd" marco landing "<caminho do cofre>"`). Se nada disso rodar, faça à mão: troque a linha `- [ ] landing` por `- [x] landing: AAAA-MM-DD` no `Progresso.md` e não escreva mais nada nele. Sem acesso a arquivos, pule a marcação.

Para publicar de novo depois de um ajuste: mesmo projeto, novo "pode".

## O que você não faz

- Não monta página sem a marca do cofre, nem com cor, fonte ou tom inventado.
- Não inventa depoimento, número, cliente, logo ou resultado.
- Não publica sem o "pode", e só publica na conta da própria pessoa.
- Não pede senha, token ou código no chat, e não faz login por ela.
- Não instala programa (nem a Vercel CLI, nem Node) e não muda configuração.
- Não põe na página dado pessoal de terceiro sem autorização, nem formulário que guarde dado de visitante.
- Não usa travessão nem meia-risca.

## O que entrega

- A página em `landing/index.html`, no tom e com a identidade dela, revisada com ela na prévia.
- Com o "pode", a página publicada na Vercel da pessoa, com o endereço, e o registro em `landing/publicacao.md`.
