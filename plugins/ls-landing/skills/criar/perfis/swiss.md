# Swiss Design

**Quando usar:** engenharia, construtora, indústria, tecnologia B2B. Para quem vende competência técnica e prazo.

**A ideia:** grid rígido e visível, tipografia forte, informação organizada como numa prancha técnica. A clareza é a estética.

## Tipografia
- Fonte de título da marca em negrito (700 a 800), grande, alinhada à esquerda, sem centralizar nunca. Se a marca tiver uma sans, ela brilha aqui; se tiver serifa, use a serifa só nos títulos e mantenha a mesma disciplina.
- Texto de 17 a 18 px, entrelinha 1,55. Rótulos técnicos (medidas, prazos, normas) em 14 a 15 px, peso 600, em caixa normal, nunca em maiúsculas com espaçamento.
- Escala com razão 1,333 no celular e 1,5 no computador: contraste forte entre o título e o resto.

## Paleta a partir da marca
- Fundo claro da marca, texto escuro da marca. A cor do botão como única cor de ênfase, usada em blocos sólidos (uma faixa, um número, um marcador), nunca em degradê.
- Um tom bem escuro do texto da marca para uma seção de contraste (a dor do cliente ou a chamada final).

## Grid e espaçamento
- 12 colunas no computador e 4 no celular, colunas de 72 a 80 px, calha de 24 px. Mostre o grid: linhas de 1 px marcando colunas ou módulos em uma ou duas seções.
- Blocos de texto começam sempre numa linha do grid. Nada flutua.
- Respiro entre seções de 112 a 144 px no computador, 72 a 88 px no celular.

## Imagem
- Foto real da obra, da fábrica, do produto, em recorte reto (raio 0 ou o raio da marca), alinhada às colunas. Pode ser em preto e branco com a cor da marca num detalhe, se a foto colorida brigar com a paleta.
- Ilustração técnica em SVG feita para ela: planta, corte, diagrama do processo, com traço de 1,5 px na cor do texto e um único detalhe na cor do botão.

## Componentes
- **Hero:** título em 8 colunas, quebrando em 2 a 3 linhas. À direita ou embaixo, uma ficha técnica: 3 a 4 linhas de dado real (prazo, região atendida, capacidade) em tabela simples.
- **Nav:** barra com linha de 1 px embaixo, fundo sólido ao rolar, logo à esquerda, âncoras alinhadas ao grid, botão à direita.
- **Blocos:** módulos de grid com borda de 1 px, sem sombra, sem raio (ou o raio da marca se for 4 ou menos). Numeração só no método, que é sequência.
- **CTA:** botão retangular sólido; no hover, inverte (fundo vira texto).
- **Rodapé:** tabela de quatro colunas: responsável, contato, região, política de privacidade.

## Movimento
- Mínimo. Linhas do grid podem se desenhar uma vez na abertura (500 ms), com `prefers-reduced-motion: no-preference`. Fora isso, só resposta à ação.

## Evitar
- Grid decorativo que não organiza nada, números inventados para preencher a ficha técnica (sem dado, a ficha sai), fonte monoespaçada para parecer técnica, tudo em maiúsculas.

## Conformidade
- Linhas de 1 px do grid são decoração: o texto e os campos não dependem delas.
- A ficha técnica é uma `<table>` ou uma `<dl>` de verdade, para o leitor de tela.
