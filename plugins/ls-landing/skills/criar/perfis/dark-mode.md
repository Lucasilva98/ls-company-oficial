# Dark Mode UI

**Quando usar:** tecnologia, segurança, IA, produtos digitais. Quando o fundo da marca é escuro, quase sempre entra na recomendação.

**A ideia:** fundo escuro com camadas de profundidade, luz só onde importa. Lembra uma boa interface de produto, não um cartaz.

## Tipografia
- Fonte de título da marca em seminegrito (600 a 700). Em fundo escuro as letras parecem mais grossas: um peso abaixo do que usaria no claro.
- Texto em 17 a 18 px, peso regular, entrelinha 1,6, cor do texto da marca (nunca branco puro sobre preto puro: use os tons da marca).

## Paleta a partir da marca
- Três níveis de fundo tirados do fundo da marca: a base, um tom 4% mais claro para seções e um 8% mais claro para blocos. Profundidade por tom, não por sombra.
- A cor do botão como luz: botão, um número, um traço. Um brilho suave atrás de um elemento só (um `radial-gradient` da cor do botão com 12% a 18% de opacidade), nunca em toda seção.
- Texto secundário com o texto da marca em 70% a 80%: confira o contraste, porque é onde reprova.

## Grid e espaçamento
- 12 colunas, largura máxima de 1200 px. Respiro de 112 a 144 px entre seções.
- Blocos com borda de 1 px no tom do texto a 10% ou 12% de opacidade.

## Imagem
- Foto real tratada para o escuro: escurecida nas bordas, ou recortada com fundo escuro. Tela do produto real, com moldura simples.
- Ilustração em SVG de linha na cor do texto e um detalhe na cor do botão: fluxo de dados, rota, rede.

## Componentes
- **Hero:** título grande, linha de apoio em tom secundário, botão na cor de destaque, e a imagem do produto ou do processo à direita com o brilho atrás.
- **Nav:** fundo da base com 85% a 92% de opacidade e desfoque (`backdrop-filter: blur(12px)` no `::before` do nav, nunca no nav: ver `componentes.md`) ao rolar, linha de 1 px embaixo.
- **Blocos:** painéis no tom 8% mais claro, raio da marca, borda fina. Cada painel com conteúdo diferente.
- **CTA:** botão sólido na cor de destaque com o texto do botão do `tokens.json`.
- **Rodapé:** no tom mais escuro da base.

## Movimento
- Um momento na abertura (o brilho aparece em 600 ms ou uma linha de rota se desenha), com `prefers-reduced-motion: no-preference`. Hover dos painéis: borda clareia.

## Evitar
- Neon, verde ácido ou roxo que não são da marca, texto cinza baixo demais, grade de pontos de fundo, partículas, cara de terminal com fonte monoespaçada.

## Conformidade
- Confira o contraste de todo texto secundário e dos textos pequenos do rodapé: é onde o escuro falha.
- Foco visível: contorno de 2 px na cor de destaque, que precisa de 3:1 contra o fundo.
- Não ofereça modo claro só porque dá: só se a marca dela tiver as duas paletas e as duas passarem no contraste.
