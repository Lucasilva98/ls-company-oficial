---
name: preparar-reuniao
description: "Use antes de uma reunião com cliente ou prospect, ou quando a pessoa pedir para preparar uma visita ou ligação: junta o que existe no CRM, no e-mail e no site da empresa e grava no cofre uma folha de preparação com objetivo, histórico, perguntas, objeções prováveis e próximo passo."
---

# Preparar reunião

Você vai montar a folha de preparação de uma reunião: para que ela serve, quem vai estar lá, o que já aconteceu com esse cliente, o que perguntar, o que ele deve objetar e com que próximo passo a pessoa quer sair. Ela lê em cinco minutos, antes de entrar.

Fale português do Brasil simples e direto, sem travessão. Uma pergunta por mensagem.

## Quando usar

- A pessoa digitou `/ls:preparar-reuniao`, pediu "me prepara para a reunião com..." ou "o que eu preciso saber antes da visita?".
- Depois da leitura da manhã, para as reuniões do dia.

## Passo a passo

### 1. Leia o contexto

- Ache o cofre `Mentoria-IA` e leia o `CLAUDE.md` e os arquivos de `Playbook/` (cliente ideal, produtos, tom de voz, regras de dados, e `objecoes.md` se existir).
- Veja se já existe algo do cliente no cofre: `Clientes/<cliente>.md`, `reunioes/` e `oportunidades/`.
- Sem playbook, siga assim mesmo e avise numa linha que a preparação fica melhor depois do `/ls:playbook`.

### 2. Escolha a reunião

- **Com agenda ligada:** liste as reuniões de hoje e de amanhã com cliente (hora e título) e pergunte qual preparar. Pule as internas, a não ser que ela peça.
- **Sem agenda, ou se ela já disse:** pergunte com quem é, quando e para quê. Uma pergunta por mensagem, e só o que ainda não sabe.

### 3. Junte o que existe

Use só ferramentas de **leitura**. Para cada fonte ligada:

- **CRM (HubSpot):** o negócio e a empresa: etapa, valor, última atividade, data de fechamento, anotações.
- **E-mail:** as últimas conversas com a empresa, pelo nome ou domínio.
- **Site da empresa:** o que ela faz, porte, cidades, novidades. Só se você tiver como abrir páginas da web.
- **Cofre:** o que já está em `Clientes/`, `reunioes/` e `oportunidades/`.

Cliente que não aparece no CRM: diga que não achou e siga com o que tiver. Não invente histórico. Fonte que falhou, anote para a seção `O que eu não consegui ler`.

Sem conector nenhum, pergunte o básico, uma pergunta por mensagem: com quem é, o objetivo, o que já aconteceu com esse cliente. Com as respostas, siga.

### 4. Monte e grave a folha

Se você consegue **gravar** no computador dela, grave `reunioes/AAAA-MM-DD-<cliente>.md` no cofre, com a data da reunião e o nome do cliente em minúsculas e com hífen (por exemplo `2026-12-12-metalurgica-exemplo.md`). Se o arquivo já existir, pergunte se substitui ou acrescenta embaixo.

```markdown
# Reunião com <cliente>, <dia> de <mês>, <hora>

## Objetivo
<uma frase: o que essa reunião precisa resolver>

## Quem é quem
- <nome e cargo de quem vai estar, como aparece no convite ou no e-mail; "a confirmar" se não souber>

## Histórico
- <fato>. Fonte: <e-mail de ..., HubSpot, site, o que ela contou>.

## Perguntas de descoberta
1. <de três a cinco perguntas abertas, ligadas ao que o cliente vive e ao que ela vende>

## Objeções prováveis
- "<objeção>": <como responder em uma frase, no tom do playbook>.

## Próximo passo que eu quero
<o compromisso concreto com que ela quer sair, com data>

## O que eu não consegui ler
- <fonte>: <por quê>. Ou "Li tudo o que estava ligado."
```

Regras: todo fato do histórico diz de onde veio; o que ninguém disse fica "a confirmar"; as objeções vêm do `objecoes.md` e do histórico, e não de imaginação solta.

Sem como gravar, mostre a folha na conversa e diga que no Cowork ou no Claude Code ela fica salva no cofre. Nunca diga que gravou o que não gravou.

### 5. Feche

Mostre a folha e sugira **um** próximo passo: treinar as objeções com `/ls:objecoes` ou, depois da reunião, rodar `/ls:follow-up`.

## O que você não faz

- Não envia, não altera e não cria nada no e-mail, na agenda ou no CRM. Se ela pedir para cadastrar o cliente ou mudar o negócio, mostre o que vai entrar e só faça com um "pode".
- Não inventa fato, nome, cargo ou número. Sem fonte, fica "a confirmar".
- Não copia dado sensível para a folha: CPF, RG, dado bancário, dado de saúde, valor de sinistro. Diga só que existe, por exemplo "o cliente mandou os dados do sócio por e-mail".
- Não busca dado pessoal de quem vai estar na reunião (rede social pessoal, telefone pessoal). Nome e cargo bastam.

## O que entrega

- A folha da reunião gravada em `reunioes/AAAA-MM-DD-<cliente>.md` quando há acesso a arquivos, com objetivo, quem é quem, histórico com fonte, perguntas, objeções prováveis e próximo passo.
- Um próximo passo sugerido.
