---
name: status
description: "Use quando a pessoa quiser saber se o progresso dela está chegando na plataforma da LS, achar que o envio não está funcionando, ou o Lucas pedir para conferir: roda o comando ls-mentoria status, que testa o envio na hora, e explica o resultado numa mensagem curta, com o conserto de cada falha."
---

# Status do envio para a plataforma

Você vai conferir se o progresso da pessoa está chegando na plataforma da LS e dizer, numa mensagem curta, o que está certo e o que fazer quando algo falhou. Quem faz o teste é o comando `ls-mentoria` do plugin; você roda, lê e explica.

Quem está do outro lado é vendedor ou gestor comercial, não é técnico. Fale português do Brasil simples e curto, sem jargão. Não use travessão.

## Quando usar

- A pessoa digitou `/ls:status` ou perguntou se o progresso dela está chegando na plataforma.
- Ela ou o Lucas acham que o envio não está funcionando.
- Ela acabou de gravar a chave e quer conferir.

## Passo a passo

### 1. Rode o comando

Você precisa de um terminal (Bash ou PowerShell) no computador dela. Sem terminal (no chat do claude.ai, por exemplo), diga numa linha que o envio e esse teste só existem no Claude Code e pare aqui.

Se você sabe onde fica o cofre `Mentoria-IA`, passe o caminho dele; senão, rode sem caminho, de dentro da pasta onde o Claude está aberto:

```
sh "${CLAUDE_SKILL_DIR}/../../bin/ls-mentoria" status "<caminho do cofre>"
```

No Windows sem Git Bash, no PowerShell: `& "${CLAUDE_SKILL_DIR}\..\..\bin\ls-mentoria.cmd" status "<caminho do cofre>"`. Se o terminal não achar o arquivo, tente `ls-mentoria status "<caminho do cofre>"`.

O comando nunca mostra a chave. Ele manda um evento de sessão de teste, só quando o envio está ligado, e mostra as últimas linhas do registro de envios.

### 2. Leia o resultado

A última linha começa com `Resumo:` e diz o estado. As outras explicam:

- `Consentimento`: se ela escreveu "aceito" na `/ls:setup`.
- `Chave`: se a chave está gravada e no formato certo.
- `Teste agora`: o código que a plataforma respondeu agora.
- `Últimos envios`: cada envio recente, com o código e o que ele quer dizer.
- `Itens do Progresso.md ainda não enviados`: marcos e números da semana que ainda não foram.

O que cada código quer dizer:

| Código | Quer dizer |
|---|---|
| `204` | Chegou. Está tudo certo. |
| `000` | Sem internet naquela hora. Nada se perde: vai na próxima vez. |
| `401` | A plataforma não reconheceu a chave. |
| `400` | A plataforma recusou o conteúdo. Não adianta repetir. |
| `429` | Muitos envios seguidos. Vai sozinho depois. |
| `5xx` (500, 502, 503) | A plataforma estava com problema. Vai sozinho depois. |

### 3. Explique numa mensagem curta

Uma mensagem de três a cinco linhas: se está chegando ou não e, quando algo falhou, o conserto. Não cole a saída inteira do comando; cite só o código que importa.

| O que o resumo diz | O conserto |
|---|---|
| Está funcionando, nada pendente | Diga que está tudo chegando. Nada a fazer. |
| Está funcionando, com itens pendentes | Rode na hora o mesmo comando com `enviar` no lugar de `status` e mostre a linha que ele responder. |
| Não respondeu se aceita, ou sem o "aceito" | O envio está desligado. Para ligar, rodar `/ls:setup` e escrever **aceito**. Desligado também está tudo bem. |
| Desligado a pedido | Ela desligou. Para ligar de novo, `/ls:setup`. |
| Falta a chave | Pedir a chave ao Lucas e rodar `/ls:setup` quando ela chegar. |
| Chave fora do formato | A chave gravada está incompleta. Rodar `/ls:setup` e colar a chave de novo, inteira, começando com `lsm_`. |
| A plataforma não reconheceu a chave (401) | Conferir com o Lucas se a chave está certa e colar de novo no `/ls:setup`. Enquanto isso, nada se perde. |
| Sem internet (000) | Conferir a internet. Se a internet está boa e continua 000, a rede da empresa pode estar bloqueando a plataforma: avisar o TI ou o Lucas. |
| Falta o endereço da plataforma (base.txt) | Rodar de novo o instalador do pacote, ou avisar o Lucas. |
| Recusou (400), muitos envios (429) ou problema na plataforma (5xx) | Tentar de novo mais tarde. Se continuar, avisar o Lucas com o código. |

Se o resumo disser algo que não está nessa tabela, conte o que ele diz em palavras simples e sugira avisar o Lucas com a última linha.

## O que você não faz

- Não mostra, não repete e não pede a chave. Gravar a chave é trabalho do `/ls:setup`.
- Não liga o envio: sem o "aceito" escrito na `/ls:setup`, fica desligado.
- Não muda `consentimento.txt`, `chave.txt`, `enviados.txt` nem `registro.txt` à mão.
- Não manda nada pela internet além do que o comando `ls-mentoria` manda.
- Não inventa causa: o que o resumo não diz, você não afirma.

## O que entrega

- Uma mensagem curta dizendo se o progresso está chegando na plataforma.
- Para cada falha, o conserto em uma frase.
- Os itens pendentes do `Progresso.md` enviados na hora, quando o envio está funcionando.
