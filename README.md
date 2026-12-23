# LS Company: plugins da mentoria para o Claude Code

Este é o marketplace oficial da mentoria da LS Company. Ele traz três plugins para o Claude Code:

| Plugin | Para que serve |
|---|---|
| `ls` | O método da mentoria: preparar o cofre no Obsidian, montar o playbook comercial, achar oportunidades, preparar reuniões, treinar objeções, fazer follow-up e ver em que etapa você está. |
| `ls-landing` | Criar e publicar a sua landing page a partir do playbook, da sua marca e das suas fotos, com direção de arte feita para o seu negócio, LGPD, SEO local, domínio próprio e pixel da Meta. |
| `ls-whatsapp` | Ligar o seu WhatsApp ao Claude Code para ler as conversas e enviar uma mensagem por vez, só com o seu "pode". Usa o Baileys, que não é oficial: o WhatsApp pode bloquear o número, e a skill de conectar explica isso antes. |

## Como instalar

No terminal, com o Claude Code já instalado, rode uma linha por vez:

```
claude plugin marketplace add anthropics/claude-plugins-official
claude plugin marketplace add Lucasilva98/ls-company-oficial
claude plugin install ls@ls-company-oficial
claude plugin install ls-landing@ls-company-oficial
claude plugin install ls-whatsapp@ls-company-oficial
```

A primeira linha adiciona o marketplace oficial da Anthropic, de onde vem o `frontend-design`, a skill de design que o `ls-landing` usa. O Claude Code instala ele sozinho junto com o `ls-landing`.

Não precisa de conta no GitHub. Quem é aluno da mentoria recebe um instalador que faz tudo isso sozinho e já liga a atualização automática.

## Atualização automática

Para receber as versões novas sem fazer nada, abra o Claude, digite `/plugin`, vá em Marketplaces, escolha `ls-company-oficial` e ligue a atualização automática. Daí em diante, quando sai uma versão nova, ela chega da próxima vez que você abrir o Claude.

Se preferir atualizar na mão:

```
claude plugin marketplace update ls-company-oficial
claude plugin update ls@ls-company-oficial
claude plugin update ls-landing@ls-company-oficial
claude plugin update ls-whatsapp@ls-company-oficial
```

## Acompanhamento da mentoria

O plugin `ls` só manda alguma coisa para a plataforma da mentoria se você aceitar, escrevendo "aceito" no `/ls:setup`. Nesse caso vão os marcos que você concluiu e os números da semana, com a chave que o Lucas te passou. O conteúdo do seu cofre nunca sai do seu computador. O comando `/ls:status` mostra o que está ligado e o que já foi enviado. Para desligar quando quiser, diga "desliga o envio" na `/ls:onde-estou`.

## WhatsApp

O `ls-whatsapp` fica parado até você digitar `/ls-whatsapp:conectar` no Claude. Só então, e depois do seu "pode", ele baixa o Node e o Baileys para a sua pasta de usuário e mostra o QR code para você ler com o celular. A sessão fica em `.ls-whatsapp`, na sua pasta de usuário, fora do cofre. Nenhuma mensagem sai sem você ver o texto e para quem vai e responder "pode", e o Claude Code ainda pede a sua confirmação na tela. Para desligar: `/ls-whatsapp:desconectar`.

## Direitos

Licença proprietária, todos os direitos reservados à LS Company (veja o arquivo `LICENSE`). O uso é permitido somente aos alunos da mentoria; copiar, modificar, redistribuir ou revender depende de autorização por escrito.
