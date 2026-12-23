# Glassmorphism

**Quando usar:** fintech, app, tecnologia de consumo. Com moderação e com contraste garantido.

**A ideia:** camadas translúcidas sobre um fundo com cor, como vidro fosco. O vidro é tempero: dois ou três elementos na página, não ela toda.

## Tipografia
- Fonte de título da marca em seminegrito, grande e limpa. Texto em 17 a 18 px, peso regular, entrelinha 1,55.
- Nunca texto fino sobre vidro.

## Paleta a partir da marca
- Fundo de cor feito só com as cores da marca: duas ou três manchas grandes e desfocadas (tons da cor do botão e do fundo) atrás das camadas de vidro. Nenhum matiz novo.
- Vidro: fundo da marca com 60% a 75% de opacidade, `backdrop-filter: blur(16px) saturate(140%)`, borda de 1 px branca ou do texto com 20% a 30%.
- Sem suporte a `backdrop-filter`, o vidro vira o fundo da marca com 92% de opacidade (`@supports not (backdrop-filter: blur(1px))`).

## Grid e espaçamento
- 12 colunas, largura máxima de 1160 px. Respiro de 112 a 144 px entre seções. Seções de leitura (perguntas, sobre, política) em fundo sólido, sem vidro.

## Imagem
- Tela do produto ou do app real dentro de um vidro, ou foto real com recorte arredondado no raio da marca.

## Componentes
- **Hero:** fundo de cor com as manchas, título sobre fundo sólido ou sobre vidro com contraste medido, um cartão de vidro com a informação mais importante (a oferta ou o produto).
- **Nav:** vidro ao rolar (fundo 75% e desfoque no `::before` do nav, nunca no nav: ver `componentes.md`), sólido no celular se o desfoque pesar.
- **Blocos:** no máximo três elementos de vidro na página inteira; o resto em fundo sólido.
- **CTA:** botão sólido, nunca de vidro.
- **Rodapé:** sólido.

## Movimento
- As manchas de fundo podem se mover devagar (20 a 30 s por ciclo) só com `prefers-reduced-motion: no-preference`; com menos movimento, ficam paradas. Nada mais se mexe sozinho.

## Evitar
- Texto pequeno sobre vidro, vidro em cima de vidro, botão translúcido, cores de fundo que não são da marca, a página toda em vidro.

## Conformidade
- O contraste do texto sobre vidro depende do que passa por baixo. Meça no pior ponto: o texto do vidro contra a mancha mais clara (ou mais escura) atrás dele. Se não der 4,5:1, aumente a opacidade do vidro até dar. O portão marca esses textos como "não medido": confira na captura e escreva o número em `landing/direcao.md`.
- Campo de formulário nunca em vidro: fundo sólido e borda com 3:1.
- O desfoque pesa em celular fraco: no máximo três elementos com `backdrop-filter`.
