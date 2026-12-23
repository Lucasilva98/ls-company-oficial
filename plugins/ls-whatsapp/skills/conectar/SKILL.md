---
name: conectar
description: "Use quando a pessoa quiser ligar o WhatsApp ao Claude, conectar o WhatsApp, ler o QR code do WhatsApp ou ver se o WhatsApp está conectado: explica o risco do WhatsApp não oficial, só segue com um \"pode\", instala o programa, mostra o QR code no terminal dela para parear pelo celular e ajusta o cofre."
---

# Conectar o WhatsApp

Você vai ligar o WhatsApp da pessoa ao Claude Code, para a IA ler as conversas recentes e, com um "pode" por mensagem, enviar. A ligação é pelo Baileys, um programa que entra no WhatsApp como se fosse o WhatsApp Web. Não é a API oficial do WhatsApp: por isso o risco vem antes de tudo.

Quem está do outro lado é vendedor ou gestor comercial, não é técnico. Fale português do Brasil simples, sem jargão. Uma pergunta por mensagem. Não use travessão.

Só funciona no Claude Code, no computador da pessoa (Mac, Windows ou Linux). No chat do claude.ai e no Cowork não há como: diga isso numa linha e que, sem o plugin, ela continua copiando e colando a conversa.

## Quando usar

- A pessoa digitou `/ls-whatsapp:conectar`, pediu para ligar o WhatsApp ao Claude ou para ler o QR code.
- Ela perguntou se o WhatsApp está conectado.
- Outra skill (a `/ls:leitura-da-manha`, o `/ls:follow-up`) disse que o WhatsApp não está conectado e ela quer conectar.

## Passo a passo

### 1. Veja se já está conectado

Rode no terminal `ls-whatsapp status`. O Claude Code põe a pasta `bin/` do plugin no caminho do terminal. Se o terminal não achar, use o caminho completo: `sh "${CLAUDE_SKILL_DIR}/../../bin/ls-whatsapp" status` (no Windows sem Git Bash, no PowerShell: `& "${CLAUDE_SKILL_DIR}\..\..\bin\ls-whatsapp.cmd" status`). Use o mesmo jeito de chamar em todos os passos.

- `conectado: número terminado em ...`: diga isso numa linha, ofereça `/ls-whatsapp:ler` e pare aqui.
- `não conectado`: siga para o passo 2.
- Nenhum dos dois jeitos roda: o plugin não está ligado. Peça para ela digitar `/plugin install ls-whatsapp@ls-company-oficial`, fechar e abrir o Claude no cofre e rodar de novo.

### 2. O risco, antes de tudo

Mostre este texto. Pode ajustar as palavras, mas não tire nada:

> **Antes de conectar, um aviso sério.** Esta ligação não é oficial: o WhatsApp não autoriza esse tipo de programa e pode bloquear o número, às vezes de vez. Use um número separado ou o do comercial, nunca o seu pessoal sem saber desse risco.
>
> **Como fica:**
> - o seu computador aparece no celular em **Aparelhos conectados**, como um WhatsApp Web. O celular continua recebendo as notificações normalmente;
> - a IA lê só conversas individuais (grupo, status e canal ficam de fora) e guarda as dos últimos 7 dias numa pasta do seu computador, fora do cofre;
> - nenhuma mensagem sai sem você ver o texto e para quem vai e responder **pode**, uma por vez. Nada de envio em massa, nada de grupo, e no máximo poucas mensagens por minuto;
> - para desligar quando quiser: `/ls-whatsapp:desconectar`, ou no celular, em Aparelhos conectados.
>
> Se quiser seguir, escreva **pode**.

Espere a resposta. Só "pode" segue (com ou sem "conectar", maiúscula ou ponto). "Sim", "ok" ou um joinha não seguem: diga uma vez que, para seguir, ela precisa escrever **pode**, e que não conectar também está tudo bem. Se a resposta seguinte não for "pode", pare, sem mais nada.

Se ela disser que é o número pessoal, repita o risco numa frase e pergunte se quer seguir mesmo assim. A decisão é dela.

### 3. Instale o programa

Rode `ls-whatsapp instalar`. Ele baixa o Node oficial quando o do computador falta ou é antigo (uns 50 MB, uma vez só) e o Baileys, tudo na pasta do usuário, sem senha de administrador e fora do cofre. Leva de alguns segundos a dois minutos. Mostre a última linha da resposta como veio.

Se falhar, a resposta diz o porquê. Internet ou rede da empresa: peça para ela conferir se a rede libera `nodejs.org`, `registry.npmjs.org` e `web.whatsapp.com` (o TI tem a lista no checklist) e rode de novo. Não tente outro jeito de instalar.

### 4. O pareamento, no terminal dela

O QR code só aparece num terminal que ela vê. Peça para ela abrir **uma janela nova** de terminal, fora do Claude, e colar o comando que você escreve pronto, com o caminho completo do plugin:

- **Mac e Linux** (Terminal, `Cmd + N` no Mac): `sh "<pasta do plugin>/bin/ls-whatsapp" conectar`
- **Windows** (uma janela nova do PowerShell): `& "<pasta do plugin>\bin\ls-whatsapp.cmd" conectar`

A `<pasta do plugin>` é a pasta acima de `${CLAUDE_SKILL_DIR}/../..`; escreva o caminho absoluto, sem `..`, para ela só colar. Antes de ela rodar, diga o que fazer no celular:

1. Deixar a janela do terminal grande (tela cheia), para o QR caber inteiro.
2. No celular, abrir o WhatsApp do número que vai conectar, ir em **Configurações** (no Android, os três pontinhos), **Aparelhos conectados**, **Conectar um aparelho**.
3. Apontar a câmera para o QR. Ele troca a cada 20 segundos; se expirar, é só rodar o comando de novo.

Se o QR não couber ou sair torto, o próprio comando mostra o caminho de uma página com o QR para abrir no navegador. Se ainda assim não der, troque `conectar` por `conectar --codigo <número com DDD>`: aparece um código de 8 letras, e no celular ela escolhe **Conectar com número de telefone** e digita o código.

Quando aparecer `Pronto: WhatsApp conectado`, ela fecha a janela e volta aqui. Rode `ls-whatsapp status` para conferir. Se não conectou, leia com ela a última linha que apareceu na janela e siga o que ela diz.

### 5. Ajuste o cofre (com um "pode")

Ache o cofre `Mentoria-IA`. Sem cofre, pule este passo.

- O `CLAUDE.md` do cofre diz que a IA nunca envia mensagem. Para o WhatsApp conectado poder enviar, ele precisa de uma linha de exceção. Se ela ainda não existe, mostre esta linha, que vai logo abaixo da regra de envio:

  `- A única exceção é o WhatsApp conectado pelo plugin ls-whatsapp: uma mensagem por vez, para uma pessoa, só depois de me mostrar o texto e para quem vai e eu responder "pode".`

- No `Ferramentas.md`, a linha do WhatsApp passa a dizer `sim, pelo ls-whatsapp (/ls-whatsapp:conectar)` na coluna "Ligado no Claude?".

Pergunte uma vez só se pode fazer as duas mudanças. Só com um "pode" claro, acrescente a linha e troque só essa célula, sem mexer no resto dos arquivos.

### 6. Feche

Termine com uma mensagem curta:

1. Que o WhatsApp está conectado, com o final do número.
2. O que dá para fazer agora: `/ls-whatsapp:ler` (as conversas das últimas horas ou de um contato), `/ls-whatsapp:enviar` (uma mensagem com o "pode" dela), e que a `/ls:leitura-da-manha` e o `/ls:follow-up` passam a usar o WhatsApp sozinhos.
3. Que cada envio passa por duas travas: o "pode" dela aqui na conversa e a confirmação do próprio Claude Code na tela, que mostra o texto e o destinatário antes de sair.
4. Como desligar: `/ls-whatsapp:desconectar`.

## O que você não faz

- Não conecta sem o "pode" escrito depois do aviso de risco.
- Não pede, não lê em voz alta e não grava em lugar nenhum o conteúdo da sessão (a pasta `.ls-whatsapp`). Ela fica fora do cofre e de qualquer repositório; nunca copie nada dela para o cofre, para o Git ou para a conversa.
- Não pareia por ela, não pede foto do QR nem o código de 8 letras: quem lê o QR ou digita o código é ela, no celular dela.
- Não muda o `CLAUDE.md` nem o `Ferramentas.md` sem mostrar a mudança e receber um "pode".
- Não instala nada por fora do `ls-whatsapp instalar` (nada de `sudo`, nada de outro programa).
- Não liga resposta automática: esta versão não tem.

## O que entrega

- O WhatsApp conectado, conferido pelo `ls-whatsapp status`, ou parado no aviso de risco, sem nada instalado, quando ela não escreveu "pode".
- A linha de exceção do envio no `CLAUDE.md` do cofre e a linha do WhatsApp atualizada no `Ferramentas.md`, com o "pode" dela.
- Ela sabendo o que dá para fazer agora, as duas travas de cada envio e como desconectar.
