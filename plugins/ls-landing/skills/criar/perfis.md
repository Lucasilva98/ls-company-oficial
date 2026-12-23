# Perfis de estilo

Um perfil é a **base técnica** de uma direção de arte: grid, forma dos componentes, regras de contraste e de movimento que funcionam juntas. Ele **não é a página**: o conceito, a composição de cada seção, o papel da letra e a assinatura vêm do ofício dela (`direcao-de-arte.md`). Dois negócios com o mesmo perfil de base saem com páginas diferentes. O perfil também **não troca a marca**: as cores e as fontes continuam as do `tokens.json` (ou o par novo que ela aprovar), o tom continua o da `voz.md`.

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

## Como escolher a base de cada direção

Cada uma das três direções do `direcao-de-arte.md` escolhe uma base daqui. Olhe três coisas, nesta ordem, e escreva o porquê em uma frase que cite o cofre:

1. **O negócio e o cliente ideal** (`empresa-e-produtos.md`, `cliente-ideal.md`): use a tabela acima. Quem compra de construtora quer ver obra e prazo (Swiss); quem contrata assessoria de investimentos quer sentir segurança e cuidado (Luxury ou Editorial); quem escolhe provedor de internet compara planos (Bento).
2. **A marca** (`tokens.json`, `identidade-visual.md`):
   - Fundo escuro no `tokens.json` puxa Dark Mode UI; fundo claro afasta.
   - Fonte de título serifada ou de alto contraste puxa Editorial ou Luxury. Sans pesada e geométrica puxa Swiss, Bento ou Neo-Brutalism. Não recomende Luxury com uma fonte de título grossa e arredondada: o perfil vive do contraste fino das letras.
   - Raio 0 ou 4 combina com Swiss, Editorial e Neo-Brutalism; raio 12 ou mais combina com Bento, Glassmorphism e Minimalism.
   - As palavras dela em `identidade-visual.md` ("sério", "moderno", "jovem", "premium") valem mais que qualquer regra daqui.
3. **A voz** (`voz.md`): voz direta e técnica pede Swiss ou Minimalism; voz de opinião e conteúdo pede Editorial; voz despojada e bem-humorada abre a porta para Neo-Brutalism.

A direção fiel costuma ter uma base segura (Minimalism ou Swiss, o que couber melhor); a ousada e a outra leitura, bases com mais personalidade. Mas o que separa as três direções são os sete eixos, não o nome da base.

## A prévia é por direção

A prévia não é mais por perfil: é por direção, com o nav, a abertura e a seção da assinatura, em `landing/direcoes/` e reunidas em `landing/direcoes/escolha.html` (`direcao-de-arte.md`, seção 4). A direção escolhida fica no `landing/direcao.md`, na linha `Direção: <nome> (base: <perfil>)`, e governa a página inteira; o arquivo do perfil de base, o `padrao-visual.md` e o `componentes.md` valem por cima dela no que é técnico.

## O que vale para todos

- Nav superior fixo, com fundo ao rolar, logo, âncoras e o botão principal, e menu móvel acessível (`componentes.md`).
- As seções e o texto do `secoes.md`, com a composição de cada seção escolhida no `direcao.md`.
- O que cada arquivo de perfil diz sobre "Hero", "Blocos" ou "Componentes" é uma possibilidade da base, não o desenho obrigatório: se a composição do `direcao.md` pede outra coisa, vale a do `direcao.md`.
- O par de fontes: o da marca ou o da tabela do `padrao-visual.md`, seção 2, pelo papel da letra, se ela escolher.
- Conformidade inteira (`conformidade.md`): LGPD, WCAG 2.2 AA, publicidade honesta, SEO e desempenho.
- O portão de qualidade e a autocrítica visual (`critica.md`) antes de mostrar, e o portão antes de publicar.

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
