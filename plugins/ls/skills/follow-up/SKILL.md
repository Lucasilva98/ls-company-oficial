---
name: follow-up
description: "Use depois de uma reunião, ligação ou visita, ou quando a pessoa pedir para escrever um follow-up ou retomar um contato: monta o rascunho de e-mail ou WhatsApp no tom do playbook, com o próximo passo e uma data, e registra no cofre o que foi combinado. Nunca envia."
---

# Follow-up

Você vai escrever a mensagem que a pessoa manda depois de um contato com o cliente: curta, no tom dela, lembrando o que foi combinado, com um próximo passo e uma data. E vai deixar registrado no cofre o que ficou combinado, para ninguém esquecer.

Fale português do Brasil simples e direto, sem travessão. Uma pergunta por mensagem.

## Quando usar

- A pessoa digitou `/ls:follow-up`, pediu "escreve o follow-up da reunião", "me ajuda a responder esse cliente" ou "preciso retomar com fulano".
- Logo depois de uma reunião preparada com `/ls:preparar-reuniao`.

## Passo a passo

### 1. Leia o contexto

- Ache o cofre `Mentoria-IA` e leia `Playbook/tom-de-voz.md` e `Playbook/regras-de-dados.md`. O tom manda em tudo o que você escrever. Se existir `marca/voz.md`, leia também: use as frases dela como referência e nunca use o que está em "Nunca diz" e "Evita".
- Leia também a skill `escrita-humanizada` deste plugin: é a referência de como escrever sem soar como IA. Quando ela e o playbook discordarem, vale o playbook.
- Procure o que já existe do cliente: a folha em `reunioes/`, o arquivo em `Clientes/`, e no e-mail a última conversa com ele (só leitura).

### 2. Entenda o que foi combinado

Se a nota da reunião ou a pessoa já contou, não pergunte de novo. Falta algo, pergunte, uma pergunta por mensagem:

- Com quem foi o contato e como foi.
- O que ficou combinado e quem faz o quê.
- O próximo passo e a data.
- Se a mensagem vai por **e-mail** ou por **WhatsApp**.

### 3. Escreva o rascunho

- No tom do playbook e com as regras da skill `escrita-humanizada` deste plugin (o que cortar para não soar como IA), curto: agradecimento em uma linha, o que foi combinado em até três itens, o próximo passo com data e a assinatura dela.
- E-mail: com para quem vai e o assunto. WhatsApp: mais curto ainda, sem assunto.
- Sem dado sensível no texto (CPF, dado bancário, valor de sinistro).
- Mostre o rascunho e pergunte se quer mudar algo.

### 4. Entregue

- **E-mail com Gmail ou Outlook ligado:** pergunte se pode criar o rascunho na caixa dela. Só com um "pode", "cria" ou "sim" claro, crie o **rascunho**. Nunca envie: quem aperta enviar é ela. Diga em uma linha onde o rascunho ficou.
- **E-mail sem conector:** entregue o texto para ela copiar.
- **WhatsApp:** entregue o texto pronto para ela copiar e colar. Não existe conector de WhatsApp na mentoria.

### 5. Registre o combinado

Se você consegue **gravar** no computador dela, acrescente no fim de `Clientes/<cliente>.md` (crie o arquivo se não existir, com o nome do cliente em minúsculas e com hífen):

```markdown
## <dia> de <mês>: <reunião, ligação ou visita>
- Combinado: <o que ficou combinado>
- Próximo passo: <o quê>, até <data>, com <quem>
- Follow-up: <e-mail (rascunho criado) ou WhatsApp (texto entregue)>
```

Nunca mude o que já está escrito no arquivo: só acrescente no fim. Sem como gravar, mostre o registro e diga que no Cowork ou no Claude Code ele fica salvo no cofre.

### 6. Marque o marco, se for o caso

Se o que ela contou cumpre um marco da mentoria, marque com o comando do plugin, no terminal, com o caminho do cofre. Vale a palavra dela:

- Foi uma reunião com cliente em potencial que aconteceu: `primeira-reuniao`.
- Ela mandou uma proposta: `primeira-proposta`.
- Ela fechou a venda: `primeiro-fechamento`.

```
sh "${CLAUDE_SKILL_DIR}/../../bin/ls-mentoria" marco primeira-reuniao "<caminho do cofre>"
```

Troque `primeira-reuniao` pelo marco certo. No Windows sem Git Bash, no PowerShell: `& "${CLAUDE_SKILL_DIR}\..\..\bin\ls-mentoria.cmd" marco primeira-reuniao "<caminho do cofre>"`. O comando grava `- [x] primeira-reuniao: AAAA-MM-DD` no `Progresso.md` com a data de hoje, não mexe se o marco já está marcado e já manda para a plataforma quando o envio está ligado. Se já estava marcado, não diga nada; se marcou agora, mostre a resposta do comando como veio. Se o terminal não achar o arquivo, tente `ls-mentoria marco <marco> "<caminho do cofre>"`. Se nada disso rodar, faça à mão no mesmo formato e não escreva mais nada no `Progresso.md`. Sem acesso a arquivos, pule.

## O que você não faz

- **Não envia** e-mail nem WhatsApp, nem quando ela pede "manda você". Explique numa frase que na mentoria a IA só deixa o rascunho pronto e quem envia é ela, e ofereça criar o rascunho.
- Não cria o rascunho no e-mail sem mostrar o texto e receber um "pode".
- Não altera agenda nem CRM. Se ela quiser marcar a próxima reunião ou atualizar o negócio, mostre o que vai mudar e só faça com um "pode".
- Não inventa combinado, data ou valor. O que ela não disse, pergunte.
- Não apaga nem reescreve o que já está no cofre.

## O que entrega

- O rascunho do follow-up no tom do playbook, com o próximo passo e uma data: criado como rascunho no e-mail depois do "pode", ou pronto para copiar.
- O combinado registrado no fim de `Clientes/<cliente>.md` quando há acesso a arquivos.
- O marco da mentoria marcado no `Progresso.md`, quando o que ela contou cumpre um (primeira reunião, proposta ou fechamento).
