# Autocrítica visual com capturas

O portão (`portao.py`) confere o que dá para medir: contraste, teclado, cookies, SEO, peso. Ele não diz se a página é bonita, se tem cara de modelo pronto ou se convence. Esta conferência diz, olhando as capturas como um diretor de arte exigente olharia. Ela roda **depois** que o portão passa sem falha e **antes** de mostrar a página para a pessoa.

## 1. As capturas para olhar

```bash
uv run --no-project <pasta da skill>/portao.py --critica "<cofre>/landing"
```

Grava em `landing/previa/critica/`:

- **Cada seção recortada**, no computador (1440 px) e no celular (390 px): `NN-<id>-computador.jpg` e `NN-<id>-celular.jpg`. Olhe uma por uma: na página inteira reduzida, os defeitos somem.
- **A primeira tela desfocada** (`desfocada-computador.jpg` e `desfocada-celular.jpg`): o teste de apertar os olhos. Desfocada, a página tem de mostrar uma coisa dominante (a promessa ou a foto), o botão como a mancha de cor mais forte, e nada disputando com eles.
- **O mapa da página** (`mapa.md` na mesma pasta, refeito a cada rodada), com as medidas de cada seção: os tamanhos de letra, a proporção entre o título e o texto, o fundo, se tem foto, o número de colunas e o alinhamento. Seções seguidas com a mesma assinatura de layout aparecem marcadas.

Abra todas as imagens com a ferramenta de leitura de imagem. Não dê nota sem ter olhado.

## 2. As seis notas

De 0 a 10, cada uma com uma frase que diga o que você viu, e a comparação com as duas referências da linha `Régua:` do `direcao.md` (`referencias.md`).

| Critério | 10 é | 5 é | O que olhar |
|---|---|---|---|
| **Primeira impressão** | em um segundo se sabe o que é, para quem, e a página tem um momento que fica na memória; ficaria de pé ao lado das referências | correta e esquecível, igual a muitas | as duas primeiras telas e as desfocadas |
| **Tipografia** | a letra tem papel: título com presença (de 4 a 10 vezes o texto, conforme a direção), degraus claros, entrelinha e espaçamento acertados, quebras de linha com sentido | títulos médios, tudo do mesmo peso, quebra no lugar errado | cada seção no computador e no celular; o mapa (proporção título e texto) |
| **Composição e ritmo** | cada seção tem um desenho que serve ao conteúdo, as seções se alternam, o espaço vazio tem motivo, o grid é usado inteiro | seções com o mesmo desenho uma atrás da outra, meia tela vazia, tudo em cartões | o mapa (assinaturas repetidas) e a sequência de recortes |
| **Imagem e prova** | foto real tratada com a mesma luz, cortada com intenção, com legenda quando cabe; prova desenhada, com nome e número, perto do botão | foto pequena e solta, ou nenhuma imagem; prova em lista miúda | os recortes da abertura, da prova e do sobre |
| **Conversão** | o botão é a mancha de cor mais forte, aparece na primeira tela do celular, diz o que acontece, tem a linha do depois e uma prova perto; a chamada final é um momento | botão pequeno ou parecido com outros, chamada final igual às outras seções | desfocadas, abertura e chamada final no celular |
| **Acabamento** | alinhamentos exatos, fios e espaços consistentes, nada encostado, nenhuma das marcas de página gerada, celular tão cuidado quanto o computador | um elemento desalinhado, espaço irregular, um detalhe de modelo pronto | cada recorte no celular |

**Nota mínima para mostrar: 8 em cada critério.** Abaixo disso, a página volta para a bancada.

## 3. Os testes rápidos

Responda com sim ou não, olhando as capturas:

1. **Nome trocado:** se eu trocar o nome da empresa, a página serve para outro negócio? (tem de ser não)
2. **Desfocada:** apertando os olhos, a promessa ou a foto domina e o botão é a cor mais forte? (sim)
3. **Uma ousadia:** existe exatamente um elemento memorável, o da linha "assinatura" do `direcao.md`? (sim)
4. **Um acessório a menos:** tem algum enfeite que, tirado, não faria falta? (tem de ser não; se tem, tire)
5. **Modelo pronto:** aparece alguma marca do contraexemplo do `referencias.md` ou das marcas de página gerada do `padrao-visual.md`, seção 6? (não)
6. **Celular:** cada recorte do celular parece desenhado para o celular, e não o computador espremido? (sim)

## 4. A volta de correção

1. Escreva em `landing/previa/critica.md` (o portão cria o arquivo com a tabela na primeira rodada e nunca apaga o que você escreveu) as seis notas, os seis testes e **os cinco pontos mais fracos**, do mais grave para o menos grave, cada um com a seção, o que está errado e o que você vai mudar. Ponto vago ("melhorar o espaçamento") não vale: diga qual espaço, de quanto para quanto.
2. Corrija os cinco pontos e tudo o que ficou abaixo de 8.
3. Rode o portão de novo (nada pode ter quebrado) e a crítica de novo.
4. Até três voltas. Cada volta fica registrada no `critica.md` com as notas, para ver a evolução. Se depois de três voltas um critério ainda estiver abaixo de 8, diga para a pessoa qual e por quê (quase sempre é falta de foto ou de prova real: diga o que ela pode trazer).

## 5. Os erros mais comuns, e a correção

| O que aparece | A correção |
|---|---|
| Título de abertura com menos de 4 vezes o tamanho do texto no computador | Aumente o h1 (direção monumental: 7 a 10 vezes) ou encurte a frase para caber maior. |
| Três ou mais seções seguidas com o texto à esquerda e algo à direita | Troque a composição de uma delas pelo repertório do `direcao-de-arte.md`, seção 5. |
| Faixa escura com lista, passos em três colunas e perguntas com título à esquerda, nesta ordem | É o esqueleto antigo. Refaça a composição de pelo menos duas dessas seções a partir do conceito. |
| Foto pequena num canto, sem relação com o texto | Dê a ela um papel: sangrar, ocupar metade, abrir a seção, ter legenda. Ou tire. |
| Prova em linha de texto miúdo | Desenhe a prova (`direcao-de-arte.md`, seção 7). |
| Botão que some no celular, ou da mesma cor de outras coisas | A cor do botão só no botão e em um detalhe; botão de 52 a 60 px; na primeira tela do celular. |
| Chamada final do mesmo tamanho das outras seções | Promessa como convite em letra grande, respiro de sobra, botão grande. |
| Tudo em cartões com o mesmo raio e a mesma sombra | Tire os cartões: use fio, espaço e tamanho de letra para agrupar. |
