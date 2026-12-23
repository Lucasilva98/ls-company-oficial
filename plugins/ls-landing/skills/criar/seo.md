# SEO: ser achada no Google e nos assistentes de IA

Uma landing de uma página não vai ganhar do portal de notícias, mas pode aparecer para quem procura o serviço dela na cidade dela. Isso depende de três coisas: a página dizer com clareza o que ela faz, onde e para quem; o Google saber que a página existe; e o perfil da empresa no Google apontar para ela.

## 1. A palavra-chave

Antes da direção de arte, escolha com ela **uma** palavra-chave principal: o que o cliente digitaria no Google para achar alguém como ela. Quase sempre é **serviço + cidade ou região** ("energia solar em Chapecó", "contador para clínica em Curitiba", "embalagem de papelão sob medida SC"). B2B sem cidade: o serviço como o comprador fala ("ERP para distribuidora de bebidas").

- De onde sai: o `cliente-ideal.md` ("o que ele digita no Google"), o `empresa-e-produtos.md` e a pergunta da entrevista. Use as palavras do cliente, não as do setor ("placa solar" pode ser mais buscado que "sistema fotovoltaico": use as duas na página).
- Mais duas ou três secundárias, variações naturais ("placa solar preço", "energia solar para aviário").
- Grave no `direcao.md` numa linha só: `Palavra-chave: energia solar em Chapecó`. O portão confere se ela está no title, na description e no topo da página.

**Onde ela entra**, escrita como gente fala, sem repetir à toa:

| Lugar | Como |
|---|---|
| `<title>` | no começo: "Energia solar em Chapecó e região \| Solar Exemplo" (até 60 caracteres) |
| `description` | a oferta com a palavra-chave e o próximo passo, de 120 a 155 caracteres |
| h1, linha de apoio ou um h2 | pelo menos um deles, sem forçar a promessa |
| texto | uma ou duas vezes no corpo, na área atendida e nas perguntas frequentes |
| `alt` da foto principal | se a foto mostra o serviço, descreva com as palavras do serviço e da cidade |
| endereço da página | com domínio próprio, o nome da empresa basta; nada de domínio cheio de palavra-chave |

Nada de lista de cidades escondida, texto da cor do fundo, palavra-chave repetida em sequência ou uma página para cada cidade com o mesmo texto: o Google pune, e o cliente percebe.

## 2. Estrutura que o Google lê

- Um h1 só, com a promessa; h2 para cada seção, dizendo o que tem nela ("Como funciona a instalação", não "Nosso processo"); h3 dentro de seção.
- Texto de verdade no HTML: nada de texto importante dentro de imagem ou SVG.
- Perguntas frequentes com a pergunta como o cliente faz e a resposta completa na primeira frase: é o trecho que o Google e os assistentes de IA (ChatGPT, Gemini, Perplexity) citam.
- Fatos que o cliente procura escritos por extenso: cidades atendidas, horário, forma de pagamento, prazo, registro profissional.
- Link interno só o necessário: âncoras do nav, política, termos.

## 3. Dados estruturados

O `@graph` de `componentes.md`, seção 1: a empresa, o site e as perguntas frequentes. Escolha o tipo da empresa pelo ramo:

| Ramo | Tipo no schema.org |
|---|---|
| energia solar, elétrica | `Electrician` |
| construção, reforma, telhado, pintura | `GeneralContractor`, `RoofingContractor`, `HousePainter` ou `HomeAndConstructionBusiness` |
| ar-condicionado, climatização | `HVACBusiness` |
| encanador, desentupidora | `Plumber` |
| contabilidade | `AccountingService` |
| advocacia | `LegalService` |
| seguros, consórcio, crédito, investimentos | `InsuranceAgency` ou `FinancialService` |
| imobiliária, corretor | `RealEstateAgent` |
| oficina, autopeças | `AutoRepair` ou `AutomotiveBusiness` |
| clínica, consultório, dentista | `MedicalClinic`, `Physician` ou `Dentist` |
| estética, salão, academia | `BeautySalon`, `HealthAndBeautyBusiness` ou `ExerciseGym` |
| restaurante, padaria | `Restaurant` ou `Bakery` |
| escola, curso | `EducationalOrganization` |
| serviço B2B sem atendimento local | `ProfessionalService` ou `Organization` |
| profissional autônomo sem empresa | `Person`, com `jobTitle` e `worksFor` se representa uma empresa |

Depois de publicar, ela pode colar o endereço no Teste de pesquisa aprimorada do Google (search.google.com/test/rich-results) para ver se a leitura está limpa. Avaliações: nunca no schema (`aggregateRating` ou `review` da própria empresa, o Google não aceita); na página, como texto, com o link para o perfil.

## 4. SEO local

Para quem atende uma cidade ou região, o que mais traz cliente pelo Google é o **Perfil da Empresa no Google** (o cartão com mapa, nota e telefone), não a landing. A landing reforça o perfil:

- **Nome, endereço e telefone iguais** na página (rodapé e schema.org), no perfil do Google e nas redes. Mesma grafia.
- **Área atendida por extenso**, numa seção ou no rodapé: as cidades, os bairros ou a região, como ela atende de verdade.
- **O perfil aponta para a página:** depois de publicar, ela põe o endereço no campo Site do perfil (business.google.com). Se ela ainda não tem perfil e atende clientes na cidade, sugira criar: é gratuito, e ela faz pelo celular. A verificação é por vídeo, ligação ou código, sempre feita por ela.
- **Avaliações reais:** sugira que ela peça avaliação aos clientes satisfeitos com o link do próprio perfil (no perfil, "Pedir avaliações"). Nunca avaliação comprada, trocada por desconto ou escrita por ela: é proibido pelo Google e pelo Código de Defesa do Consumidor.
- A nota do Google na página só como está no perfil, com o número de avaliações, o link e a data em que foi conferida no `direcao.md`.

## 5. Técnico (o portão confere)

`lang="pt-BR"`, title e description, canonical, `robots.txt` com o sitemap, `sitemap.xml` com as três páginas, Open Graph e `twitter:card` próprios em cada página, `404.html` com `noindex` e sem canonical, imagem com `alt`, https, página leve e rápida no celular (Core Web Vitals: LCP até 2,5 s, INP até 200 ms, CLS até 0,1).

## 6. Depois de publicar: Google Search Console

É o painel gratuito onde o Google diz se a página está no índice e por quais buscas ela aparece. Guie, um passo por mensagem; ela faz com a conta Google dela:

1. search.google.com/search-console, **Adicionar propriedade**, opção **Prefixo do URL**, com o endereço da página (`https://<projeto>.vercel.app/` ou o domínio dela). Com domínio próprio e acesso ao DNS, a opção **Domínio** é melhor (cobre `www` e sem `www`); ela confirma criando o registro TXT que o Google mostrar, no mesmo lugar do `dominio.md`.
2. Na verificação por prefixo, escolha **Tag HTML**. O Google mostra `<meta name="google-site-verification" content="...">`. Ela cola no chat (não é senha); você põe no `<head>` do `index.html`, roda o portão, pede o "pode" e publica. Ela clica em **Verificar**. A tag fica na página para sempre: sem ela, a verificação cai.
3. **Sitemaps**, digitar `sitemap.xml`, Enviar.
4. **Inspeção de URL**, colar o endereço da página, **Solicitar indexação**.
5. Em alguns dias aparecem os dados. Ela confere em **Desempenho** as buscas que trouxeram visitas; a palavra-chave do `direcao.md` deveria estar entre elas em algumas semanas.

Registre no `publicacao.md` a data do envio do sitemap. Com domínio novo, repita para o domínio.

## 7. Prévia nas redes

Cada página tem a prévia própria (`og.png` na principal, `og-privacidade.png`, `og-termos.png` e `og-404.png` nas outras), e as imagens estão juntas em `landing/previa/compartilhamento.png` (`componentes.md`, seção 8). O WhatsApp e o LinkedIn guardam a prévia por um tempo. Depois de trocar uma imagem de prévia ou um título, ela confere cada página no LinkedIn Post Inspector (linkedin.com/post-inspector) e, no Facebook, no Depurador de Compartilhamento (developers.facebook.com/tools/debug), clicando em "Extrair novamente".
