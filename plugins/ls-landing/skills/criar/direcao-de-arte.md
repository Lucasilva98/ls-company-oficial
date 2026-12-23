# Direção de arte: uma página que só podia ser dela

O método para sair de "página bem feita" e chegar a "página que parece feita por um estúdio para este negócio". Leia inteiro no passo 4, antes das prévias, e de novo antes de construir. A régua de qualidade está em `referencias.md`; a conferência, em `critica.md`.

## Por que as páginas saíam parecidas

Medido na 0.4.0 (`docs/landing-0.5.0-design.md` no repositório do plugin): a página passava no portão, tinha Lighthouse 100 e mesmo assim parecia modelo pronto. Os motivos:

- **Estilo escolhido num catálogo.** "Bento Grid", "Swiss", "Editorial" são nomes de tendência. Duas páginas "Bento" de negócios diferentes saem iguais, porque o estilo vem antes do negócio.
- **O mesmo esqueleto de layout.** Faixa escura com a lista de dores, três passos em três colunas, perguntas com o título à esquerda: os exemplos do `padrao-visual.md` viravam a página.
- **Nenhum conceito.** Nada na página nascia do ofício dela. Trocando o nome da empresa, a página servia para outra.
- **Letra tímida.** Título de 64 px e texto de 16 px, em fonte comum, sem nenhum momento em que a letra fosse o desenho.
- **Sem foto, sem gente.** Nem o rosto, nem as mãos, nem a obra. A página não tinha ninguém dentro.
- **Prova e botão burocráticos.** Prova em lista miúda, botão pequeno, chamada final igual a qualquer outra seção.

A direção de arte resolve isso nesta ordem: matéria-prima, conceito, eixos, três direções diferentes, e só então a página.

## 1. A matéria-prima

Antes de pensar em layout, junte no `direcao.md` o que existe no mundo dela. Tudo daqui sai do cofre, da entrevista e das fotos; nada inventado.

| O que | Onde achar | Exemplo (marcenaria) |
|---|---|---|
| Objetos e materiais do ofício | `empresa-e-produtos.md`, fotos | plaina, paquímetro, MDF, madeira maciça, fita de borda |
| Documentos do ofício | o que ela entrega ou usa no dia a dia | projeto 3D, orçamento fechado, contrato com prazo, ficha de corte |
| Lugares | `quem-sou.md`, fotos | a oficina no Prado, o apartamento do cliente |
| Gestos | fotos, `voz.md` | medir, conferir, passar a mão na peça |
| Palavras dela | `voz.md` (frases), `dna.md` | "mede três vezes e corta uma", "quem fabrica é quem monta" |
| Números reais | `mensagem.md`, entrevista | 14 anos, 35 a 45 dias úteis, 5 anos de garantia, nota 4,8 com 51 avaliações |
| As fotos | a pasta que ela indicou | tamanho em px de cada uma, luz, o que mostram, quem aparece |
| A marca | `tokens.json`, `identidade-visual.md` | cores e papéis, fontes, raio, as palavras dela sobre como quer parecer |

**Leia as fotos de verdade:** abra cada uma (ferramenta de leitura de imagem) e anote o que tem nela, a luz, onde está o ponto de interesse (para o `object-position`) e o tamanho (`sips -g pixelWidth -g pixelHeight` no Mac). Foto com menos de 1600 px de largura não ocupa a tela inteira do computador: vai em meia largura ou menos.

## 2. O conceito, em uma frase

Escreva: **"A página é ___."**, com uma imagem tirada da matéria-prima. O conceito decide a composição, o tratamento da letra e o elemento memorável.

- Marcenaria: "A página é a ficha de corte: medidas exatas, nada sobrando." ou "A página é a oficina aberta: você vê as mãos trabalhando."
- Nutricionista: "A página é a primeira consulta: calma, uma pergunta de cada vez." ou "A página é o prato visto de cima."
- Energia solar: "A página é a conta de luz explicada na mesa da cozinha." ou "A página é o telhado do vizinho."

**O teste do nome trocado:** troque o nome da empresa por outra de outro ramo. Se o conceito continua fazendo sentido ("A página é moderna e confiável"), ele é genérico. Refaça.

## 3. Os sete eixos

Uma direção é uma escolha em cada eixo. As três direções que você mostra para ela diferem em pelo menos **quatro** eixos; se só a cor e a fonte mudam, não são direções, são a mesma página.

| Eixo | Posições possíveis |
|---|---|
| **Papel da letra** | **monumental** (a promessa enorme, de 6 a 10 vezes o texto, é a imagem da abertura); **editorial** (serifa ou grotesca fina, ritmo de revista, legendas, citação grande); **técnica** (grotesca firme, números tabulares, ficha, medidas); **humana** (peso leve, entrelinha generosa, frases curtas, muito ar) |
| **Composição** | **cartaz** (uma ideia por tela, blocos inteiros); **revista** (colunas assimétricas, foto com legenda, texto que corre ao lado); **galeria** (a foto conduz, o texto vira legenda); **documento** (a página imita um objeto do ofício: ficha, orçamento, receituário, contrato); **conversa** (as perguntas do cliente conduzem a página) |
| **Cor** | **claro contido** (fundo claro, a cor da marca só no botão e em um detalhe, 90/8/2); **campo de cor** (seções inteiras na cor da marca ou num tom dela); **escuro** (fundo no tom mais escuro da marca, foto com luz); **tom sobre tom** (fundos em tons da mesma cor da marca) |
| **Imagem** | **retrato de trabalho**; **mãos e detalhe** (série de fotos de perto); **obra ou produto pronto**; **o objeto do ofício em HTML e CSS** (com dado real); **só letra** |
| **Ritmo** | **aberto** (poucas coisas por seção, muito ar); **denso** (informação organizada, ficha, tabela); **alternado** (aberto e denso se revezando de propósito) |
| **Movimento** | um momento só: **a promessa entra linha a linha**; **a foto se revela** (recorte que abre); **a linha se desenha** (uma régua, um traço, o caminho dos passos); **nenhum** (a calma é a escolha) |
| **Assinatura** | a única coisa que alguém lembraria da página: uma régua em milímetros como divisor, o número da garantia enorme, a frase dela assinada à mão em SVG feito com o traço da marca, a foto das mãos sangrando a tela, a promessa ocupando a tela inteira |

**Base técnica:** cada direção pode apoiar a parte técnica (grid, componentes, regras de contraste) num dos perfis de `perfis.md`. O perfil é a gramática; o conceito e os eixos são a página. Anote "base: <perfil>" na direção.

## 4. As três direções

Monte **três** direções para ela escolher:

1. **A fiel:** a marca como está, a leitura mais direta do conceito, composição calma. É a escolha segura, e mesmo assim tem conceito e assinatura.
2. **A ousada:** o mesmo conceito com a letra ou a foto levada ao máximo (monumental ou galeria), campo de cor ou escuro.
3. **A outra leitura:** outro conceito tirado da mesma matéria-prima, com outra composição (documento ou revista ou conversa).

Para cada uma, escreva no `direcao.md`: **nome** tirado do mundo dela (nada de "Moderna", "Clean" ou nome de perfil: "Ficha de corte", "Oficina aberta", "Mesa da cozinha"), o conceito, a posição nos sete eixos, o par de fontes, a base técnica e uma frase do porquê que cite o cofre.

**Fontes:** cada direção tem o par que serve ao papel da letra. Se as fontes da marca são das "fontes de sempre" (`padrao-visual.md`, seção 2), pelo menos uma direção usa as fontes dela e as outras usam pares da tabela, escolhidos pelo papel da letra (monumental pede uma fonte que fica bonita enorme; humana pede uma fonte leve e aberta).

### A prévia de cada direção

Para cada direção, monte `landing/direcoes/<nome-curto>.html` com o nav, a abertura inteira e **a seção da assinatura** (a que tem o elemento memorável), com o texto real dela, as fotos dela tratadas e a marca dela. Não é a página inteira, mas é o suficiente para ela ver a diferença. Capture em `1440x900` e `390x844` com o `portao.py --capturar` e, na de computador, também a página inteira da prévia (`--inteira`).

Junte em `landing/direcoes/escolha.html`: uma coluna por direção, com o nome, o conceito em uma frase, o porquê, e as capturas. **Antes de mostrar, olhe as capturas** e aplique a parte "primeira impressão" do `critica.md` a cada uma: prévia que tira menos de 7 nesse critério não vai para ela, refaça.

## 5. Composição de cada seção

O esqueleto e o trabalho de cada seção estão no `secoes.md`. Aqui está o repertório de composições, para que nenhuma página saia com o mesmo desenho. Escolha uma por seção, pela direção, e anote no `direcao.md`. Duas seções seguidas nunca com a mesma composição nem o mesmo fundo.

**Abertura**
- **Cartaz de letra:** a promessa em 8 a 12 colunas, 6 a 10 vezes o texto, quebrada em pontos de sentido; apoio, botão e prova curta embaixo, alinhados à esquerda.
- **Foto sangrada com bloco:** a foto ocupa a tela (só com 1600 px ou mais) e o texto fica num bloco de cor sólida da marca, encostado numa borda.
- **Revista:** título em 7 colunas, foto vertical em 4 colunas com legenda (o que, onde), a foto começando mais alto ou mais baixo que o título.
- **Documento:** a promessa e, ao lado, o documento do ofício montado em HTML com dado real (a ficha da visita, o orçamento com os itens que ele traz, sem preço inventado).
- **Mãos em série:** título curto e, embaixo, duas ou três fotos de detalhe em tamanhos diferentes, como uma tira.
- **Conversa:** a pergunta que o cliente faz, enorme, e a resposta dela em seguida, menor, com o botão.

**O problema:** a frase do cliente como citação enorme com a resposta curta ao lado; duas colunas "hoje" e "com ela" em texto; a lista de dores com fio, no fundo base (o fundo escuro não é obrigatório).

**Como funciona:** passos em linha com uma régua que se desenha; passos empilhados com o número enorme e o prazo em destaque; o título fixo à esquerda e os passos rolando à direita; os passos como as etapas do documento do ofício.

**Prova:** veja a seção 7.

**O que inclui e preço:** ficha técnica (lista de definição com fio, números tabulares); o preço grande com a condição embaixo, se ela deu; a garantia como número enorme ("5 anos") com a frase do que cobre.

**Sobre:** retrato de trabalho grande com a história ao lado; a frase dela enorme, assinada, com a história menor; a linha do tempo só com datas reais.

**Perguntas:** em largura de leitura (até 70 caracteres), com o botão ao lado no computador; ou em duas colunas de perguntas curtas.

**Chamada final:** veja a seção 8.

## 6. A foto real, tratada

A foto da pessoa é o que mais separa uma página de estúdio de um modelo pronto. Trate as fotos como um diretor de arte trataria:

- **Corte com intenção.** Retrato de trabalho em 4:5 ou 3:4; detalhe de mãos em 1:1 ou 3:4; oficina, obra ou lugar em 3:2 ou numa faixa larga (21:9). Defina o ponto de interesse com `object-position` (as mãos, o rosto, a peça), conferindo na captura do celular, onde o corte muda.
- **Tamanho conforme a foto.** Só sangra a tela do computador a foto com 1600 px ou mais. Foto menor vai em meia largura ou menos. Tudo pelo `portao.py --foto`, em 1600 e 900 px (`componentes.md`, seção 9).
- **Uma luz para todas.** As fotos de celular vêm com cores diferentes. Um único tratamento em CSS para todas, leve, deixa a página com uma cara só:

```css
.foto img { filter: saturate(0.92) contrast(1.04); }
/* Fotos muito diferentes entre si: duotom com as cores da marca (só nas fotos, nunca no texto). */
.foto--duotom { position: relative; background: var(--texto); }
.foto--duotom img { filter: grayscale(1) contrast(1.1); mix-blend-mode: luminosity; opacity: 0.9; }
.foto--duotom::after { content: ""; position: absolute; inset: 0; background: var(--botao); mix-blend-mode: soft-light; opacity: 0.35; pointer-events: none; }
```

- **Legenda como peça de design.** Uma linha embaixo da foto dizendo o que é e onde ("Ajuste de porta de armário, oficina do Prado"), em texto pequeno. Dá cara de revista e de verdade.
- **Texto sobre foto** só com um bloco de cor sólida da marca ou uma faixa escura com o contraste conferido na captura (o portão marca como "não medido"). Nunca texto solto sobre a parte clara da foto.
- **Nunca:** recorte em bolha ou forma orgânica, moldura com sombra e cantos muito arredondados, cartões flutuando por cima do retrato com número, estrelinhas e confetes em volta, foto de banco, pessoa gerada por IA.
- **Sem foto do rosto:** a página usa as mãos, o lugar e o trabalho, e o "sobre" fica tipográfico com a frase dela assinada. Diga a ela, depois da prévia, que um retrato de trabalho (seção 5 do `padrao-visual.md`) é o que mais vai melhorar a página.

## 7. Prova de nível premium

A prova é desenhada, não listada. Use o que ela tem, nesta ordem de força, e dê a cada uma o tamanho que ela merece:

- **Depoimento autorizado:** a frase em letra grande (h2 ou maior), com aspas desenhadas na fonte do título, o nome autorizado, a função e a cidade embaixo, em texto pequeno. Um depoimento forte sozinho vale mais que três pequenos. Nunca carrossel.
- **Nota do Google:** como tipografia, não como estrelinha: o número grande ("4,8"), embaixo "51 avaliações no Google" e o link "Ver as avaliações no Google". Sem marcar no schema.org (`seo.md`).
- **Números reais:** como ficha (lista de definição, números tabulares, fio fino), cada um com o que ele quer dizer ("14 anos" e embaixo "na mesma oficina do Prado"). Número sem fonte não entra.
- **Registro profissional:** como selo tipográfico ("CRN-8 00000" em letra pequena com fio em volta), perto do nome dela e do botão. Sem ícone de escudo nem de medalha.
- **A promessa dela assinada:** a frase da `voz.md` que é compromisso ("Se eu atrasar, você sabe antes de mim"), com o nome dela embaixo. Funciona como prova quando não há depoimento.
- **Perto do pedido:** uma linha de prova a um palmo do botão da abertura e do botão final, sempre.

## 8. A chamada para a ação

- **Um botão, sempre igual:** mesmo texto, mesma cor, do nav à chamada final e à barra do celular. Altura de 52 a 60 px, letra do título em 600 ou 700, raio da marca. É a coisa de cor mais forte da página: a cor do botão aparece pouco no resto.
- **O texto diz o que acontece**, e embaixo vem uma linha do que acontece depois do clique e uma prova curta.
- **A chamada final é um momento**, não mais uma seção: a promessa como convite em letra grande (do tamanho do h1 ou perto), o botão grande, a linha do depois, e os outros contatos menores. Fundo em campo de cor da marca ou no tom mais escuro, se a direção pede; a seção tem respiro de sobra.
- **Sem seta** no fim do texto do botão, sem dois botões do mesmo peso, sem "Saiba mais".

## 9. O movimento

Um momento orquestrado na abertura e respostas ao toque. Tudo dentro de `@media (prefers-reduced-motion: no-preference)`, só em CSS, e a página aparece inteira sem ele (o estado final é o normal; a animação só começa de outro lugar).

```css
@media (prefers-reduced-motion: no-preference) {
  .abertura h1 .linha { display: block; animation: subir 700ms cubic-bezier(.2,.7,.2,1) both; }
  .abertura h1 .linha:nth-child(2) { animation-delay: 90ms; }
  .abertura h1 .linha:nth-child(3) { animation-delay: 180ms; }
  .abertura .foto img { animation: revelar 900ms cubic-bezier(.2,.7,.2,1) 150ms both; }
  @keyframes subir { from { opacity: 0; transform: translateY(0.35em); } }
  @keyframes revelar { from { clip-path: inset(0 0 100% 0); } }
}
```

Se o título tiver `<span class="linha">`, ele continua sendo um `h1` só, lido inteiro pelo leitor de tela. Um efeito ligado à rolagem, no máximo, e só em elemento decorativo (`padrao-visual.md`, seção 7). Nada de cada seção subindo ao rolar, nada de número contando.

## 10. O que vai no `direcao.md`

Depois que ela escolhe, o `direcao.md` tem, com a data:

1. `Direção: <nome>` (base: <perfil>) e o conceito em uma frase.
2. A matéria-prima (a tabela da seção 1, curta).
3. A posição nos sete eixos.
4. `Régua:` as duas referências do `referencias.md` e o que vem de cada uma.
5. As partes do `padrao-visual.md`, seção 1 (paleta com papéis e contraste, par de fontes e escala, espaçamento, grid, imagem com o tratamento de cada foto, elemento memorável e wireframes em 390 e 1440, a composição de cada seção, `Palavra-chave:` e `Rastreamento:`).
6. A revisão contra o genérico: o que sairia igual na página de outro negócio, e o que você trocou.
