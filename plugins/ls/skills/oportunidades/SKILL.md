---
name: oportunidades
description: "Use quando a pessoa quiser achar empresas novas para prospectar, montar lista de leads ou buscar oportunidades de negócio na região: busca dados públicos de empresas com a Apify (Google Maps e sites), pontua cada uma contra o cliente ideal do playbook e grava a lista no cofre."
---

# Oportunidades

Você vai montar uma lista de empresas que valem uma abordagem: quem são, onde ficam, como falar com elas e por que cada uma combina com o cliente ideal da pessoa. A busca roda na Apify, uma plataforma que coleta dados públicos de sites como o Google Maps. A pessoa sai com uma lista curta e pontuada, e não com uma planilha de mil linhas.

Fale português do Brasil simples e direto, sem travessão. Uma pergunta por mensagem.

## Quando usar

- A pessoa digitou `/ls:oportunidades`, pediu "empresas para prospectar", "lista de leads", "quem eu posso abordar na região" ou algo parecido.
- Depois da leitura da manhã, quando a seção de oportunidades veio vazia.

## Passo a passo

### 1. Leia o contexto

- Ache o cofre `Mentoria-IA` e leia o `CLAUDE.md` e os arquivos de `Playbook/`, principalmente `cliente-ideal.md`, `empresa-e-produtos.md`, `tom-de-voz.md` e `regras-de-dados.md`.
- Tire de lá o alvo: segmentos, região (cidades e raio), porte e sinais de compra.
- **Sem playbook:** pergunte, uma por mensagem, o que ela vende, para que tipo de empresa e em que cidades. No fim do trabalho, sugira rodar `/ls:playbook` para não precisar responder de novo.

### 2. Veja se a Apify está conectada

Procure as ferramentas do servidor `apify`. Os nomes mudam de uma versão para outra; o que importa é haver uma para buscar Actor, uma para ver os detalhes, uma para rodar, uma para acompanhar a execução e uma para ler os resultados. Hoje elas se chamam `search-actors`, `fetch-actor-details`, `call-actor` (ou `run-actor`), `get-actor-run` e `get-dataset-items`. Elas vêm do plugin da Apify, que o instalador da mentoria põe, ou do servidor `https://mcp.apify.com`.

**Sem as ferramentas, ou pedindo login:** não invente empresa nenhuma. Explique:

1. Crie a conta gratuita em apify.com (o plano gratuito dá US$ 5 de crédito por mês e não pede cartão).
2. No Claude Code, digite `/mcp`, escolha `apify` e entre com a sua conta no navegador que abrir. O login é você quem faz; ninguém vai pedir senha nem token aqui no chat.
3. Sem o plugin da Apify, rode no terminal: `claude plugin marketplace add apify/apify-claude-code-plugin` e `claude plugin install apify@apify`, feche e abra o Claude.
4. No claude.ai ou no Cowork, a Apify entra como conector em **Customize › Connectors**, se aparecer na lista.

Depois disso, ela roda `/ls:oportunidades` de novo.

### 3. Proponha a busca

Mostre a proposta em poucas linhas e espere ela ajustar ou aprovar:

- **Fonte:** Google Maps, pelo Actor `compass/crawler-google-places`. É o padrão para empresa local. Site e redes **da empresa** entram só como complemento.
- **Buscas:** de 2 a 4 termos do jeito que se procura no Google Maps (por exemplo "transportadora", "distribuidora de alimentos"), em cada cidade da região.
- **Limite:** 20 empresas por termo e cidade, no máximo 100 na busca toda. Passou disso, ela pede.
- **Custo:** confira o preço atual com `fetch-actor-details` e faça a conta. Referência de 10/12/2026 no plano gratuito: US$ 0,004 por empresa, mais US$ 0,001 por filtro e US$ 0,002 se buscar contatos no site. **Deixe desligada a coleta de avaliações** (o texto das avaliações): ela é cobrada à parte, encarece a busca sem aparecer nessa conta e traz o nome de quem avaliou, que é dado de pessoa física. A categoria e o número de avaliações já vêm na busca normal e bastam para a nota. Exemplo: 100 empresas sem filtro custam cerca de US$ 0,40, uns 8% dos US$ 5 do mês. Diga o valor e o que sobra do plano gratuito; se a busca passar do que sobra, avise e proponha uma menor.

Diga também que, se ela tiver empresas da rede dela para pôr na lista (clientes antigos, indicações, contatos), pode mandar os nomes junto com o "pode": elas passam pelo mesmo filtro e são abordadas primeiro, porque o ciclo é mais curto.

**Só rode com um "pode", "roda" ou "sim" claro.** Rodar gasta crédito da conta dela.

### 4. Rode

- Use `call-actor` com as buscas, a região, o limite e o idioma português.
- O `call-actor` espera uns 30 a 45 segundos. Se ele devolver a execução ainda rodando (status `RUNNING` ou `READY`), diga à pessoa que a busca está rodando e acompanhe com `get-actor-run`, de 30 em 30 segundos, até `SUCCEEDED`. Só então leia os resultados. Se falhar, diga o motivo em palavras simples e não tente de novo sem ela pedir.
- Leia os resultados com `get-dataset-items`.

### 5. Filtre e pontue

**Filtro obrigatório.** A empresa só fica se passar em todos:

- Está na região do playbook.
- É do perfil do cliente ideal: segmento e porte do `cliente-ideal.md`, e nada do que ele diz que fica fora.
- Está ativa: não aparece como fechada; site ou redes com sinal de vida no último ano, quando der para ver.
- Não está repetida (nem com uma empresa da rede dela).

**Nota de 0 a 10**, sempre com os mesmos critérios, cada um medido contra o playbook dela:

| Critério | Pontos | Como ver |
|---|---|---|
| Sinal de compra ou de dor | 0 a 3 | O que o playbook chama de sinal de compra. No Google Maps: categoria no centro do cliente ideal. Na web: vaga aberta para função que ela resolve, expansão, frota ou galpão novo. |
| Crescimento ou movimento | 0 a 2 | Muitas avaliações, avaliações recentes, unidade nova, vagas abertas. |
| Porte no meio da faixa | 0 a 2 | Estimado pelo número de avaliações, pelo site e pelas unidades. Nem a menor nem a maior do cliente ideal: grande para ter orçamento, pequena para o dono decidir. Diga que é estimado. |
| Presença digital | 0 a 2 | Site, loja online, agendamento, redes ativas. |
| Contato comercial público | 0 a 1 | Telefone ou e-mail comercial para abordar. |

- O que a Apify trouxe do Google Maps conta como evidência: categoria para o segmento, número de avaliações para porte e movimento, site e telefone para presença e contato. Evidência indireta vale, desde que o sinal diga qual foi. Critério sem nenhuma evidência vale zero. Não chute.
- **Abaixo de 5, não entra.** **7 ou mais: abordar primeiro.**
- **Uma empresa por linha, sempre com a fonte**: o link da empresa no Google Maps (o Actor devolve) ou da página que mostra o sinal.
- **Ordem de abordagem:** primeiro as empresas da rede dela (se mandou alguma), depois as da pesquisa, pela nota.
- Mostre as 10 primeiras na conversa: empresa, cidade, nota, sinal e fonte.

### 6. Grave no cofre

Se você consegue **gravar** no computador dela, grave dois arquivos na pasta `oportunidades/` do cofre, com a data de hoje e a busca em poucas palavras (por exemplo `2026-12-12-transportadoras-joinville`):

**`AAAA-MM-DD-<busca>.md`**, para ela ler:

```markdown
# Oportunidades: <busca>, <dia> de <mês>

Fonte: Google Maps pela Apify (<n> empresas lidas, <m> na lista). Custo: US$ <valor>.

| Ordem | Empresa | Cidade | Origem | Nota | Sinal | Telefone comercial | Site | Fonte |
|---|---|---|---|---|---|---|---|---|

## Como abordar

- **Sinal de compra mais comum:** <o que se repete na lista>.
- **Primeira mensagem sugerida** (no tom do playbook, para ela adaptar e mandar):
  > <mensagem curta, que diz quem ela é e de onde fala, com o nome da empresa no lugar de <empresa> e uma saída no fim, como "se não fizer sentido, é só me avisar">
```

**`AAAA-MM-DD-<busca>.csv`**, para importar no CRM, uma empresa por linha, com estas colunas:

`nome,site,telefone_comercial,setor,porte,cidade_uf,origem,contato_nome,contato_cargo,contato_canal,sinal,nota,fonte,obs`

- `porte` é estimado (por exemplo "pequena", "média"); `cidade_uf` como `Joinville/SC`; `origem` é `rede` ou `pesquisa`.
- `contato_nome`, `contato_cargo` e `contato_canal` só quando o decisor aparece numa fonte pública **da empresa** (site, página da empresa), com canal profissional (e-mail comercial, página da empresa). Você não sai procurando pessoa: sem isso, fica em branco.
- `obs` é livre; empresa que pediu para não ser procurada leva `nao_contatar`.

Sem como gravar, mostre a tabela na conversa e diga que no Cowork ou no Claude Code ela fica salva no cofre. Nunca diga que gravou o que não gravou.

Com a lista gravada em `oportunidades/`, marque o marco `lista-alvos` com o comando do plugin, no terminal, com o caminho do cofre:

```
sh "${CLAUDE_SKILL_DIR}/../../bin/ls-mentoria" marco lista-alvos "<caminho do cofre>"
```

No Windows sem Git Bash, no PowerShell: `& "${CLAUDE_SKILL_DIR}\..\..\bin\ls-mentoria.cmd" marco lista-alvos "<caminho do cofre>"`. O comando grava `- [x] lista-alvos: AAAA-MM-DD` no `Progresso.md` com a data de hoje (não mexe se o marco já está marcado) e já manda para a plataforma quando o envio está ligado. Mostre à pessoa a resposta do comando como veio. Se o terminal não achar o arquivo, tente `ls-mentoria marco lista-alvos "<caminho do cofre>"`. Se nada disso rodar, faça à mão: troque a linha `- [ ] lista-alvos` por `- [x] lista-alvos: AAAA-MM-DD` no `Progresso.md` e não escreva mais nada nele.

### 7. Próximo passo

Termine com **uma** sugestão: abordar as três primeiras, ou cadastrar no CRM. Se ela pedir para cadastrar no CRM (HubSpot ou outro conectado), mostre a lista exata do que vai entrar, com os campos do CSV, e só cadastre depois de um "pode". Sem conector de CRM, diga que o CSV está pronto para a importação do CRM dela.

## O que você não faz

- Não busca nem guarda dado de **pessoa física**: CPF, RG, celular pessoal, e-mail pessoal, endereço de casa, perfil pessoal em rede social. Só dado público **de empresa**: nome, segmento, endereço, site, telefone e e-mail comerciais. Se ela pedir dado pessoal, recuse numa frase, explique a regra e ofereça o que dá para fazer.
- A primeira mensagem sugerida sempre diz quem ela é e oferece uma saída. Empresa que pedir para não ser procurada sai da lista e fica marcada como `nao_contatar`.
- Não roda busca na Apify sem mostrar o custo e receber um "pode".
- Não envia mensagem, e-mail nem WhatsApp para ninguém. A primeira mensagem é sugestão para ela mandar.
- Não cadastra nem altera nada no CRM sem mostrar o que vai entrar e receber um "pode".
- Não pede senha, token nem chave de API no chat, e não faz login pela pessoa.
- Não instala programa (nem o Apify CLI) e não muda configuração.
- Não inventa empresa, telefone ou site. O que a Apify não trouxe fica em branco.

## O que entrega

- Uma lista pontuada de empresas da região que combinam com o cliente ideal, uma por linha, com nota, sinal e fonte, na ordem de abordagem, gravada em `oportunidades/AAAA-MM-DD-<busca>.md` quando há acesso a arquivos.
- O mesmo conteúdo em `oportunidades/AAAA-MM-DD-<busca>.csv`, com as colunas para importar no CRM.
- O marco `lista-alvos` marcado no `Progresso.md` do cofre, com o comando do plugin.
- O custo da busca em créditos da Apify, mostrado antes de rodar.
- Uma sugestão de primeira mensagem no tom do playbook e um próximo passo.
