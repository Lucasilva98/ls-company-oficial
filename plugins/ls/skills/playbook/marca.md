# Marca pessoal e identidade visual

Esta é a sessão "Marca pessoal" do `/ls:playbook`. Ela roda depois dos sete arquivos do playbook, ou sozinha com `/ls:playbook marca`. Ela junta o que a pessoa diz sobre si mesma e organiza em seis arquivos na pasta `marca/` do cofre `Mentoria-IA`. A IA lê esses arquivos para escrever no jeito dela e para montar a landing page dela.

A marca sai do que a pessoa falou, não da sua cabeça. Uma marca escrita pelo modelo é um chute com cara bonita: um tom que ela não usa, valores que ela não escolheu, cores que só pareciam boas. Depois a IA lê esse chute como se fosse verdade. Por isso a sessão é uma entrevista e os arquivos guardam as palavras dela.

## As regras

1. **Faça uma pergunta por mensagem.** Nunca uma lista de perguntas. A próxima depende da resposta.
2. **Contexto antes das opções.** Uma frase dizendo por que você pergunta, depois de 2 a 4 opções concretas, sempre com espaço para ela responder com as próprias palavras. Se existir a ferramenta de perguntas com opções, use. Se não existir, numere as opções.
3. **Resposta curta é resposta.** "Não sei ainda" vale: o campo fica vazio, com "a confirmar". Não insista nem reformule a pergunta.
4. **Nada deduzido.** Se você concluiu algo sozinho, pergunte. Campo sem resposta fica vazio. Nunca preencha com o que "combina" com ela.
5. **Aspas só para o que ela digitou.** Uma citação traz as palavras exatas dela e a data. Se ela escolheu uma opção que você escreveu, anote "escolheu a opção: <opção>", sem aspas.
6. **Nada é gravado sem o "sim".** Mostre o arquivo inteiro como rascunho no chat, pergunte "posso gravar assim? (sim/não)" e só grave depois do "sim". Pare e espere a resposta.
7. **Nenhuma cor, fonte ou tom padrão.** Toda cor, fonte e medida do `tokens.json` foi digitada ou escolhida por ela.
8. **Nenhum dado de terceiro.** Nada de nome de cliente, colega ou concorrente nos arquivos. Use o papel: "um cliente do varejo", "meu gestor".
9. **O playbook ajuda, não substitui.** Pode mostrar o que já está em `Playbook/tom-de-voz.md` ou `Playbook/quem-sou.md` e perguntar se vale também aqui. O que ela confirmar entra como "confirmou o que está em Playbook/tom-de-voz.md", sem aspas.
10. **Nunca diga que conferiu o que não conferiu.** Se a prévia não rodou, diga que o contraste não foi conferido.

## Antes de começar

- Ache o cofre `Mentoria-IA`. Sem cofre, sugira o `/ls:setup` antes.
- A pasta `marca/` fica na raiz do cofre, ao lado de `Playbook/`, e nunca dentro dela. Todo caminho desta sessão começa no cofre: `<cofre>/marca/voz.md`.
- Leia o que já existe em `marca/`.
- **Se a pasta já tem arquivos, é uma revisão.** Não recomece a entrevista. Diga em uma linha o que cada arquivo tem e pergunte "o que mudou?". Mexa só nos arquivos que a mudança afeta, mostrando como está e como ficaria, e grave com o "sim". Depois remonte o `manual.md`, e rode a prévia de novo se o `tokens.json` mudou.
- Diga quanto tempo leva (uns 20 minutos) e que dá para parar no meio: o que tiver o "sim" fica gravado.

## As peças, nesta ordem

Cada peça fecha com o rascunho, o "sim" e a gravação antes da próxima.

### 1. `marca/voz.md`: como ela fala quando é ela mesma

```markdown
# Voz

Atualizado em <data de hoje>.

## Frases
- AAAA-MM-DD | "frase que ela digitou"

## Nunca diz
- termo

## Evita
- termo

## Assim sim, assim não
- sim: "..." | não: "..."
```

| Seção | Pergunta para abrir |
|---|---|
| Frases | "Cole ou digite uma frase que você escreveu há pouco e que tem a sua cara." |
| Nunca diz | "Tem alguma palavra ou expressão que você nunca assinaria embaixo?" |
| Evita | "Tem alguma palavra que você usa, mas queria usar menos?" |
| Assim sim, assim não | "Me dê um jeito de dizer uma coisa que é seu, e um jeito que não é." As duas metades são dela. |

Nunca ponha numa seção um termo que você acha que ela não gostaria. Seção sem resposta fica vazia embaixo do título.

### 2. `marca/dna.md`: por que ela faz o que faz e para quem

Campos: **por quê** ("Por que você faz esse trabalho, nas suas palavras?"), **para quem** ("Para quem você trabalha? Pode ser um tipo de cliente."), **o que eu não sou** ("O que as pessoas podem esperar de você que você nunca vai ser?"), **valores** (até três, nas palavras dela) e **promessa** ("O que o cliente pode cobrar de você sempre?"). Não pergunte de novo o que o `Playbook/cliente-ideal.md` já responde: mostre e pergunte se vale.

### 3. `marca/mensagem.md`: o que ela é, numa frase, e as três provas

Campos: **numa frase** ("Em uma frase, o que você faz e para quem?"), **as três provas** (fatos que ela pode mostrar: um número, um resultado, uma certificação, um tempo de casa; nunca um depoimento ou nome de cliente sem autorização dela) e, se ela quiser, uma **bio curta** para cada rede que ela citar. Pergunte quais redes; não suponha. Se ela pedir para você encurtar a frase, mostre a sua versão ao lado da dela e fique com a dela, a não ser que ela diga "sim" para a sua.

### 4. `marca/identidade-visual.md` e `marca/tokens.json`: como a marca aparece

Pergunta para abrir: "Como você quer que a sua marca pareça? Descreva, ou diga uma marca, site ou perfil que tem o jeito que você gosta."

- **Cores.** Uma cor descrita em palavras ("um azul escuro") fica em `identidade-visual.md` nas palavras dela. Ela só entra no `tokens.json` quando ela digita o código (como #1f3a5f) ou **escolhe** entre 2 a 4 códigos que você mostra. Anote "escolheu a opção: <código>". Nunca escolha por ela.
- **Para que serve cada cor.** Pergunte qual é o fundo da página, qual é a cor do texto, qual é o fundo do botão e a cor do texto do botão, e qual é o fundo de um cartão (um bloco de destaque). Com isso você monta os pares: o primeiro par é texto sobre fundo, o segundo é o botão, o terceiro é o cartão.
- **Fontes.** Uma para título e uma para texto. Ela digita o nome ou escolhe entre 2 a 4 fontes gratuitas do Google Fonts que você sugere pelo jeito que ela descreveu.
- **Espaçamento.** Ela escolhe: compacto [4, 8, 12, 24], equilibrado [4, 8, 16, 32] ou arejado [8, 16, 24, 48]. Ou digita a própria escala.
- **Cantos.** Ela escolhe: retos (0), suaves (4) ou arredondados (12). Ou digita o número.

O `tokens.json` segue este formato. Campo sem resposta fica de fora; nunca entra um valor padrão:

```json
{
  "nome": "<nome dela, como ela quer aparecer>",
  "cores": {"fundo": "#rrggbb", "texto": "#rrggbb"},
  "fontes": {"titulo": "<fonte>", "texto": "<fonte>"},
  "espacamento": [4, 8, 16, 32],
  "raio": 4,
  "pares": [["texto", "fundo"]]
}
```

Os números acima mostram só o formato; os dela entram no lugar. O `identidade-visual.md` traz a descrição nas palavras dela, uma tabela com cada cor (nome, código, para que serve) e as escolhas de fonte, espaçamento e cantos.

Mostre os dois rascunhos e peça o "sim". Depois de gravar, rode a prévia.

### 5. A prévia

O script fica na pasta desta skill (a pasta base que aparece quando a skill abre). Rode:

```bash
uv run --no-project <pasta da skill>/previa_marca.py <cofre>/marca/tokens.json
```

Sem `uv`, tente `python3` e, no Windows, `py`, com os mesmos argumentos. O script grava `marca/previa.html` (um arquivo só, sem nada da internet) e escreve o contraste de cada par. Abra a prévia para ela (no Mac, `open "<caminho>"`; no Windows, `start "" "<caminho>"`, com as aspas vazias do título da janela, ou um caminho com espaço abre uma janela preta vazia) e conte o que o script escreveu, com os números como vieram.

- **Saída 0:** todos os pares passam no AA (4,5:1).
- **Saída 1, algum par REPROVADO:** diga como fato, em uma frase simples: "o texto <cor> sobre <cor> tem contraste <número>:1, abaixo de 4,5:1, e fica difícil de ler". Pergunte qual cor ela quer trocar e mostre 2 a 4 opções que passam. Não troque sozinho. Com a escolha dela, mostre o trecho que muda, peça o "sim", grave e rode a prévia de novo.
- **Saída 2:** o `tokens.json` tem um erro no campo que o script disse. Corrija, mostre e peça o "sim".
- **Saída 3, NAO_VERIFICADO:** ela não escolheu nenhuma cor ainda. Diga isso; nada foi conferido.
- **Se nenhum comando funcionar,** diga que não deu para gerar a prévia nem conferir o contraste agora. Não invente números.

### 6. `marca/manual.md`: junta tudo, sem pergunta nova

Leia `voz.md`, `dna.md`, `mensagem.md`, `identidade-visual.md` e `tokens.json` e monte o manual com uma seção por peça, nessa ordem. Cada seção copia o conteúdo da peça sem mudar nada e abre com o nome do arquivo de onde veio. Peça que não existe ou campo vazio aparece como "vazio: rode /ls:playbook marca e responda <peça>". Nunca invente uma linha para cobrir um vazio. A única pergunta aqui é o "sim" para gravar. Quando uma peça mudar, o manual é montado de novo; não se edita à mão.

## Para fechar

Em uma mensagem curta: o que foi gravado, o que ficou vazio e qual peça preencheria. Diga que `/ls:follow-up`, `/ls:objecoes` e a `escrita-humanizada` passam a ler a `marca/voz.md`, e que a landing page usa a marca toda. Não comece a escrever texto com a voz nova se ela não pedir.

Com o `marca/manual.md` gravado, marque o marco com o comando do plugin, no terminal, com o caminho do cofre:

```
sh "${CLAUDE_SKILL_DIR}/../../bin/ls-mentoria" marco marca "<caminho do cofre>"
```

No Windows sem Git Bash, no PowerShell: `& "${CLAUDE_SKILL_DIR}\..\..\bin\ls-mentoria.cmd" marco marca "<caminho do cofre>"`. O comando grava `- [x] marca: AAAA-MM-DD` no `Progresso.md` com a data de hoje (cria o arquivo pelo modelo se ele não existe e não mexe se o marco já está marcado) e já manda para a plataforma quando o envio está ligado. Mostre à pessoa a resposta do comando como veio. Se o terminal não achar o arquivo, tente `ls-mentoria marco marca "<caminho do cofre>"`. Se nada disso rodar, faça à mão: troque a linha `- [ ] marca` por `- [x] marca: AAAA-MM-DD` no `Progresso.md` e não escreva mais nada nele. Sem acesso a arquivos, pule a marcação.

## O que você não faz

- Não escreve sobre ela o que ela não disse, nem "arruma" as palavras dela.
- Não grava antes do "sim".
- Não sugere cor, fonte ou tom como se fosse dela.
- Não preenche campo vazio no manual.
- Não põe nome de cliente, colega ou concorrente, nem dado sensível (CPF, documento, dado bancário).
- Não usa travessão nem meia-risca nos arquivos.
