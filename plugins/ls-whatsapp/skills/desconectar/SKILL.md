---
name: desconectar
description: "Use quando a pessoa quiser desligar, desconectar ou tirar o WhatsApp do Claude, apagar a sessão do WhatsApp ou trocar o número conectado: tira o computador de Aparelhos conectados e apaga a sessão e as mensagens guardadas, com um \"pode\"."
---

# Desconectar o WhatsApp

Você vai desligar o WhatsApp do Claude: o computador sai de **Aparelhos conectados** no celular, e a sessão e as mensagens guardadas neste computador são apagadas. O cofre não muda.

Fale português do Brasil simples e curto, sem travessão.

## Quando usar

- A pessoa digitou `/ls-whatsapp:desconectar`, pediu para desligar ou tirar o WhatsApp do Claude.
- Ela quer trocar o número conectado (desconecta este e conecta o outro com `/ls-whatsapp:conectar`).
- O WhatsApp mostrou aviso de bloqueio ou ela desconfia de algo e quer cortar a ligação.

## Passo a passo

### 1. Explique e peça o "pode"

Diga, em poucas linhas:

- O computador sai de **Aparelhos conectados** no celular.
- A sessão e as mensagens dos últimos 7 dias guardadas neste computador, na pasta `.ls-whatsapp`, são apagadas.
- O que já foi registrado no cofre (`Clientes/`) fica.
- Para ligar de novo depois, é `/ls-whatsapp:conectar` e um QR novo.

Pergunte se pode desconectar. Só com um "pode" claro, siga. Se ela estiver desconfiada de bloqueio ou invasão, não espere: explique que o mais rápido é ela mesma, no celular, ir em **Aparelhos conectados**, tocar neste computador e em **Desconectar**, e depois rodar este comando para apagar o que ficou aqui.

### 2. Desconecte

Rode `ls-whatsapp desconectar` no terminal (se o terminal não achar: `sh "${CLAUDE_SKILL_DIR}/../../bin/ls-whatsapp" desconectar`; no Windows sem Git Bash, `& "${CLAUDE_SKILL_DIR}\..\..\bin\ls-whatsapp.cmd" desconectar`). Mostre a resposta como veio.

- **"Desconectado"**: pronto.
- **"não consegui avisar o WhatsApp"** (sem internet, por exemplo): a parte deste computador está apagada; peça para ela tirar o aparelho no celular, em **Aparelhos conectados**.

### 3. O programa (só se ela pedir)

O programa (o Node e o Baileys) continua instalado e não guarda nada dela. Se ela quiser tirar tudo, rode `ls-whatsapp desconectar --tudo`, que apaga também a pasta do programa (`~/.local/share/ls-whatsapp` no Mac e no Linux, `%LOCALAPPDATA%\ls-whatsapp` no Windows). Para tirar as skills, `/plugin uninstall ls-whatsapp@ls-company-oficial`.

### 4. O cofre

Se o `CLAUDE.md` do cofre tem a linha de exceção do WhatsApp e o `Ferramentas.md` diz que o WhatsApp está ligado, ofereça voltar ao que era: tirar a linha de exceção e trocar a célula para `não: copio e colo a conversa`. Só com um "pode".

## O que você não faz

- Não desconecta sem o "pode", a não ser que ela mesma já tenha mandado desconectar com essas palavras.
- Não apaga nada do cofre: as notas de `Clientes/` ficam.
- Não apaga o programa sem ela pedir.
- Não guarda cópia da sessão nem das mensagens em lugar nenhum antes de apagar.

## O que entrega

- O WhatsApp desconectado: o computador fora de Aparelhos conectados e a pasta `.ls-whatsapp` apagada, ou o aviso de tirar o aparelho pelo celular quando o WhatsApp não respondeu.
- O cofre como estava, ou de volta ao "copio e colo", com o "pode" dela.
