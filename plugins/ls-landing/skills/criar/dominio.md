# Domínio próprio

Do registro do domínio até a página abrindo com cadeado no endereço dela, sem derrubar o e-mail que ela já tem. Quem faz cada clique é ela, no navegador, com a conta dela: você explica um passo por mensagem, espera ela dizer que fez e confere. Nunca peça senha do Registro.br, da hospedagem ou do e-mail, nem código de verificação.

O plano gratuito da Vercel aceita domínio próprio. A página tem que estar publicada antes (passo 8 do `SKILL.md`).

## 1. Ela já tem domínio?

Pergunte, uma coisa por vez:

1. **Qual o domínio** (por exemplo `solarexemplo.com.br`) e **onde ele foi registrado** (Registro.br, GoDaddy, Hostinger, Locaweb, HostGator, Cloudflare).
2. **Já tem e-mail nesse domínio** (contato@ o domínio dela)? Com qual serviço (Google Workspace, Microsoft 365, Zoho, Hostinger, Locaweb, Titan)?
3. **Já tem site nesse domínio?** Se tem, ele vai ser trocado pela landing. Confirme que ela quer isso, ou use um subdomínio (`pagina.` o domínio dela) e deixe o site antigo em paz.
4. **Onde o DNS do domínio é editado hoje.** Se ela não sabe: no Registro.br, entrar no domínio e olhar a seção DNS. Se mostra "Servidores DNS do Registro.br", o DNS é editado lá. Se mostra servidores de outra empresa (`ns1.hostinger...`, `...cloudflare.com`, `...locaweb...`), é editado na outra empresa.

## 2. Não tem domínio: registrar

- `.com.br` se registra no Registro.br (registro.br), com CPF ou CNPJ, por cerca de R$ 40 por ano (confira o preço na hora). Para empresa, registre no CNPJ.
- Ela busca o nome, escolhe, faz login com a conta dela (ou cria) e paga. Você não preenche cadastro por ela e não pede CPF.
- Nome curto, sem hífen se der, igual ao nome que o cliente fala. Se o `.com.br` já tem dono, não sugira nome parecido com marca de outra empresa.
- Depois do pagamento, o domínio pode levar algumas horas para funcionar. Siga a seção 3.

## 3. Ligar o domínio na Vercel

1. **Na Vercel:** o projeto da landing, **Settings**, **Domains**, **Add Domain**, digitar o domínio sem `www` (`solarexemplo.com.br`). A Vercel oferece incluir o `www` e redirecionar um para o outro: aceite, com o domínio sem `www` como principal.
2. **A Vercel mostra os registros a criar**, em geral um registro **A** para o domínio sem `www` (nome `@`, ou vazio) e um **CNAME** para o `www`. **Use exatamente os valores que a tela mostrar**: o número do A e o destino do CNAME podem mudar de projeto para projeto. Peça para ela copiar e colar os valores no chat (não são segredo) ou mandar um print.
3. **No lugar onde o DNS é editado** (seção 1, item 4):
   - **Registro.br, com os servidores DNS do Registro.br:** domínio, **DNS**, **Configurar zona DNS** (ou "Editar zona"). Se aparecer a opção de modo avançado, ative (a zona pode levar alguns minutos para ficar pronta). **Nova entrada**: tipo A, nome em branco, o valor da Vercel. **Nova entrada**: tipo CNAME, nome `www`, o valor da Vercel. Salvar.
   - **Hostinger, Locaweb, HostGator, GoDaddy:** painel do domínio, Zona DNS (ou Gerenciar DNS). Mesmos dois registros.
   - **Cloudflare:** DNS, Records, os mesmos dois registros com a nuvem **cinza** (somente DNS), não laranja.
4. **O que ela não apaga nem muda:** registros **MX** (e-mail), **TXT** (SPF, DKIM, DMARC, verificação do Google ou da Meta), **CNAME** de `autodiscover`, `mail`, `webmail` ou de serviços de e-mail. Só se troca o **A** do domínio sem `www` e o **CNAME** do `www`. Se já existe um A antigo (de outro site) no nome em branco, ele é substituído pelo da Vercel, não fica um ao lado do outro: dois registros A para o mesmo nome deixam a página abrindo às vezes sim, às vezes não.
5. **Antes de salvar**, peça para ela tirar um print da zona como estava. Se algo der errado, é por ele que se volta.
6. **Nunca troque os servidores DNS** do domínio para os da Vercel quando ela tem e-mail no domínio: a troca leva junto os registros de e-mail, e o e-mail para de chegar. Ficar com o DNS onde está e criar só os dois registros resolve.

## 4. Esperar e conferir

- A Vercel confere sozinha. Em minutos (às vezes algumas horas no `.br`), o domínio aparece como **Valid Configuration** na tela Domains, e a Vercel emite o certificado do cadeado (https) sem ela fazer nada.
- Se ficar em **Invalid Configuration** por mais de duas horas: confira com ela, na zona, se o A e o CNAME estão com os valores da tela, sem espaço sobrando, sem um A antigo no mesmo nome e, na Cloudflare, com a nuvem cinza. Registro **CAA** que só autoriza outra certificadora também bloqueia o cadeado: se existir um CAA, acrescente um para `letsencrypt.org`.
- Teste com ela: o domínio sem `www`, com `www`, com `http://` na frente. Os três abrem a página com cadeado.
- **E-mail:** peça para ela mandar um e-mail de outra conta para o endereço do domínio e responder. Chegou e saiu: os registros de e-mail estão intactos.

## 5. Trocar o endereço na página

1. Troque `https://<projeto>.vercel.app` pelo domínio principal (`https://solarexemplo.com.br`) nos seis lugares, **em todas as páginas**: canonical, `og:url`, `og:image`, schema.org (todos os `url` e `@id`), `robots.txt` e `sitemap.xml`. Em todas as páginas quer dizer cada `.html` da pasta `landing/`: `index.html`, `privacidade.html`, `termos.html`, `404.html` (que tem só o `og:image`, sem canonical e sem `og:url`) e qualquer outra, com o endereço que aparecer no texto delas. As imagens de prévia (`og.png`, `og-privacidade.png`, ...) não mudam: muda só o endereço delas. O portão confere: se uma página ficou com o endereço antigo, ele diz qual e não deixa publicar.
2. Rode o portão com `--publicar`, peça o "pode" e publique no mesmo projeto, com todas as páginas e todas as imagens de prévia.
3. Depois de publicar, peça para ela mandar para ela mesma no WhatsApp o endereço novo da principal e o da política: as duas prévias aparecem com a imagem de cada uma. Se aparecer a prévia antiga, é o WhatsApp que guardou; o LinkedIn Post Inspector e o Depurador de Compartilhamento do Facebook buscam de novo (`seo.md`, seção 7).
4. Registre o domínio em `landing/publicacao.md`.
5. Atualize o endereço onde ele aparece: perfil da empresa no Google (campo Site), bio do Instagram, assinatura de e-mail, anúncios.
6. No Search Console, crie a propriedade do domínio novo (`seo.md`, seção 6). No Gerenciador de Negócios da Meta, verifique o domínio (`rastreamento.md`, seção 4).

## 6. E-mail no domínio (se ela ainda não tem)

E-mail é outro serviço, à parte da Vercel: Google Workspace, Microsoft 365, Zoho Mail ou o e-mail da hospedagem. O serviço escolhido mostra os registros MX e TXT a criar, no mesmo lugar onde ela criou o A e o CNAME; eles convivem com os da Vercel sem conflito. Diga isso e deixe a escolha com ela: não contrate nada por ela.

## 7. O que você não faz

- Não registra, não compra e não renova domínio por ela, e não pede CPF, senha ou código.
- Não manda apagar registro MX ou TXT, nem trocar os servidores DNS de quem tem e-mail no domínio.
- Não liga o domínio sem a página estar publicada e aprovada.
- Não troca o site que já existe no domínio sem o "sim" dela.
