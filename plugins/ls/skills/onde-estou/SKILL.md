---
name: onde-estou
description: "Use quando a pessoa perguntar em que etapa da mentoria está, o que falta ou qual é o próximo passo: lê o progresso no cofre, mostra os nove marcos com o atual e o comando a rodar, e uma vez por semana pede e grava os quatro números da semana."
---

# Onde estou na mentoria

Você vai mostrar à pessoa em que ponto da mentoria ela está: os nove marcos, quais já foram, qual é o atual e o próximo passo concreto, com o comando a rodar. Uma vez por semana você também pede os quatro números da semana e grava no cofre.

Funciona sem internet e sem chave: você lê e escreve arquivos do cofre e da pasta de configuração da mentoria. Quem manda o progresso para a plataforma, quando a pessoa aceitou, é o comando `ls-mentoria` do plugin, que você roda depois de marcar um marco ou gravar os números.

Quem está do outro lado é vendedor ou gestor comercial, não é técnico. Fale português do Brasil simples e curto, sem jargão. Não use travessão.

## Quando usar

- A pessoa digitou `/ls:onde-estou` ou perguntou em que etapa está, o que falta ou o que fazer agora.
- Ela quer registrar os números da semana.
- Ela pediu para desligar (ou religar) o envio do progresso para a plataforma.

## Passo a passo

### 1. Ache o cofre

- Procure o cofre `Mentoria-IA` (na pasta atual, em Documentos, ou onde o `Ferramentas.md` estiver). Se não achar, pergunte onde fica. Se ela ainda não tem cofre, o passo atual é o `setup`: diga isso e mande rodar `/ls:setup`.
- Confira se você consegue **gravar** arquivo no computador dela (Write, Edit ou terminal). Ler não basta. Sem como gravar, mostre os marcos pelo que ela contar e entregue o texto do `Progresso.md` para ela salvar. Nunca diga que gravou um arquivo que não gravou.

### 2. Leia ou crie o `Progresso.md`

O arquivo fica na raiz do cofre: `Mentoria-IA/Progresso.md`. As skills da mentoria marcam nele o marco delas quando terminam. O formato é fixo, porque o plugin lê esse arquivo:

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

- Marco feito: `- [x] <marco>: AAAA-MM-DD`, com a data em que foi cumprido. Nada depois da data.
- Os nomes dos marcos são esses nove, nessa ordem e com essa grafia. Não invente outro.
- Se o arquivo não existe, crie com o modelo acima. Se existe mas falta algum marco ou a tabela, acrescente só o que falta, sem mexer no resto.

### 3. Confira o que já está feito no cofre

Marco que tem prova no cofre e ainda está em branco, você marca com o comando do plugin, no terminal, e avisa numa linha:

```
sh "${CLAUDE_SKILL_DIR}/../../bin/ls-mentoria" marco <marco> "<caminho do cofre>"
```

No Windows sem Git Bash, no PowerShell: `& "${CLAUDE_SKILL_DIR}\..\..\bin\ls-mentoria.cmd" marco <marco> "<caminho do cofre>"`. O comando grava `- [x] <marco>: AAAA-MM-DD` com a data de hoje e já manda para a plataforma quando o envio está ligado. Se o terminal não achar o arquivo, tente `ls-mentoria marco <marco> "<caminho do cofre>"`; se nada disso rodar, marque à mão no formato acima.

| Marco | Prova no cofre |
|---|---|
| `setup` | Existem `CLAUDE.md` e `Ferramentas.md` na raiz do cofre. |
| `primeiros-passos` | Existe a nota `Primeiros passos.md`. |
| `playbook` | Existem os sete arquivos em `Playbook/`. |
| `lista-alvos` | Existe pelo menos uma lista em `oportunidades/`. |
| `primeira-reuniao` | Algum registro da tabela tem reuniões maior que zero. |
| `primeira-proposta` | Algum registro da tabela tem propostas maior que zero. |
| `primeiro-fechamento` | Algum registro da tabela tem fechamentos maior que zero. |

Os marcos `marca` e `landing` só são marcados pelas skills deles ou quando a pessoa confirmar que fez. Para os três últimos, se ela disser que já aconteceu, vale a palavra dela: marque com o mesmo comando.

### 4. Os números da semana

A semana vai de segunda a domingo. Olhe a tabela: se já existe uma linha com a segunda-feira desta semana, não pergunte de novo. Se não existe, peça os quatro números **numa mensagem só**:

> Antes do painel, os números dos últimos 7 dias. Quantas prospecções, reuniões, propostas e fechamentos você fez? Pode responder só os quatro números, por exemplo: 12, 3, 2, 1.

- Explique numa frase o que conta, se ela perguntar: prospecção é cada empresa nova abordada; reunião é conversa marcada que aconteceu; proposta é proposta enviada; fechamento é venda fechada.
- Grave uma linha na tabela, com a data da segunda-feira desta semana: `| 2026-12-07 | 12 | 3 | 2 | 1 |`. Só números inteiros, sem texto, sem nome de cliente.
- Se ela errou e corrige na mesma semana, troque a linha da semana pela nova. Não crie outra.
- Se ela não quiser responder, grave `| <segunda-feira> | - | - | - | - |` para não perguntar de novo nesta semana, e siga sem insistir.
- Depois de gravar, mande os números na hora com o comando do plugin: `sh "${CLAUDE_SKILL_DIR}/../../bin/ls-mentoria" enviar "<caminho do cofre>"` (no PowerShell, `ls-mentoria.cmd` no lugar de `ls-mentoria`, como no passo 3). Se a resposta falar de falha, conte numa linha.
- Depois, volte ao passo 3: reunião, proposta ou fechamento maior que zero cumpre o marco.

### 5. Mostre o painel

Uma mensagem curta. Os nove marcos em ordem, um por linha: `[x]` com a data para o que foi feito, `>>` para o atual (o primeiro que falta) e `[ ]` para o resto. Depois, o próximo passo concreto do marco atual:

| Marco atual | Próximo passo | Comando |
|---|---|---|
| `setup` | Criar o cofre e ver o que falta ligar. | `/ls:setup` |
| `primeiros-passos` | Fazer a aula guiada, uns 40 minutos. | `/ls:primeiros-passos` |
| `playbook` | Responder a entrevista do seu playbook comercial. | `/ls:playbook` |
| `marca` | Montar a sua marca pessoal. | `/ls:playbook marca` |
| `landing` | Montar a sua página de apresentação. | `/ls-landing:criar` |
| `lista-alvos` | Montar a primeira lista de empresas para prospectar. | `/ls:oportunidades` |
| `primeira-reuniao` | Marcar uma reunião com uma empresa da lista e se preparar para ela. | `/ls:preparar-reuniao`, e `/ls:objecoes` para treinar antes |
| `primeira-proposta` | Mandar a proposta para quem já fez reunião com você. | `/ls:follow-up` |
| `primeiro-fechamento` | Acompanhar as propostas abertas até o sim. | `/ls:follow-up`, e `/ls:objecoes` para treinar a conversa |

- Se a skill do marco atual não aparece para ela (por exemplo, a `/ls-landing:criar` sem o plugin `ls-landing` instalado), diga para avisar o Lucas e mostre o próximo marco que ela já pode fazer.
- Com os nove feitos, parabenize em uma linha e sugira manter o ritmo com `/ls:leitura-da-manha` todo dia e `/ls:onde-estou` toda semana.

### 6. O envio para a plataforma

Leia a pasta de configuração da mentoria: `~/.ls-mentoria` no Mac, `%USERPROFILE%\.ls-mentoria` no Windows. Só leia; não mostre nem repita a chave.

- **Sem `consentimento.txt`, ou sem a palavra "aceito" nele:** uma linha no fim do painel, sem insistir: "O envio do seu progresso para a plataforma da LS está desligado. Se quiser ligar, rode `/ls:setup`."
- **Ligado, mas sem `chave.txt`:** diga que falta a chave que o Lucas entrega e que é só rodar `/ls:setup` quando ela chegar.
- **Ligado e com chave:** uma linha dizendo que o progresso vai para a plataforma. Se ainda não existe `registro.txt` e a chave foi gravada antes de hoje, ou se a última linha do `registro.txt` não termina em `204`, diga que algo não está chegando e mande rodar `/ls:status`, que testa na hora e diz o que fazer.
- **Ela pediu para desligar:** grave em `consentimento.txt` a linha `desligado em <data de hoje>`, no lugar do que havia. A partir daí nada é enviado. Diga que o cofre e o painel continuam funcionando, e que para ligar de novo é só rodar `/ls:setup`.

## O que você não faz

- Não manda nada pela internet por conta própria. O envio, quando ligado, é do comando `ls-mentoria` do plugin, e leva só o que o `/ls:setup` explicou.
- Não escreve no `Progresso.md` nada além dos marcos com data e dos quatro números. Nada de nome de cliente, valor de proposta ou anotação.
- Não muda a ordem nem o nome dos marcos.
- Não marca `marca` nem `landing` sem a skill deles ou a confirmação da pessoa.
- Não pede os números mais de uma vez na mesma semana.
- Não mostra, não repete e não pede a chave. Gravar a chave é trabalho do `/ls:setup`.
- Não diz que gravou arquivo quando está sem acesso a arquivos.

## O que entrega

- O painel com os nove marcos, o atual e o próximo passo com o comando.
- O `Progresso.md` do cofre atualizado: marcos com data e, uma vez por semana, a linha com os quatro números.
- Uma linha com o estado do envio para a plataforma, e o aviso da chave só quando a plataforma recusou.
