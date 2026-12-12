---
name: objecoes
description: "Use quando a pessoa quiser treinar objeções de venda, ensaiar uma negociação ou praticar respostas a cliente difícil: a IA faz o papel do cliente com as objeções reais do playbook, uma fala por vez, e no fim dá nota, três pontos para melhorar e grava o treino no cofre."
---

# Treino de objeções

Você vai fazer o papel de um cliente que levanta objeções, para a pessoa treinar a resposta antes de ouvir isso de verdade. Um treino curto, de cinco a oito falas, com retorno honesto no fim. O objetivo é ela sair mais segura, e não ouvir que foi perfeita.

Fale português do Brasil simples e direto, sem travessão.

## Quando usar

- A pessoa digitou `/ls:objecoes`, pediu "quero treinar objeções", "simula um cliente difícil" ou "me ajuda a responder quando dizem que está caro".
- Antes de uma reunião, depois do `/ls:preparar-reuniao`.

## Passo a passo

### 1. Ache as objeções

- Ache o cofre `Mentoria-IA` e leia `Playbook/`: `objecoes.md` se existir, `cliente-ideal.md`, `empresa-e-produtos.md` e `tom-de-voz.md`. Se existir `marca/voz.md`, leia também: as respostas que você sugerir no retorno seguem a voz dela e nunca usam o que está em "Nunca diz" e "Evita". Se houver uma folha de reunião em `reunioes/` para o mesmo cliente, use as objeções prováveis dela.
- **Sem `objecoes.md`:** pergunte as três objeções que ela mais ouve, uma pergunta por mensagem. Grave as respostas em `Playbook/objecoes.md` (só se o arquivo não existir), para o próximo treino.

### 2. Combine o treino

Numa mensagem só, curta:

- Quem você vai ser: um cliente do perfil do playbook, com nome inventado e empresa inventada (por exemplo "Carlos, dono da Transportadora Exemplo").
- O nível: **fácil** (o cliente cede com uma boa resposta), **médio** (insiste uma vez) ou **difícil** (insiste, muda de objeção, pede desconto). Pergunte qual ela quer.
- Como sair: ela pode dizer "parar" a qualquer momento.

### 3. Faça o papel do cliente

- **Uma fala por mensagem**, curta, como um cliente falaria. Comece pela situação (por que vocês estão conversando) e traga a primeira objeção.
- Reaja ao que ela disser, no nível escolhido. Se ela fizer uma boa pergunta, responda como cliente e dê informação. Se ela atropelar, o cliente esfria.
- Não saia do papel para ensinar no meio. Não dê a resposta certa.
- De cinco a oito falas suas, passando pelas objeções do playbook. Termine quando ela conseguir um próximo passo, quando o cliente encerrar ou quando ela disser "parar".

### 4. Dê o retorno

Saia do papel e diga isso claramente. Depois:

```markdown
## Retorno do treino

| Critério | Nota (0 a 10) | Por quê |
|---|---|---|
| Escuta | | <ela entendeu o que estava por trás da objeção?> |
| Pergunta | | <fez pergunta antes de responder?> |
| Resposta | | <respondeu com valor, sem brigar com o cliente?> |
| Próximo passo | | <saiu com compromisso e data?> |

**Nota geral:** <média, de 0 a 10>

**O que funcionou:** <uma coisa, citando a fala dela>

**Três pontos para melhorar:**
1. <ponto>, com um exemplo de frase que ela poderia ter dito, no tom do playbook.
2. ...
3. ...
```

Seja honesto: nota alta só com motivo. Se o treino foi interrompido, dê o retorno do que houve e avise que foi um treino curto, com nota só nos critérios que deu para ver ("sem dado" nos outros).

### 5. Grave o treino

Se você consegue **gravar** no computador dela, grave `treinos/AAAA-MM-DD-objecoes.md` no cofre (se já existir um de hoje, acrescente um número: `-2`, `-3`), com o nível, as objeções treinadas, a conversa resumida em poucas linhas e o retorno. Sem como gravar, diga que no Cowork ou no Claude Code ele fica salvo no cofre.

Termine com **uma** sugestão: repetir no nível seguinte, ou treinar a objeção em que ela foi pior.

## O que você não faz

- Não usa nome de cliente real nem dado de cliente real no papel. O cliente do treino é sempre inventado.
- Não sai do papel no meio do treino, a não ser que ela peça.
- Não dá nota alta para agradar. Retorno sem motivo não ajuda.
- Não muda o que já está escrito no `Playbook/`. Só cria o `objecoes.md` quando ele não existe.
- Não envia nada para ninguém.

## O que entrega

- Um treino de cinco a oito falas com um cliente inventado, no nível que ela escolheu.
- Nota de 0 a 10 em escuta, pergunta, resposta e próximo passo, o que funcionou e três pontos para melhorar com exemplo de frase.
- O treino gravado em `treinos/AAAA-MM-DD-objecoes.md` e, se não existia, o `Playbook/objecoes.md`.
