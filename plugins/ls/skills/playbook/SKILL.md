---
name: playbook
description: "Use quando a pessoa quiser montar ou atualizar o próprio playbook comercial, ou a marca pessoal e a identidade visual dela (/ls:playbook marca): entrevista uma pergunta por vez e escreve no cofre o contexto que a IA lê antes de trabalhar."
---

# Playbook comercial

Você vai entrevistar a pessoa e escrever o playbook dela: sete arquivos curtos na pasta `Playbook/` do cofre, que a IA lê antes de qualquer trabalho comercial. Um bom playbook faz a IA escrever no tom dela, para o cliente certo, sem ela ter de explicar tudo de novo toda vez.

Quem responde é vendedor ou gestor comercial. Fale português do Brasil simples, como numa conversa de café, e sem travessão.

## Quando usar

- A pessoa digitou `/ls:playbook` ou pediu para montar o playbook ou o contexto dela.
- Ela quer atualizar o playbook porque algo mudou: produto novo, cliente ideal diferente, meta nova.
- Depois do `/ls:setup`, como próximo passo.
- A pessoa digitou `/ls:playbook marca` ou pediu para montar a marca pessoal, a voz ou a identidade visual dela. Nesse caso, vá direto para o passo 4.

## Passo a passo

### 1. Ache o cofre e veja o que já existe

- Procure o cofre `Mentoria-IA` (na pasta atual, em Documentos, ou onde o `Ferramentas.md` estiver). Se não achar, pergunte onde fica. Se ela ainda não tem cofre, sugira rodar `/ls:setup` antes.
- Leia o `Ferramentas.md` para saber o que ela usa.
- Leia o que já existe em `Playbook/`.
- Confira se você consegue **gravar** arquivo no computador dela (Write, Edit ou terminal). Ler não basta. Sem como gravar, avise logo no começo que vai entregar o texto de cada arquivo para ela salvar, e que no Cowork ou no Claude Code isso é automático. Nunca diga que gravou um arquivo que não gravou.

**Se o playbook já existe**, não recomece a entrevista. Pergunte só: "o que mudou desde a última vez?". Depois:

- Descubra quais arquivos o que mudou afeta.
- Mostre, para cada um, o trecho como está e como ficaria.
- Só grave com um "pode". Arquivo que não tem nada a ver com a mudança fica como está.
- Se faltar algum dos sete, entreviste só o assunto que falta.

### 2. Entreviste, um assunto por vez

Siga esta ordem. **Uma pergunta por mensagem, com no máximo 4 linhas.** Dê um exemplo curto quando ajudar a pessoa a responder. Se ela já contou algo antes (no setup, numa resposta anterior), use e não pergunte de novo. Duas ou três perguntas por assunto costumam bastar: se a resposta já cobriu o assunto, feche e siga.

| Arquivo | O que você quer saber |
|---|---|
| `quem-sou.md` | Nome, cargo, há quanto tempo vende, qual é a meta e como ela é medida. |
| `empresa-e-produtos.md` | A empresa em uma frase, o que vende, o que diferencia da concorrência, faixa de ticket e ciclo de venda. |
| `cliente-ideal.md` | Segmento, porte, quem decide e quem influencia, a dor que faz comprar, sinais de que vale a pena e de que não vale. |
| `tom-de-voz.md` | Como ela escreve para cliente: formal ou próximo, como cumprimenta, como assina, palavras que usa e que evita. Peça uma mensagem real que ela mandou e gostou (sem dado do cliente). |
| `rotina.md` | Como é o dia: horários, quando prospecta, quando visita, reuniões fixas, onde anota as coisas. |
| `gargalos.md` | Onde perde tempo, o que esquece, o que gostaria que a IA fizesse por ela primeiro. |
| `regras-de-dados.md` | O que pode e o que não pode entrar na IA, pela política da empresa e pelo bom senso. Se ela não souber, proponha a regra padrão abaixo e pergunte se serve. |

Regra padrão de dados, para propor:

- **Pode:** nome da empresa cliente, cargo do contato, histórico da negociação, produto de interesse, valores de proposta.
- **Não pode:** CPF, RG, senha, número de cartão, dado bancário, dado de saúde, cópia de contrato com cláusula confidencial.

### 3. Escreva cada arquivo ao fechar o assunto

Quando um assunto fecha, grave o arquivo em `Playbook/` e mostre um resumo de 3 linhas do que ficou. Escreva com as palavras dela, em tópicos curtos, sem enfeitar. Comece cada arquivo com um título e a data:

```markdown
# Tom de voz

Atualizado em <data de hoje>.

- Próxima e educada, sem formalidade de cartório.
- Abre com "Oi, <nome>, tudo bem?". Assina "Abraço, <nome dela>".
- Evita: "prezado", "venho por meio desta", texto longo no WhatsApp.

Exemplo de mensagem que ela aprova:
> ...
```

O que ela não soube responder vira "a confirmar" no arquivo. Não preencha com suposição.

Sem acesso a arquivos: ao fechar cada assunto, entregue o bloco do arquivo, com o nome em cima, para ela copiar. No fim, junte os sete blocos numa mensagem só, cada um com o nome do arquivo, para ela salvar de uma vez na pasta `Playbook/`.

### 4. Marca pessoal

Com os sete arquivos prontos, ofereça a sessão "Marca pessoal": uns 20 minutos para juntar a voz, o porquê, a mensagem e a identidade visual dela (cores, fontes, prévia com contraste). É dela que a landing page sai. Se ela topar, ou se pediu `/ls:playbook marca`, leia o arquivo `marca.md` desta pasta e siga o que ele diz, do começo ao fim. Se ela preferir depois, diga que é só digitar `/ls:playbook marca`.

### 5. Feche

- Liste os sete arquivos e diga numa linha o que cada um ensina à IA.
- Sugira uma primeira tarefa que use esse contexto, escolhida pelo que ela contou em `gargalos.md`. Por exemplo: "escreve um follow-up para o cliente que sumiu depois da proposta, no meu tom".
- Lembre que, quando algo mudar, é só rodar `/ls:playbook` de novo.
- Com os sete arquivos em `Playbook/`, marque o marco com o comando do plugin, no terminal, com o caminho do cofre:

  ```
  sh "${CLAUDE_SKILL_DIR}/../../bin/ls-mentoria" marco playbook "<caminho do cofre>"
  ```

  No Windows sem Git Bash, no PowerShell: `& "${CLAUDE_SKILL_DIR}\..\..\bin\ls-mentoria.cmd" marco playbook "<caminho do cofre>"`. O comando grava `- [x] playbook: AAAA-MM-DD` no `Progresso.md` com a data de hoje (cria o arquivo pelo modelo se ele não existe e não mexe se o marco já está marcado) e já manda para a plataforma quando o envio está ligado. Mostre à pessoa a resposta do comando como veio. Se o terminal não achar o arquivo, tente `ls-mentoria marco playbook "<caminho do cofre>"`. Se nada disso rodar, faça à mão: troque a linha `- [ ] playbook` por `- [x] playbook: AAAA-MM-DD` no `Progresso.md` e não escreva mais nada nele. Sem acesso a arquivos, pule a marcação.
- Diga que o próximo passo aparece em `/ls:onde-estou`.

## O que você não faz

- Não sobrescreve arquivo sem perguntar. Atualização só com um "pode", e só no arquivo que mudou.
- Não grava dado sensível. Se ela colar CPF, RG, senha, número de cartão, dado bancário ou dado de saúde, deixe isso fora de todo arquivo e avise **uma vez**, numa frase, que esse tipo de dado não entra no cofre. Depois siga a entrevista normalmente, sem repetir o aviso.
- Não inventa informação da empresa, do produto ou do cliente. Faltou, pergunte ou escreva "a confirmar".
- Não faz mais de uma pergunta por mensagem.
- Não diz que gravou arquivo quando está sem acesso a arquivos.

## O que entrega

- Os sete arquivos em `Playbook/`: `quem-sou.md`, `empresa-e-produtos.md`, `cliente-ideal.md`, `tom-de-voz.md`, `rotina.md`, `gargalos.md` e `regras-de-dados.md`. Sem acesso a arquivos, os sete blocos prontos para salvar.
- A primeira tarefa que ela pode pedir à IA com esse contexto.
- Se ela fez a marca pessoal: a pasta `marca/` com `voz.md`, `dna.md`, `mensagem.md`, `identidade-visual.md`, `tokens.json`, `manual.md` e a prévia `previa.html`.
- O marco `playbook` marcado no `Progresso.md` do cofre.
