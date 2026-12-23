# Neo-Brutalism

**Quando usar:** startup, agência, marca jovem e criativa. Só quando a marca pede ousadia: a voz dela é despojada e as palavras dela em `identidade-visual.md` falam em ousado, jovem, diferente.

**A ideia:** blocos chapados, bordas grossas, sombra dura deslocada, tipografia pesada. Parece feito à mão de propósito, mas é organizado.

## Tipografia
- Fonte de título da marca no peso máximo, muito grande, entrelinha 0,95 a 1,05. Texto em 18 px, peso regular ou médio, entrelinha 1,55.
- Títulos podem quebrar o grid (passar da coluna, encostar na borda), o texto nunca.

## Paleta a partir da marca
- Cores da marca chapadas, sem degradê. Um tom bem escuro do texto da marca para bordas e sombras (o "preto" do perfil é o da marca).
- Blocos alternando o fundo, a cor do botão e o fundo do cartão do `tokens.json`, sempre com os pares que passaram no contraste.

## Grid e espaçamento
- 12 colunas com blocos que se deslocam de propósito (2 a 4 graus de rotação em um ou dois elementos decorativos, nunca em texto longo).
- Bordas de 2 a 3 px, sombra dura de 4 a 6 px deslocada para baixo e para a direita, sem desfoque.
- Respiro de 96 a 128 px entre seções.

## Imagem
- Foto real recortada com borda grossa e sombra dura, ou adesivos em SVG desenhados para ela com o vocabulário do negócio. Nada de clip-art.

## Componentes
- **Hero:** título enorme, um bloco de cor com a linha de apoio, o botão com borda e sombra dura.
- **Nav:** fundo sólido com borda grossa embaixo, botão com sombra dura.
- **Blocos:** caixas com borda e sombra, de tamanhos diferentes. Cada uma com uma ideia.
- **CTA:** no hover, a sombra some e o botão desce 4 px (parece apertado), em 100 ms.
- **Rodapé:** bloco de cor com borda em cima.

## Movimento
- Só resposta à ação: botão apertando, bloco com sombra que cresce no hover. Nada animado ao rolar.

## Evitar
- Ousadia que esconde a oferta: a promessa e o botão continuam sendo o que mais se vê. Cores fora da marca. Rotação em texto que precisa ser lido. Fonte fina.

## Conformidade
- Os blocos de cor usam só os pares do `tokens.json` que passaram no contraste. Texto sobre a cor do botão segue o par do botão.
- A sombra dura não pode ser o único sinal de foco: contorno de 3 px no tom escuro da marca, afastado 3 px.
- Rotação e deslocamento nunca em campo de formulário, botão ou texto corrido.
