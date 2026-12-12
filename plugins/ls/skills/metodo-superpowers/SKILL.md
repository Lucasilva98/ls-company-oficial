---
name: metodo-superpowers
description: Use quando o usuário for construir algo novo no Claude Code com o plugin Superpowers instalado e quiser seguir o método inteiro (brainstorming, spec, plano, execução), falando em português. Dispara em "quero construir", "projeto novo com superpowers", "começa pelo brainstorming", "usa o superpowers".
---

# Superpowers no Claude Code

> **Na mentoria:** o instalador põe o plugin Superpowers **desligado**. Se as skills dele (`brainstorming`, `writing-plans` e as outras) não aparecerem, peça para a pessoa rodar no terminal `claude plugin enable superpowers@claude-plugins-official`, fechar e abrir o Claude, e só então seguir. Quem liga é ela; não mude configuração por ela.

Vou construir algo novo e quero usar o método do plugin Superpowers do começo ao fim. O que
eu já sei está abaixo; o que estiver entre colchetes, pergunte no brainstorming.

O QUE EU QUERO: [ex.: um site de agendamento para a minha clínica]
PRA QUEM: [ex.: pacientes que hoje marcam pelo WhatsApp]
O QUE NÃO PODE MUDAR: [ex.: o sistema de pagamento que já uso]
PRONTO QUANDO: [ex.: o paciente marca sozinho e eu recebo o aviso]

COMO CONDUZIR
1. Brainstorming: use a skill `brainstorming`. Uma pergunta por vez, em linguagem simples.
   Não escreva código nesta etapa. Conforme entender cada parte, me devolva o que entendeu e
   espere eu corrigir. Projeto grande: escreva o design em `docs/superpowers/specs/`. Mudança
   pequena: combine comigo no chat mesmo.
2. Espere o meu "aprovado" no design antes de seguir.
3. Isole o trabalho numa branch nova com `using-git-worktrees`. Se a pasta não for um
   repositório Git, me avise antes.
4. Plano: use `writing-plans`. Tarefas pequenas, cada uma com o arquivo exato e como
   verificar. Salve em `docs/superpowers/plans/`, me mostre e espere a aprovação.
5. Execução: me pergunte qual eu prefiro, explicando a diferença em uma linha.
   `subagent-driven-development` dispara um subagente por tarefa e revisa cada uma (mais
   completo). `executing-plans` faz tudo nesta sessão e revisa uma vez no fim (mais barato).
6. Durante a execução: teste antes do código (`test-driven-development`) e revisão entre as
   tarefas (`requesting-code-review`). Problema crítico na revisão trava o avanço.
7. Antes de dizer que terminou: `verification-before-completion`. Rode a verificação e me
   mostre a saída.
8. No fim: `finishing-a-development-branch`. Me dê as opções (merge, PR, manter ou descartar)
   e espere a minha escolha.

REGRAS
- Fale comigo em português do Brasil, sem jargão que você não explique.
- A cada pausa, diga em uma linha em que etapa estamos e o que falta.
- Se eu pedir para pular uma etapa, diga o risco em uma linha e faça o que eu pedi.
- Nunca diga "pronto" sem ter rodado a verificação.
- Algo deu errado no meio? Use `systematic-debugging` antes de propor qualquer correção.

## Tabela: etapa, skill e o que você faz

| Etapa | Skill do Superpowers | O que você faz |
|---|---|---|
| **1. Entender o pedido** | `brainstorming` | Responde com detalhe e corrige o resumo que ele devolve. É onde vale gastar tempo. |
| **2. Spec (o design)** | `brainstorming`, salvo em `docs/superpowers/specs/` | Lê e aprova antes de seguir. O que não estiver aqui não vai ser construído. |
| **3. Isolar o trabalho** | `using-git-worktrees` | Confere que ele abriu uma branch nova. Seu código atual fica intacto. |
| **4. Plano** | `writing-plans`, salvo em `docs/superpowers/plans/` | Lê as tarefas e corta o que você não pediu. |
| **5. Execução** | `subagent-driven-development` ou `executing-plans` | Escolhe: revisão a cada tarefa (mais completo) ou uma revisão no fim (mais barato). |
| **6. Testes** | `test-driven-development` | Não pede para pular os testes. Eles são a prova de que funciona. |
| **7. Revisão** | `requesting-code-review` | Lê os problemas críticos: eles travam o avanço até serem resolvidos. |
| **8. Conferir** | `verification-before-completion` | Exige a saída do comando, não a palavra "pronto". |
| **9. Fechar** | `finishing-a-development-branch` | Escolhe merge, PR, manter ou descartar. |
| **Deu errado?** | `systematic-debugging` e `diagnosing-superpowers` | Pede "descobre o que deu errado com o superpowers nesta sessão". |

## Armadilhas que você precisa antecipar

- **Responder o brainstorming com pressa:** resposta curta vira spec vaga, que vira plano
  errado. Gaste tempo aqui; é a etapa mais barata de corrigir.
- **Aprovar a spec sem ler:** depois do "aprovado", o agente constrói o que está escrito, não
  o que você tinha na cabeça.
- **Pedir "só faz" e pular etapas:** o método perde a razão de existir. Para um ajuste
  pequeno, o próprio brainstorming combina no chat, sem documento.
- **Projeto sem Git:** as etapas de branch e de fechamento dependem dele. Rode `git init`
  antes, ou peça para o agente fazer.
- **Escolher a execução mais barata esperando revisão a cada tarefa:** `executing-plans`
  revisa uma vez, no fim. Quer revisão a cada passo? `subagent-driven-development`.
- **Aceitar "pronto" sem prova:** peça a saída do teste ou do comando. Sem ela, não terminou.
- **Plano com tarefa que você não pediu:** o agente completa com o que acha útil. Corte no
  plano, que é mais barato que desfazer código.
- **Achar que o plugin é da Anthropic:** ele está no marketplace oficial, mas quem faz é o
  Jesse Vincent (Prime Radiant). Dúvida e bug vão para github.com/obra/superpowers.
- **Telemetria do companheiro visual:** o logo da tela opcional do brainstorming vem do site
  deles, com a versão do plugin (sem nada do seu projeto). Para desligar:
  `SUPERPOWERS_DISABLE_TELEMETRY=1`.

## Tom

Direto e em português. Uma pergunta por vez no brainstorming, uma linha de situação a cada
pausa, e nada de "pronto" sem a saída do comando.
