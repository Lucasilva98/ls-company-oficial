# Seções, copy e conversão

O que cada seção da página faz e como escrever. A direção de arte diz a aparência e a composição de cada seção (`direcao-de-arte.md`, seção 5); este arquivo diz o trabalho de cada bloco. Leia antes da direção de arte e de novo antes de escrever o texto.

## 1. Os princípios

- **Uma página, um passo.** Tudo leva ao mesmo botão. Link para fora só na política, nos termos e no rodapé.
- **O teste dos cinco segundos.** Quem olha a primeira tela do celular por cinco segundos tem que conseguir dizer: o que ela vende, para quem, onde (se é local) e o que fazer agora. Se uma dessas quatro falta, a abertura está errada.
- **Específico ganha de bonito.** "Instalação em um ou dois dias, homologação na Celesc por nossa conta" convence; "soluções completas em energia" não diz nada. Cada frase tem um substantivo concreto do negócio dela: o telhado, a conta de luz, o caminhão, a expedição, o vendedor de rua.
- **As palavras do cliente.** A dor e as perguntas saem do `cliente-ideal.md` e do `objecoes.md`, do jeito que o cliente fala. O jeito de responder sai da `voz.md`.
- **A objeção é respondida onde ela aparece.** Medo de empresa que some: perto da prova e do "sobre". Preço: nas perguntas frequentes e perto do botão final. Prazo: no método.
- **Prova perto do pedido.** Um fato de prova (anos, número com fonte, nota do Google, registro profissional) fica a um palmo do botão da abertura e do botão final.
- **O que acontece depois do clique.** Debaixo do botão, uma linha que tira o medo: "Você manda a conta de luz e eu respondo no mesmo dia útil." Só o que ela confirmou que faz.
- **Botão diz o que acontece:** verbo e destino ("Chamar no WhatsApp", "Agendar a visita", "Mandar a conta de luz"). Nada de "Saiba mais", "Enviar", "Fale conosco".
- **Leitura fácil.** Frases de até 20 palavras, um assunto por parágrafo, parágrafo de até quatro linhas no celular. Subtítulo que diz o benefício. Escreva para quem lê pulando.

## 2. O esqueleto

As seções, nesta ordem, cada uma com o `id` que o nav usa. As marcadas "se houver" só entram com conteúdo real.

| Seção | `id` | Entra |
|---|---|---|
| Nav superior | | sempre |
| Abertura | `topo` | sempre |
| O problema do cliente | `problema` | sempre |
| Como funciona (o método) | `como` | sempre |
| Prova | `prova` | se houver prova real |
| Para quem é | `para-quem` | se o `cliente-ideal.md` diz bem quem é e quem não é |
| O que está incluído | `inclui` | se a oferta tem entregas claras, condições, garantia ou forma de pagamento |
| Área atendida | `onde` | se o negócio é local ou regional |
| Sobre | `sobre` | sempre |
| Perguntas frequentes | `perguntas` | sempre, com três a seis |
| Chamada final | `contato` | sempre |
| Rodapé | | sempre |
| Barra do WhatsApp no celular | | se o objetivo é o WhatsApp (`componentes.md`, seção 11) |

Mínimo de seis seções no `main`, máximo de dez. O nav mostra no máximo cinco âncoras (as mais úteis para o cliente) e o botão.

**Ritmo:** duas seções seguidas nunca com a mesma composição nem o mesmo fundo. Escolha as composições no `direcao.md`, com o wireframe de cada uma; as variações abaixo são pontos de partida, e o repertório completo está no `direcao-de-arte.md`, seção 5.

## 3. As seções

### Abertura

**Trabalho:** passar no teste dos cinco segundos e mostrar o botão na primeira tela do celular.

**Texto:**
- **Promessa (h1):** o resultado ou a oferta, concreta, com o cliente ou o lugar quando cabe. De 6 a 14 palavras. Fórmulas que funcionam: "[o serviço] para [quem] em [onde]"; "[resultado que o cliente quer], [sem a dor que ele teme]"; a frase principal da `mensagem.md` se ela já passa no teste.
- **Linha de apoio:** como ela faz, ou o diferencial, numa frase na voz dela. Aqui cabe a frase dela da `voz.md`.
- **Botão** e a linha do que acontece depois do clique.
- **Prova curta:** um ou dois fatos, logo abaixo do botão ("Desde 2017 no oeste de SC", "Nota 4,9 com 37 avaliações no Google"), como texto ou lista, nunca separados por ponto no meio.

**Variações** (escolha pela direção e pelo que ela tem; mais no `direcao-de-arte.md`, seção 5):
1. **Foto real dominante:** a foto do trabalho ocupa metade da tela ou o fundo inteiro, com o texto num bloco de cor sólida da marca (nunca texto solto sobre foto).
2. **Tipográfica:** a promessa enorme, ocupando 8 a 10 colunas, como a imagem da página. Um único elemento gráfico do negócio ao lado ou atrás, sem competir.
3. **Com ficha:** promessa à esquerda e, à direita, uma ficha de dados reais (região, prazo, registro, forma de pagamento) em tabela ou lista de definição. Combina com Swiss.
4. **Com o objeto do trabalho:** o artefato real do negócio desenhado em HTML e CSS (a ficha da visita técnica, o cronograma da obra, a mensagem pronta do WhatsApp) com o texto real dela. Veja `padrao-visual.md`, seção 5.

**Evite:** tudo centralizado com dois botões e degradê atrás; h1 que é só o nome dela; h1 de mais de três linhas no computador (encurte ou diminua); espaço vazio entre o título e o botão.

### O problema do cliente

**Trabalho:** fazer o cliente pensar "é exatamente isso".

**Texto:** a dor do `cliente-ideal.md`, na voz do cliente, em duas a quatro situações concretas. Pode abrir com a pergunta que ele faz a si mesmo. Sem exagero e sem medo inventado.

**Variações:** lista com fio (um título forte e uma frase por dor); uma citação grande, a frase que o cliente fala, com a explicação ao lado; "como é hoje" e "como fica" em duas colunas, só com o que ela de fato muda.

### Como funciona

**Trabalho:** tirar o medo do desconhecido: o cliente vê o caminho inteiro e o que ele precisa fazer.

**Texto:** os três (ou quatro) passos do `empresa-e-produtos.md`. Cada passo com o título em verbo ("Visita e conta de luz"), uma ou duas frases, e o que o cliente faz e o que ela faz. Prazo só se ela confirmou.

**Variações:** linha do tempo horizontal no computador (vira vertical no celular), com a linha que liga os passos; passos com o título fixo à esquerda (`position: sticky`) e os passos rolando à direita; passos grandes, um por linha, com o número enorme. Aqui a numeração faz sentido, porque é sequência.

### Prova

**Trabalho:** mostrar que outras pessoas confiaram e deu certo.

**O que vale, nesta ordem de força:** depoimento real autorizado (com nome autorizado, tipo de negócio e cidade); nota do Google com o número de avaliações e o link; número com fonte ("320 sistemas instalados desde 2017"); registro profissional e certificação; anos de experiência; foto do trabalho feito, com autorização.

**Variações:** um depoimento em destaque, grande, com o resto dos fatos menores ao lado; fatos em blocos de tamanhos diferentes (o mais forte maior), nunca três caixas iguais; uma faixa estreita de fatos entre duas seções. Como desenhar cada tipo de prova (citação, nota do Google, número, registro, a frase dela assinada) está no `direcao-de-arte.md`, seção 7.

**Nunca:** depoimento, número, logo de cliente, selo ou prêmio sem prova; avaliação escolhida a dedo apresentada como média; "clientes satisfeitos" sem número nem nome.

### Para quem é (se houver)

**Trabalho:** fazer o cliente certo se reconhecer e o errado desistir antes de chamar, o que poupa o tempo dela.

**Texto:** "É para você se..." com três situações do `cliente-ideal.md`; e, se ela concordar, "Não é para você se..." com uma ou duas (por exemplo, "se a sua conta é menor que R$ 150").

**Variações:** duas colunas lado a lado; uma lista só com o "é para você" e uma frase final com o "não é".

### O que está incluído (se houver)

**Trabalho:** deixar claro o que o cliente leva e em que condições.

**Texto:** as entregas, a garantia que ela de fato dá, forma de pagamento e financiamento como ela informou, com o que vale ("depende da análise de crédito"). Preço só se ela informou, com a condição. Tudo o que estiver aqui vale como oferta (Código de Defesa do Consumidor, art. 30).

**Variações:** lista de definição (o item e o detalhe); tabela simples de duas colunas; um bloco de cor com a garantia em destaque.

### Área atendida (se houver)

**Trabalho:** dizer ao cliente e ao Google onde ela atende.

**Texto:** as cidades ou a região por extenso, e o que acontece fora delas ("Fora dessas cidades, consulte").

**Variações:** a lista de cidades em letra grande, como tipografia; a lista ao lado de um desenho abstrato da região (formas da marca, sem fingir mapa). Mapa de verdade só como link para o perfil no Google: um mapa desenhado à mão erra posição e escala.

### Sobre

**Trabalho:** mostrar a pessoa por trás da empresa. Em negócio local e B2B, o cliente compra de alguém.

**Texto:** a história do `quem-sou.md` e o porquê do `dna.md`, em primeira pessoa se a voz dela é assim. Uma frase dela em destaque. Registro profissional e equipe se ela quiser.

**Variações:** foto dela grande ao lado do texto; texto em duas colunas com a frase em destaque; linha do tempo curta da história (só datas reais).

### Perguntas frequentes

**Trabalho:** responder as objeções antes da conversa.

**Texto:** de três a seis, do `objecoes.md`, com a pergunta como o cliente faz ("E em dia nublado?") e a resposta dela com a informação na primeira frase. A mesma pergunta e a mesma resposta vão no `FAQPage` do schema.org.

**Variações:** título fixo à esquerda e perguntas à direita; perguntas em largura total com uma chamada ao lado ("Ficou outra dúvida? Me chama no WhatsApp").

### Chamada final

**Trabalho:** pedir o passo de novo, para quem leu tudo.

**Texto:** uma frase que retoma a promessa como convite, o mesmo botão, a linha do que acontece depois, e os outros contatos (telefone, e-mail, endereço, horário) para quem prefere. O formulário entra aqui, se houver. `id="contato"`.

**Variações:** bloco de cor cheia da marca; a frase em letra enorme com o botão; dividido com os contatos de um lado e o botão do outro. Em todas, a chamada final é um momento, não mais uma seção (`direcao-de-arte.md`, seção 8).

## 4. Palavras e frases

**Proibidas, porque servem para qualquer empresa** (o portão avisa): soluções inovadoras, completas ou personalizadas; excelência; somos referência; parceiro ideal; parceria de sucesso; qualidade e compromisso; transforme o seu negócio; potencialize; alavanque; revolucione; de ponta; atendimento diferenciado; nossa missão; mais do que uma empresa; venha nos conhecer; leve o seu negócio ao próximo nível; tudo o que você precisa.

**Troque por:** o fato que provaria o adjetivo. "Atendimento diferenciado" vira "se der problema, é comigo que você fala"; "qualidade" vira "a engenheira assina o projeto".

**Texto de link:** diga o destino ("Ler a política de cookies", "Ver as avaliações no Google"). Nada de "clique aqui", "saiba mais", seta no fim do texto (→) ou informações separadas por ponto no meio (A · B · C).

## 5. Anúncios e a página

Se ela anuncia (Instagram, Facebook, Google), a promessa da abertura repete a promessa do anúncio, com as mesmas palavras: quem clicou num anúncio de "energia solar para aviário" e cai numa página que fala de "casa" volta. Se ela tem anúncios muito diferentes entre si, sugira uma frase pronta diferente no WhatsApp por anúncio (`componentes.md`, seção 12) em vez de páginas diferentes. As políticas de anúncio da Meta e do Google pedem página com responsável, contato, política de privacidade e sem promessa enganosa: o portão já confere isso.
