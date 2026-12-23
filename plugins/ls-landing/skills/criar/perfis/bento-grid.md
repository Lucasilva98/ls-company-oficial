# Bento Grid

**Quando usar:** SaaS, produto com várias funções, provedor de internet, planos e serviços em módulos. Para quem precisa mostrar várias coisas sem virar uma lista sem fim.

**A ideia:** a página como uma caixa de bento: blocos de tamanhos diferentes num grid, cada um com uma ideia. O tamanho do bloco diz a importância.

## Tipografia
- Fonte de título da marca em seminegrito (600 a 700), títulos de bloco em 22 a 28 px, título principal em 48 a 64 px no computador.
- Texto de bloco em 16 a 17 px, entrelinha 1,5, no máximo três linhas por bloco.

## Paleta a partir da marca
- Fundo da marca. Blocos no fundo de cartão do `tokens.json` (o terceiro par), um ou dois blocos de destaque na cor do botão com o texto do botão.
- Tons mais claros e mais escuros das cores da marca para diferenciar blocos; nenhum matiz novo.

## Grid e espaçamento
- Grid de 4 colunas no computador (ou 6), com linhas de altura fixa (180 a 220 px) e blocos ocupando 1x1, 2x1, 1x2 ou 2x2. No celular, uma coluna, na ordem de importância.
- Calha entre blocos de 12 a 16 px. Respiro de 96 a 128 px entre seções.
- Use `grid-template-areas` ou `grid-column: span` para que o bloco maior seja de fato o mais importante.

## Imagem
- Foto real dentro do bloco (a equipe instalando, o produto na mão), com o raio da marca e `object-fit: cover`.
- Ilustração em SVG feita para o bloco: mapa da região atendida, gráfico de velocidade com o número real do plano, tela do produto desenhada a partir do produto real.

## Componentes
- **Hero:** título e botão no bloco grande à esquerda (2x2), três blocos menores com os diferenciais reais.
- **Nav:** fundo sólido da marca ao rolar, botão à direita, âncoras para as seções.
- **Blocos:** tamanhos diferentes de verdade. Nunca a fileira de três blocos iguais: se o conteúdo tem peso igual, use lista, não bento.
- **Planos (provedor, SaaS):** um bloco por plano com preço e condição só se ela informou; o recomendado maior ou na cor de destaque.
- **CTA:** botão sólido, raio da marca, também dentro do bloco de destaque.
- **Rodapé:** um bloco largo com responsável, CNPJ, contato e política.

## Movimento
- No hover (só em quem tem mouse), o bloco clicável sobe 2 px e a borda escurece, em 150 ms. Nada entra animado ao rolar.

## Evitar
- Blocos todos do mesmo tamanho, ícone grande genérico no centro de cada bloco, número inventado para encher bloco, preço que ela não deu.

## Conformidade
- A ordem do HTML é a ordem de leitura do celular; o grid só reorganiza o visual. O teclado segue a ordem do HTML.
- Bloco inteiro clicável: um único `<a>` com texto que diz o destino, nunca um bloco com dois links.
- Bloco de destaque na cor do botão: o texto dele usa o par do botão do `tokens.json`, que já passou no contraste.
