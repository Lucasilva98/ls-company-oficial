# Perfis de estilo

Um perfil é o jeito da página inteira: grid, tratamento da tipografia, forma dos componentes, imagem e movimento. Ele **não troca a marca**: as cores e as fontes continuam as do `tokens.json`, o tom continua o da `voz.md`. O perfil diz como usar a marca.

São só oito, escolhidos para negócio: quem visita uma landing de um comercial B2B quer entender rápido, confiar e falar com alguém. Estilo que atrapalha leitura, contraste ou credibilidade não entra.

## Os oito

| Perfil | Arquivo | Para que negócio | Sensação |
|---|---|---|---|
| Minimalism | `perfis/minimalism.md` | consultoria, serviço profissional, B2B em geral | calma, clareza, confiança. É o padrão seguro |
| Swiss Design | `perfis/swiss.md` | engenharia, construtora, indústria, tecnologia B2B | precisão, ordem, competência técnica |
| Editorial Design | `perfis/editorial.md` | assessoria, advocacia, consultoria, marca pessoal com conteúdo | autoridade, ritmo de revista, opinião |
| Luxury Typography | `perfis/luxury-typography.md` | imobiliária de alto padrão, investimentos, arquitetura, joalheria, estética premium | exclusividade, silêncio, cuidado |
| Bento Grid | `perfis/bento-grid.md` | SaaS, produto com várias funções, provedor de internet, planos e serviços em módulos | tudo à vista, organizado em blocos |
| Dark Mode UI | `perfis/dark-mode.md` | tecnologia, segurança, IA, produtos digitais | foco, tecnologia, profundidade |
| Glassmorphism | `perfis/glassmorphism.md` | fintech, app, tecnologia de consumo | leveza, camadas, produto digital. Com moderação |
| Neo-Brutalism | `perfis/neo-brutalism.md` | startup, agência, marca jovem e criativa | ousadia, energia, personalidade. Só quando a marca pede |

## Como recomendar dois ou três

Olhe três coisas, nesta ordem, e escreva o porquê de cada recomendação em uma frase que cite o cofre:

1. **O negócio e o cliente ideal** (`empresa-e-produtos.md`, `cliente-ideal.md`): use a tabela acima. Quem compra de construtora quer ver obra e prazo (Swiss); quem contrata assessoria de investimentos quer sentir segurança e cuidado (Luxury ou Editorial); quem escolhe provedor de internet compara planos (Bento).
2. **A marca** (`tokens.json`, `identidade-visual.md`):
   - Fundo escuro no `tokens.json` puxa Dark Mode UI; fundo claro afasta.
   - Fonte de título serifada ou de alto contraste puxa Editorial ou Luxury. Sans pesada e geométrica puxa Swiss, Bento ou Neo-Brutalism. Não recomende Luxury com uma fonte de título grossa e arredondada: o perfil vive do contraste fino das letras.
   - Raio 0 ou 4 combina com Swiss, Editorial e Neo-Brutalism; raio 12 ou mais combina com Bento, Glassmorphism e Minimalism.
   - As palavras dela em `identidade-visual.md` ("sério", "moderno", "jovem", "premium") valem mais que qualquer regra daqui.
3. **A voz** (`voz.md`): voz direta e técnica pede Swiss ou Minimalism; voz de opinião e conteúdo pede Editorial; voz despojada e bem-humorada abre a porta para Neo-Brutalism.

Recomende sempre um perfil seguro (Minimalism ou Swiss, o que couber melhor) e um ou dois que tenham mais personalidade. Os recomendados têm que ser bem diferentes entre si; dois perfis que dariam a mesma página não valem como escolha.

## A prévia de cada perfil

Para cada recomendado, monte `landing/perfis/<perfil>.html` só com o nav e a abertura, com o texto real dela (a oferta, a linha de apoio, o botão) e a marca dela, seguindo o arquivo do perfil. Capture com o `portao.py --capturar` em 1440x900 e 390x844 e junte as capturas em `landing/perfis/escolha.html`: uma coluna por perfil, com o nome, o porquê em uma frase e as duas capturas. Abra essa página para ela escolher. A prévia é rascunho: não precisa passar no portão, mas não pode ter texto inventado.

O perfil escolhido fica em `landing/direcao.md` (linha `Perfil: <nome>`, com a data e o porquê) e governa a página inteira: cada decisão do passo de construção sai do arquivo do perfil, e o `padrao-visual.md` e o `componentes.md` valem por cima dele.

## O que vale para todos

- Nav superior fixo, com fundo ao rolar, logo, âncoras e o botão principal, e menu móvel acessível (`componentes.md`).
- As seções e o texto do `secoes.md`, com a variação de cada seção escolhida para o perfil.
- O par de fontes: o da marca ou o do perfil na tabela do `padrao-visual.md`, seção 2, se ela escolher.
- Conformidade inteira (`conformidade.md`): LGPD, WCAG 2.2 AA, publicidade honesta, SEO e desempenho.
- O portão de qualidade antes de mostrar e antes de publicar.

## Os que ficam fora

Atrapalham a conversão, a acessibilidade ou a credibilidade de um negócio, então não entram nem a pedido; se a pessoa pedir um deles, explique numa frase e ofereça o perfil mais próximo da lista:

| Fora | Por quê | Ofereça |
|---|---|---|
| Maximalism, Mixed Media, Scrapbook, Graffiti | excesso de elementos esconde a oferta e o botão | Neo-Brutalism ou Editorial |
| Brutalism (o cru, sem o "neo") | ignora hierarquia e contraste de propósito | Neo-Brutalism |
| Neumorphism | sombras claras sobre fundo claro reprovam no contraste de componentes (3:1) | Minimalism |
| Surrealism, Conceptual Sketch, Ethereal, Anthropomorphic | a imagem compete com a mensagem e confunde o que se vende | Editorial |
| Y2K, Synthwave, Cyberpunk, Cybercore | brilho, neon e texto sobre imagem reprovam no contraste e datam a marca | Dark Mode UI |
| Pixel Art | lê como jogo, não como fornecedor | Neo-Brutalism |
| Victorian, Gothic, Bohemian | ornamento pesado e fontes de leitura difícil | Luxury Typography ou Editorial |
| Wabi Sabi, Claymorphism | ver as exceções abaixo | Minimalism ou Glassmorphism |

**Exceções documentadas.** Wabi Sabi pode entrar para bem-estar e produto artesanal; Claymorphism, para produto infantil ou app de consumo. Nenhum aluno da mentoria hoje tem esse perfil de negócio. Se aparecer, siga o Minimalism como base, aplique só a textura (Wabi Sabi: tons terrosos da própria marca, imperfeição na imagem, nunca no texto; Claymorphism: formas 3D suaves só em ilustração, nunca em botão ou campo) e grave em `landing/direcao.md` que é uma exceção e por quê.
