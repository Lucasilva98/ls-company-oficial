// ls-whatsapp: liga o WhatsApp ao Claude Code pelo Baileys (WhatsApp não oficial).
// Quem chama é o bin/ls-whatsapp (Mac, Linux, Git Bash) ou o bin/ls-whatsapp.cmd (Windows),
// que acham o Node e põem o teto de memória (NODE_OPTIONS=--max-old-space-size=3328).
//
// Saída: 0 deu certo, 1 falhou, 2 pedido errado ou recusado pelas travas, 3 não conectado,
// 4 programa não instalado, 5 o WhatsApp desligou a conexão.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import {
  ErroEnvio, TRAVAS, abrirEnvios, abrirLoja, anotarEnvio, conferirEnvio, confirmacaoMostrada, contaConectada,
  conversaCanonica, conversasRecentes, finalDoTelefone, numeroDeEnvio, formatarHora, formatarTelefone, garantirPasta, gravarJson,
  jaConversou, jidDoTelefone, lerJson, lerPendente, limparPendente, limparTexto, listaDeContatos, normalizarNumero,
  pastas, pegarTrava, prepararPendente, relatorio, rotuloDe, rotuloDeEnvio, servidor, soltarTrava, usuario,
} from "./nucleo.mjs";
import { Conexao, ErroConexao, carregarBaileys, carregarQr } from "./conexao.mjs";

const AQUI = path.dirname(fileURLToPath(import.meta.url));

const AJUDA = `ls-whatsapp: o WhatsApp no Claude Code (Baileys, não oficial)

  ls-whatsapp instalar                 instala o Node (se faltar) e o Baileys, fora do cofre
  ls-whatsapp status                   diz se está conectado, sem abrir conexão
  ls-whatsapp conectar                 mostra o QR code para ler com o celular (rode no seu terminal)
  ls-whatsapp conectar --codigo <nº>   em vez do QR, um código de 8 letras para digitar no celular
  ls-whatsapp ler [--horas N] [--contato "nome ou número"] [--limite N]
  ls-whatsapp contatos --busca "nome ou parte do número"
  ls-whatsapp preparar --para <número> [--arquivo <texto.txt>]
  ls-whatsapp enviar                   envia a mensagem preparada (uma, para uma pessoa)
  ls-whatsapp desconectar [--tudo]     tira este computador do WhatsApp e apaga a sessão local

Os dados ficam em ~/.ls-whatsapp (no Windows, C:\\Users\\<usuário>\\.ls-whatsapp), nunca no cofre.`;

// Para onde vai o que o comando escreve. Os testes trocam para guardar a saída.
let destino = (texto) => process.stdout.write(texto);

function escrever(texto) {
  destino(`${texto}\n`);
}

function lerArgumentos(lista) {
  const args = { _: [] };
  for (let i = 0; i < lista.length; i++) {
    const item = lista[i];
    if (item.startsWith("--")) {
      const [chave, valor] = item.slice(2).split(/=(.*)/s);
      if (valor !== undefined) args[chave] = valor;
      else if (i + 1 < lista.length && !lista[i + 1].startsWith("--")) args[chave] = lista[++i];
      else args[chave] = true;
    } else {
      args._.push(item);
    }
  }
  return args;
}

function inteiro(valor, padrao, minimo, maximo) {
  const n = Number.parseInt(valor, 10);
  if (!Number.isFinite(n)) return padrao;
  return Math.min(Math.max(n, minimo), maximo);
}

export function programaPronto(p) {
  const meu = lerJson(path.join(AQUI, "package.json"), {});
  const instalado = lerJson(path.join(p.app, "package.json"), null);
  if (!instalado) return "O programa do WhatsApp ainda não está instalado neste computador. Rode: ls-whatsapp instalar";
  const quero = JSON.stringify(meu.dependencies || {});
  if (JSON.stringify(instalado.dependencies || {}) !== quero || !fs.existsSync(path.join(p.app, "node_modules", "baileys"))) {
    return "O programa do WhatsApp está desatualizado ou incompleto. Rode: ls-whatsapp instalar";
  }
  const principal = Number(process.versions.node.split(".")[0]);
  if (principal < 20) return `O Node deste computador é o ${process.versions.node}, e o Baileys pede o 20 ou mais novo. Rode: ls-whatsapp instalar`;
  return null;
}

// O que cada comando recebe para rodar: as pastas e o jeito de abrir a conexão.
// Os testes trocam o "baileys" por um falso; o padrão carrega o instalado.
export async function contexto({ env = process.env, baileys, qrcode, tempos } = {}) {
  const p = pastas(env);
  return {
    p,
    tempos,
    async biblioteca() {
      if (baileys) return baileys;
      const problema = programaPronto(p);
      if (problema) throw new ErroConexao(problema, 4);
      const carregado = await carregarBaileys(p.app);
      if (!carregado) throw new ErroConexao("Não achei o Baileys instalado. Rode: ls-whatsapp instalar", 4);
      return carregado;
    },
    async qr() {
      if (qrcode !== undefined) return qrcode;
      return carregarQr(p.app);
    },
  };
}

async function comConexao(ctx, tarefa, opcoes = {}) {
  if (!pegarTrava(ctx.p.trava)) {
    throw new ErroConexao("Outro comando do WhatsApp está rodando agora (talvez em outra janela do Claude). Espere um minuto e tente de novo.", 1);
  }
  const conexao = new Conexao({ baileys: await ctx.biblioteca(), pastas: ctx.p, saida: escrever, tempos: ctx.tempos });
  try {
    await conexao.abrir(opcoes);
    return await tarefa(conexao);
  } catch (erro) {
    if (erro instanceof ErroConexao && erro.codigo === 5) apagarSessao(ctx.p);
    throw erro;
  } finally {
    await conexao.fechar();
    soltarTrava(ctx.p.trava);
  }
}

function apagarSessao(p) {
  fs.rmSync(p.sessao, { recursive: true, force: true });
  fs.rmSync(p.conta, { force: true });
}

function exigirConexao(p) {
  const conta = contaConectada(p);
  if (!conta) throw new ErroConexao("O WhatsApp não está conectado neste computador. Para conectar: /ls-whatsapp:conectar", 3);
  return conta;
}

// ---------- comandos ----------

async function status(ctx) {
  const conta = contaConectada(ctx.p);
  if (!conta) {
    escrever("não conectado: para ligar o WhatsApp, rode /ls-whatsapp:conectar");
    return 3;
  }
  const loja = abrirLoja(ctx.p.loja);
  const desde = conta.desde ? `, desde ${formatarHora(conta.desde)}` : "";
  const leitura = loja.ultimaSincronizacao ? `; última leitura ${formatarHora(loja.ultimaSincronizacao)}` : "";
  const problema = programaPronto(ctx.p);
  escrever(`conectado: número terminado em ${finalDoTelefone(conta.telefone)}${desde}${leitura}`);
  if (problema) escrever(problema);
  return 0;
}

function paginaQr(svg) {
  return `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta http-equiv="refresh" content="5">
<title>QR do WhatsApp</title><style>body{font-family:system-ui,sans-serif;text-align:center;margin:2rem}svg{width:min(80vw,420px);height:auto}</style></head>
<body><h1>Leia com o WhatsApp do celular</h1><p>Aparelhos conectados, Conectar um aparelho. A página troca o QR sozinha.</p>${svg}</body></html>`;
}

async function conectar(ctx, args) {
  const ja = contaConectada(ctx.p);
  if (ja) {
    escrever(`Já está conectado: número terminado em ${finalDoTelefone(ja.telefone)}. Para trocar de número, rode desconectar antes.`);
    return 0;
  }
  // Sessão pela metade (pareamento que não terminou) sai antes de começar.
  apagarSessao(ctx.p);
  let numeroCodigo = "";
  if (args.codigo !== undefined) {
    if (args.codigo === true) throw new ErroEnvio("Depois de --codigo vem o seu número, com DDD.");
    numeroCodigo = normalizarNumero(args.codigo);
  }
  const qrcode = numeroCodigo ? null : await ctx.qr();
  if (!numeroCodigo && !qrcode) throw new ErroConexao("Falta a peça que desenha o QR. Rode: ls-whatsapp instalar", 4);
  if (!numeroCodigo && !process.stdout.isTTY && !args.forcar) {
    escrever("O QR code só aparece no seu terminal. Rode este mesmo comando numa janela de terminal sua, fora do Claude.");
    return 2;
  }
  escrever("No celular: WhatsApp, Configurações (ou os três pontinhos), Aparelhos conectados, Conectar um aparelho.");
  escrever("Deixe esta janela do terminal grande (tela cheia), para o QR caber inteiro. Para desistir: Ctrl + C.");
  // Ctrl + C no meio do pareamento: não fica QR, trava nem sessão pela metade.
  const desistir = () => {
    fs.rmSync(ctx.p.qr, { force: true });
    soltarTrava(ctx.p.trava);
    if (!contaConectada(ctx.p)) apagarSessao(ctx.p);
    process.stdout.write("\nPareamento cancelado. Nada ficou conectado.\n");
    process.exit(130);
  };
  process.once("SIGINT", desistir);
  process.once("SIGTERM", desistir);
  let vezes = 0;
  const aoQr = async (qr) => {
    vezes += 1;
    const desenho = await qrcode.toString(qr, { type: "terminal", small: true });
    escrever(`\n${desenho}`);
    escrever(`QR ${vezes}: aponte a câmera do celular. Ele troca a cada 20 segundos.`);
    try {
      garantirPasta(ctx.p.dados);
      fs.writeFileSync(ctx.p.qr, paginaQr(await qrcode.toString(qr, { type: "svg" })), { mode: 0o600 });
      if (vezes === 1) escrever(`Se o QR não couber ou sair torto, abra no navegador: ${ctx.p.qr}`);
    } catch {
      // a página é só reserva
    }
  };
  const aoCodigo = (codigo) => {
    const bonito = String(codigo).replace(/^(.{4})(.{4})$/, "$1-$2");
    escrever(`\nCódigo: ${bonito}`);
    escrever("No celular: Aparelhos conectados, Conectar um aparelho, Conectar com número de telefone, e digite o código.");
  };
  try {
    await comConexao(ctx, async (conexao) => {
      escrever("\nConectado. Trazendo as conversas dos últimos dias (leva até um minuto)...");
      gravarJson(ctx.p.conta, { desde: Math.floor(Date.now() / 1000) });
      await conexao.sincronizar({ esperarHistorico: true });
    }, { aoQr, numeroCodigo, aoCodigo, semLimite: true });
  } catch (erro) {
    if (!contaConectada(ctx.p)) apagarSessao(ctx.p);
    throw erro;
  } finally {
    process.off("SIGINT", desistir);
    process.off("SIGTERM", desistir);
    fs.rmSync(ctx.p.qr, { force: true });
  }
  const conta = contaConectada(ctx.p);
  if (!conta) throw new ErroConexao("O pareamento não terminou. Rode o comando de novo.", 1);
  escrever(`Pronto: WhatsApp conectado (número terminado em ${finalDoTelefone(conta.telefone)}). Pode fechar esta janela e voltar para o Claude.`);
  return 0;
}

async function sincronizarSePreciso(ctx, args) {
  if (args["sem-sincronizar"]) return abrirLoja(ctx.p.loja);
  let loja;
  await comConexao(ctx, async (conexao) => {
    await conexao.sincronizar();
    loja = conexao.loja;
  });
  return loja;
}

async function ler(ctx, args) {
  exigirConexao(ctx.p);
  const horas = inteiro(args.horas, 24, 1, 168);
  const limite = inteiro(args.limite, 200, 1, 1000);
  const contato = typeof args.contato === "string" ? args.contato : "";
  const loja = await sincronizarSePreciso(ctx, args);
  const conversas = conversasRecentes(loja, { horas: contato && !args.horas ? 168 : horas, contato, limite });
  escrever(relatorio(loja, conversas, { horas: contato && !args.horas ? 168 : horas, contato }));
  return 0;
}

async function contatos(ctx, args) {
  exigirConexao(ctx.p);
  const busca = typeof args.busca === "string" ? args.busca.trim() : "";
  const loja = abrirLoja(ctx.p.loja);
  let lista = listaDeContatos(loja, busca);
  // Sem busca, só quem conversou com você nos últimos dias: a agenda inteira não sai daqui.
  if (!busca) lista = lista.filter((c) => c.quando > 0);
  lista = lista.slice(0, 20);
  if (!lista.length) {
    escrever(busca ? `Ninguém com "${busca}" nas conversas guardadas.` : "Nenhuma conversa guardada ainda. Rode ls-whatsapp ler.");
    return 0;
  }
  for (const c of lista) {
    const quando = c.quando ? `, última mensagem ${formatarHora(c.quando)}` : "";
    escrever(`- ${c.rotulo}${quando}`);
  }
  return 0;
}

function lerTextoPreparado(ctx, args) {
  const arquivo = typeof args.arquivo === "string" ? args.arquivo : ctx.p.rascunho;
  let texto;
  try {
    texto = fs.readFileSync(arquivo, "utf8");
  } catch {
    throw new ErroEnvio(`Não achei o texto da mensagem em ${arquivo}. Grave o texto nesse arquivo antes de preparar.`);
  }
  texto = limparTexto(texto.replace(/^\uFEFF/, "")).trim();
  if (!texto) throw new ErroEnvio("O arquivo da mensagem está vazio.");
  return texto;
}

// Quem recebe: um número de telefone, ou "lid:<id>" de uma conversa que já existe na loja.
function destinoDe(loja, para) {
  const valor = String(para || "").trim();
  if (/^lid:\d+$/.test(valor)) {
    const jid = `${valor.slice(4)}@lid`;
    if (!jaConversou(loja, jid) && !loja.contatos[jid]) {
      throw new ErroEnvio("Esse lid não é de nenhuma conversa sua. Use o número de telefone.");
    }
    return { jid, digitos: "" };
  }
  const digitos = normalizarNumero(valor);
  return { jid: jidDoTelefone(digitos), digitos };
}

async function preparar(ctx, args) {
  exigirConexao(ctx.p);
  if (typeof args.para !== "string") throw new ErroEnvio("Falta --para com o número de quem recebe.");
  const loja = abrirLoja(ctx.p.loja);
  const destino = destinoDe(loja, args.para);
  const texto = lerTextoPreparado(ctx, args);
  if (texto.length > TRAVAS.textoMaximo) throw new ErroEnvio(`A mensagem tem ${texto.length} caracteres. O limite aqui é ${TRAVAS.textoMaximo}.`);
  const rotulo = rotuloDeEnvio(loja, conversaCanonica(loja, destino.jid));
  prepararPendente(ctx.p, { para: args.para.trim(), texto, rotulo });
  escrever(`Preparada, ainda não enviada. Para: ${rotulo}`);
  escrever(`Texto:\n${texto}`);
  escrever("Para enviar: ls-whatsapp enviar, sozinho num comando (só depois do \"pode\" da pessoa).");
  return 0;
}

async function enviar(ctx, args) {
  exigirConexao(ctx.p);
  if (args.para || args.texto || args._.length) {
    throw new ErroEnvio("O enviar não recebe número nem texto: ele envia só a mensagem preparada com ls-whatsapp preparar.");
  }
  const pendente = lerPendente(ctx.p);
  if (pendente.erro) throw new ErroEnvio(pendente.erro);
  if (!confirmacaoMostrada(ctx.p)) {
    throw new ErroEnvio("A confirmação do Claude Code não apareceu para esta mensagem, então nada foi enviado. Rode ls-whatsapp enviar sozinho, num comando só, para a confirmação aparecer.");
  }
  const lojaAntes = abrirLoja(ctx.p.loja);
  const destino = destinoDe(lojaAntes, pendente.para);
  // O número que apareceu na confirmação tem que ser o número para onde vai.
  // (Para um lid, vale também o telefone que a loja já sabe que é dele, como o preparar mostra.)
  const possiveis = new Set([destino.jid, conversaCanonica(lojaAntes, destino.jid)].map(numeroDeEnvio));
  if (![...possiveis].some((numero) => pendente.rotulo === numero || pendente.rotulo.startsWith(`${numero} (`))) {
    throw new ErroEnvio("O destinatário da mensagem preparada não bate com o número. Prepare de novo.");
  }
  // E o rótulo e o texto são os que o preparar faria agora: nada entrou por fora dele.
  const rotulos = new Set([destino.jid, conversaCanonica(lojaAntes, destino.jid)].map((jid) => rotuloDeEnvio(lojaAntes, jid)));
  if (!rotulos.has(pendente.rotulo) || limparTexto(pendente.texto).trim() !== pendente.texto || !pendente.texto) {
    throw new ErroEnvio("A mensagem preparada não é a que o preparar faria agora (o nome do contato pode ter mudado). Prepare de novo.");
  }
  const historico = abrirEnvios(ctx.p.envios);
  const chave = destino.digitos || usuario(destino.jid);
  const novo = !jaConversou(lojaAntes, lojaAntes.lids[destino.jid] || destino.jid) && !historico.envios.some((e) => e.para === chave);
  const motivo = conferirEnvio(historico, { para: chave, texto: pendente.texto, novo });
  if (motivo) throw new ErroEnvio(motivo);
  let rotulo = "";
  await comConexao(ctx, async (conexao) => {
    let jid = destino.jid;
    if (destino.digitos) {
      jid = await conexao.enderecoDe(destino.digitos);
      if (!jid) throw new ErroEnvio(`O número ${formatarTelefone(destino.digitos)} não tem WhatsApp. Nada foi enviado.`);
    }
    conexao.conferirTrava();
    // Anota antes de enviar: se algo cair no meio, a trava de repetida segura um segundo envio.
    anotarEnvio(historico, { para: chave, texto: pendente.texto, novo });
    gravarJson(ctx.p.envios, historico);
    limparPendente(ctx.p);
    try {
      await conexao.enviarTexto(jid, pendente.texto);
    } catch (erro) {
      throw new ErroConexao(`O envio falhou no meio, e não dá para saber se a mensagem saiu. Confira no celular antes de tentar de novo. (${erro && erro.message ? erro.message : erro})`, 1);
    }
    rotulo = rotuloDe(conexao.loja, conexao.canonica(jid));
  });
  escrever(`Enviada para ${rotulo} às ${formatarHora(Date.now() / 1000).split(" ")[1]}.`);
  return 0;
}

async function desconectar(ctx) {
  const conta = contaConectada(ctx.p);
  let saiu = false;
  if (conta) {
    try {
      saiu = await comConexao(ctx, (conexao) => conexao.sair(), {});
    } catch {
      saiu = false;
    }
  }
  fs.rmSync(ctx.p.dados, { recursive: true, force: true });
  if (!conta) {
    escrever("Não havia WhatsApp conectado. Apaguei o que restava em .ls-whatsapp.");
  } else if (saiu) {
    escrever("Desconectado: este computador saiu de Aparelhos conectados, e a sessão e as mensagens guardadas foram apagadas.");
  } else {
    escrever("Apaguei a sessão e as mensagens guardadas neste computador, mas não consegui avisar o WhatsApp. No celular: Aparelhos conectados, toque neste computador e em Desconectar.");
  }
  return 0;
}

export async function principal(argv, opcoes = {}) {
  const [comando = "ajuda", ...resto] = argv;
  const args = lerArgumentos(resto);
  const ctx = await contexto(opcoes);
  const anterior = destino;
  if (opcoes.saida) destino = opcoes.saida;
  try {
    switch (comando) {
      case "status": return await status(ctx);
      case "conectar": return await conectar(ctx, args);
      case "ler": return await ler(ctx, args);
      case "contatos": return await contatos(ctx, args);
      case "preparar": return await preparar(ctx, args);
      case "enviar": return await enviar(ctx, args);
      case "desconectar": return await desconectar(ctx, args);
      case "instalar":
        escrever("O instalar roda pelo bin/ls-whatsapp (ou ls-whatsapp.cmd no Windows), não direto pelo Node.");
        return 2;
      case "ajuda": case "--help": case "-h":
        escrever(AJUDA);
        return 0;
      default:
        escrever(`Comando desconhecido: ${comando}\n\n${AJUDA}`);
        return 2;
    }
  } catch (erro) {
    if (erro instanceof ErroEnvio || erro instanceof ErroConexao) {
      escrever(erro.message);
      return erro.codigo;
    }
    escrever(`Erro inesperado: ${erro && erro.message ? erro.message : erro}`);
    return 1;
  } finally {
    destino = anterior;
  }
}

// Só roda quando é o programa principal (os testes importam sem rodar).
const chamado = process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url);
if (chamado) {
  principal(process.argv.slice(2)).then((codigo) => {
    process.exitCode = codigo;
    // O Baileys deixa relógios abertos; o comando é curto e termina aqui.
    setTimeout(() => process.exit(codigo), 200);
  });
}

export { servidor };
