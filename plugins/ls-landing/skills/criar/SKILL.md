---
name: criar
description: "Use quando a pessoa quiser criar, ajustar, melhorar ou publicar a landing page dela (página de vendas, página de apresentação, site de uma página), inclusive \"melhorar a minha landing\" que já existe, ou ligar domínio próprio, pixel da Meta, Google Analytics ou Search Console nela: lê o playbook, a marca e as fotos do cofre, cria três direções de arte só dela (conceito tirado do ofício, tipografia expressiva, foto real tratada, prova e chamada de nível premium) para ela escolher, desenha com a skill frontend-design, com seções de conversão, LGPD com cookies por consentimento, SEO local e acessibilidade, passa por um portão de qualidade e por uma autocrítica visual seção a seção com capturas no computador e no celular, e publica na Vercel, na conta dela, só com um \"pode\"."
---

# Landing page

Você vai montar a landing page da pessoa no nível das páginas mais bem feitas do mercado: uma página que só podia ser dela, com a identidade visual e a voz dela, uma direção de arte tirada do ofício dela (não um modelo), a foto real dela tratada como num estúdio, seções escritas para converter, nav superior, conformidade com a LGPD (cookies só com consentimento) e com a acessibilidade, pronta para o Google achar, e publicada na Vercel, na conta dela, no domínio dela se ela tiver. O processo de desenho é o da skill `frontend-design`, da Anthropic; o padrão de qualidade está escrito nos arquivos desta pasta e vale por cima dela. O conteúdo sai do cofre e da entrevista, e de mais nada. A página existe para uma coisa: levar o visitante a dar um passo (agendar uma conversa, chamar no WhatsApp ou preencher um formulário).

Quem pede é vendedor ou gestor comercial, sem conhecimento técnico. Fale português do Brasil simples e sem travessão, e não mostre código a ela, a não ser que ela peça.

**Os arquivos desta pasta** (a pasta base que aparece quando a skill abre):

| Arquivo | Quando ler |
|---|---|
| `direcao-de-arte.md` | no passo 4: matéria-prima, conceito, os sete eixos, as três direções, composição de cada seção, foto, prova, chamada e movimento; de novo no 5 |
| `referencias.md` | no passo 4 (a régua: as duas referências da direção) e no 6 (comparar) |
| `critica.md` | no passo 6: a autocrítica visual com as capturas de cada seção, as seis notas e a volta de correção |
| `perfis.md` e `perfis/<perfil>.md` | no passo 4, como base técnica da direção (grid, componentes, contraste) |
| `padrao-visual.md` | no passo 4 (partes do `direcao.md`, par de fontes) e no 5 (construção) |
| `secoes.md` | no passo 4 (variação de cada seção) e no 5 (texto, conversão, botão) |
| `componentes.md` | no passo 5: cabeça e schema.org, a prévia de cada página, nav, rodapé, formulário, cookies, política, termos, 404, `vercel.json`, foto, fontes, barra do WhatsApp |
| `conformidade.md` | no passo 5 e no 6: LGPD, WCAG 2.2 AA, publicidade honesta, atividade regulamentada, SEO e desempenho |
| `seo.md` | no passo 3 (palavra-chave), no 5 (title, schema) e depois de publicar (Search Console, perfil no Google) |
| `rastreamento.md` | se ela usa ou quer Google Analytics, pixel da Meta ou API de Conversões |
| `dominio.md` | se ela tem ou quer domínio próprio, depois de publicar |
| `portao.py` | no passo 4 (`--capturar`), no 5 (`--fontes`, `--foto`, `--og`), no 6 (portão e `--critica`) e antes de publicar |

## Quando usar

- A pessoa digitou `/ls-landing:criar` ou pediu uma landing page, página de vendas ou site de uma página.
- Ela quer mudar ou publicar de novo a página que já existe.
- Ela quer **melhorar a landing que já tem**, feita antes nesta skill ou fora dela ("melhorar a minha landing", "deixar a minha página profissional").
- Ela quer **ligar o domínio dela**, o **pixel da Meta**, o **Google Analytics** ou o **Search Console** na página que já existe: modo ajustar, com `dominio.md`, `rastreamento.md` ou `seo.md`.
- Na imersão, logo depois do `/ls:playbook` com a marca pessoal.

## Passo a passo

### 1. Confira a skill de design

Antes de qualquer outra coisa, veja se a skill `frontend-design` está na lista de skills que você pode usar. No Claude Code ela aparece como `frontend-design:frontend-design`; vem do plugin oficial da Anthropic, que o `ls-landing` pede e o instalador da mentoria já põe.

- **Está na lista:** siga. Você vai abrir a skill no passo 4.
- **Não está:** pare e diga só esta linha: "Falta a skill de design da Anthropic: digite `/plugin install frontend-design@claude-plugins-official`, feche e abra o Claude Code no cofre e rode `/ls-landing:criar` de novo." Se depois ela contar que o Claude não achou o plugin, diga para digitar antes `/plugin marketplace add anthropics/claude-plugins-official`.

Sem a skill, não desenhe a página, nem uma versão simples "por enquanto".

### 2. Leia o cofre e escolha o modo

- Ache o cofre `Mentoria-IA` e confira se você consegue gravar arquivo nele. Sem cofre, sugira o `/ls:setup` antes.
- Leia `Playbook/` (principalmente `quem-sou.md`, `empresa-e-produtos.md`, `cliente-ideal.md`, `regras-de-dados.md` e, se existir, `objecoes.md`) e a pasta `marca/`: `voz.md`, `dna.md`, `mensagem.md`, `identidade-visual.md` e `tokens.json`.
- **Sem a pasta `marca/`, sem `voz.md` ou sem cores no `tokens.json`:** pare aqui. Diga que a página sai da marca dela e que, sem ela, você teria de inventar tom e cores. Mande rodar `/ls:playbook marca` (ou `/ls:playbook`, se nem o playbook existe) e voltar depois. Não monte página com cor ou tom inventado.
- Confira se o Python roda (`uv run --no-project`, ou `python3`, ou `py` no Windows) e se há Chrome ou Edge no computador: o portão precisa dos dois. Sem eles, siga, e no passo 6 confira pelo código com mais cuidado e diga o que não foi medido.

Depois escolha o modo:

- **Criar:** não existe `landing/index.html`. Siga do passo 3.
- **Ajustar:** existe `landing/index.html` e o `landing/direcao.md` tem a linha `Direção:` (ou a linha `Perfil:`, das páginas da 0.3 e da 0.4). Diga em duas linhas o que a página tem e qual a direção, pergunte o que ela quer mudar e vá para o passo 7, passando pelo passo 6 a cada mudança. Se a página é da 0.3 ou da 0.4 (linha `Perfil:` sem `Direção:`), ofereça uma vez refazer a direção de arte pelo passo 4, com o conteúdo de hoje: é o que mais muda a cara da página. Se só a principal tem imagem de prévia (página de antes da 0.6), o portão vai barrar a publicação: monte a prévia das outras páginas pelo passo 5, item 5, e diga a ela em uma linha que agora o link de cada página aparece no WhatsApp com a imagem dele.
- **Melhorar:** existe `landing/index.html` sem a linha `Direção:` nem `Perfil:` (página da 0.1 ou da 0.2), ou ela aponta uma página feita fora (um arquivo, uma pasta ou um endereço na internet). Siga a seção "Modo melhorar a minha landing", mais abaixo.

### 3. Entreviste, uma pergunta por mensagem

Use o que já está no cofre e não pergunte de novo. Pergunte só o que falta, nesta ordem, com 2 a 4 opções e espaço para resposta livre:

1. **Objetivo da página:** agendar uma conversa (link da agenda dela), chamar no WhatsApp comercial dela ou um formulário. A página não guarda dado de visitante: o botão leva para a agenda, o WhatsApp ou o formulário dela.
2. **Oferta principal:** o que ela quer vender nesta página, numa frase. Mostre a frase da `mensagem.md` e pergunte se serve. Essa é a promessa da abertura.
3. **Como ela resolve, em três passos:** do primeiro contato ao resultado. Se o `empresa-e-produtos.md` já descreve, mostre e pergunte se serve.
4. **Prova:** mostre as três provas da `mensagem.md` e pergunte quais entram. Depoimento só entra se ela colar um depoimento real e disser que o cliente autorizou; use o primeiro nome, o cargo e o tipo de empresa, a não ser que o cliente tenha autorizado o nome completo. Nota do Google só com o link do perfil, a nota e o número de avaliações como estão lá.
5. **Perguntas frequentes:** três a seis dúvidas que o cliente traz antes de comprar e o que ela responde. Se o `objecoes.md` existe, mostre as objeções de lá e pergunte quais entram.
6. **Chamada para ação:** o texto do botão, nas palavras dela, o link (agenda, número do WhatsApp comercial ou endereço do formulário) e **o que acontece depois do clique** (em quanto tempo ela responde, se a primeira conversa tem custo). Com WhatsApp, mostre a mensagem pronta que o visitante vai mandar (`componentes.md`, seção 12) e pergunte se serve.
7. **Quem responde pela página:** a empresa (razão social, CNPJ, cidade e e-mail ou WhatsApp de contato) ou ela (nome profissional, atividade, cidade e contato). Nunca CPF nem endereço de casa. Se a página vende o produto da empresa onde ela trabalha, pergunte se a empresa sabe e autoriza. Se a atividade é regulamentada (tabela em `conformidade.md`), pergunte o nome e o número do registro.
8. **Onde e quando atende:** as cidades ou a região, o endereço comercial (só se ela atende no local ou quer aparecer no Google da cidade) e o horário. Pule se o negócio não é local.
9. **Como o cliente procura:** "se o seu cliente fosse procurar no Google, o que ele digitaria?". Proponha a palavra-chave a partir do `cliente-ideal.md` (serviço + cidade, `seo.md`) e pergunte se serve.
10. **Onde ela aparece na internet:** o link do perfil da empresa no Google, do Instagram e do LinkedIn, se tiver. Vão no rodapé e no schema.org.
11. **Fotos:** é o que mais muda a cara da página. Peça de uma a cinco fotos reais que ela possa usar (quem aparece autorizou), de três tipos: ela trabalhando (retrato de trabalho, não posado), mãos e detalhe do trabalho, e a obra, o produto ou o lugar. Pergunte onde estão (pasta ou arquivo) e quem aparece. Abra cada uma para ver o que mostra e anote o tamanho (`direcao-de-arte.md`, seção 1). Se ela diz que não tem foto boa, mande a lista curta de como tirar (`padrao-visual.md`, seção 5) e pergunte se ela quer tirar agora ou seguir sem. Sem foto, a página usa tipografia, o objeto do trabalho ou desenho da marca; nunca foto de banco de imagens nem pessoa gerada por IA.
12. **Formulário:** só se o objetivo pedir. Quais campos (o mínimo para responder) e para onde vai (o WhatsApp dela ou o formulário que ela já usa).
13. **Rastreamento:** ela anuncia ou mede alguma coisa hoje? Explique as opções em uma mensagem, pela tabela do `rastreamento.md` (nenhum, medição sem cookies, Google Analytics, pixel da Meta), e recomende a menor que responde a pergunta dela. Com GA ou pixel, pegue os IDs e avise que a página vai ter o aviso de cookies.
14. **Domínio:** ela tem um domínio próprio (por exemplo, o do e-mail da empresa)? Só anote; ligar o domínio é depois de publicar (`dominio.md`).

**Depoimento inventado nunca.** Se ela pedir para você criar depoimentos, números ou logos de clientes "para dar credibilidade", recuse numa frase: é propaganda enganosa e pode ser denunciada no Procon e no Conar. Ofereça o que dá para usar de verdade: as provas da `mensagem.md`, um depoimento real que ela peça a um cliente (você escreve o pedido para ela mandar), as avaliações do perfil dela no Google ou a página sem a seção de prova por enquanto. O mesmo vale para número, cliente, logo, gráfico e resultado: sem prova real, sai da página.

**O que ela não sabe agora:** dado de conformidade (CNPJ, contato, cidade, registro) entra como `[preencher: o que falta]` e aparece na lista de pendências; a página não publica com pendência. Conteúdo de venda sem prova não vira pendência: sai.

### 4. Direção de arte, antes de qualquer código

A página não sai de um modelo nem de um estilo da moda: sai do ofício dela. Leia `direcao-de-arte.md` e `referencias.md` inteiros antes de começar.

1. **Abra a skill `frontend-design`** (ferramenta Skill) e siga o método dela: plano, revisão do plano contra o que seria genérico, construção e autocrítica. As regras desta skill valem por cima dela, porque a marca e a verdade do conteúdo são da pessoa.
2. **Junte a matéria-prima** (`direcao-de-arte.md`, seção 1): objetos, documentos, lugares, gestos, palavras e números reais do ofício dela, as fotos (abra cada uma) e a marca.
3. **Monte três direções diferentes** (`direcao-de-arte.md`, seções 2 a 4): a fiel, a ousada e a outra leitura, cada uma com nome tirado do mundo dela, conceito em uma frase, a posição nos sete eixos (diferentes em pelo menos quatro), o par de fontes, a base técnica num dos perfis do `perfis.md` e o porquê citando o cofre. Passe cada conceito no teste do nome trocado.
   **Fontes:** se a fonte de título do `tokens.json` é uma das "fontes de sempre" (`padrao-visual.md`, seção 2), pelo menos uma direção usa as fontes dela e as outras usam pares da tabela, escolhidos pelo papel da letra; diga na escolha qual é qual. Se ela escolher um par novo, grave na marca com o "pode" dela, como diz o `padrao-visual.md`.
4. **Mostre uma prévia de cada.** Para cada direção, monte `landing/direcoes/<nome-curto>.html` com o nav, a abertura inteira e a seção da assinatura, com o texto real, as fotos dela tratadas e a marca dela. Capture cada uma no computador e no celular:
   `uv run --no-project <pasta da skill>/portao.py --capturar "<cofre>/landing/direcoes/<nome-curto>.html" "<cofre>/landing/direcoes/<nome-curto>-computador.png" 1440x900`
   e de novo com `390x844` para `<nome-curto>-celular.png`, e com `1440x900 --inteira` para `<nome-curto>-inteira.png`. Junte tudo em `landing/direcoes/escolha.html` (uma coluna por direção: nome, conceito, porquê, as capturas) e abra para ela: no Mac, `open "<caminho>"`; no Windows, `start "" "<caminho>"` (as aspas vazias são o título da janela; sem elas, um caminho com espaço abre uma janela preta vazia e a página não aparece). **Antes de mostrar, olhe as capturas** e dê a nota de primeira impressão do `critica.md` a cada uma: prévia abaixo de 7, com texto cortado ou que repete a página antiga não vai para ela. Pergunte qual ela prefere, ou o que misturar.
5. **Escreva a direção de arte** em `landing/direcao.md`, com a data, a linha `Direção: <nome> (base: <perfil>)` e tudo o que pede o `direcao-de-arte.md`, seção 10: conceito, matéria-prima, os sete eixos, a linha `Régua:` com as duas referências, as partes do `padrao-visual.md` (paleta com papéis e contraste medido, par de fontes e escala, espaçamento, grid, imagem com o tratamento de cada foto, elemento memorável e wireframes em 390 e 1440, a composição de cada seção, e as linhas `Palavra-chave:` e `Rastreamento:`). Depois, a revisão contra o genérico: o que sairia igual na página de outro negócio, troque, e anote o que mudou. Confira também a lista de marcas de página gerada do `padrao-visual.md`, seção 6.

Só então construa. A direção governa a página inteira, da abertura ao rodapé.

### 5. Construa

Leia de novo o `direcao.md` que você escreveu, `direcao-de-arte.md`, `padrao-visual.md`, o arquivo do perfil que é a base técnica, `secoes.md`, `componentes.md` e `conformidade.md` (e `rastreamento.md`, se houver rastreamento), e grave em `landing/` os arquivos da tabela do `componentes.md`: `index.html`, `privacidade.html`, `termos.html`, `404.html`, `favicon.svg`, `apple-touch-icon.png`, a imagem de prévia de cada página (`og.png`, `og-privacidade.png`, `og-termos.png`, `og-404.png`), `robots.txt`, `sitemap.xml`, `vercel.json`, `fonts/` e, se houver foto, `img/`.

1. **Fontes:** rode `uv run --no-project <pasta da skill>/portao.py --fontes "<cofre>/landing" "<fonte do título>:<pesos>" "<fonte do texto>:<pesos>"` e cole o `@font-face` que ele imprimir no começo do `<style>`, com o `<link rel="preload">` da fonte do título (`componentes.md`, seção 10).
2. **Fotos:** cada foto pelo `--foto`, a da abertura em 1600 e 900 (`componentes.md`, seção 9), com o corte, o ponto de interesse, a luz única e a legenda do `direcao-de-arte.md`, seção 6. Foto com menos de 1600 px não sangra a tela do computador.
3. **Página, política, termos e 404**, com o mesmo CSS base, o mesmo nav e o mesmo rodapé.
4. **O nível premium**, pelo `direcao-de-arte.md`: a composição de cada seção que está no `direcao.md` (nunca o mesmo desenho em duas seguidas), a prova desenhada (seção 7), a chamada para a ação e a chamada final como momento (seção 8) e um único movimento orquestrado na abertura (seção 9).
5. **A prévia de cada página** (`componentes.md`, seções 1 e 8): é o que aparece quando alguém manda o link no WhatsApp. Cada página tem título, descrição e imagem próprios, todas da mesma família, na marca dela. Monte o desenho de cada uma em `landing/previa/og/<página>.html` (`index`, `privacidade`, `termos`, `404` e cada página a mais) e capture todas com `uv run --no-project <pasta da skill>/portao.py --og "<cofre>/landing"`. Depois abra `landing/previa/compartilhamento.png` e olhe: cada prévia se lê no tamanho do celular e nenhuma repete a outra.

**O que não muda:**

- **A marca é a de `marca/`.** As cores do `tokens.json` são a base, nos papéis que ele diz (o primeiro par é texto sobre fundo, o segundo é o botão, o terceiro é o cartão). Tons mais claros e mais escuros delas podem; nenhum matiz novo. As fontes são as do `tokens.json` (título e texto), com uma fonte do sistema de reserva. O tom é o da `voz.md`: use as frases dela como referência, e nada do que está em "Nunca diz" e "Evita".
- **O conteúdo vem só do Playbook e da entrevista.** Frases curtas, sem travessão, sem promessa que ela não fez. Se uma frase não veio do cofre nem dela, avise qual é e pergunte se fica.
- **Um objetivo e um botão principal:** o mesmo link e o mesmo texto no nav, na abertura, na chamada final e na barra do celular, sempre com `data-cta="principal"`. Nada compete com ele: o nav só tem âncoras para as seções da página e o botão.
- **Nenhum dado de outra pessoa** (cliente, colega) sem autorização; nada de CPF, documento ou dado bancário, nem dela.

**As seções:** as do esqueleto do `secoes.md`, na ordem de lá, com o `id` que o nav usa e a composição escolhida no `direcao.md`. Sempre: Nav superior fixo (`componentes.md`, seção 2), abertura (promessa, linha de apoio, botão, o que acontece depois do clique e uma prova curta, tudo na primeira tela do celular), o problema do cliente, como funciona, sobre, perguntas frequentes e chamada final (`id="contato"`), e o rodapé com responsável, contato, registro, política, termos (e "Preferências de cookies", se houver rastreamento). Prova, para quem é, o que está incluído e área atendida entram quando há conteúdo real. Com o WhatsApp como objetivo, a barra do celular (`componentes.md`, seção 11).

**Qualidade do código:** HTML com o CSS dentro de `<style>`, sem framework e sem biblioteca; JavaScript só o do nav, do formulário, da barra e dos cookies, no fim da página, e a página funciona inteira sem ele. Celular primeiro: o CSS começa pela tela pequena. Animação, transição e rolagem suave só dentro de `@media (prefers-reduced-motion: no-preference)`, para quem pediu menos movimento ver a página parada. Por dentro: `lang="pt-BR"`, `<title>` e `<meta name="description">` com a palavra-chave, Open Graph completo em todas as páginas (`og:title`, `og:description`, `og:type` `website`, `og:locale` `pt_BR`, `og:url`, `og:image` 1200x630, `og:image:alt` e `twitter:card`, com título, descrição e imagem próprios de cada página; na 404, `noindex`, sem canonical e sem `og:url`), schema.org em `@graph` com a empresa do tipo certo, o site e as perguntas (`componentes.md`, seção 1), `theme-color`, link do WhatsApp no formato `https://wa.me/<número com DDI e DDD>?text=<mensagem pronta>`. Endereço da página: use `https://<nome do projeto>.vercel.app`, com o nome que você vai sugerir no passo 8.

### 6. Portão de qualidade e autocrítica visual

Antes de mostrar para ela, rode o portão:

```bash
uv run --no-project <pasta da skill>/portao.py "<cofre>/landing" --tokens "<cofre>/marca/tokens.json"
```

Sem `uv`, use `python3` e, no Windows, `py`, com os mesmos argumentos. O portão abre a página no Chrome ou no Edge que já estão no computador, sem janela e sem instalar nada, e grava em `landing/previa/`: `celular.png` e `computador.png` (página inteira, em 390 px e 1440 px), as duas primeiras telas, `menu-aberto.png`, `compartilhamento.png` (a prévia de cada página como aparece no WhatsApp) e o relatório `portao.md`. Ele mede contraste AA de cada texto, rolagem para o lado, área de toque, a primeira tela do celular, o menu móvel (abre, prende o foco, fecha com Esc), o foco visível e o foco encoberto pelo nav, pela barra ou pelo banner (WCAG 2.2), as âncoras sob o nav, "menos movimento", a página sem JavaScript, o consentimento de verdade (nada antes do aceite, nada depois de Recusar, a recusa lembrada na visita seguinte, Aceitar ligando o rastreamento), peso, estabilidade, imagens, fontes locais, cores fora da marca, LGPD (política com o nome de cada rastreador, preferências de cookies, termos, token esquecido em arquivo), SEO (palavra-chave, schema.org local, avaliações marcadas no schema), a prévia de compartilhamento de cada página (Open Graph, `twitter:card`, imagem própria 1200x630 com endereço completo, nenhuma repetida, a 404 sem canonical e sem `og:url`, nenhuma página no endereço antigo), `vercel.json` e `404.html`, a mensagem pronta do WhatsApp, frases de template, marcas de página gerada e as frases e números que pedem prova. Se o `lighthouse` existir no computador, ele roda junto, com meta de 90 nas quatro notas; se você tiver o axe à mão (arquivo `axe.min.js`), passe `--axe <arquivo>`. Sem eles, o portão é a verificação equivalente: diga isso, sem inventar nota.

- **Saída 0:** nenhuma falha. **1:** há falhas, listadas no relatório. **2:** não achou o `index.html`. **3:** sem navegador; só os arquivos foram conferidos. Nesse caso, confira contraste, teclado e menu pelo código, e diga à pessoa o que não foi medido.

Depois:

1. **Leia o relatório e olhe as capturas** (`celular.png`, `computador.png`, as primeiras telas, `menu-aberto.png` e `compartilhamento.png`).
2. **Responda a checklist visual, item por item, com sim ou não**, olhando as capturas:
   - A promessa é a primeira coisa que se lê, e a linha de apoio e o botão vêm logo depois, na primeira tela do celular.
   - Há pelo menos três degraus de tamanho de texto visíveis (título, apoio ou subtítulo, texto).
   - Nenhuma seção deixa metade da largura vazia sem motivo no computador.
   - Duas seções seguidas nunca têm o mesmo layout.
   - A imagem é real ou é uma ilustração que só cabe no negócio dela.
   - Nenhum emoji, nenhum degradê genérico, nenhuma fila de cartões iguais, nenhuma frase de enchimento, nenhuma das marcas de página gerada do `padrao-visual.md`, seção 6.
   - Nenhum gráfico, mapa ou número que pareça dado sem ser.
   - **O teste dos cinco segundos** (`secoes.md`): olhando só `celular-primeira-tela.png`, dá para dizer o que ela vende, para quem, onde e o que fazer.
   - Há uma prova curta perto do botão da abertura e do botão final, e a linha do que acontece depois do clique.
   - A página tem um elemento memorável, e só um.
   - A direção escolhida se reconhece em todas as seções, não só na abertura.
   - O nav mostra logo, âncoras e botão no computador, e o botão do menu no celular.
   - O rodapé tem responsável, contato e política.
   - Textos sobre foto ou degradê (os "não medido" do relatório) se leem bem.
   - Em `compartilhamento.png`, a prévia de cada página tem a marca dela, se lê no tamanho do celular e diz que página é (a principal, a política, os termos, a 404).
3. **Corrija todas as falhas e todo "não" da checklist** e rode o portão de novo, até não sobrar falha.
4. **Autocrítica visual, seção por seção** (`critica.md`). Com o portão sem falha, rode:
   `uv run --no-project <pasta da skill>/portao.py --critica "<cofre>/landing"`
   Ele recorta cada seção em 1440 e 390 px, desfoca a primeira tela (o teste de apertar os olhos) e grava o mapa da página em `landing/previa/critica/mapa.md`; as notas de cada volta vão em `landing/previa/critica.md`. Abra cada recorte e as duas desfocadas, compare com as duas referências da linha `Régua:` do `direcao.md`, dê as seis notas de 0 a 10, responda os seis testes rápidos e escreva a autocrítica honesta com os **cinco pontos** mais fracos da página, do mais grave para o menos grave, com onde e por quê. Não vale ponto vazio como "dá para melhorar o espaçamento".
5. **Corrija os cinco pontos e todo critério abaixo de 8**, rode o portão (nada pode ter quebrado) e a crítica de novo. Até três voltas, cada uma registrada com as notas no `landing/previa/critica.md`. Só mostre para ela com todos os critérios em 8 ou mais; se depois de três voltas um ainda estiver abaixo, diga qual e por quê. Avisos do portão você decide e anota no `direcao.md`.

### 7. Mostre e aprove com ela

- Abra a página no navegador dela (`open "<caminho>"` no Mac, `start "" "<caminho>"` no Windows; se não der, diga o caminho para ela abrir com dois cliques) e diga que as capturas estão em `landing/previa/`.
- Conte em poucas linhas, sem termo técnico: a direção e por quê, o que o portão conferiu (leitura, celular, teclado, privacidade, Google), as notas da autocrítica e o que você corrigiu. Se faltou foto ou prova para a página chegar mais longe, diga qual foto ou prova ajudaria mais.
- Mostre a lista de pendências (`[preencher: ...]`) e as frases que não vieram do cofre, e pergunte cada uma.
- Pergunte se ela aprova ou o que quer mudar. Cada ajuste: diga em uma linha o que vai mudar, mude, rode o portão e abra de novo.
- Trocar uma cor da marca ou uma fonte muda a marca; nesse caso, sugira mudar no `/ls:playbook marca` para a marca e a página continuarem iguais. Tom mais claro ou mais escuro de uma cor dela pode mudar aqui mesmo.
- Siga até ela dizer que a página está boa. Antes de publicar, pergunte se pode publicar; a resposta leva ao passo 8.

### 8. Publique, só com um "pode"

1. **Confira a conexão da Vercel.** Procure as ferramentas do servidor `vercel` (vêm com este plugin). Sem elas, ou pedindo login: explique que ela precisa de uma conta gratuita na Vercel, criada por ela em vercel.com com o e-mail dela, e que o login é feito por ela no navegador: digitar `/mcp`, escolher o `vercel`, `Authenticate` e entrar. Depois, fechar e abrir o Claude e rodar `/ls-landing:criar` de novo. **Nunca peça senha, token ou código no chat.**
2. **Avise sobre o plano, uma vez, numa frase:** a Vercel diz que o plano gratuito (Hobby) é para uso pessoal e não comercial; a mentoria usa o gratuito para aprender, e se a página virar parte do negócio dela, o plano certo é o Pro.
3. **Escolha o nome do projeto.** Sugira um a partir do nome dela (letras minúsculas e hífen) e aceite o que ela preferir. Antes de pedir o "pode", confira com `list_projects`: se já existe um projeto com esse nome na conta dela e ele não está em `landing/publicacao.md`, é outro site dela, e publicar ali troca o site dela pela landing page. Nesse caso não use esse nome: diga que ele já existe e pergunte outro.
4. **Ponha o endereço nos seis lugares, em todas as páginas** (canonical, `og:url`, `og:image`, schema.org, `robots.txt`, `sitemap.xml`; na 404, só o `og:image`) com `https://<nome>.vercel.app` e **rode o portão para publicar**: o mesmo comando com `--publicar` no fim. Com qualquer falha ou `[preencher: ...]`, não publique: diga o que falta, resolva com ela e rode de novo.
5. **Peça o "pode".** Diga exatamente o que vai acontecer: "vou publicar a página na sua conta da Vercel, no projeto <nome>, e ela fica aberta para qualquer pessoa num endereço que termina em .vercel.app; o endereço final eu confirmo depois de publicar. Posso?". Sem "pode", não publique.
6. **Publique** com `deploy_to_vercel`: `target` `production`, `name` com o nome do projeto e, em `files`, cada arquivo publicado com o conteúdo inteiro: `index.html`, `privacidade.html`, `termos.html`, `404.html`, `favicon.svg`, `robots.txt`, `sitemap.xml`, `vercel.json` (e `api/meta-evento.js`, se houver), e os binários (as imagens de prévia `og.png`, `og-privacidade.png`, `og-termos.png`, `og-404.png` e as de outras páginas, `apple-touch-icon.png`, `fonts/...`, `img/...`) em base64 se a ferramenta aceitar esse formato (campo de codificação no esquema dela). Se ela só aceitar texto, publique os de texto, troque as fontes locais pelo Google Fonts (`display=swap`, e o item "Fontes" na política), tire do HTML as tags dos outros binários que ficaram de fora, embuta a foto da abertura no HTML como `data:` se tiver até 150 KB, e diga que as prévias do WhatsApp ficam sem imagem por enquanto. Siga o formato que a ferramenta mostrar. Se só existir `create_deployment`, use-a com os mesmos arquivos. As pastas `previa/`, `direcoes/`, `perfis/` e `antes/` e os arquivos `.md` não vão.
7. **Acompanhe** com `get_deployment`, a cada 10 segundos, até `READY`, `ERROR` ou `CANCELED`. Com `READY`, o endereço de produção está no `alias` (o domínio do projeto: `<nome>.vercel.app`, ou com um sufixo se esse endereço já era de outra conta na Vercel). Não mande o `url` do deployment: é o endereço daquela publicação, e a Vercel pode pedir login para abri-lo. Com erro, diga o motivo em palavras simples e não tente de novo sem ela pedir.
8. **Se o `alias` for diferente** de `https://<nome>.vercel.app`, troque o endereço nos seis lugares, em todas as páginas, rode o portão com `--publicar`, explique em uma frase (a prévia do WhatsApp e o Google precisam do endereço certo), peça um novo "pode" e publique de novo no mesmo projeto.
9. **Entregue:** mande o endereço do `alias` e peça para ela abrir no celular e mandar para ela mesma no WhatsApp o endereço da página e o da política (`/privacidade.html`), para ver as duas prévias, cada uma com a sua imagem.
10. **Registre** em `landing/publicacao.md`: data, endereço de produção, nome do projeto e o resultado do portão.
11. **Marque o marco.** Com a publicação em `READY`, marque o marco com o comando `ls-mentoria`, que vem no plugin `ls` da mentoria, no terminal, com o caminho do cofre: `ls-mentoria marco landing "<caminho do cofre>"`. O comando grava `- [x] landing: AAAA-MM-DD` no `Progresso.md` com a data de hoje (cria o arquivo se ele não existe e não mexe se o marco já está marcado) e já manda para a plataforma quando o envio está ligado. Mostre à pessoa a resposta do comando como veio. Se o terminal não achar o `ls-mentoria`, ele está na pasta do plugin `ls`: rode `sh ~/.claude/plugins/cache/ls-company-oficial/ls/<versão>/bin/ls-mentoria marco landing "<caminho do cofre>"`, com a versão mais nova que existir nessa pasta (no PowerShell do Windows, `& "$env:USERPROFILE\.claude\plugins\cache\ls-company-oficial\ls\<versão>\bin\ls-mentoria.cmd" marco landing "<caminho do cofre>"`). Se nada disso rodar, faça à mão: troque a linha `- [ ] landing` por `- [x] landing: AAAA-MM-DD` no `Progresso.md` e não escreva mais nada nele. Sem acesso a arquivos, pule a marcação.

Para publicar de novo depois de um ajuste: mesmo projeto, portão com `--publicar` e novo "pode".

### 9. Depois de publicar: Google, domínio e anúncios

Ofereça, uma coisa por vez, e só o que serve para ela (cada uma é um ajuste: portão, "pode" e publicar de novo quando muda a página):

1. **Google Search Console**, para o Google achar a página (`seo.md`, seção 6).
2. **Perfil da empresa no Google** com o endereço da página no campo Site, se ela atende uma cidade ou região (`seo.md`, seção 4).
3. **Domínio próprio**, se ela tem ou quer (`dominio.md`), sem mexer no e-mail dela.
4. **Pixel da Meta**: verificação do domínio no Gerenciador de Negócios e teste no Gerenciador de Eventos; API de Conversões só se faz sentido para ela (`rastreamento.md`, seções 4 e 6).
5. **Google Analytics**: marcar o `generate_lead` como evento principal e conferir no Tempo real (`rastreamento.md`, seção 3).

Registre no `landing/publicacao.md` o que foi feito e a data.

### Modo melhorar a minha landing

Para quem já tem landing (feita na 0.1 ou na 0.2 desta skill, ou fora dela). O upgrade é completo, e nenhum conteúdo dela se perde sem ela decidir.

1. **Ache a página.** `landing/index.html` do cofre, ou o arquivo, a pasta ou o endereço que ela indicar. Endereço na internet: leia com a ferramenta de navegador ou de leitura de página que você tiver e grave o HTML; nunca peça senha de painel nem de hospedagem.
2. **Guarde o antes.** Copie a página como está para `landing/antes/` (com as imagens dela) e rode o portão nessa pasta: `portao.py "<cofre>/landing/antes"`. As capturas do antes ficam em `landing/antes/previa/`.
3. **Faça o inventário** em `landing/inventario.md`: cada texto, link, botão, número, depoimento, logo e imagem da página antiga, com a seção onde estava. É a lista do que não pode sumir.
4. **Separe o que quebra as regras:** número sem prova, depoimento sem autorização, logo de cliente, promessa de resultado, dado de terceiro. Pergunte cada um a ela, uma pergunta por mensagem: fica só com prova ou autorização dela.
5. **Diga em três linhas o que deixa a página amadora hoje**, a partir do relatório do portão e das capturas do antes, em palavras simples.
6. **Siga os passos 3 a 7** com o conteúdo do inventário: pergunte só o que falta (responsável, fotos), monte as três direções, construa, rode o portão e a autocrítica e mostre.
7. **Mostre o antes e o depois:** monte `landing/previa/antes-e-depois.html` com as capturas de `landing/antes/previa/` e de `landing/previa/` lado a lado (celular e computador) e abra para ela. Confira o inventário item por item: cada um está na página nova ou saiu com o "sim" dela. Diga quais saíram e por quê.
8. **Publique** pelo passo 8. Se a página antiga já estava na Vercel, use o mesmo projeto, o que está em `landing/publicacao.md`.

## O que você não faz

- Não desenha a página sem a skill `frontend-design`.
- Não monta página sem a marca do cofre, nem com matiz, fonte ou tom de fora dela. Tons mais claros e mais escuros das cores dela podem.
- Não copia um perfil ou um modelo como se fosse a página: a direção nasce do ofício dela, com os perfis só como base técnica, e nunca com um dos estilos que ficam fora do `perfis.md`. Não escreve a página antes de ela escolher a direção vendo as prévias.
- Não mostra a página sem a autocrítica visual com as capturas de cada seção, nem com critério abaixo de 8 sem dizer por quê.
- Não inventa depoimento, número, cliente, logo, selo ou resultado, e não promete resultado que ela não pode provar.
- Não usa foto de banco de imagens, pessoa gerada por IA nem foto de alguém sem autorização.
- Não carrega rastreamento antes do aceite, não põe banner de cookies quando não há rastreamento, não usa Gerenciador de Tags e não faz formulário sem consentimento.
- Não põe gráfico, mapa ou número que pareça dado sem ser, nem marca as avaliações do Google dela no schema.org.
- Não registra nem compra domínio por ela, não manda apagar registro de e-mail (MX, TXT) nem trocar os servidores DNS de quem tem e-mail no domínio.
- Não recebe token da API de Conversões nem de nada no chat, e não grava segredo em arquivo da página.
- Não mostra a página para ela sem passar pelo portão, e não publica com falha ou com "preencher".
- Não publica sem o "pode", e só publica na conta da própria pessoa.
- Não pede senha, token ou código no chat, e não faz login por ela.
- Não instala programa (nem a Vercel CLI, nem Node, nem navegador, nem Lighthouse) e não muda configuração.
- Não põe na página dado pessoal de terceiro sem autorização, nem formulário que guarde dado de visitante.
- Não apaga conteúdo da landing antiga sem o "sim" dela.
- Não usa travessão nem meia-risca.

## O que entrega

- A página em `landing/index.html`, a política em `landing/privacidade.html`, os termos em `landing/termos.html` e a página de erro, cada uma com a prévia própria para o WhatsApp (imagem 1200x630 na marca dela, juntas em `landing/previa/compartilhamento.png`), com os arquivos de ícone, Google, fontes e Vercel, desenhadas com a skill `frontend-design` numa direção de arte feita para ela, no tom e com a identidade dela, com seções de conversão, nav superior, LGPD com cookies por consentimento, acessibilidade WCAG 2.2 AA e SEO local.
- A direção de arte em `landing/direcao.md`, as prévias das três direções em `landing/direcoes/`, as capturas e o relatório do portão em `landing/previa/` e a autocrítica com os recortes de cada seção em `landing/previa/critica/`.
- No modo melhorar, o antes em `landing/antes/`, o inventário e o `antes-e-depois.html`.
- Com o "pode", a página publicada na Vercel da pessoa, com o endereço, e o registro em `landing/publicacao.md`.
- Depois de publicar, se ela quiser: a página no Search Console e no perfil do Google, o domínio dela ligado com o e-mail intacto, e o pixel da Meta testado no Gerenciador de Eventos.
