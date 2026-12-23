// A conversa com o WhatsApp, pelo Baileys. Cada comando abre a conexão, faz o que tem de fazer
// e fecha: nada fica rodando por trás. O Baileys entra por injeção (biblioteca), para os testes
// usarem um socket falso e nunca parearem número nenhum.
import fs from "node:fs";
import path from "node:path";
import {
  abrirLoja, anotarContato, anotarLid, conversaCanonica, eConversaIndividual, garantirPasta,
  gravarLoja, guardarMensagem, jidDoTelefone, juntarConversas, normalizarJid, paraNumero, servidor,
  usuario,
} from "./nucleo.mjs";

export class ErroConexao extends Error {
  constructor(mensagem, codigo = 1) {
    super(mensagem);
    this.codigo = codigo;
  }
}

// Os códigos que o WhatsApp devolve ao fechar, em português.
export const MOTIVOS = {
  401: "O WhatsApp desligou esta conexão: o aparelho saiu de Aparelhos conectados, pelo celular ou pelo próprio WhatsApp.",
  403: "O WhatsApp recusou a conexão. Pode ser bloqueio do número: abra o WhatsApp no celular e veja se apareceu algum aviso.",
  411: "O WhatsApp recusou esta sessão. Desconecte e conecte de novo.",
  440: "Outra janela do Claude usou a mesma conexão ao mesmo tempo. Feche as outras e tente de novo.",
  503: "O WhatsApp está fora do ar agora. Tente de novo em alguns minutos.",
};

export function codigoDoErro(erro) {
  return (erro && erro.output && erro.output.statusCode) || (erro && erro.statusCode) || 0;
}

export function silencioso() {
  const nada = () => {};
  const logger = { level: "silent", trace: nada, debug: nada, info: nada, warn: nada, error: nada, fatal: nada };
  logger.child = () => logger;
  return logger;
}

function esperar(ms) {
  return new Promise((ok) => setTimeout(ok, ms));
}

// Ouve um evento até a condição valer ou o tempo acabar. Devolve true quando valeu.
function esperarEvento(sock, evento, condicao, ms) {
  return new Promise((ok) => {
    let feito = false;
    const fim = (valor) => {
      if (feito) return;
      feito = true;
      clearTimeout(relogio);
      if (sock.ev.off) sock.ev.off(evento, ouvir);
      ok(valor);
    };
    const ouvir = (dados) => {
      try {
        if (condicao(dados)) fim(true);
      } catch {
        // condição com erro não derruba o comando
      }
    };
    const relogio = setTimeout(() => fim(false), ms);
    sock.ev.on(evento, ouvir);
  });
}

export class Conexao {
  constructor({ baileys, pastas, saida = () => {}, tempos = {} }) {
    this.baileys = baileys;
    this.p = pastas;
    this.saida = saida;
    this.tempos = {
      pendentes: 30000, silencio: 3000, maximo: 25000, historico: 20000, depoisDoEnvio: 8000, digitando: 1,
      conectar: 90000, ...tempos,
    };
    this.loja = abrirLoja(pastas.loja);
    this.sock = null;
    this.eu = "";
    this.ultimoEvento = Date.now();
    this.historicoChegou = false;
    this.fechou = null;
  }

  async abrir({ aoQr, numeroCodigo, aoCodigo, semLimite = false } = {}) {
    const b = this.baileys;
    garantirPasta(this.p.sessao);
    const { state, saveCreds } = await b.useMultiFileAuthState(this.p.sessao);
    this.creds = state.creds;
    const { proto } = b;
    const tipos = proto && proto.HistorySync && proto.HistorySync.HistorySyncType;
    const config = {
      auth: state,
      autoConnect: false,
      logger: silencioso(),
      browser: b.Browsers ? b.Browsers.appropriate("Chrome") : undefined,
      // O celular continua recebendo as notificações: esta conexão não fica "online".
      markOnlineOnConnect: false,
      syncFullHistory: false,
      // Só o histórico recente. O completo traria anos de conversa para este computador.
      shouldSyncHistoryMessage: ({ syncType }) => !tipos || syncType !== tipos.FULL,
      // Grupo, lista de transmissão, status e canal não são ignorados aqui de propósito: o Baileys
      // recusaria (nack) essas mensagens e o WhatsApp mandaria de novo a cada conexão. Elas chegam,
      // são confirmadas e a loja (guardarMensagem) descarta tudo que não é conversa individual.
      getMessage: async (key) => this.mensagemEnviada(key),
      // Poucas tentativas: o comando é curto e não pode ficar preso tentando para sempre.
      reconnect: (ctx) => {
        if (ctx.attempt > 3) return false;
        return b.defaultReconnectPolicy ? b.defaultReconnectPolicy(ctx) : 1000;
      },
    };
    const sock = b.makeWASocket(config);
    this.sock = sock;
    sock.ev.on("creds.update", saveCreds);
    sock.ev.on("connection.update", (u) => this.aoMudarConexao(u, { aoQr, numeroCodigo, aoCodigo }));
    sock.ev.on("messages.upsert", ({ messages }) => this.aoChegar(messages));
    sock.ev.on("messaging-history.set", (h) => this.aoHistorico(h));
    sock.ev.on("contacts.upsert", (lista) => this.aoContatos(lista));
    sock.ev.on("contacts.update", (lista) => this.aoContatos(lista));
    sock.ev.on("lid-mapping.update", (par) => this.aoParLid(par));
    this.pendentes = esperarEvento(sock, "connection.update", (u) => u.receivedPendingNotifications === true, this.tempos.pendentes);
    try {
      const conectar = sock.connect();
      if (semLimite) {
        await conectar;
      } else {
        let relogio;
        const limite = new Promise((_, falha) => {
          relogio = setTimeout(() => falha(new ErroConexao("O WhatsApp demorou demais para responder. Confira a internet e tente de novo.", 1)), this.tempos.conectar);
        });
        try {
          await Promise.race([conectar, limite]);
        } finally {
          clearTimeout(relogio);
        }
      }
    } catch (erro) {
      throw this.traduzir(erro);
    }
    if (this.fechou) throw this.traduzir(this.fechou);
    this.eu = normalizarJid((sock.user && sock.user.id) || (state.creds.me && state.creds.me.id) || "");
    return sock;
  }

  traduzir(erro) {
    if (erro instanceof ErroConexao) return erro;
    const codigo = codigoDoErro(erro);
    if (codigo === 401) return new ErroConexao(MOTIVOS[401], 5);
    if (MOTIVOS[codigo]) return new ErroConexao(MOTIVOS[codigo], 1);
    const texto = String((erro && erro.message) || erro || "");
    if (/ENOTFOUND|EAI_AGAIN|ECONNREFUSED|ETIMEDOUT|ECONNRESET|getaddrinfo/i.test(texto)) {
      return new ErroConexao("Sem internet, ou a rede bloqueia o WhatsApp Web. Confira a internet e tente de novo.", 1);
    }
    if (/QR refs attempts ended|qr.*(ended|expired|timed out)/i.test(texto)) {
      return new ErroConexao("O QR code expirou sem ninguém ler. Rode o comando de novo para ter um QR novo.", 1);
    }
    return new ErroConexao(`A conexão com o WhatsApp falhou${codigo ? ` (código ${codigo})` : ""}. Tente de novo em um minuto.`, 1);
  }

  aoMudarConexao(u, { aoQr, numeroCodigo, aoCodigo }) {
    this.ultimoEvento = Date.now();
    if (u.qr) {
      if (numeroCodigo) {
        if (!this.pediuCodigo) {
          this.pediuCodigo = true;
          Promise.resolve(this.sock.requestPairingCode(numeroCodigo))
            .then((codigo) => aoCodigo && aoCodigo(codigo))
            .catch(() => {
              this.pediuCodigo = false;
              this.saida("O WhatsApp não aceitou pedir o código agora. Vou tentar de novo no próximo.");
            });
        }
      } else if (aoQr) {
        aoQr(u.qr);
      }
    }
    if (u.passkeyRequired) {
      this.saida("O WhatsApp pediu uma chave de acesso (passkey) para conectar, e este programa ainda não sabe fazer isso. Tente com o código: conectar --codigo <seu número com DDD>.");
    }
    if (u.reachoutTimeLock && u.reachoutTimeLock.isActive) {
      this.travaDoWhatsApp = u.reachoutTimeLock;
    }
    if (u.connection === "open") this.fechou = null;
    if (u.connection === "close" && u.lastDisconnect) {
      const codigo = codigoDoErro(u.lastDisconnect.error);
      // 515 é o normal logo depois de parear: o Baileys reconecta sozinho.
      if (codigo && codigo !== 515 && codigo !== 428) this.fechou = u.lastDisconnect.error;
    }
  }

  aoChegar(mensagens) {
    this.ultimoEvento = Date.now();
    for (const m of mensagens || []) guardarMensagem(this.loja, m, this.eu);
  }

  aoHistorico({ messages, contacts, lidPnMappings }) {
    this.ultimoEvento = Date.now();
    this.historicoChegou = true;
    for (const par of lidPnMappings || []) anotarLid(this.loja, par.lid, par.pn);
    for (const c of contacts || []) anotarContato(this.loja, c);
    const desde = Date.now() / 1000 - 7 * 86400;
    for (const m of messages || []) {
      if (paraNumero(m.messageTimestamp) >= desde) guardarMensagem(this.loja, m, this.eu);
    }
  }

  aoContatos(lista) {
    this.ultimoEvento = Date.now();
    for (const c of lista || []) anotarContato(this.loja, c);
  }

  aoParLid(par) {
    for (const item of Array.isArray(par) ? par : [par]) {
      if (item && item.lid && item.pn) anotarLid(this.loja, item.lid, item.pn);
    }
  }

  // Para o WhatsApp reenviar uma mensagem nossa que o outro lado não conseguiu abrir.
  mensagemEnviada(chave) {
    const guardada = this.enviadas && this.enviadas.get(chave && chave.id);
    return guardada || undefined;
  }

  // Espera o WhatsApp entregar o que chegou enquanto o computador estava desligado.
  async sincronizar({ esperarHistorico = false } = {}) {
    await this.pendentes;
    const inicio = Date.now();
    const limite = esperarHistorico ? this.tempos.historico + this.tempos.maximo : this.tempos.maximo;
    while (Date.now() - inicio < limite) {
      const quieto = Date.now() - this.ultimoEvento >= this.tempos.silencio;
      if (quieto && (!esperarHistorico || this.historicoChegou || Date.now() - inicio >= this.tempos.historico)) break;
      await esperar(Math.min(250, this.tempos.silencio));
    }
    juntarConversas(this.loja);
    this.loja.ultimaSincronizacao = Math.floor(Date.now() / 1000);
    this.gravar();
  }

  gravar() {
    gravarLoja(this.p.loja, this.loja);
  }

  // Confere no WhatsApp se o número existe e devolve o endereço certo dele.
  async enderecoDe(digitos) {
    const resposta = await this.sock.onWhatsApp(jidDoTelefone(digitos));
    const achado = (resposta || [])[0];
    if (!achado || !achado.exists) return null;
    if (achado.lid) anotarLid(this.loja, achado.lid, achado.jid);
    return normalizarJid(achado.jid);
  }

  // O WhatsApp avisa quando segurou os envios do número (excesso de mensagem, denúncia).
  conferirTrava() {
    if (this.travaDoWhatsApp && this.travaDoWhatsApp.isActive) {
      const ate = this.travaDoWhatsApp.timeEnforcementEnds;
      throw new ErroConexao(`O WhatsApp está segurando os envios deste número${ate ? ` até ${new Date(ate).toLocaleString("pt-BR")}` : ""}. Não mando nada antes disso.`, 1);
    }
  }

  async enviarTexto(jid, texto) {
    this.conferirTrava();
    if (!eConversaIndividual(jid)) throw new ErroConexao("Só conversa individual.", 2);
    const sock = this.sock;
    // Um momento "digitando", como uma pessoa faria.
    try {
      await sock.sendPresenceUpdate("composing", jid);
      await esperar(Math.min(4000, 1000 + String(texto).length * 30) * this.tempos.digitando);
      await sock.sendPresenceUpdate("paused", jid);
    } catch {
      // presença é enfeite: se falhar, segue o envio
    }
    const enviada = await sock.sendMessage(jid, { text: texto });
    this.enviadas = this.enviadas || new Map();
    if (enviada && enviada.key && enviada.message) this.enviadas.set(enviada.key.id, enviada.message);
    if (enviada && enviada.key) {
      guardarMensagem(this.loja, { ...enviada, key: { ...enviada.key, remoteJid: jid, fromMe: true } }, this.eu);
    }
    // Fica aberto uns segundos: se o outro lado pedir a mensagem de novo, ela ainda sai.
    await esperar(this.tempos.depoisDoEnvio);
    this.gravar();
    return enviada;
  }

  async sair() {
    try {
      await this.sock.logout();
      return true;
    } catch {
      return false;
    }
  }

  async fechar() {
    if (!this.sock) return;
    try {
      if (this.sock.disconnect) await this.sock.disconnect();
      else if (this.sock.end) this.sock.end(undefined);
    } catch {
      // já estava fechada
    }
  }

  canonica(jid) {
    return conversaCanonica(this.loja, jid);
  }
}

// Carrega o Baileys instalado na pasta do programa (fora do plugin, fora do cofre).
export async function carregarBaileys(pastaApp) {
  const { createRequire } = await import("node:module");
  const { pathToFileURL } = await import("node:url");
  const pacote = path.join(pastaApp, "package.json");
  if (!fs.existsSync(pacote)) return null;
  const exigir = createRequire(pacote);
  let caminho;
  try {
    caminho = exigir.resolve("baileys");
  } catch {
    return null;
  }
  const modulo = await import(pathToFileURL(caminho).href);
  const makeWASocket = modulo.makeWASocket || modulo.default;
  return { ...modulo, makeWASocket };
}

export async function carregarQr(pastaApp) {
  const { createRequire } = await import("node:module");
  try {
    return createRequire(path.join(pastaApp, "package.json"))("qrcode");
  } catch {
    return null;
  }
}

export { servidor, usuario };
