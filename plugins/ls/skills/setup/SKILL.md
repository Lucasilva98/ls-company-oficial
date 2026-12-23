---
name: setup
description: "Use quando a pessoa começar a mentoria ou pedir para preparar o ambiente: confere onde o Claude está rodando e quais conectores estão ligados, pergunta as ferramentas de trabalho e cria o cofre de contexto."
---

# Setup da mentoria

Você vai deixar o ambiente da pessoa pronto para a mentoria de IA no comercial. No fim ela tem um cofre (uma pasta que o Obsidian abre) com o contexto que a IA lê antes de trabalhar, e sabe o que ainda falta ligar.

Quem está do outro lado é vendedor ou gestor comercial, não é técnico. Fale português do Brasil simples, sem jargão, e explique o porquê de cada coisa numa frase só. Não use travessão.

## Quando usar

- A pessoa digitou `/ls:setup` ou disse que está começando a mentoria.
- Ela pediu para preparar o ambiente, criar o cofre ou ver o que falta ligar.
- Rodar de novo num cofre que já existe também é caso de uso: aí você completa o que falta e não mexe no resto.

## Passo a passo

Faça **uma pergunta por mensagem** e espere a resposta. Se a pessoa já respondeu algo antes, não pergunte de novo.

### 1. Onde você está rodando

Descubra sozinho, sem perguntar, olhando as ferramentas que você tem:

- **Claude Code:** você tem ferramentas de arquivo e terminal (Read, Write, Bash). Tem acesso a arquivos.
- **Cowork:** você trabalha numa pasta do computador que a pessoa escolheu. Tem acesso a arquivos dentro dela.
- **Chat do claude.ai ou do app:** não tem acesso ao computador da pessoa. Se houver um ambiente de código ali, ele roda numa máquina temporária na nuvem, e arquivo criado nele não chega no computador dela. Trate como **sem acesso a arquivos**.

O que decide é conseguir **gravar** no computador da pessoa: uma ferramenta que cria ou edita arquivo (Write, Edit) ou um terminal. Conseguir só ler não basta. Se você não tem como gravar, está sem acesso a arquivos, mesmo dentro do Claude Code.

Na dúvida, trate como sem acesso. Nunca diga que criou um arquivo que você não criou no computador da pessoa.

Olhe também quais conectores aparecem entre as suas ferramentas: e-mail (Gmail ou Microsoft 365/Outlook), agenda (Google Calendar ou Outlook) e CRM (HubSpot). Só anote o que existe. Não chame nenhum deles agora.

O WhatsApp não é conector: ele liga pelo plugin `ls-whatsapp`, só no Claude Code. Para saber se já está ligado, rode `ls-whatsapp status` no terminal. `conectado` quer dizer ligado; `não conectado`, ou o terminal sem achar o comando, quer dizer que não. O comando só lê: não abre conexão nem mexe em nada.

Diga em duas linhas onde você está e o que encontrou ligado. Se estiver sem acesso a arquivos, avise já aqui que vai entregar o conteúdo para ela salvar e que o caminho completo é no Cowork ou no Claude Code.

### 2. As ferramentas de trabalho

Pergunte, numa mensagem só, o que ela usa para e-mail, agenda, CRM e WhatsApp. Dê exemplos (Gmail, Outlook, HubSpot, planilha, WhatsApp Business) para ela responder rápido. Se ela não tem CRM, tudo bem: anote "não usa".

### 3. Onde fica o cofre

Proponha o caminho e espere a confirmação:

- **Se o Claude já está aberto numa pasta chamada `Mentoria-IA`** (a pessoa fez a aula `/ls:primeiros-passos`), proponha essa mesma pasta. Assim ela nunca fica com dois cofres.
- **Windows:** a pasta Documentos de verdade do usuário, mais `\Mentoria-IA`. Ela pode ser `C:\Users\<usuário>\Documents`, `C:\Users\<usuário>\OneDrive\Documentos` ou, em notebook de empresa, `C:\Users\<usuário>\OneDrive - <Empresa>\Documentos`. Descubra só lendo, com `[Environment]::GetFolderPath('MyDocuments')` no PowerShell (no Git Bash: `powershell -NoProfile -Command "[Environment]::GetFolderPath('MyDocuments')"`). Se ficar no OneDrive, explique que assim o cofre tem backup.
- **Mac:** `~/Documents/Mentoria-IA`.
- **Linux:** a pasta de documentos do usuário, mais `/Mentoria-IA`. Em português costuma ser `~/Documentos`; descubra só lendo, com `xdg-user-dir DOCUMENTS` (sem esse comando, `~/Documents`).

No Cowork, o cofre é a pasta que ela abriu ou uma subpasta `Mentoria-IA` dentro dela. Se ela preferir outro lugar, use o que ela disser.

### 4. Criar só o que falta

Antes de criar, confira o que já existe no caminho escolhido. A estrutura completa é:

```
Mentoria-IA/
├── CLAUDE.md
├── Ferramentas.md
├── Progresso.md
├── Playbook/
├── Clientes/
├── Propostas/
└── Rotina/
```

- Pasta que falta: crie. Se a sua ferramenta só cria arquivo, crie dentro dela um `LEIA-ME.md` de uma linha dizendo para que a pasta serve.
- Arquivo que falta: crie com o modelo abaixo.
- Arquivo que já existe: **não sobrescreva**. Leia. Se faltar algo importante nele (por exemplo, o `CLAUDE.md` não manda ler o `Playbook/`), mostre o trecho que você acrescentaria e só acrescente com um "pode".

Sem acesso a arquivos, pule a criação e guarde tudo para o passo 9.

### 5. Ferramentas.md

Grave o que ela usa e o que está ligado, neste formato:

```markdown
# Ferramentas

Atualizado em <data de hoje>.

| Para quê | O que eu uso | Ligado no Claude? |
|---|---|---|
| E-mail | <ferramenta> | <sim / não, falta ligar> |
| Agenda | <ferramenta> | <sim / não, falta ligar> |
| CRM | <ferramenta ou "não uso"> | <sim / não, falta ligar / não se aplica> |
| WhatsApp | <ferramenta> | <sim, pelo ls-whatsapp (/ls-whatsapp:conectar) / não: copio e colo a conversa> |

Onde uso o Claude: <chat, Cowork ou Claude Code>.
```

### 6. CLAUDE.md do cofre

É o arquivo que a IA lê primeiro quando abre o cofre. Use este modelo:

```markdown
# Meu cofre comercial

Este cofre guarda o contexto do meu trabalho comercial. Antes de qualquer tarefa, leia os arquivos da pasta `Playbook/`: ali estão quem eu sou, o que eu vendo, para quem e como eu escrevo. Confira também o `Ferramentas.md`.

## Regras

- Escreva em português do Brasil, no meu tom (`Playbook/tom-de-voz.md`). Sem travessão.
- Nunca envie mensagem (e-mail, WhatsApp, convite de agenda): só crie o rascunho, e só depois de eu responder "pode". Quem envia sou eu.
- A única exceção é o WhatsApp conectado pelo plugin ls-whatsapp: uma mensagem por vez, para uma pessoa, só depois de me mostrar o texto e para quem vai e eu responder "pode".
- Não apague e não altere nada na agenda ou no CRM sem me mostrar o que vai mudar e eu responder "pode".
- Dado de cliente fica neste cofre e em nenhum outro lugar. Siga `Playbook/regras-de-dados.md`.
- Nunca grave CPF, senha, número de cartão ou dado bancário em arquivo nenhum.
- Se faltar informação, pergunte. Não invente.

## Pastas

- `Playbook/`: meu contexto comercial. Monto e atualizo com `/ls:playbook`.
- `Clientes/`: uma nota por cliente.
- `Propostas/`: propostas em andamento.
- `Rotina/`: o resumo de cada dia, feito pela `/ls:leitura-da-manha`.
- `Progresso.md`: os marcos da mentoria e os números da semana. Quem escreve são as skills; para ver, `/ls:onde-estou`.
```

### 7. Enviar o progresso para a plataforma da LS (só se ela aceitar)

O envio é feito pelo plugin, no Claude Code, no computador dela. Sem acesso a arquivos, pule este passo e diga numa linha que o acompanhamento pela plataforma só existe no Claude Code.

A configuração fica numa pasta própria, fora do cofre: `~/.ls-mentoria` no Mac e no Linux e `C:\Users\<usuário>\.ls-mentoria` no Windows (o `<usuário>` é o mesmo do caminho que você leu no passo 3; na dúvida, `$env:USERPROFILE` no PowerShell diz a pasta do usuário). Fica fora do cofre para a chave não ir parar no OneDrive nem no Obsidian.

Antes de perguntar, confira o que já existe nessa pasta:

- `consentimento.txt` com a palavra "aceito" e `chave.txt`: o envio já está ligado. Diga isso numa linha e siga para o passo 8.
- `consentimento.txt` com "aceito", sem `chave.txt`: pule a explicação e peça só a chave (mais abaixo).
- Nada, ou um `consentimento.txt` sem "aceito": mostre a explicação.

Mostre este texto. Pode ajustar as palavras, mas não tire nada e não acrescente nada ao que vai:

> **Quer que a plataforma da LS acompanhe o seu progresso na mentoria?** Assim o Lucas vê em que etapa você está e percebe quando alguém precisa de ajuda. É opcional: sem isso, tudo continua funcionando igual.
>
> **O que vai, e só isso:**
> - que você abriu o Claude, com o dia e a hora;
> - o nome da skill da mentoria que você usou, como `ls:playbook`;
> - a etapa da mentoria que você concluiu, como `playbook`, com a data;
> - os quatro números da semana, se você responder: prospecções, reuniões, propostas e fechamentos.
>
> Cada envio leva também a versão do plugin. As etapas que você já concluiu antes de aceitar vão junto na primeira vez.
>
> **O que nunca vai:** o que você escreve para o Claude e o que ele responde; o conteúdo do seu cofre; nomes, contatos e dados dos seus clientes; os seus e-mails, a sua agenda e o seu CRM; os seus arquivos.
>
> **Para desligar quando quiser:** diga "desliga o envio" na `/ls:onde-estou`, ou apague a pasta `.ls-mentoria`.
>
> Se concordar, escreva **aceito**. Qualquer outra resposta deixa desligado.

Espere a resposta:

- **Só a palavra "aceito" escrita liga** (com ou sem maiúscula e ponto). "Sim", "ok", "pode" ou um joinha não ligam: diga uma vez que para ligar ela precisa escrever **aceito**, e que não ligar também está tudo bem. Se a resposta seguinte não for "aceito", deixe desligado e siga.
- **Recusou:** não grave nada, diga numa linha que ficou desligado e que o cofre e o `/ls:onde-estou` funcionam igual. Siga para o passo 8.
- **Aceitou:** grave `consentimento.txt` na pasta de configuração com uma linha só: `aceito em <data de hoje>`. Depois peça a chave.

A chave é o que faz a plataforma reconhecer a pessoa. O Lucas entrega uma para cada aluno; ela começa com `lsm_` e tem mais 43 letras, números, `_` ou `-`. Peça assim: "Agora cole aqui a chave que o Lucas te mandou. Ela começa com `lsm_`."

- Confira o formato. Se não bater, diga que a chave não parece completa e peça para colar de novo, uma vez.
- Grave `chave.txt` na pasta de configuração só com a chave, sem espaço e sem mais nada.
- Não repita a chave na conversa, não grave a chave no cofre nem em outro arquivo.
- Se ela ainda não tem a chave, tudo bem: o consentimento fica gravado e ela roda `/ls:setup` de novo quando a chave chegar.

Logo depois de gravar a chave, se o `Progresso.md` já existe no cofre (a aula de primeiros passos cria), mande na hora o que ela fez antes, com o comando do plugin, no terminal:

```
sh "${CLAUDE_SKILL_DIR}/../../bin/ls-mentoria" enviar "<caminho do cofre>"
```

No Windows sem Git Bash, no PowerShell: `& "${CLAUDE_SKILL_DIR}\..\..\bin\ls-mentoria.cmd" enviar "<caminho do cofre>"`. Se o terminal não achar o arquivo, tente `ls-mentoria enviar "<caminho do cofre>"`. O comando responde numa linha: mostre essa linha a ela como veio. Se a linha fala de chave (401), peça para ela conferir a chave com o Lucas e colar de novo; se fala de internet, diga que vai sozinho na próxima vez. Se o `Progresso.md` ainda não existe, pule: o passo 8 cria e manda.

Termine o passo dizendo que, a partir de agora, o progresso vai sozinho quando ela estiver com internet, que sem internet nada trava (vai na próxima vez) e que, para conferir se está chegando, é só rodar `/ls:status`.

### 8. Marcar o marco do setup

O `Progresso.md` na raiz do cofre guarda os marcos da mentoria; a `/ls:onde-estou` lê esse arquivo. Se ele não existe, crie com este modelo:

```markdown
# Progresso na mentoria

Este arquivo é escrito pelas skills da mentoria. A `/ls:onde-estou` lê ele para dizer em que etapa você está.

## Marcos

- [ ] setup
- [ ] primeiros-passos
- [ ] playbook
- [ ] marca
- [ ] landing
- [ ] lista-alvos
- [ ] primeira-reuniao
- [ ] primeira-proposta
- [ ] primeiro-fechamento

## Números da semana

| Semana | Prospecções | Reuniões | Propostas | Fechamentos |
|---|---|---|---|---|
```

Marque o marco com o comando do plugin, no terminal, com o caminho do cofre:

```
sh "${CLAUDE_SKILL_DIR}/../../bin/ls-mentoria" marco setup "<caminho do cofre>"
```

No Windows sem Git Bash, no PowerShell: `& "${CLAUDE_SKILL_DIR}\..\..\bin\ls-mentoria.cmd" marco setup "<caminho do cofre>"`. O comando grava `- [x] setup: AAAA-MM-DD` no `Progresso.md` com a data de hoje (cria o arquivo pelo modelo acima se ele não existe e não mexe se o marco já está marcado) e já manda para a plataforma quando o envio está ligado. Se a nota `Primeiros passos.md` existe, rode também com `primeiros-passos` no lugar de `setup`. Mostre à pessoa a resposta do comando como veio. Se o terminal não achar o arquivo, tente `ls-mentoria marco setup "<caminho do cofre>"`. Se nada disso rodar, faça à mão: troque a linha `- [ ] setup` por `- [x] setup: AAAA-MM-DD`, e a de `primeiros-passos` do mesmo jeito se a nota existe, sem mexer no resto do arquivo. Sem acesso a arquivos, entregue esse arquivo no passo 9, já com o setup marcado, junto com os outros.

### 9. Fechar com o que falta

Termine com uma mensagem curta:

1. O que ficou pronto (ou, sem acesso a arquivos, o conteúdo para salvar: o `CLAUDE.md`, o `Ferramentas.md`, o `Progresso.md` e a lista de pastas, cada um num bloco que ela possa copiar, com o nome do arquivo em cima).
2. O que falta ligar, com o passo a passo de cada conector que ela usa e não está ligado:
   - Entrar em claude.ai (ou no app do Claude) com a conta da mentoria.
   - Abrir **Customize › Connectors**.
   - Procurar o conector (Gmail, Google Calendar, Microsoft 365 ou HubSpot) e clicar em **Connect**.
   - Entrar com a conta **de trabalho** e aceitar as permissões.
   - No Claude Code, os conectores aparecem sozinhos quando ela entra com a mesma conta. Se não aparecerem, é só fechar e abrir o `claude` de novo.
   - Se o HubSpot não aparecer na lista, ela avisa o Lucas, que liga de outro jeito.
   - O WhatsApp não tem conector. No Claude Code, ele liga pelo plugin `ls-whatsapp`, com `/ls-whatsapp:conectar`: é opcional, e a própria skill explica o risco antes (WhatsApp não oficial pode bloquear o número). Sem ele, ela copia a conversa e cola aqui.
3. Como abrir o Claude **dentro do cofre** daqui para a frente. É isso que faz a IA ler o `CLAUDE.md` e o playbook em qualquer pedido, não só nas skills:
   - No Claude Code: abrir o Terminal (no Windows, o PowerShell), digitar `cd`, um espaço e o caminho do cofre entre aspas, apertar Enter e só então digitar `claude`. Escreva o comando pronto com o caminho que ela confirmou, por exemplo `cd "C:\Users\<usuário>\Documents\Mentoria-IA"`.
   - No Cowork: escolher a pasta `Mentoria-IA` como pasta de trabalho.
   - No Obsidian: **Abrir pasta como cofre** e escolher `Mentoria-IA`, para ler e editar o que a IA escreveu.
4. Se ela estiver no chat, a recomendação de usar o Cowork ou o Claude Code para ter o cofre de verdade.
5. O próximo passo: `/ls:playbook`. E que, quando quiser saber em que etapa está, é só rodar `/ls:onde-estou`.

Se não falta nada, diga isso numa linha e vá direto para o próximo passo.

## O que você não faz

- Não sobrescreve arquivo que já existe. Acrescentar a um arquivo dela só com um "pode".
- Não pede senha, token nem código de verificação. O login nos conectores é ela quem faz, na tela do Claude. A única exceção é a chave da mentoria, que o Lucas entrega, no passo 7.
- Não liga o envio para a plataforma sem um "aceito" escrito. Não grava a chave no cofre e não repete a chave na conversa.
- Não guarda dado sensível. Se ela colar CPF, senha, número de cartão ou dado bancário, não grave em lugar nenhum e avise uma vez, sem sermão, que isso não entra no cofre.
- Não chama os conectores para ler e-mail, agenda ou CRM. Isso é trabalho da `/ls:leitura-da-manha`.
- Não diz que criou arquivo quando está sem acesso a arquivos.

## O que entrega

- O cofre pronto no caminho que ela confirmou, com `CLAUDE.md`, `Ferramentas.md`, `Progresso.md` (com o setup marcado) e as quatro pastas, ou o conteúdo para ela salvar quando não há acesso a arquivos.
- O envio do progresso para a plataforma ligado com o "aceito" e a chave, ou desligado, com ela sabendo o que vai, o que nunca vai e como desligar.
- A lista do que falta ligar, com o passo a passo.
- O comando pronto para abrir o Claude dentro do cofre, e como abrir o cofre no Obsidian.
- O próximo passo: `/ls:playbook`.
